"""Gurukul NOTES – Std 10 Mathematics Part 1 (Algebra), Ch 4 Financial Planning."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from notes import Notes
from qbank import ROOT
import na04_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
def pc(p, x): return Fr(str(p)) * Fr(str(x)) / 100
def close(a, b, e=0.006): return abs(float(a) - float(b)) < e

# ---------------- verification of every number ----------------
# tax-invoice sample (goods)
inv = [(200, 5), (80, 28), (200, 18), (35, 0), (125, 12)]
tot = sum(Fr(v) * (100 + r) / 100 for v, r in inv); assert tot == Fr(72340, 100) and sum(pc(r / 2, v) for v, r in inv) == Fr(4170, 100)
# solved examples 4.1
assert pc(2.5, 545) == Fr(13625, 1000) and round(545 + 2 * 13.63, 2) == 572.26 and round(2 * 13.63, 2) == 27.26
assert Fr(90, 500) * 100 == 18 and 590 == 500 + 90
assert 50000 * 0.9 == 45000 and pc(9, 45000) == 4050 and 45000 + 8100 == 53100
# practice set 4.1
assert 12 / 2 == 6 and 9 * 2 == 18 and pc(14, 2800) == 392 and 2 * 392 == 784 and 2800 * 2 == 5600 and 2 * 784 == 1568
assert Fr(586) * Fr(118, 100) == Fr(69148, 100)
assert Fr(1770) * 100 / 118 == 1500 and pc(9, 1500) == 135
assert Fr(51200) * 100 / 128 == 40000 and pc(28, 40000) == 11200 and pc(14, 40000) == 5600
assert 40000 * Fr(95, 100) == 38000 and pc(28, 38000) == 10640 and 38000 + 10640 == 48640 and 10640 / 2 == 5320
# trading chain
assert [pc(12, v) for v in (200, 300, 400)] == [24, 36, 48] and [36 - 24, 48 - 36] == [12, 12] and 24 + 12 + 12 == 48 and 400 + 48 == 448
assert [v + pc(12, v) for v in (200, 300, 400)] == [224, 336, 448]
# solved examples 4.2
assert 8000 - 6500 == 1500 and 1500 / 2 == 750
assert pc(18, 8000) == 1440 and pc(18, 10000) == 1800 and 1800 - 1440 == 360
x = Fr(8000) * 100 / 118; y = Fr(10000) * 100 / 118
assert round(float(x), 2) == 6779.66 and round(8000 - 6779.66, 2) == 1220.34 and round(float(y), 2) == 8474.58 and round(10000 - 8474.58, 2) == 1525.42
assert round(1525.42 - 1220.34, 2) == 305.08 and round(305.08 / 2, 2) == 152.54
assert [pc(12, v) for v in (4000, 4800, 5200)] == [480, 576, 624] and 576 - 480 == 96 and 624 - 576 == 48 and 480 / 2 == 240 and 48 / 2 == 24 and 480 + 96 + 48 == 624
# practice 4.2
assert 122500 - 100500 == 22000 and 14750 - 12500 == 2250 and 4100 - 3800 == 300 and 4500 - 4100 == 400
assert pc(5, 26500) - pc(5, 24500) == 100 and pc(18, 10000) / 2 == 900
# IGST example
assert pc(28, 20000) == 5600 and pc(28, 25000) == 7000 and 3500 - 3500 == 0 and 5600 - 3500 == 2100 and 3500 - 2100 == 1400 and 7000 - 5600 == 1400
# shares
assert 50 * 120 == 6000 and 50 * 50 == 2500 and Fr(15 * 100, 120) == Fr(25, 2)
assert 10 + 7 == 17 and 25 - 16 == 9 and 350 * 17 == 5950 and 2750 * 4 == 11000 and 50 * 150 == 7500 and 5950 + 11000 + 7500 == 24450
assert 12000 // 12 == 1000 and 50 * 25 == 1250 and 50 * pc(30, 10) == 150 and Fr(150 * 100, 1250) == 12
# practice 4.3
assert Fr(20 * 100, 80) == 25 and 200 * 20 + 45 * 500 + 10540 == 37040 and 20000 // 25 == 800
assert round(float(Fr(7 * 100, 120)), 2) == 5.83 and Fr(16, 80) > Fr(20, 120) and 575 - 500 == 75
# brokerage
assert 150 + pc(0.5, 150) == Fr(15075, 100) and 100 * Fr(15075, 100) == 15075 and 150 - Fr(75, 100) == Fr(14925, 100)
assert pc(18, 75) == Fr(27, 2) and Fr(15075) + Fr(27, 2) == Fr(30177, 2) and pc(9, 75) == Fr(675, 100)
assert pc(0.5, 40) == Fr(1, 5) and 100 * Fr(201, 5) == 4020 and pc(18, 20) == Fr(18, 5) and 4020 + Fr(18, 5) == Fr(40236, 10)
assert pc(0.2, 125) == Fr(1, 4) and pc(18, Fr(1, 4)) == Fr(9, 200) and Fr(125) + Fr(1, 4) + Fr(9, 200) == Fr(125295, 1000)
assert Fr(125250) / Fr(12525, 100) == 1000 and 1000 * Fr(1, 4) == 250 and 1000 * Fr(9, 200) == 45
# Nalinitai
bp = 60 + pc(0.4, 60); n = Fr(6024) / bp; assert (bp, n) == (Fr(6024, 100), 100)
sp = 50 - pc(0.4, 50); assert sp == Fr(4980, 100) and n * sp == 4980 and n * pc(60, 10) == 600 and 4980 + 600 == 5580 and 6024 - 5580 == 444
loss = (n * (60 + pc(0.4, 60) * Fr(118, 100)) - (n * (50 - pc(0.4, 50) * Fr(118, 100)) + 600)); assert round(float(loss), 2) == 451.92
# practice 4.4
assert 200 + pc(0.3, 200) == Fr(20060, 100) and 1000 - pc(0.1, 1000) == 999
assert pc(0.2, 4500) == 9 and pc(9, 9) == Fr(81, 100) and 4500 + 9 + Fr(162, 100) == Fr(451062, 100)
assert pc(0.2, 15000) == 30 and pc(9, 30) == Fr(27, 10) and 15000 - 30 - Fr(54, 10) == Fr(1496460, 100)
per = 50 - pc(0.2, 50) - pc(18, pc(0.2, 50)); assert per == Fr(49882, 1000) and Fr(498820, 100) / per == 100
buy = 200 * 150 + 20; div = 200 * pc(50, 50); s1 = 100 * (50 + 100 - 10 - 100) ; s1 = 100 * 40 - 20; s2 = 100 * 125 - 20
assert (buy, div, s1, s2) == (30020, 5000, 3980, 12480) and buy - (div + s1 + s2) == 8560
# problem set 4A
assert 25000 * 0.9 == 22500 and pc(28, 22500) == 6300 and 22500 + 6300 == 28800 and 6300 / 2 == 3150
assert 1000 * Fr(95, 100) * Fr(105, 100) == Fr(9975, 10) and pc(5, 250000) == 12500
assert pc(5, 90000) - pc(5, 85000) == 250 and pc(5, 85000) == 4250
assert pc(18, 64500) - 1550 == 10060 and Fr(10060, 2) == 5030
assert Fr(84000) * 100 / 112 == 75000 and pc(12, 75000) == 9000 and 9000 / 2 == 4500
assert pc(18, 180000) == 32400 and pc(18, 220000) == 39600 and pc(9, 180000) == 16200 and pc(9, 220000) == 19800
assert (32400 - pc(18, 150000)) / 2 == 2700 and (39600 - 32400) / 2 == 3600
assert pc(28, 14000) == 3920 and 3920 / 2 == 1960 and pc(28, 16800) == 4704 and 4704 / 2 == 2352 and (4704 - 3920) / 2 == 392
assert [pc(12, v) for v in (5000, 6000, 6500)] == [600, 720, 780] and [720 - 600, 780 - 720] == [120, 60] and 600 + 120 + 60 == 780 and 6500 + 780 == 7280
# problem set 4B
assert pc(30, 100) == 30 and 130 + pc(0.3, 130) == Fr(13039, 100) and 10 * Fr(50, 100) == 5
assert Fr(40 * 50, 50 * 180) * 100 == Fr(200, 9) and round(200 / 9, 1) == 22.2 and 300 * (100 - 30) == 21000 and 60000 // 120 == 500
sh = 10200 // 100; buy6 = 10200 + pc(0.1, 10200)
rec = 60 * (125 - pc(0.1, 125)) + (sh - 60) * (90 - pc(0.1, 90)); assert sh == 102 and round(float(rec - buy6), 2) == 1058.52
assert Fr(12, 132) < Fr(16, 144) and 1000 * Fr(50118, 1000) == 50118 and 50 * (1 + Fr(2, 1000) * Fr(118, 100)) == Fr(50118, 1000)
assert pc(0.1, 30350 + 69650) * Fr(118, 100) == 118 and 100 * 1200 == 120000 and pc(0.3, 120000) == 360 and pc(18, 360) == Fr(324, 5) and 120000 + 360 + Fr(324, 5) == Fr(1204248, 10)
c = 22 * 660; cost = c + pc(0.1, c); inc = 22 * 650 - pc(0.1, 22 * 650) + 22 * pc(20, 100)
assert c == 14520 and round(float(inc - cost), 2) == 191.18 and round(float((inc - cost) / cost * 100)) == 1
# NAV
assert Fr(200, 8) == 25 and 10000 // 25 == 400 and Fr(1065, 100) * 500 == 5325

N = Notes("MATHEMATICS – I (ALGEBRA)", "Ch4", class_label="10")
N.title("Chapter 4 : Financial Planning", "Complete notes for SSC Board  •  GST, tax invoice, input tax credit, shares, brokerage, mutual funds and SIP")
N.box("key", "Chapter at a glance", ["GST: CGST + SGST (same state), IGST (different states); tax invoice, HSN / SAC, GSTIN", "GST payable = Output tax − Input tax credit (ITC)", "Shares: FV, MV, premium / discount, dividend on FV, rate of return, brokerage + GST on brokerage",
      "Mutual funds: NAV, units, SIP"])
N.h1("Part A – Goods and Services Tax (GST)")
N.h1("1. Introduction to GST")
N.para("<b>GST = Goods and Service Tax</b>, a single indirect tax on supply of goods and services, in force in India from <b>1 July 2017</b>. Before GST every state levied different taxes at different stages. GST subsumes excise duty, custom (countervailing and special additional) duty, VAT, central sales tax, service tax, luxury tax, entertainment tax, octroi, central surcharges and cess – hence <b>‘One nation, One tax, One market’</b>.")
N.bullets(["Tax is <b>indirect</b>: the trader collects it from the customer and pays it to the government, so the consumer finally bears it.", "<b>Dual model</b>: equal amounts go to the Central and State governments.",
           "Removes the <b>cascading effect</b> (tax on tax) through input tax credit; transparent, technology-driven, statewise registration, boosts ‘Make in India’.", "Electricity, petrol and diesel are outside GST (as printed in the book)."])
N.figure(fig["types"], 15.5, "The types of GST.")
N.table([["Type", "When levied", "Collected by"], ["CGST + SGST", "Trade <b>within a state</b> (intra-state); equal rates", "Centre and State, half each"], ["CGST + UTGST", "Trade within a Union Territory (e.g. Chandigarh)", "Centre and Union Territory"],
         ["IGST", "Trade <b>between two or more states</b> (inter-state)", "Centre only"], ["Composition scheme", "Annual turnover ₹20 lakh – ₹1.5 crore (see section 6)", "Special low rates"]], widths=[3.6, 8.4, 5]); N.shade_header()
N.h1("2. Tax Invoice")
N.para("A <b>tax invoice</b> is the bill issued by a GST-registered supplier. It shows supplier name, address, GSTIN, invoice number and date, description of goods with <b>HSN</b> code (services: <b>SAC</b>), taxable amount, rate and amount of CGST and SGST, and the total.")
N.bullets(["<b>GSTIN</b> – Goods and Service Tax Identification Number: <b>15 alpha-numerals</b> (2-digit state code + 10-digit PAN + 1 registration digit + ‘Z’ + check-sum digit). Compulsory when the annual turnover in the previous financial year exceeds ₹20 lakh. State code of Maharashtra = 27.",
           "<b>HSN</b> – Harmonized System of Nomenclature (numerical code for goods).  <b>SAC</b> – Service Accounting Code (for services).",
           "<b>CGST</b> goes to the Central Government, <b>SGST</b> to the State Government. <b>In a tax invoice CGST amount = SGST amount</b> and GST rate = CGST rate + SGST rate.",
           "<b>Taxable value</b> = value of goods before GST. <b>Invoice value (total value)</b> = taxable value + GST. If not stated, the selling price is the taxable value.",
           "<b>B2B</b> – sale between two GSTIN holders; <b>B2C</b> – sale by a GSTIN holder to a consumer (last link of the chain)."])
N.figure(fig["gstin"], 15.5, "Anatomy of a GSTIN.")
N.h2("GST slabs (book’s list)")
N.table([["Rate", "Type", "Goods (examples)", "Services (examples)"], ["0 %", "Zero rated", "food grains, fruits, vegetables, milk, salt, earthen pots", "education, health care, public library, charitable activities"],
         ["5 %", "Low rated", "LPG cylinder, tea, coffee, oil, honey, spices, sweets", "railway, bus, taxi, economy air travel"], ["12 %", "Standard (I)", "butter, ghee, dry fruits, jam, pickles, mobile phone", "printing job work, guest house"],
         ["18 %", "Standard (II) – most items", "marble, granite, perfumes, computer, printer, CCTV", "courier, outdoor catering, cinema, currency exchange, broker services"], ["28 %", "Highly rated", "luxury items, motor cycles, AC, fridge, washing machine, aerated water", "five-star hotels, amusement parks, casino, IPL"]], widths=[1.6, 3.2, 6.4, 5.8]); N.shade_header()
N.para("<i>The rates and codes are for information; the book says there is no need to memorise them – rates are given in every question.</i>")
N.h2("The book’s sample goods invoice (A to Z Sweet Mart, 31-Jul-2017)")
N.table([["Product", "Taxable ₹", "CGST", "SGST", "Total ₹"], ["Pedhe 500 g", "200.00", "2.5 % = 5.00", "2.5 % = 5.00", "210.00"], ["Chocolate", "80.00", "14 % = 11.20", "14 % = 11.20", "102.40"], ["Ice-cream", "200.00", "9 % = 18.00", "9 % = 18.00", "236.00"], ["Bread", "35.00", "0 %", "0 %", "35.00"], ["Butter 250 g", "125.00", "6 % = 7.50", "6 % = 7.50", "140.00"], ["Total", "", "41.70", "41.70", "<b>723.40</b>"]], widths=[3.6, 2.6, 3.8, 3.8, 3.2]); N.shade_header()
N.para("So the GST rates here are 5 %, 28 %, 18 %, 0 % and 12 % – each is twice the CGST rate. The service invoice (Food Junction, Pune) is similar but uses a <b>SAC</b> instead of an HSN.")
N.h1("3. Computation of GST")
N.box("key", "Formulas", ["GST rate = CGST rate + SGST rate;  CGST rate = SGST rate = ½ GST rate", "GST amount = rate % × taxable value;  Total (invoice) value = taxable value + CGST + SGST", "Taxable value from total value:  taxable value = total value × 100/(100 + rate)",
      "After discount: taxable value = printed price − discount (GST is charged on the discounted price)"])
N.example("Arati Gas Agency sells an LPG cylinder, taxable value ₹545, GST 5 %. Find CGST, SGST, the amount paid and GST payable by the agency.", ["CGST rate = SGST rate = 2.5 %. CGST = 2.5/100 × 545 = 13.625 ≈ ₹13.63; SGST = ₹13.63.", "Consumer pays 545 + 13.63 + 13.63 = ₹572.26.", "The agency pays CGST ₹13.63 + SGST ₹13.63 = ₹27.26 as GST (collected from the consumer)."], "₹572.26; GST ₹27.26")
N.example("A courier agent charges ₹590 in all; taxable value ₹500, CGST ₹45, SGST ₹45. Find the GST rate.", ["Total GST = 45 + 45 = ₹90.  Rate = 90/500 × 100 = 18 %."], "18 %")
N.example("A laptop with printed price ₹50 000 is sold at 10 % discount; GST 18 % on the discounted price.", ["Discount = ₹5000, taxable value = ₹45 000. CGST rate 9 %: CGST = 9/100 × 45 000 = ₹4050 = SGST.", "Amount paid = 45 000 + 4050 + 4050 = ₹53 100."], "CGST = SGST = ₹4050; pays ₹53 100")
N.h2("Practice Set 4.1 – answers")
N.table([["Q", "Working", "Answer"], ["1", "12 % ÷ 2", "CGST 6 %, SGST 6 %"], ["2", "SGST = CGST; GST = 9 + 9", "SGST 9 %, GST 18 %"], ["3", "14 % of 2800 = 392 per tin; 2 tins", "CGST ₹784, SGST ₹784"],
         ["4", "586 × 118/100", "₹691.48"], ["5", "1770 × 100/118 = 1500; 9 % of 1500", "Taxable ₹1500, CGST ₹135, SGST ₹135"],
         ["6", "(1) SGST = 14 %  (2) GST = 28 %  (3) 51 200 × 100/128 = 40 000  (4) 28 % of 40 000 = 11 200  (5), (6) half each", "14 %; 28 %; ₹40 000; ₹11 200; ₹5600; ₹5600"],
         ["7", "Discount 5 % of 40 000 = 2000 → 38 000; GST 28 % = 10 640 (5320 + 5320); 38 000 + 10 640", "₹48 640; CGST ₹5320, SGST ₹5320"]], widths=[1.1, 9.4, 6.5]); N.shade_header()
N.h1("4. GST in a Trading Chain – Input Tax Credit (ITC)")
N.box("def", "Input tax, output tax, ITC", ["<b>Input tax</b> = GST paid by a trader when he <b>purchases</b>.   <b>Output tax</b> = GST he collects when he <b>sells</b>.", "<b>Input Tax Credit (ITC)</b> = deduction of the input tax from the output tax when paying to the government.", "<b>GST payable = Output tax − ITC</b>;   payable CGST = payable SGST = ½ GST payable."])
N.para("<b>Illustration (book):</b> a manufacturer sells a watch for ₹200 to a wholesaler, who sells it for ₹300 to a retailer, who sells it for ₹400 to a customer; GST 12 % at each stage. Each sale generates its own tax invoice (CGST 6 % + SGST 6 %).")
N.figure(fig["chain"], 15.5, "GST paid at each stage of the chain: the government finally receives 12 % of the last price.")
N.table([["Stage", "Taxable value", "Output tax (CGST + SGST)", "ITC", "GST payable", "Invoice total", "Type"], ["Manufacturer → wholesaler", "₹200", "12 + 12 = 24", "0", "₹24 (12 + 12)", "₹224", "B2B"], ["Wholesaler → retailer", "₹300", "18 + 18 = 36", "24", "₹12 (6 + 6)", "₹336", "B2B"], ["Retailer → consumer", "₹400", "24 + 24 = 48", "36", "₹12 (6 + 6)", "₹448", "B2C"]], widths=[3.6, 2, 3.2, 1.2, 2.6, 2.2, 1.6]); N.shade_header()
N.box("remember", "Key observations", ["Each trader pays only the tax on his <b>value addition</b> (e.g. wholesaler: 36 − 24 = 12), because he gets back the tax he had paid as ITC.", "The consumer finally pays ₹448, so the total ₹48 of tax is borne by the consumer – GST is an <b>indirect tax</b>.", "If output tax = input tax, nothing is payable; if output tax is less than input tax, there is no payment and the excess credit is carried forward (book’s ‘Let’s think’)."])
N.example("Retailer Rohit paid GST ₹6500 on purchases and collected ₹8000 on sales. Find ITC, payable GST, CGST and SGST.", ["Input tax = ITC = ₹6500; output tax = ₹8000.", "GST payable = 8000 − 6500 = ₹1500; CGST = SGST = ₹750."], "₹1500 (₹750 + ₹750)")
N.example("Jay Chemicals buys liquid soap, taxable value ₹8000, sells at taxable value ₹10 000; GST 18 %.", ["Input tax = 18 % of 8000 = 1440; output tax = 18 % of 10 000 = 1800.", "GST payable = 1800 − 1440 = ₹360; CGST = SGST = ₹180."], "CGST ₹180, SGST ₹180")
N.example("Same, but the prices ₹8000 and ₹10 000 are <b>with GST</b> (18 %).", ["Total value : taxable value = 118 : 100, so taxable value = total × 100/118.", "Purchase: taxable = 8000 × 100/118 = ₹6779.66; input tax = 8000 − 6779.66 = ₹1220.34.", "Sale: taxable = 10 000 × 100/118 = ₹8474.58; output tax = 10 000 − 8474.58 = ₹1525.42.", "GST payable = 1525.42 − 1220.34 = ₹305.08; CGST = SGST = ₹152.54."], "CGST ₹152.54, SGST ₹152.54")
N.para("<i>Compare the last two examples: always check whether the printed price includes GST.</i>")
N.example("Cycle: manufacturer → wholesaler ₹4000, wholesaler → retailer ₹4800, retailer → customer ₹5200 (taxable values); GST 12 %.", ["Manufacturer: 12 % of 4000 = ₹480 payable (CGST 240, SGST 240).", "Wholesaler: output 12 % of 4800 = 576; payable 576 − 480 = ₹96 (48 + 48).", "Retailer: output 12 % of 5200 = 624; payable 624 − 576 = ₹48 (24 + 24).", "Total payable = 480 + 96 + 48 = ₹624 = 12 % of 5200."], "₹480, ₹96, ₹48; total ₹624")
N.h2("Practice Set 4.2 – answers")
N.table([["Q", "Working", "Answer"], ["1", "1 22 500 − 1 00 500", "₹22 000"], ["2", "ITC = input tax ₹12 500; 14 750 − 12 500", "ITC ₹12 500; payable ₹2250"],
         ["3", "Amir: 4100 − 3800 = 300; Akbari: 4500 − 4100 = 400 (Mayank is the last buyer: pays 4500 as input tax)", "Amir ₹300 (150 + 150); Akbari ₹400 (200 + 200)"], ["4", "Output 5 % of 26 500 = 1325; input 5 % of 24 500 = 1225; 1325 − 1225", "GST ₹100: CGST ₹50, UTGST ₹50"],
         ["5", "Tax invoice is for the <b>sale</b>: 18 % of 10 000 = 1800", "CGST = SGST = ₹900"], ["6, 7", "Make a B2C / B2B tax invoice from the data (name, address, GSTIN, HSN, rate, CGST, SGST, total)", "format exercise"]], widths=[1.1, 9.4, 6.5]); N.shade_header()
N.h2("Worked format for Q6 (B2C invoice)")
N.table([["Item", "HSN", "Taxable ₹", "Rate", "CGST", "SGST", "Total ₹"], ["Mobile battery ×1", "8507", "200.00", "12 %", "12.00", "12.00", "224.00"], ["Headphone ×1", "8518", "750.00", "18 %", "67.50", "67.50", "885.00"], ["Total", "", "950.00", "", "79.50", "79.50", "<b>1109.00</b>"]], widths=[4, 1.6, 2.4, 1.6, 2.2, 2.2, 3]); N.shade_header()
N.h1("5. IGST and Composition Scheme (For more information)")
N.para("<b>IGST</b> is charged by the Central Government when goods go from one state to another. ITC of IGST is first used for IGST output liability, then CGST, and the rest for SGST.")
N.example("Trader M (Maharashtra) buys scooter parts worth ₹20 000 from trader P (Punjab) and pays 28 % IGST. He sells locally for ₹25 000 collecting 28 % GST. Find the SGST payable.", ["Input IGST = 28 % of 20 000 = ₹5600. Output = 28 % of 25 000 = ₹7000 = CGST 3500 + SGST 3500.", "Use credit for CGST first: CGST payable = 3500 − 3500 = 0; remaining credit 5600 − 3500 = 2100 goes to SGST.", "SGST payable = 3500 − 2100 = ₹1400 (total tax paid 1400 = 7000 − 5600)."], "SGST payable ₹1400, CGST ₹0")
N.h2("Composition scheme")
N.bullets(["For dealers with annual turnover less than ₹1.5 crore (and above ₹20 lakh); rates: <b>restaurants 5 %</b> (2.5 + 2.5), <b>manufacturers and traders 1 %</b> (0.5 + 0.5).", "They cannot collect tax from customers, so they issue a <b>bill of supply</b>, not a tax invoice; they print ‘Composition taxable person not eligible to collect tax on supplies’.",
           "Cannot claim ITC; file return <b>quarterly</b>; cannot make inter-state sales (but may purchase from other states); signboard must say ‘Composition taxable person’."])
N.h1("Part B – Shares, Mutual Funds and SIP")
N.h1("6. Shares")
N.para("To start a company the promoters need <b>capital</b>, divided into small equal parts called <b>shares</b> (₹1, ₹2, ₹5, ₹10, ₹100 …) and sold in the share market. A company is registered under the Indian Companies Act, 1956 and is a <b>Limited Company</b>.")
N.table([["Term", "Meaning"], ["Share", "Smallest unit of the capital; value printed on the share certificate"], ["Share holder", "Part owner of the company in proportion to the number of shares held"], ["Stock exchange", "Place where shares are bought and sold – BSE (oldest in Asia) and NSE (largest in India)"],
         ["Face value (FV)", "Value printed on the certificate (nominal / par value)"], ["Market value (MV)", "Price at which the share is bought or sold in the market; changes with demand and supply"], ["Dividend", "Part of the annual profit distributed per share; <b>always calculated on the face value</b>; tax free for the share holder"],
         ["SENSEX / NIFTY", "Indices: SENSEX (BSE, 30 stocks, introduced 1-1-1986); NIFTY (NSE, 50 stocks)"], ["Demat account", "Electronic record of shares held; a trading account is needed to buy / sell; brokers are SEBI-registered"]], widths=[3.4, 13.6]); N.shade_header()
N.box("key", "Comparing MV and FV", ["MV > FV : share at <b>premium</b> (premium = MV − FV)     MV = FV : at <b>par</b>     MV < FV : at <b>discount</b> (discount = FV − MV)", "MV = FV + premium  or  MV = FV − discount"])
N.box("key", "Formulas for shares", ["Sum invested = number of shares × MV;   number of shares = sum invested ÷ MV", "Dividend per share = dividend % × FV / 100;  total dividend = number of shares × dividend per share", "<b>Rate of return = (dividend income ÷ sum invested) × 100</b>"])
N.example("50 shares, FV ₹100, bought at MV ₹120; 15 % dividend per share. Rate of return?", ["For one share: invested ₹120, dividend 15 % of 100 = ₹15.", "Rate of return = 15/120 × 100 = 12.5 %."], "12.5 %")
N.example("Complete: (i) FV ₹10, premium ₹7; (ii) FV ₹25, MV ₹16; (iii) at par, MV ₹5.", ["(i) MV = 10 + 7 = ₹17.  (ii) discount = 25 − 16 = ₹9.  (iii) FV = ₹5."], "17; discount ₹9; FV ₹5")
N.example("Neel: A 350 shares FV ₹10 premium ₹7; B 2750 shares FV ₹5 discount ₹1; C 50 shares FV ₹100 MV ₹150. Total investment?", ["A: MV 17, 350 × 17 = 5950.  B: MV 4, 2750 × 4 = 11 000.  C: 50 × 150 = 7500.", "Total = 5950 + 11 000 + 7500 = ₹24 450."], "₹24 450")
N.example("Smita invests ₹12 000 in shares FV ₹10 at premium ₹2. How many shares?", ["MV = 10 + 2 = ₹12; shares = 12 000 / 12 = 1000."], "1000 shares")
N.example("50 shares FV ₹10 bought at MV ₹25, dividend 30 %. Find investment, dividend, rate of return.", ["Investment = 50 × 25 = ₹1250.", "Dividend per share = 30/100 × 10 = ₹3; total = 50 × 3 = ₹150.", "Rate of return = 150/1250 × 100 = 12 %."], "₹1250; ₹150; 12 %")
N.h2("Practice Set 4.3 – answers")
N.table([["Q", "Working", "Answer"], ["1", "(1) at par → MV = FV = ₹100; (2) premium 500, MV 575 → FV = 575 − 500; (3) MV 5 < FV 10 → discount 10 − 5", "MV ₹100; FV ₹75; at discount of ₹5"],
         ["2", "Dividend per share = 20 % of 100 = ₹20; return = 20/80 × 100", "25 %"], ["3", "A: MV = 2 + 18 = 20, 200 × 20 = 4000; B: 45 × 500 = 22 500; C: 10 540", "₹37 040"],
         ["4", "MV = 5 + 20 = ₹25; 20 000 / 25", "800 shares"], ["5", "Dividend 7 % of 100 = ₹7; 7/120 × 100", "5.83 %"],
         ["6", "With the same FV compare dividend ÷ MV: A = 16/80 = 0.20; B = 20/120 = 0.167. A gives more per rupee invested", "Company A is more profitable"]], widths=[1.1, 10.4, 5.5]); N.shade_header()
N.h1("7. Brokerage and GST on Brokerage")
N.para("Only registered members of the stock exchange – <b>share brokers</b> – can trade for us. For this service they charge <b>brokerage</b>, always calculated on the <b>market value</b>. GST at <b>18 %</b> is charged on the brokerage (CGST 9 % + SGST 9 %). (STT, SEBI charges, stamp duty are ignored in the book.)")
N.box("key", "Buying and selling", ["Cost of one share when buying = MV + brokerage (+ GST on brokerage)", "Amount received for one share when selling = MV − brokerage (− GST on brokerage)", "Gain or loss = total received (selling + dividend) − total spent"])
N.example("FV ₹100, MV ₹150, brokerage 0.5 %. Cost of 100 shares; receipt on selling 100 shares?", ["Brokerage per share = 0.5 % of 150 = ₹0.75.", "Buying: 150.75 × 100 = ₹15 075 (share price 15 000 + brokerage 75).", "Selling: (150 − 0.75) × 100 = ₹14 925."], "buy ₹15 075; sell ₹14 925")
N.example("Add 18 % GST on the brokerage ₹75 in the previous purchase – contract note.", ["GST = 18 % of 75 = ₹13.50 (CGST 6.75 + SGST 6.75).", "Total value = 15 000 + 75 + 13.50 = ₹15 088.50."], "₹15 088.50")
N.table([["No. of shares", "MV", "Total price", "Brokerage 0.5 %", "CGST 9 % on brokerage", "SGST 9 % on brokerage", "Total value"], ["100 (B)", "150", "₹15 000", "₹75", "₹6.75", "₹6.75", "₹15 088.50"]], widths=[2.2, 1.4, 2.4, 2.6, 3, 3, 2.4]); N.shade_header()
N.example("Bashirkhan buys 100 shares of MV ₹40, brokerage 0.5 %, GST 18 % on brokerage. Total paid?", ["Brokerage per share = 0.5 % of 40 = ₹0.20; cost of 100 shares = 40.20 × 100 = ₹4020; brokerage = ₹20.", "GST = 18 % of 20 = ₹3.60; total = 4020 + 3.60 = ₹4023.60."], "₹4023.60")
N.example("Pankajrao invests ₹1 25 295 in shares, FV ₹10, MV ₹125, brokerage 0.2 %, GST 18 %. Find shares, brokerage, GST.", ["Brokerage per share = 0.2 % of 125 = ₹0.25; GST per share = 18 % of 0.25 = ₹0.045.", "Cost per share = 125 + 0.25 + 0.045 = ₹125.295; shares = 1 25 295 / 125.295 = 1000.", "Total brokerage = 1000 × 0.25 = ₹250; total GST = 1000 × 0.045 = ₹45.  (The book’s working prints the sum as 1,25,250 = 1000 × 125.25 – it is the cost without GST; the question’s ₹1,25,295 includes GST.)"], "1000 shares; brokerage ₹250; GST ₹45")
N.example("Nalinitai invested ₹6024 in shares FV ₹10, MV ₹60; sold all at MV ₹50 after 60 % dividend; brokerage 0.4 % each time (ignore GST). Gain or loss?", ["Buy: brokerage 0.4 % of 60 = 0.24; cost per share 60.24; number = 6024/60.24 = 100.", "Sell: brokerage 0.4 % of 50 = 0.20; receive 49.80 per share → 100 × 49.80 = ₹4980.", "Dividend = 60 % of 10 = ₹6 per share → ₹600.  Income = 4980 + 600 = ₹5580.", "Loss = 6024 − 5580 = ₹444.  (With 18 % GST on the brokerage the loss becomes ₹451.92 – verified by calculation.)"], "Loss ₹444")
N.h2("Practice Set 4.4 – answers")
N.table([["Q", "Working", "Answer"], ["1", "200 + 0.3 % of 200 = 200 + 0.60", "₹200.60"], ["2", "1000 − 0.1 % of 1000 = 1000 − 1", "₹999"],
         ["3", "Buy 100 × 45 = 4500; brokerage 0.2 % = 9; GST 9 % of 9 = 0.81 each; total 4500 + 9 + 1.62.  Sell 75 × 200 = 15 000; brokerage 30; 9 % of 30 = 2.70 each; total 15 000 − 30 − 5.40", "Buy ₹4510.62;  Sell ₹14 964.60"],
         ["4", "Per share: 50 − 0.10 − 18 % of 0.10 (0.018) = 49.882; 4988.20 / 49.882", "100 shares"],
         ["5", "Buy 200 × (50 + 100) = 30 000 + 20 brokerage = 30 020. Dividend 50 % of 50 = 25 → 5000. Sell 100 at MV 40: 4000 − 20 = 3980. Sell 100 at MV 125: 12 500 − 20 = 12 480. Receipts = 5000 + 3980 + 12 480 = 21 460", "Loss = 30 020 − 21 460 = ₹8560"]], widths=[1.1, 11.4, 4.5]); N.shade_header()
N.h1("8. Mutual Funds and SIP")
N.para("In a <b>mutual fund (MF)</b> many investors with a common objective pool money, managed by professional experts of an <b>Asset Management Company (AMC)</b>, who invest in shares (<b>equity fund</b>), debentures and bonds (<b>debt fund</b>) or a mix (<b>balanced fund</b>). Investment gets diversified, so the risk reduces; profit is shared among investors. As we get <b>shares</b> in the share market, we get <b>units</b> in a mutual fund; the market value of one unit is the <b>NAV – Net Asset Value</b>.")
N.box("key", "NAV formulas", ["NAV of one unit × number of units = total fund value", "NAV = total fund value ÷ number of units issued;   number of units = sum invested ÷ NAV"])
N.box("def", "SIP – Systematic Investment Plan", ["Investing a small fixed amount (e.g. ₹500) at regular intervals – monthly or quarterly – in a mutual fund. It builds the saving habit, protects from market fluctuations and suits long periods (minimum 3–5 years, best 10–15 years)."])
N.bullets(["<b>Benefits of mutual funds:</b> professional managers, diversification, transparency, liquidity (units can be redeemed), limited risk, short- and long-term gains; ELSS funds qualify for deduction under section 80C.", "‘Mutual fund investments are subject to market risk’ – returns are not guaranteed; risk and return go hand in hand. Bank / post-office FDs are safer but give a low return that barely beats inflation."])
N.example("Total value of a scheme ₹200 crore, 8 crore units issued. NAV? Units for ₹10 000 at NAV ₹25?", ["NAV = 200/8 = ₹25 per unit.  Units = 10 000/25 = 400."], "₹25; 400 units")
N.h1("Problem Set 4A – answers")
N.table([["Q", "Working", "Answer"], ["1", "(1) zero for essentials (2) CGST (3) 1 July 2017 (4) 18/2 (5) 15 alpha-numerals (6) B2B", "C, B, D, B, A, B"], ["2", "25 000 − 10 % = 22 500; GST 28 % = 6300", "Bill ₹28 800; CGST ₹3150, SGST ₹3150"],
         ["3", "1000 − 5 % = 950; +5 % GST", "₹997.50"], ["4", "Surat and Rajkot are both in Gujarat → CGST + SGST together 5 % of 2 50 000", "₹12 500"], ["5", "ITC = 5 % of 85 000 = 4250; output 5 % of 90 000 = 4500", "ITC ₹4250; payable ₹250"],
         ["6", "Output 18 % of 64 500 = 11 610; ITC 1550; payable 10 060", "ITC ₹1550; CGST ₹5030, SGST ₹5030"], ["7", "Taxable = 84 000 × 100/112 = 75 000; GST 9000", "₹75 000; CGST ₹4500, SGST ₹4500"],
         ["8", "Wholesaler’s invoice: 18 % of 1 80 000 = 32 400; retailer’s: 18 % of 2 20 000 = 39 600. Payable: wholesaler 32 400 − 27 000 = 5400; retailer 39 600 − 32 400 = 7200", "Invoices CGST/SGST ₹16 200 each and ₹19 800 each; payable ₹2700 + ₹2700 and ₹3600 + ₹3600"],
         ["9", "Anna: 28 % of 14 000 = 3920; shopkeeper: 28 % of 16 800 = 4704; payable 4704 − 3920 = 784", "(1) ₹1960 + ₹1960 (2) ₹2352 + ₹2352 (3) ₹392 + ₹392"]], widths=[1.1, 9.8, 6.1]); N.shade_header()
N.para("<b>Q10</b> (12 % GST; taxable values ₹5000, ₹6000, ₹6500):")
N.table([["Person", "Output tax", "ITC", "Payable CGST", "Payable SGST", "Payable GST"], ["Wholesaler", "600", "0", "300", "300", "600"], ["Distributor", "720", "600", "60", "60", "120"], ["Retailer", "780", "720", "30", "30", "60"], ["Total", "", "", "390", "390", "<b>780</b>"]], widths=[3.2, 2.6, 2.2, 3, 3, 3]); N.shade_header()
N.para("Consumer pays 6500 + 780 = <b>₹7280</b>. Tax invoice I (wholesaler → distributor) and II (distributor → retailer) are <b>B2B</b>; III (retailer → consumer) is <b>B2C</b>.")
N.h1("Problem Set 4B – answers")
N.table([["Q", "Working", "Answer"], ["1", "(1) MV < FV, 100 − 75 (2) 50 % of 10 (3) 10.65 × 500 = 5325 (4) 18 % (5) added to", "B, B, A, C, A"], ["2", "MV = 130; brokerage 0.3 % of 130 = 0.39", "₹130.39"],
         ["3", "Dividend 40 % of 100 = 40 per share → 2000; investment 50 × 180 = 9000; 2000/9000 × 100", "22.2 %"], ["4", "MV = 100 − 30 = 70; 300 × 70", "₹21 000"], ["5", "60 000 / 120", "500 shares"],
         ["6", "102 shares at ₹100: cost 10 200 + brokerage 10.20 = 10 210.20. Sold 60 at 125 (−0.125 brokerage): 7492.50; 42 at 90 (−0.09): 3776.22; total 11 268.72", "Profit ₹1058.52"],
         ["7", "Dividend ÷ MV: A = 12/132 = 9.09 %; B = 16/144 = 11.11 %", "Company B"], ["8", "Cost per share = 50 + 0.10 + 0.018 = 50.118; 50 118 / 50.118", "1000 shares"],
         ["9", "Total traded = 30 350 + 69 650 = 1 00 000; brokerage 0.1 % = 100; GST 18 % of 100 = 18", "₹118"],
         ["10", "100 × 1200 = 1 20 000; brokerage 0.3 % = 360; GST 18 % of 360 = 64.80", "(1) ₹1 20 000 (2) ₹360 (3) ₹64.80 (4) ₹1 20 424.80"],
         ["11", "Cost 22 × 660 = 14 520 + 14.52 brokerage = 14 534.52. Sale 22 × 650 = 14 300 − 14.30 = 14 285.70; dividend 20 % of 100 × 22 = 440; receipts 14 725.70; profit 191.18; 191.18/14 534.52 × 100 = 1.3", "Sum invested ₹14 520; profit ≈ 1 %"]], widths=[1.1, 10.4, 5.5]); N.shade_header()
N.h1("Quick Revision")
N.table([["Topic", "Remember"], ["GST rate split", "GST = CGST + SGST (equal); inter-state: IGST only"], ["Total invoice value", "taxable value × (100 + rate)/100"], ["Taxable from total", "total × 100/(100 + rate)"], ["GST payable", "output tax − ITC;  CGST = SGST = half"],
         ["MV, FV", "MV = FV + premium = FV − discount; sum invested = shares × MV"], ["Dividend", "on face value: shares × FV × % /100"], ["Rate of return", "dividend income / sum invested × 100"], ["Brokerage", "on MV; buy: MV + brok + GST; sell: MV − brok − GST; GST 18 % on brokerage"], ["Mutual fund", "NAV = fund value / units; units = sum / NAV"]], widths=[4, 13]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("GST came into force on", ["1 April 2017", "1 July 2017", "1 Jan 2017", "1 July 2018"], "b"), ("If GST rate is 12 % then SGST rate is", ["12 %", "24 %", "6 %", "3 %"], "c"), ("Number of alpha-numerals in a GSTIN", ["10", "12", "15", "16"], "c"),
        ("Tax collected by the Centre alone on inter-state sale", ["CGST", "SGST", "UTGST", "IGST"], "d"), ("Taxable value ₹500, GST 18 %: invoice total", ["₹590", "₹509", "₹518", "₹600"], "a"), ("Dividend is calculated on", ["market value", "face value", "NAV", "brokerage"], "b"),
        ("FV ₹10, MV ₹7 means the share is", ["at premium ₹3", "at par", "at discount ₹3", "at premium ₹7"], "c"), ("Brokerage is charged on", ["face value", "market value", "dividend", "NAV"], "b"), ("Output tax ₹900, ITC ₹650: GST payable", ["₹250", "₹1550", "₹125", "₹650"], "a"),
        ("NAV of a unit = ", ["fund value × units", "fund value ÷ units", "units ÷ fund value", "FV ÷ MV"], "b")])
N.answer_key()
N.coverage(["Practice Set 4.1", "Practice Set 4.2", "Practice Set 4.3", "Practice Set 4.4", "Problem Set 4A", "Problem Set 4B", "GSTIN", "HSN", "SAC", "Input Tax Credit", "IGST", "Composition", "NAV", "SIP", "brokerage", "dividend", "premium", "B2B", "451.92"])
out = os.path.join(ROOT, "NOTES", "A4_Ch04_Financial_Planning", "A4_Ch04_Financial_Planning_Notes.docx")
print(N.save(out, "Financial Planning – Notes"))
