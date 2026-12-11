from a1 import *
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# F1: ITC flow  Manufacturer -> Wholesaler -> Retailer -> Consumer (GST 18 %)
f, ax = canvas(6.8, 2.6)
ax.set_aspect("auto"); ax.set_xlim(0, 13.2); ax.set_ylim(0, 4.4)
boxes = [("Manufacturer", "Sells at ₹ 1,000\nGST collected\n= ₹ 180"), ("Wholesaler", "Sells at ₹ 1,200\nOutput tax = ₹ 216\nInput tax = ₹ 180"), ("Retailer", "Sells at ₹ 1,500\nOutput tax = ₹ 270\nInput tax = ₹ 216"), ("Consumer", "Pays ₹ 1,500\n+ GST ₹ 270")]
for i, (h, b) in enumerate(boxes):
    x = i * 3.4
    ax.add_patch(FancyBboxPatch((x, 0.4), 2.6, 3.0, boxstyle="round,pad=0.03,rounding_size=0.15", fc="#FFF2CC" if i < 3 else "#E2F0D9", ec=INK, lw=1.4))
    ax.text(x + 1.3, 3.0, h, ha="center", va="center", fontsize=9, fontweight="bold"); ax.text(x + 1.3, 1.7, b, ha="center", va="center", fontsize=7.5)
    if i < 3: ax.add_patch(FancyArrowPatch((x + 2.65, 1.9), (x + 3.35, 1.9), arrowstyle="-|>", mutation_scale=14, lw=1.4, color=INK))
f1 = save(f, "itc")

P = new("Financial Planning")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("GST stands for ______.", ["Goods and Services Tax", "General Sales Tax", "Government Service Tax", "Goods Sale Tax"])
P.Q("If the rate of GST is 18%, the rate of CGST is ______.", ["18%", "9%", "6%", "2.5%"])
P.Q("The tax levied by the State Government on a sale within the state is called ______.", ["CGST", "SGST", "IGST", "VAT"])
P.Q("IGST is levied on ______.", ["intra-state trade", "inter-state trade", "exempted goods only", "services only within a city"])
P.Q("The code assigned to goods in a tax invoice is called ______.", ["SAC", "HSN", "PAN", "TIN"])
P.Q("The face value of a share is ₹ 10 and its market value is ₹ 25. The share is at a ______.", ["premium of ₹ 15", "discount of ₹ 15", "premium of ₹ 10", "par"])
P.Q("Dividend is always calculated on the ______ of a share.", ["market value", "face value", "brokerage", "premium"])
P.Q("SENSEX is determined from the prices of ______ stocks.", ["10", "30", "50", "100"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The full form of ITC is ______.")
P.Q("The service code in a tax invoice for services is called ______.")
P.Q("GST payable = Output tax – ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("In a tax invoice, the amount of CGST is equal to the amount of SGST.")
P.Q("If the market value of a share is less than its face value, the share is at a discount.")
P.Q("SIP means investing a lump sum amount only once.")
P.sub("Match the pairs:")
P.Q("Match the terms in Column A with their meanings in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. CGST", "a. Tax levied by the Central Government on sale within the state"), ("2. SGST", "b. Tax levied by the State Government on sale within the state"), ("3. IGST", "c. Tax on inter-state trade"), ("4. Face value", "d. Printed value of a share")], widths=[4.0, 13.0])
P.sub("Observe the figure and answer:")
P.Q("The figure shows the flow of goods from the manufacturer to the consumer. GST is charged at 18%.", keep=True); P.picture(f1, 11.5)
P.parts(["(a) How much input tax credit does the wholesaler get?", "(b) How much GST does the wholesaler pay to the government? How much does the retailer pay?"])
P.Q("Complete the following tax invoice for goods. (Rate of GST on the item is 12%.)", keep=True)
P.table([("Item", "HSN", "Qty", "Rate (₹)", "Taxable value (₹)", "CGST (6%)", "SGST (6%)", "Total (₹)"), ("Jam", "2007", "10", "100", "1000", "______", "______", "______")], widths=[1.6, 1.4, 1.2, 1.8, 3.0, 2.6, 2.6, 2.4])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["What is GST? Name its three components.",
          "What is input tax credit (ITC)?",
          "The taxable value of an article is ₹ 2,000 and the rate of GST is 12%. Find the CGST, the SGST and the total amount paid by the customer.",
          "On a certain service, CGST is ₹ 45 and SGST is ₹ 45 on a taxable value of ₹ 500. Find the rate of GST.",
          "Define: (a) face value of a share  (b) market value of a share.",
          "A share has face value ₹ 10 and market value ₹ 50. Is it at a premium or a discount? By how much?",
          "A company declares a dividend of 20% on shares of face value ₹ 10. Find the dividend per share.",
          "Write any two differences between a share and a mutual fund.",
          "What is SIP? Write any two advantages of investing through SIP."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["A trader purchased goods worth ₹ 50,000 and sold them for ₹ 70,000. The rate of GST is 18% on both. Find the input tax, the output tax, and the GST payable by the trader.",
          "The printed price of a laptop is ₹ 50,000. A discount of 10% is given and GST at 18% is charged on the discounted price. Find the CGST, the SGST and the total amount paid.",
          "Mr Patil bought 100 shares of face value ₹ 10 at a market value of ₹ 50. The company declared a dividend of 20%. Find the amount invested, the dividend received and the rate of return.",
          "Mr Joshi bought a share of market value ₹ 150 and paid brokerage at 0.5%. Find the buying price per share and the selling price per share if he sells it at the same market value and the same brokerage.",
          "Prepare a tax invoice for the sale of 5 kg sweets at ₹ 400 per kg to a customer. Rate of GST is 5%. Find the CGST, the SGST and the total amount.",
          "Monthly SIP of ₹ 2,000 is made for 12 months. Find the total amount invested. If the value of the investment after 12 months is ₹ 26,000, find the profit and the percentage profit.",
          "The CGST on a service is ₹ 270 and the taxable value is ₹ 3,000. Find the rate of GST, the SGST and the total amount payable by the customer."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["A manufacturer sells goods to a wholesaler at ₹ 1,000 plus 18% GST. The wholesaler sells them to a retailer at ₹ 1,200 plus 18% GST. The retailer sells them to a consumer at ₹ 1,500 plus 18% GST. Find the GST paid by the manufacturer, the wholesaler and the retailer to the government after taking ITC. (See the figure in Section B.)",
          "Explain how a share is bought and sold through a broker. A share of market value ₹ 200 is bought at 0.4% brokerage. Find the amount to be paid for 50 shares.",
          "Write a short note on SENSEX and NIFTY. Explain why the share prices change.",
          "Explain the terms: (a) mutual fund  (b) SIP  (c) dividend  (d) rate of return. A person invests ₹ 8,000 in shares and receives a dividend of ₹ 600 in a year. Find the rate of return."]: P.Q(q)
done(P, "A1_Ch04_Financial_Planning", "Financial Planning")
