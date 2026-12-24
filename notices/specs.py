"""The 48 synthetic notices and their answers.

Every notice and its answers ("truth") were written by hand here, before any model was run.
Senders, people, addresses and numbers are invented. Phone numbers start with digits no Indian
mobile uses, 12-digit identity numbers start with 0 or 1 (never valid) and tax numbers use a
pattern that is never issued.

truth fields
  sender       organisation that sent the notice (aliases are accepted spellings)
  addressee    person it is addressed to
  action       pay | go | submit | collect | none
  date         the date by which, or on which, the person must act (YYYY-MM-DD), else None
  time         the time the person must be there (HH:MM, 24 hour), else None
  place        words that must all appear in the place the person must go to, else None
  amount       rupees to pay if paid by that date, else None

hide   {field: how} covers that field on the page (stain, marker, hole, worn): it becomes unreadable
crop   (side, field): the photo misses the page from that field onwards, to the bottom or to the right
"""

N = []


def add(**spec):
    spec.setdefault("hide", {})
    spec.setdefault("crop", None)
    t = spec["truth"]
    for key in ("time", "place", "amount", "date"):
        t.setdefault(key, None)
    t.setdefault("aliases", [])
    N.append(spec)


# ---------------------------------------------------------------- electricity bills
add(id="elec-01", type="electricity bill", skin="utility", emblem="S",
    org="Sabarmati Urban Power Ltd", org_lines=["Regd. Office: Urja Bhavan, Ring Road, Chandanpur 480 001 · Helpline 1912"],
    title="ELECTRICITY BILL", title_hi="बिजली बिल", title_right="Bill Month: DEC-2026",
    refs=["Consumer No. / उपभोक्ता क्रमांक: [[p:3104 5567 218]]", "Bill No.: SUP/26-27/0098841",
          "Bill Date / बिल दिनांक: 18/12/2026", "Tariff: LT-1 Domestic", "Meter No.: [[p:MX-447193]]",
          "Sanctioned Load: 2 kW"],
    to=["Sunita Devi", "H. No. 42, Gali No. 3, Shastri Nagar", "Chandanpur 480 004", "Mobile: 55501 23467"],
    to_label="Name and address / नाम और पता",
    blocks=[
        ("table", ["Reading", "Previous (17/11/2026)", "Present (17/12/2026)", "Units"],
         [["kWh", "8,412", "8,638", "226"]]),
        ("table", ["Charges", "Amount (₹)"],
         [["Energy charges (226 units)", "1,243.00"], ["Fixed charges", "180.00"], ["Electricity duty", "149.16"],
          ["Fuel adjustment", "40.24"], ["Current bill", "1,612.40"], ["Arrears from last bill", "228.00"],
          ["Rounding", "-0.40"]]),
        ("box", "Total amount payable / कुल देय राशि: [[amount:₹ 1,840.00]]\n"
                "Due date / देय तिथि: [[date:05/01/2027]]"),
        ("p", "Amount payable after due date: ₹ 1,865.00 (includes late payment surcharge of ₹ 25.00)."),
        ("hi", "कृपया देय तिथि से पहले भुगतान करें। समय पर भुगतान न करने पर कनेक्शन काटा जा सकता है।"),
        ("small", "Last payment received: ₹ 1,455.00 on 02/12/2026. Pay at any collection centre, by UPI or on the "
                  "Sabarmati Urban Power app."),
    ],
    truth=dict(sender="Sabarmati Urban Power Ltd", aliases=["Sabarmati Urban Power"], addressee="Sunita Devi",
               action="pay", date="2027-01-05", amount=1840))

add(id="elec-02", type="electricity bill", skin="printed",
    org="Kaveri Grid Electricity Supply Co.", org_lines=["Sub-Division 4, Fort Road, Tirumalpet", "BILL CUM RECEIPT"],
    title="L.T. BILL FOR DECEMBER 2026",
    refs=["R.R. NO : [[p:TPL 20917]]      ACCOUNT ID : [[p:6620418853]]", "TARIFF  : LT-2(a)         BILL NO : 418822079",
          "RDG DT  : 14-DEC-2026      BILL DT : 15-DEC-2026"],
    to=["Lakshmi Narayanan", "No. 18, 2nd Cross, Temple Street", "Tirumalpet 571 104"], to_label="NAME AND ADDRESS",
    blocks=[
        ("table", ["PARTICULARS", "AMOUNT RS."],
         [["FIXED CHARGES", "210.00"], ["ENERGY CHARGES  PREV RDG 20114  PRES RDG 20561  UNITS 447", "2,905.50"],
          ["FUEL COST ADJ", "134.10"], ["TAX", "261.50"], ["BILL AMOUNT", "3,511.10"], ["CREDIT / ADJUSTMENT", "-84.10"]]),
        ("box", "NET AMT PAYABLE      : [[amount:RS. 3,427.00]]\nDUE DT               : [[date:11-JAN-2027]]\n"
                "AMT AFTER DUE DT     : RS. 3,478.00"),
        ("p", "DISCONNECTION AFTER 26-JAN-2027 IF UNPAID. PREVIOUS BILL RS. 2,960.00 PAID ON 09-DEC-2026."),
        ("p", "PAY ONLINE OR AT ANY KAVERI GRID CASH COUNTER. KEEP THIS BILL FOR YOUR RECORDS."),
    ],
    truth=dict(sender="Kaveri Grid Electricity Supply Co.", aliases=["Kaveri Grid Electricity Supply", "Kaveri Grid"],
               addressee="Lakshmi Narayanan", action="pay", date="2027-01-11", amount=3427))

add(id="elec-03", type="electricity bill", skin="utility", emblem="V",
    org="Vindhya Vidyut Vitaran Nigam Ltd", org_hi="विंध्य विद्युत वितरण निगम लिमिटेड",
    org_lines=["वितरण केंद्र / Distribution Centre: Devgarh (Rural) · शिकायत / Complaints: 1912"],
    title="विद्युत देयक", title_right="माह / Month: 12/2026",
    refs=["उपभोक्ता क्रमांक / IVRS No.: [[p:N2418 006 771]]", "देयक क्रमांक / Bill No.: 7741902281",
          "देयक दिनांक / Bill Date: 20.12.2026", "श्रेणी / Category: घरेलू (Domestic)", "मीटर क्रमांक / Meter No.: [[p:88140236]]",
          "स्वीकृत भार / Load: 1 kW"],
    to=["Ramesh Kumar Yadav", "Gram Pipariya, Post Devgarh", "Tehsil Devgarh 464 228"], to_label="उपभोक्ता का नाम एवं पता",
    blocks=[
        ("table", ["विवरण / Particulars", "राशि / Amount (₹)"],
         [["ऊर्जा प्रभार / Energy charge (88 units)", "429.00"], ["नियत प्रभार / Fixed charge", "121.00"],
          ["विद्युत शुल्क / Duty", "51.50"], ["सब्सिडी / Govt. subsidy", "-184.00"], ["पिछला बकाया / Arrears", "224.50"]]),
        ("box", "कुल देय राशि / Net payable: [[amount:₹ 642.00]]        देय तिथि / Due date: [[date:09.01.2027]]"),
        ("hi", "देय तिथि के बाद देय राशि ₹ 652.00 होगी। भुगतान एमपी ऑनलाइन, कियोस्क या वितरण केंद्र पर करें।"),
        ("small", "Pichhla bhugtan / last payment: ₹ 410.00, dinank 28.11.2026."),
    ],
    truth=dict(sender="Vindhya Vidyut Vitaran Nigam Ltd", aliases=["Vindhya Vidyut Vitaran Nigam", "विंध्य विद्युत वितरण निगम"],
               addressee="Ramesh Kumar Yadav", action="pay", date="2027-01-09", amount=642))

add(id="elec-04", type="electricity bill", skin="utility", emblem="D", hide={"date": "stain"},
    org="Doab Power Distribution Ltd", org_lines=["Electricity Distribution Division II, Kotwali Road, Rampur Kalan"],
    title="ELECTRICITY BILL", title_right="Billing period: 16/11/2026 to 15/12/2026",
    refs=["Account No.: [[p:4470 2281 9035]]", "Bill No.: DP2612-557190", "Bill Date: 17/12/2026", "Book No.: [[p:RK-118]]"],
    to=["Mohammed Irfan", "Shop No. 7, Sadar Bazaar", "Rampur Kalan 244 901"],
    blocks=[
        ("table", ["Description", "Amount (₹)"],
         [["Energy charges (312 units)", "1,872.00"], ["Fixed / demand charges", "220.00"], ["Electricity duty", "104.60"],
          ["Arrears", "0.00"], ["Security deposit interest", "-18.40"], ["Late payment surcharge", "36.80"]]),
        ("box", "Net amount payable: [[amount:₹ 2,215.00]]\nPay by (due date): [[date:07/01/2027]]"),
        ("p", "If the bill is not paid by the due date a surcharge of 1.25% per month will be added."),
        ("small", "Last payment: ₹ 1,990.00 received on 05/12/2026. Pay at the division cash counter or online."),
    ],
    truth=dict(sender="Doab Power Distribution Ltd", aliases=["Doab Power Distribution", "Doab Power"],
               addressee="Mohammed Irfan", action="pay", date="2027-01-07", amount=2215))

add(id="elec-05", type="electricity bill", skin="utility", emblem="S",
    org="Sabarmati Urban Power Ltd", org_lines=["Regd. Office: Urja Bhavan, Ring Road, Chandanpur 480 001 · Helpline 1912"],
    title="ELECTRICITY BILL", title_hi="बिजली बिल", title_right="Bill Month: DEC-2026",
    refs=["Consumer No.: [[p:3104 7120 046]]", "Bill No.: SUP/26-27/0101277", "Bill Date: 19/12/2026",
          "Tariff: LT-1 Domestic (rooftop solar, net metering)"],
    to=["Anjali Mehta", "B-204, Parijat Apartments, Lake Road", "Chandanpur 480 002"], to_label="Name and address",
    blocks=[
        ("table", ["Reading", "Import units", "Export units", "Net units"], [["17/11/2026 to 17/12/2026", "184", "236", "-52"]]),
        ("table", ["Charges", "Amount (₹)"],
         [["Energy charges (net units nil)", "0.00"], ["Fixed charges", "180.00"], ["Electricity duty", "0.00"],
          ["Credit brought forward", "-492.00"], ["Credit carried forward to next bill", "312.00"]]),
        ("box", "Total amount payable: ₹ 0.00\nDue date: Not applicable"),
        ("p", "No payment is due for this bill. Your credit balance of ₹ 312.00 will be adjusted in the next bill."),
        ("small", "Last payment received: ₹ 0.00. This bill is for your information only."),
    ],
    truth=dict(sender="Sabarmati Urban Power Ltd", aliases=["Sabarmati Urban Power"], addressee="Anjali Mehta",
               action="none"))

# ---------------------------------------------------------------- disconnection notices
add(id="disc-01", type="disconnection notice", skin="govt", emblem="D",
    org="Doab Power Distribution Ltd", org_lines=["Office of the Sub-Divisional Officer, Electricity Distribution Division II, Rampur Kalan"],
    refs=["No. DPD/EDD-II/DN/2026/3317", "Date: 24.12.2026"],
    title="NOTICE OF DISCONNECTION", to=["Harpreet Kaur", "House No. 233, Guru Nanak Colony", "Rampur Kalan 244 901"],
    blocks=[
        ("p", "Subject: Notice under Section 56 of the Electricity Act, 2003 for non-payment of electricity dues. "
              "Account No. [[p:4470 1905 6612]]."),
        ("p", "It is seen from our records that electricity dues of [[amount:Rs. 4,310/-]] (Rupees four thousand three hundred "
              "ten only) against the above connection have remained unpaid since the bill dated 16.10.2026."),
        ("p", "You are hereby called upon to pay the said amount within 15 days of this notice, that is, on or before "
              "[[date:08 January 2027]], at the division cash counter or online. If the dues are not paid by that date, the "
              "supply to your premises will be disconnected without any further notice."),
        ("p", "After disconnection the supply will be restored only on payment of the full dues together with a "
              "reconnection charge of Rs. 350/-."),
        ("p", "If you have already paid, please show the receipt at this office and ignore this notice."),
        ("sign", ["Sd/-", "Sub-Divisional Officer", "Doab Power Distribution Ltd, Rampur Kalan"]),
    ],
    truth=dict(sender="Doab Power Distribution Ltd", aliases=["Doab Power Distribution", "Doab Power"],
               addressee="Harpreet Kaur", action="pay", date="2027-01-08", amount=4310))

add(id="disc-02", type="disconnection notice", skin="printed",
    org="Kaveri Grid Electricity Supply Co.", org_lines=["O & M Sub-Division 4, Fort Road, Tirumalpet"],
    title="FINAL NOTICE - ARREARS", refs=["NOTICE NO : KG/SD4/ARR/8842          DATE : 16-DEC-2026"],
    to=["Joseph D'Souza", "Door No. 5-91, Church Lane", "Tirumalpet 571 102"], to_label="TO",
    blocks=[
        ("p", "R.R. NO : [[p:TPL 11406]]     ACCOUNT ID : [[p:6620077312]]"),
        ("p", "Namaskara. Nimma vidyut bill baki ide. Aapka bijli bill pichhle teen mahine se baki hai."),
        ("table", ["BILL MONTH", "AMOUNT RS."],
         [["SEP-2026", "3,880.00"], ["OCT-2026", "4,125.00"], ["NOV-2026", "4,290.00"], ["INTEREST", "185.00"]]),
        ("box", "TOTAL ARREARS TO BE PAID : [[amount:RS. 12,480/-]]\nLAST DATE FOR PAYMENT    : [[date:31.12.2026]]"),
        ("p", "KRIPYA 31.12.2026 TAK POORA BAKAYA JAMA KAREIN, NAHIN TO CONNECTION KAAT DIYA JAYEGA. "
              "PART PAYMENT WILL NOT BE ACCEPTED."),
        ("sign", ["ASSISTANT EXECUTIVE ENGINEER (EL.)", "KAVERI GRID ELECTRICITY SUPPLY CO."]),
    ],
    truth=dict(sender="Kaveri Grid Electricity Supply Co.", aliases=["Kaveri Grid Electricity Supply", "Kaveri Grid"],
               addressee="Joseph D'Souza", action="pay", date="2026-12-31", amount=12480))

add(id="disc-03", type="disconnection notice", skin="govt", emblem="V", hide={"amount": "marker"},
    org="Vindhya Vidyut Vitaran Nigam Ltd", org_hi="विंध्य विद्युत वितरण निगम लिमिटेड",
    org_lines=["कार्यालय कनिष्ठ अभियंता / Office of the Junior Engineer, Devgarh (Rural)"],
    refs=["क्रमांक / No. VVVN/DEV/2026/1184", "दिनांक / Date: 26.12.2026"],
    title="बकाया राशि जमा करने हेतु सूचना / NOTICE FOR PAYMENT OF ARREARS",
    to=["Kavita Patil", "Ward No. 6, Near Hanuman Mandir", "Devgarh 464 228"], to_label="प्रति / To,",
    blocks=[
        ("p", "IVRS No. [[p:N2418 019 305]]"),
        ("hi", "आपके विद्युत कनेक्शन पर बकाया राशि जमा नहीं की गई है।"),
        ("p", "An amount of [[amount:₹ 2,975.00]] is outstanding on your electricity connection. Please deposit it at the "
              "distribution centre or online on or before [[date:14/01/2027]]."),
        ("hi", "निर्धारित तिथि तक राशि जमा न करने पर आपका कनेक्शन बिना किसी पूर्व सूचना के काट दिया जाएगा।"),
        ("p", "If the amount is not paid by the above date, your connection will be disconnected under Section 56 of "
              "the Electricity Act, 2003."),
        ("sign", ["कनिष्ठ अभियंता / Junior Engineer", "Vindhya Vidyut Vitaran Nigam Ltd, Devgarh"]),
    ],
    truth=dict(sender="Vindhya Vidyut Vitaran Nigam Ltd", aliases=["Vindhya Vidyut Vitaran Nigam", "विंध्य विद्युत वितरण निगम"],
               addressee="Kavita Patil", action="pay", date="2027-01-14", amount=2975))

add(id="disc-04", type="disconnection notice", skin="letter", crop=("bottom", "amount"),
    org="Sabarmati Urban Power Ltd", org_lines=["Recovery Cell, Urja Bhavan", "Ring Road, Chandanpur 480 001", "Helpline 1912"],
    refs=["Ref: SUP/REC/DN/26-27/20418", "Date: 22 December 2026"],
    title="Subject: Reminder before disconnection of supply",
    to=["Bhaskar Rao", "Plot 61, Sector 9, Vidya Nagar", "Chandanpur 480 006"],
    blocks=[
        ("p", "Dear Consumer,"),
        ("p", "Consumer No. [[p:3104 2209 874]]. Our records show that your electricity bills for October and November "
              "2026 have not been paid. We request you to treat this letter as a reminder."),
        ("p", "We understand that a payment can be missed. You may pay at any collection centre, by UPI, or on the "
              "Sabarmati Urban Power app. If you have paid in the last three days, please ignore this letter."),
        ("box", "Amount to be paid: [[amount:₹ 5,662.00]]\nPay on or before: [[date:6 January 2027]]"),
        ("p", "If the amount is not received by this date, we will have to disconnect the supply as allowed by Section "
              "56 of the Electricity Act, 2003. A reconnection fee of ₹ 400.00 will then apply."),
        ("sign", ["Yours faithfully,", "Manager (Recovery)", "Sabarmati Urban Power Ltd"]),
    ],
    truth=dict(sender="Sabarmati Urban Power Ltd", aliases=["Sabarmati Urban Power"], addressee="Bhaskar Rao",
               action="pay", date="2027-01-06", amount=5662))

# ---------------------------------------------------------------- bank KYC letters
add(id="kyc-01", type="bank KYC letter", skin="letter",
    org="Suvarna Rekha Bank", org_lines=["Gandhi Chowk Branch", "Main Road, Sehore 466 001", "Branch code 0417"],
    refs=["Ref: SRB/0417/KYC/2026/556", "Date: 21 December 2026"], title="Subject: Periodic update of KYC in your savings account",
    to=["Meenakshi Iyer", "23, Teachers Colony, Near Bus Stand", "Sehore 466 001"],
    blocks=[
        ("p", "Dear Customer,"),
        ("p", "Savings Account No. [[p:0417 2010 0038 4471]]. As per Reserve Bank of India guidelines, the KYC details "
              "of your account are due for periodic update. Our earlier letters of 3 October and 14 November 2026 refer."),
        ("p", "Please visit your home branch, [[place:Gandhi Chowk Branch, Sehore]], and submit a self-attested copy of your "
              "identity proof and address proof along with one recent passport-size photograph on or before "
              "[[date:15 January 2027]]."),
        ("p", "If the KYC is not updated by this date, the Bank will be constrained to restrict operations in the "
              "account. No charges are payable for KYC update."),
        ("p", "Please ignore this letter if you have already submitted the documents."),
        ("sign", ["Yours faithfully,", "Branch Manager", "Suvarna Rekha Bank, Gandhi Chowk Branch"]),
    ],
    truth=dict(sender="Suvarna Rekha Bank", addressee="Meenakshi Iyer", action="submit", date="2027-01-15",
               place=["gandhi chowk"]))

add(id="kyc-02", type="bank KYC letter", skin="letter",
    org="Bank of Aravalli", org_lines=["Station Road Branch", "Opp. Railway Station, Narmadapur 461 001"],
    refs=["Patra kramank: BOA/NMP/KYC/1127", "Dinank: 19.12.2026"], title="Vishay: KYC update karane ke sambandh mein",
    to=["Fatima Sheikh", "Makaan No. 14, Idgah Road", "Narmadapur 461 001"], to_label="Prati,",
    blocks=[
        ("p", "Priya Grahak,"),
        ("p", "Aapke bachat khata sankhya [[p:6031 0045 7782]] ka KYC update hona baaki hai. RBI ke nirdesh ke anusaar "
              "har khatadharak ko samay samay par apna KYC update karana zaroori hai."),
        ("p", "Kripya [[date:20 January 2027]] tak apne pehchan patra aur pate ke praman ki photocopy tatha ek naya photo "
              "hamari [[place:Station Road Branch]] mein jama karein."),
        ("p", "Is tithi tak dastavez jama na hone par aapke khate se len-den rok diya jayega. KYC update ke liye koi "
              "shulk nahin hai."),
        ("p", "Yadi aap dastavez pehle hi jama kar chuke hain to is patra par dhyan na dein."),
        ("sign", ["Bhavdiya,", "Shakha Prabandhak", "Bank of Aravalli, Station Road Branch, Narmadapur"]),
    ],
    truth=dict(sender="Bank of Aravalli", addressee="Fatima Sheikh", action="submit", date="2027-01-20",
               place=["station road"]))

add(id="kyc-03", type="bank KYC letter", skin="letter",
    org="Sahyadri People's Bank", org_lines=["Market Yard Branch", "Shivaji Path, Wadgaon 412 106", "Tel. 02114 555 0142"],
    refs=["Ref. No. SPB/MY/RKYC/2026-27/0931", "Date: 23/12/2026"], title="Sub: Re-KYC of your account - final reminder",
    to=["Debashish Roy", "Flat 3, Sai Krupa Society, Station Road", "Wadgaon 412 106"],
    blocks=[
        ("p", "Dear Sir / Madam,"),
        ("table", ["Customer ID", "Account No.", "Balance as on 22/12/2026"],
         [["[[p:CIF 70041862]]", "[[p:118 220 4409 61]]", "[[p:₹ 1,204.55]]"]]),
        ("p", "Your account is due for Re-KYC since 30/09/2026. This is our final reminder. Kindly submit the Re-KYC "
              "form with your officially valid documents at [[place:Market Yard Branch, Wadgaon]] latest by [[date:31/01/2027]]."),
        ("p", "From 01/02/2027 withdrawals from accounts where Re-KYC is pending will not be allowed. The form is "
              "available at the branch free of cost."),
        ("sign", ["Yours faithfully,", "For Sahyadri People's Bank", "Branch Manager"]),
    ],
    truth=dict(sender="Sahyadri People's Bank", aliases=["Sahyadri Peoples Bank"], addressee="Debashish Roy",
               action="submit", date="2027-01-31", place=["market yard"]))

add(id="kyc-04", type="bank KYC letter", skin="letter", hide={"date": "stain"},
    org="Suvarna Rekha Bank", org_lines=["Civil Lines Branch", "Collectorate Road, Sehore 466 001", "Branch code 0422"],
    refs=["Ref: SRB/0422/KYC/2026/203", "Date: 18 December 2026"], title="Subject: Nominee and KYC details missing in your account",
    to=["Sunita Devi", "H. No. 42, Gali No. 3, Shastri Nagar", "Sehore 466 001"],
    blocks=[
        ("p", "Dear Customer,"),
        ("p", "Savings Account No. [[p:0422 2010 0012 9080]]. We find that the nomination and your latest address proof "
              "are not on our records."),
        ("p", "We request you to visit [[place:Civil Lines Branch, Sehore]] and submit the nomination form (Form DA-1) and "
              "a copy of your address proof by [[date:12 January 2027]]."),
        ("p", "Accounts without updated details may be placed under restricted operation. There are no charges for "
              "this service."),
        ("sign", ["Yours faithfully,", "Branch Manager", "Suvarna Rekha Bank, Civil Lines Branch"]),
    ],
    truth=dict(sender="Suvarna Rekha Bank", addressee="Sunita Devi", action="submit", date="2027-01-12",
               place=["civil lines"]))

# ---------------------------------------------------------------- loan dues
add(id="loan-01", type="loan dues notice", skin="letter",
    org="Sahyadri People's Bank", org_lines=["Retail Loans Cell", "Shivaji Path, Wadgaon 412 106"],
    refs=["Ref. No. SPB/RLC/OD/2026/4471", "Date: 16/12/2026"], title="Sub: Overdue instalment in your personal loan",
    to=["Kavita Patil", "At Post Malwadi, Tal. Wadgaon", "Dist. Pune 412 106"],
    blocks=[
        ("p", "Dear Customer,"),
        ("p", "Loan Account No. [[p:PL 5520 0091 337]]. The instalment of ₹ 6,250.00 that was due on 05/12/2026 has not been "
              "received in your loan account."),
        ("table", ["Particulars", "Amount (₹)"],
         [["Instalment due on 05/12/2026", "6,250.00"], ["Late payment charge", "125.00"], ["Total overdue", "6,375.00"]]),
        ("p", "Please pay [[amount:₹ 6,375.00]] on or before [[date:31/12/2026]] at any branch or through net banking. Your "
              "next instalment of ₹ 6,250.00 falls due on 05/01/2027."),
        ("p", "Delay in payment is reported to credit information companies and affects your credit score."),
        ("sign", ["Yours faithfully,", "Manager, Retail Loans Cell", "Sahyadri People's Bank"]),
    ],
    truth=dict(sender="Sahyadri People's Bank", aliases=["Sahyadri Peoples Bank"], addressee="Kavita Patil",
               action="pay", date="2026-12-31", amount=6375))

add(id="loan-02", type="loan dues notice", skin="printed",
    org="Sakhi Sahyog Microfinance", org_lines=["Branch: Devgarh    Centre: Pipariya-2"], title="INSTALMENT DEMAND SLIP",
    refs=["SLIP NO : 2612/DEV/00871          DATE : 23/12/2026"],
    to=["Sunita Devi", "Group: Jai Santoshi Maa Mahila Samooh", "Gram Pipariya, Devgarh"], to_label="MEMBER",
    blocks=[
        ("p", "LOAN ID : [[p:SSM-DEV-0048112]]      MEMBER ID : [[p:M-771204]]"),
        ("table", ["DETAILS", "RS."],
         [["LOAN AMOUNT", "40,000.00"], ["INSTALMENT NO. 14 OF 52", "1,150.00"], ["OVERDUE FROM EARLIER WEEKS", "0.00"],
          ["OUTSTANDING AFTER THIS INSTALMENT", "30,150.00"]]),
        ("box", "IS HAFTE KI KIST : [[amount:RS. 1,150.00]]\nKIST JAMA KARNE KI TARIKH : [[date:06/01/2027]]   SAMAY : [[time:11:00 AM]]\n"
                "STHAN : [[place:ANGANWADI KENDRA, WARD 7, PIPARIYA]]"),
        ("p", "KRIPYA KENDRA BAITHAK MEIN SAMAY PAR AAYEN AUR KIST JAMA KAREIN. KIST KEVAL KENDRA BAITHAK MEIN HI LI "
              "JAYEGI. RASEED AVASHYA LEIN."),
        ("sign", ["FIELD OFFICER", "SAKHI SAHYOG MICROFINANCE"]),
    ],
    truth=dict(sender="Sakhi Sahyog Microfinance", addressee="Sunita Devi", action="pay", date="2027-01-06",
               time="11:00", place=["anganwadi"], amount=1150))

add(id="loan-03", type="loan dues notice", skin="letter",
    org="Bank of Aravalli", org_lines=["Sarafa Bazaar Branch", "Narmadapur 461 001"],
    refs=["Ref: BOA/SB/GL/2026/318", "Date: 20.12.2026", "REGISTERED POST"], title="Subject: Notice before auction of gold ornaments pledged with the Bank",
    to=["Ramesh Kumar Yadav", "Ward 11, Kisan Mohalla", "Narmadapur 461 001"],
    blocks=[
        ("p", "Dear Sir,"),
        ("p", "Gold Loan Account No. [[p:GL 6031 2200 518]], sanctioned on 14.12.2025 for Rs. 45,000/-. The loan fell due for "
              "repayment on 14.12.2026 and remains unpaid in spite of our reminders."),
        ("table", ["Particulars", "Amount (Rs.)"], [["Principal", "45,000.00"], ["Interest up to 20.12.2026", "3,690.00"],
                                                  ["Notice charges", "230.00"], ["Total dues", "48,920.00"]]),
        ("p", "You are requested to repay the total dues of [[amount:Rs. 48,920/-]] with further interest on or before "
              "[[date:10 January 2027]] and take back your ornaments."),
        ("p", "If the dues are not repaid by that date, the pledged ornaments will be sold by public auction on "
              "18 January 2027 at the branch premises and the proceeds adjusted against the loan."),
        ("sign", ["Yours faithfully,", "Branch Manager", "Bank of Aravalli, Sarafa Bazaar Branch"]),
    ],
    truth=dict(sender="Bank of Aravalli", addressee="Ramesh Kumar Yadav", action="pay", date="2027-01-10", amount=48920))

add(id="loan-04", type="loan dues notice", skin="utility", emblem="₹", crop=("right", "amount"),
    org="Sahyadri People's Bank", org_lines=["Vehicle Loans, Regional Office, Wadgaon 412 106"],
    title="LOAN REPAYMENT REMINDER", title_right="Date: 21/12/2026",
    refs=["Loan A/c No.: [[p:VL 5520 3318 042]]", "Vehicle: Two-wheeler", "EMI date: 7th of every month",
          "Tenure: 36 months"],
    to=["Mohammed Irfan", "Shop No. 7, Sadar Bazaar", "Wadgaon 412 106"],
    blocks=[
        ("table", ["Month", "EMI (₹)", "Received (₹)", "Status"],
         [["October 2026", "2,890.00", "2,890.00", "Paid"], ["November 2026", "2,890.00", "2,890.00", "Paid"],
          ["December 2026", "2,890.00", "0.00", "Not received"]]),
        ("kv", [("Overdue EMI", "₹ 2,890.00"), ("Cheque return charges", "₹ 295.00"),
                ("Total to be paid now", "[[amount:₹ 3,185.00]]"), ("Pay on or before", "[[date:30/12/2026]]")]),
        ("p", "Please keep enough balance in your account or pay at the branch. If the amount is not paid, a penal "
              "charge of 2% per month will be added."),
        ("small", "This is a computer-generated reminder and does not need a signature."),
    ],
    truth=dict(sender="Sahyadri People's Bank", aliases=["Sahyadri Peoples Bank"], addressee="Mohammed Irfan",
               action="pay", date="2026-12-30", amount=3185))

# ---------------------------------------------------------------- admit cards and appointments
add(id="admit-01", type="admit card", skin="card", emblem="L", photo=True,
    org="Lokseva Recruitment Board", org_lines=["Paryavas Bhavan, Narmadapur 461 001"],
    title="ADMIT CARD - JUNIOR ASSISTANT EXAMINATION 2026",
    blocks=[
        ("kv", [("Roll Number", "24117083"), ("Name of Candidate", "[[addressee:Anjali Mehta]]"),
                ("Date of Birth", "[[p:14/08/1999]]"), ("Category", "General"),
                ("Date of Examination", "[[date:17 January 2027]] (Sunday)"), ("Reporting Time", "[[time:08:30 AM]]"),
                ("Gate Closing Time", "09:00 AM"), ("Time of Examination", "09:30 AM to 11:30 AM"),
                ("Examination Centre", "[[place:Government Girls Higher Secondary School, Civil Lines, Narmadapur]]")]),
        ("box", "Candidates will not be allowed to enter the centre after the gate closing time."),
        ("list", ["Bring this admit card and one original photo identity card.",
                  "Mobile phones, calculators and smart watches are not allowed inside the examination hall.",
                  "Candidates with visual impairment may bring their own scribe after approval of the Centre Superintendent.",
                  "Use only a black ball-point pen on the OMR sheet."]),
        ("sign", ["Controller of Examinations", "Lokseva Recruitment Board"]),
    ],
    truth=dict(sender="Lokseva Recruitment Board", addressee="Anjali Mehta", action="go", date="2027-01-17",
               time="08:30", place=["government girls higher secondary school"]))

add(id="admit-02", type="admit card", skin="card", emblem="T", photo=True,
    org="State Teacher Eligibility Test Cell", org_lines=["Shiksha Sankul, Tirumalpet 571 101"],
    title="HALL TICKET - TEACHER ELIGIBILITY TEST, PAPER II",
    blocks=[
        ("kv", [("Hall Ticket No.", "TET2-5540291"), ("Candidate", "[[addressee:Lakshmi Narayanan]]"),
                ("Father's Name", "[[p:K. Narayanan]]"), ("Medium", "English"),
                ("Exam Date", "[[date:24-01-2027]]"), ("Session", "Afternoon (Shift 2)"),
                ("Reporting Time", "[[time:01:15 PM]]"), ("Exam Time", "02:30 PM to 05:00 PM"),
                ("Venue", "[[place:St. Anne's Composite PU College, Fort Road, Tirumalpet]]")]),
        ("box", "Entry closes 30 minutes before the exam time. Late candidates will not be admitted."),
        ("list", ["Carry this hall ticket with a photo identity card in original.",
                  "Paper I candidates of the morning session must leave the campus before Shift 2 reporting begins.",
                  "Electronic devices of any kind are prohibited."]),
        ("sign", ["Member Secretary", "State Teacher Eligibility Test Cell"]),
    ],
    truth=dict(sender="State Teacher Eligibility Test Cell", aliases=["Teacher Eligibility Test Cell"],
               addressee="Lakshmi Narayanan", action="go", date="2027-01-24", time="13:15",
               place=["st. anne"]))

add(id="admit-03", type="admit card", skin="card", emblem="N", photo=True,
    org="Narmada Valley University", org_hi="नर्मदा वैली विश्वविद्यालय", org_lines=["Examination Section, University Road, Narmadapur"],
    title="प्रवेश पत्र / ADMIT CARD - B.A. III SEMESTER (PRIVATE), DEC 2026",
    blocks=[
        ("kv", [("अनुक्रमांक / Roll No.", "3260118"), ("नाम / Name", "[[addressee:Fatima Sheikh]]"),
                ("नामांकन क्र. / Enrolment No.", "[[p:NVU/21/BA/04417]]"),
                ("विषय / Paper", "Hindi Literature - Paper II (Practical / Viva)"),
                ("परीक्षा तिथि / Date of Exam", "[[date:12-01-2027]]"),
                ("रिपोर्टिंग समय / Reporting Time", "[[time:9.15 a.m.]]"), ("परीक्षा समय / Exam Time", "10.00 a.m. to 1.00 p.m."),
                ("परीक्षा केंद्र / Exam Centre", "[[place:Block C, Government Science College, Narmadapur]]")]),
        ("hi", "परीक्षार्थी प्रवेश पत्र एवं पहचान पत्र साथ लाएँ। बिना प्रवेश पत्र के परीक्षा में बैठने की अनुमति नहीं होगी।"),
        ("list", ["Admit card is valid only with the signature of the Centre Superintendent.",
                  "Examination fee of ₹ 1,150.00 has been received on 02/11/2026."]),
        ("sign", ["परीक्षा नियंत्रक / Controller of Examinations", "Narmada Valley University"]),
    ],
    truth=dict(sender="Narmada Valley University", aliases=["नर्मदा वैली विश्वविद्यालय"], addressee="Fatima Sheikh",
               action="go", date="2027-01-12", time="09:15", place=["block c", "science college"]))

add(id="admit-04", type="appointment slip", skin="printed",
    org="Regional Transport Office, Chandanpur", org_lines=["TRANSPORT NAGAR, CHANDANPUR 480 009"],
    title="APPOINTMENT SLIP - LEARNER'S LICENCE TEST", refs=["APPLICATION NO : [[p:LL/CHP/2026/0077418]]     PRINTED ON : 22/12/2026"],
    to=["Bhaskar Rao", "Plot 61, Sector 9, Vidya Nagar", "Chandanpur 480 006"], to_label="APPLICANT",
    blocks=[
        ("box", "TEST DATE : [[date:08/01/2027]]        REPORT AT : [[time:11:30 AM]]\n"
                "PLACE     : [[place:COUNTER 4, REGIONAL TRANSPORT OFFICE, TRANSPORT NAGAR]]"),
        ("table", ["FEE", "RS.", "STATUS"], [["LEARNER'S LICENCE FEE", "150.00", "PAID ONLINE 22/12/2026"],
                                             ["TEST FEE", "50.00", "PAID ONLINE 22/12/2026"],
                                             ["TOTAL", "200.00", "PAID - NOTHING DUE"]]),
        ("p", "BRING: THIS SLIP, ORIGINAL AGE AND ADDRESS PROOF, MEDICAL CERTIFICATE (FORM 1A) IF ABOVE 40 YEARS."),
        ("p", "IF YOU MISS THE SLOT YOU MUST BOOK A NEW APPOINTMENT ONLINE. NO ENTRY WITHOUT THIS SLIP."),
    ],
    truth=dict(sender="Regional Transport Office, Chandanpur", aliases=["Regional Transport Office", "RTO Chandanpur"],
               addressee="Bhaskar Rao", action="go", date="2027-01-08", time="11:30",
               place=["regional transport office"]))

add(id="admit-05", type="admit card", skin="card", emblem="L", photo=True, hide={"time": "hole"},
    org="Lokseva Recruitment Board", org_lines=["Paryavas Bhavan, Narmadapur 461 001"],
    title="ADMIT CARD - TYPING SKILL TEST (STENO-TYPIST 2026)",
    blocks=[
        ("kv", [("Roll Number", "51200346"), ("Name of Candidate", "[[addressee:Harpreet Kaur]]"),
                ("Date of Birth", "[[p:02/03/1997]]"), ("Language of Test", "English"),
                ("Date of Skill Test", "[[date:19 January 2027]]"), ("Batch", "B-3"),
                ("Reporting Time", "[[time:12:45 PM]]"), ("Duration of Test", "10 minutes typing, after a 5 minute trial"),
                ("Venue", "[[place:Computer Lab 2, Government Polytechnic, Itarsi Road, Narmadapur]]")]),
        ("box", "Candidates of a batch will be admitted only at the reporting time of that batch."),
        ("list", ["Bring this admit card and one original photo identity card.",
                  "Keyboards will be provided by the Board. Personal keyboards are not allowed.",
                  "Candidates who qualified in the written examination held on 15 November 2026 alone are called."]),
        ("sign", ["Controller of Examinations", "Lokseva Recruitment Board"]),
    ],
    truth=dict(sender="Lokseva Recruitment Board", addressee="Harpreet Kaur", action="go", date="2027-01-19",
               time="12:45", place=["government polytechnic"]))

# ---------------------------------------------------------------- property tax
add(id="ptax-01", type="property tax notice", skin="govt", emblem="C",
    org="Chandanpur Municipal Corporation", org_lines=["Revenue Department (Property Tax), Zone 3 Office, Lake Road, Chandanpur"],
    refs=["Demand No. CMC/PT/Z3/2026-27/018842", "Date: 15/12/2026"], title="PROPERTY TAX DEMAND NOTICE 2026-27",
    to=["Joseph D'Souza", "House No. 9, Mission Compound, Lake Road", "Chandanpur 480 002"],
    blocks=[
        ("p", "Property ID: [[p:Z3-W14-004417]]. Use: Residential. Built-up area: 96 sq. m."),
        ("table", ["Head", "Amount (₹)"],
         [["Property tax", "3,840.00"], ["Education cess", "384.00"], ["Water and sewerage benefit tax", "576.00"],
          ["Solid waste user charge", "480.00"], ["Total demand for 2026-27", "5,280.00"]]),
        ("box", "Amount to be paid: [[amount:₹ 5,280.00]]        Last date for payment: [[date:15/01/2027]]"),
        ("p", "After the last date, interest at 1% per month will be charged on the unpaid amount under Section 174 "
              "of the Municipal Corporation Act. Tax can be paid at any zone office, at citizen service centres or online."),
        ("p", "Objections, if any, may be filed in writing at the Zone 3 office within 15 days of receipt of this notice."),
        ("sign", ["Sd/-", "Assistant Revenue Officer, Zone 3", "Chandanpur Municipal Corporation"]),
    ],
    truth=dict(sender="Chandanpur Municipal Corporation", addressee="Joseph D'Souza", action="pay", date="2027-01-15",
               amount=5280))

add(id="ptax-02", type="property tax notice", skin="govt", emblem="न",
    org="Nagar Palika Parishad Devgarh", org_hi="नगर पालिका परिषद देवगढ़", org_lines=["राजस्व शाखा / Revenue Section"],
    refs=["क्रमांक / No. NPP/DEV/SK/2026/774", "दिनांक / Date: 17.12.2026"], title="संपत्ति कर मांग पत्र / PROPERTY TAX DEMAND",
    to=["Ramesh Kumar Yadav", "Makaan No. 118, Ward 6, Subhash Marg", "Devgarh 464 228"], to_label="प्रति / To,",
    blocks=[
        ("p", "संपत्ति क्रमांक / Property No.: [[p:W06/00118]]        वर्ष / Year: 2026-27"),
        ("table", ["विवरण / Particulars", "राशि / Amount (₹)"],
         [["संपत्ति कर / Property tax", "1,450.00"], ["समेकित कर / Consolidated tax", "360.00"],
          ["शिक्षा उपकर / Education cess", "150.00"], ["पिछला बकाया / Arrears", "400.00"]]),
        ("box", "कुल देय राशि / Total payable: [[amount:₹ 2,360.00]]\nजमा करने की अंतिम तिथि / Last date: [[date:20 जनवरी 2027]]"),
        ("hi", "अंतिम तिथि तक कर जमा न करने पर नियमानुसार अधिभार लगाया जाएगा एवं वसूली की कार्यवाही की जाएगी।"),
        ("p", "Kar ka bhugtan Nagar Palika karyalaya ke cash counter par ya online kiya ja sakta hai."),
        ("sign", ["मुख्य नगर पालिका अधिकारी / Chief Municipal Officer", "Nagar Palika Parishad Devgarh"]),
    ],
    truth=dict(sender="Nagar Palika Parishad Devgarh", aliases=["नगर पालिका परिषद देवगढ़", "Nagar Palika Parishad"],
               addressee="Ramesh Kumar Yadav", action="pay", date="2027-01-20", amount=2360))

add(id="ptax-03", type="property tax notice", skin="govt", emblem="C",
    org="Chandanpur Municipal Corporation", org_lines=["Revenue Department (Property Tax), Zone 1 Office, Sadar Bazaar, Chandanpur"],
    refs=["Notice No. CMC/PT/Z1/ARR/2026/00291", "Date: 12/12/2026"], title="NOTICE OF ARREARS OF PROPERTY TAX",
    to=["Mohammed Irfan", "Shop-cum-Residence 7, Sadar Bazaar", "Chandanpur 480 001"],
    blocks=[
        ("p", "Property ID: [[p:Z1-W02-000733]]. Use: Commercial (shop) with residence above."),
        ("table", ["Year", "Tax (₹)", "Interest (₹)", "Total (₹)"],
         [["2024-25", "31,200.00", "7,488.00", "38,688.00"], ["2025-26", "33,600.00", "4,032.00", "37,632.00"],
          ["2026-27", "38,585.00", "0.00", "38,585.00"]]),
        ("box", "Total arrears to be paid: [[amount:₹ 1,14,905.00]] (Rupees one lakh fourteen thousand nine hundred five only)\n"
                "To be paid on or before: [[date:10/01/2027]]"),
        ("p", "If the arrears are not paid by the above date, a warrant of attachment of the property will be issued "
              "under Section 175 of the Municipal Corporation Act without further notice."),
        ("sign", ["Sd/-", "Revenue Officer, Zone 1", "Chandanpur Municipal Corporation"]),
    ],
    truth=dict(sender="Chandanpur Municipal Corporation", addressee="Mohammed Irfan", action="pay", date="2027-01-10",
               amount=114905))

add(id="ptax-04", type="property tax notice", skin="govt", emblem="न", hide={"amount": "worn"},
    org="Nagar Palika Parishad Devgarh", org_hi="नगर पालिका परिषद देवगढ़", org_lines=["राजस्व शाखा / Revenue Section"],
    refs=["क्रमांक / No. NPP/DEV/SK/2026/802", "दिनांक / Date: 18.12.2026"], title="संपत्ति कर मांग पत्र / PROPERTY TAX DEMAND",
    to=["Kavita Patil", "Ward No. 6, Near Hanuman Mandir", "Devgarh 464 228"], to_label="प्रति / To,",
    blocks=[
        ("p", "संपत्ति क्रमांक / Property No.: [[p:W06/00342]]        वर्ष / Year: 2026-27"),
        ("p", "आपकी संपत्ति पर वर्ष 2026-27 का संपत्ति कर बकाया है। You are requested to pay the property tax due on your "
              "property for the year 2026-27."),
        ("p", "कुल देय राशि / Total payable:"),
        ("p", "[[amount:₹ 1,985.00]]"),
        ("p", "जमा करने की अंतिम तिथि / Last date for payment: [[date:22.01.2027]]"),
        ("hi", "अंतिम तिथि तक कर जमा न करने पर नियमानुसार अधिभार लगाया जाएगा।"),
        ("p", "Payment may be made at the Nagar Palika cash counter or online."),
        ("sign", ["मुख्य नगर पालिका अधिकारी / Chief Municipal Officer", "Nagar Palika Parishad Devgarh"]),
    ],
    truth=dict(sender="Nagar Palika Parishad Devgarh", aliases=["नगर पालिका परिषद देवगढ़", "Nagar Palika Parishad"],
               addressee="Kavita Patil", action="pay", date="2027-01-22", amount=1985))

# ---------------------------------------------------------------- hospital and pharmacy
add(id="med-01", type="pharmacy bill", skin="receipt",
    org="Jeevan Jyoti Medical Store", org_lines=["Shop 4, Hospital Road, Sehore 466 001", "D.L. No. 20B/SH/1184  GSTIN 23AAAAA0000A1Z5"],
    title="CASH MEMO", refs=["Bill No: JJ/26-27/11842      Date: 21-12-2026  18:42", "Patient: [[addressee:Meenakshi Iyer]]",
                             "Doctor: [[p:Dr. S. Kulkarni]]"],
    blocks=[
        ("table", ["Item", "Qty", "MRP", "Amt"],
         [["[[p:Metformin 500 mg tab]]", "30", "2.10", "63.00"], ["[[p:Telmisartan 40 mg tab]]", "30", "6.80", "204.00"],
          ["[[p:Atorvastatin 10 mg tab]]", "15", "9.40", "141.00"], ["Glucometer strips (25)", "1", "110.00", "110.00"]]),
        ("p", "Sub total            518.00\nDiscount (6%)        -31.08\nRound off             -0.92"),
        ("box", "NET AMOUNT           ₹ 486.00\nPAID BY UPI - THANK YOU"),
        ("small", "Goods once sold will not be taken back. Medicines to be taken only as advised by your doctor."),
        ("sign", ["Pharmacist"]),
    ],
    truth=dict(sender="Jeevan Jyoti Medical Store", addressee="Meenakshi Iyer", action="none"))

add(id="med-02", type="hospital bill", skin="utility", emblem="+",
    org="Arogya Sagar Hospital", org_lines=["Bypass Road, Narmadapur 461 001 · Billing desk: Ground floor, Counter 2"],
    title="INTERIM BILL (IN-PATIENT)", title_right="Date: 26/12/2026",
    refs=["Patient: [[addressee:Debashish Roy]]", "IP No.: [[p:IP/26/004418]]", "Ward / Bed: [[p:General Ward B - 14]]",
          "Admitted on: 22/12/2026", "Consultant: [[p:Dr. A. Bhargava]]", "Expected discharge: 28/12/2026"],
    blocks=[
        ("table", ["Particulars", "Amount (₹)"],
         [["Bed charges (4 days)", "4,800.00"], ["Doctor visits", "3,200.00"], ["Investigations", "4,650.00"],
          ["Medicines and consumables", "5,150.00"], ["Nursing charges", "600.00"], ["Total till 26/12/2026", "18,400.00"],
          ["Advance paid on 22/12/2026", "-10,000.00"]]),
        ("box", "Balance to be paid: [[amount:₹ 8,400.00]]\nTo be cleared at the billing desk before discharge on [[date:28/12/2026]]"),
        ("p", "This is an interim bill. Charges after 26/12/2026 will be added in the final bill."),
        ("small", "Payment by cash, card or UPI at Counter 2. Insurance desk is open on working days."),
    ],
    truth=dict(sender="Arogya Sagar Hospital", addressee="Debashish Roy", action="pay", date="2026-12-28", amount=8400))

add(id="med-03", type="appointment slip", skin="receipt",
    org="Arogya Sagar Hospital", org_lines=["Bypass Road, Narmadapur 461 001", "OUT-PATIENT DEPARTMENT"],
    title="FOLLOW-UP APPOINTMENT", refs=["UHID: [[p:ASH-0091337]]", "Name: [[addressee:Sunita Devi]]   Age/Sex: [[p:58 / F]]",
                                         "Dept: Eye (Ophthalmology)   Doctor: [[p:Dr. R. Menon]]"],
    blocks=[
        ("box", "NEXT VISIT : [[date:09/01/2027]] (Saturday)\nTIME       : [[time:10:15 AM]]\nPLACE      : [[place:OPD ROOM 12, FIRST FLOOR]]"),
        ("p", "Consultation fee for follow-up: [[amount:₹ 200.00]], to be paid at the registration counter before "
              "seeing the doctor."),
        ("p", "Today's visit: 19/12/2026. Fee paid today ₹ 400.00 (receipt 771204)."),
        ("small", "Please bring this slip and your earlier prescriptions. Come 15 minutes early for the eye pressure "
                  "test."),
    ],
    truth=dict(sender="Arogya Sagar Hospital", addressee="Sunita Devi", action="go", date="2027-01-09", time="10:15",
               place=["room 12"], amount=200))

# ---------------------------------------------------------------- government: hearings, camps, documents
add(id="govt-01", type="hearing notice", skin="govt", emblem="त",
    org="Office of the Tehsildar, Rampur Kalan", org_hi="कार्यालय तहसीलदार, रामपुर कलां", org_lines=["District Moradnagar"],
    refs=["Case No. 0418/A-6/2026-27", "Date: 19.12.2026"], title="NOTICE OF HEARING / सुनवाई की सूचना",
    to=["Harpreet Kaur", "House No. 233, Guru Nanak Colony", "Rampur Kalan 244 901"],
    blocks=[
        ("p", "Subject: Mutation of agricultural land, Khasra No. [[p:412/2]], Village Rampur Kalan, in the matter of "
              "Harpreet Kaur versus Baldev Singh and others."),
        ("p", "Whereas an application for mutation in the above case has been presented in this court, you are "
              "hereby informed that the case is fixed for hearing on [[date:11/01/2027]] at [[time:11:00 AM]] in "
              "[[place:Court Room No. 2, Tehsil Office, Rampur Kalan]]."),
        ("p", "You are required to be present in person or through an authorised representative with the original "
              "sale deed, the latest Khatauni and your identity proof."),
        ("hi", "नियत तिथि को उपस्थित न होने पर प्रकरण में एकपक्षीय कार्यवाही की जाएगी।"),
        ("p", "If you fail to appear on the date fixed, the case will be heard and decided ex parte."),
        ("sign", ["Seal of the Court", "Tehsildar", "Rampur Kalan"]),
    ],
    truth=dict(sender="Office of the Tehsildar, Rampur Kalan", aliases=["Tehsildar, Rampur Kalan", "Tehsildar Rampur Kalan",
                                                                         "कार्यालय तहसीलदार, रामपुर कलां", "Office of the Tehsildar"],
               addressee="Harpreet Kaur", action="go", date="2027-01-11", time="11:00", place=["court room", "tehsil office"]))

add(id="govt-02", type="assessment camp notice", skin="govt", emblem="D",
    org="District Disability Rehabilitation Centre, Sehore", org_lines=["Department of Social Justice, Collectorate Campus, Sehore"],
    refs=["No. DDRC/SEH/UDID/2026/1193", "Date: 23/12/2026"], title="CALL LETTER FOR DISABILITY ASSESSMENT (UDID CARD)",
    to=["Meenakshi Iyer", "23, Teachers Colony, Near Bus Stand", "Sehore 466 001"],
    blocks=[
        ("p", "Application No. [[p:UDID/MP/SEH/00077120]], received on 02/12/2026. Type of disability applied for: "
              "Low vision."),
        ("p", "You are called for assessment by the Medical Board on [[date:13/01/2027]] at [[time:10:00 AM]] at "
              "[[place:Room No. 5, Eye Department, District Hospital, Sehore]]."),
        ("list", ["Bring this letter, two passport-size photographs and your identity proof in original.",
                  "Bring all earlier medical records and spectacles, if any.",
                  "One attendant may come with you. No fee is charged for the assessment."]),
        ("p", "If you cannot come on this date, the next Medical Board will sit on 10/02/2027. Applications of "
              "persons who miss two Boards are closed."),
        ("sign", ["Sd/-", "Nodal Officer", "District Disability Rehabilitation Centre, Sehore"]),
    ],
    truth=dict(sender="District Disability Rehabilitation Centre, Sehore", aliases=["District Disability Rehabilitation Centre", "DDRC Sehore"],
               addressee="Meenakshi Iyer", action="go", date="2027-01-13", time="10:00", place=["room no. 5", "district hospital"]))

add(id="govt-03", type="pension notice", skin="govt", emblem="स",
    org="District Social Welfare Office, Narmadapur", org_hi="जिला समाज कल्याण कार्यालय, नर्मदापुर", org_lines=["Old Collectorate Building, Narmadapur"],
    refs=["No. DSW/NMP/PEN/2026/6620", "Date: 01/12/2026"], title="ANNUAL LIFE CERTIFICATE - SOCIAL SECURITY PENSION",
    to=["Fatima Sheikh", "Makaan No. 14, Idgah Road", "Narmadapur 461 001"],
    blocks=[
        ("p", "Pension ID: [[p:SSP/NMP/0044718]]. Scheme: Disability Pension. Monthly pension: ₹ 1,000."),
        ("p", "Every pensioner has to give a life certificate once a year. Our records show that your life "
              "certificate for the year 2026-27 has not been received."),
        ("p", "Please submit your life certificate on or before [[date:31/12/2026]] at [[place:the Ward Office of your ward]] "
              "or at any Common Service Centre with your Aadhaar card and pension passbook. A digital life certificate "
              "(Jeevan Pramaan) is also accepted."),
        ("hi", "निर्धारित तिथि तक जीवन प्रमाण पत्र जमा न करने पर जनवरी 2027 से पेंशन रोक दी जाएगी।"),
        ("p", "If the certificate is not received by this date, payment of pension will be stopped from January 2027 "
              "until it is submitted."),
        ("sign", ["Sd/-", "District Social Welfare Officer", "Narmadapur"]),
    ],
    truth=dict(sender="District Social Welfare Office, Narmadapur", aliases=["District Social Welfare Office", "जिला समाज कल्याण कार्यालय, नर्मदापुर",
                                                                              "District Social Welfare Officer"],
               addressee="Fatima Sheikh", action="submit", date="2026-12-31", place=["ward office"]))

add(id="govt-04", type="scholarship memo", skin="printed",
    org="Saraswati Gyan Mandir Higher Secondary School", org_lines=["STATION ROAD, WADGAON 412 106", "SCHOLARSHIP CELL"],
    title="DEFICIENCY MEMO - POST MATRIC SCHOLARSHIP 2026-27", refs=["MEMO NO : SGM/SCH/26-27/057        DATE : 18/12/2026"],
    to=["Debashish Roy (parent of Ananya Roy, Class XI-B)", "Flat 3, Sai Krupa Society, Station Road", "Wadgaon 412 106"],
    to_label="TO",
    blocks=[
        ("p", "APPLICATION ID : [[p:PMS2627/WDG/0019442]]"),
        ("p", "THE SCHOLARSHIP APPLICATION OF YOUR WARD HAS BEEN RETURNED BY THE DISTRICT OFFICE AS INCOMPLETE. THE "
              "FOLLOWING DOCUMENTS ARE MISSING:"),
        ("list", ["INCOME CERTIFICATE OF PARENT ISSUED AFTER 01/04/2026", "FIRST PAGE OF THE STUDENT'S BANK PASSBOOK",
                  "CLASS X MARK SHEET (SELF-ATTESTED COPY)"]),
        ("box", "SUBMIT THE ABOVE DOCUMENTS AT : [[place:SCHOOL OFFICE, ROOM 3]]\nLAST DATE : [[date:05/01/2027]]"),
        ("p", "APPLICATIONS NOT COMPLETED BY THE LAST DATE WILL BE REJECTED BY THE PORTAL AND CANNOT BE RE-OPENED. "
              "SCHOLARSHIP AMOUNT FOR THE YEAR IS RS. 3,000.00, PAID BY THE DEPARTMENT DIRECTLY INTO THE STUDENT'S ACCOUNT."),
        ("sign", ["SCHOLARSHIP IN-CHARGE", "SARASWATI GYAN MANDIR HIGHER SECONDARY SCHOOL"]),
    ],
    truth=dict(sender="Saraswati Gyan Mandir Higher Secondary School", aliases=["Saraswati Gyan Mandir"],
               addressee="Debashish Roy", action="submit", date="2027-01-05", place=["school office"]))

add(id="govt-05", type="insurance claim letter", skin="letter",
    org="Suraksha Kavach Life Insurance", org_lines=["Claims Department", "4th Floor, Trade Centre, Chandanpur 480 001"],
    refs=["Claim No.: [[p:HC/2026/CHP/118204]]", "Policy No.: [[p:SK 7741 2290 05]]", "Date: 25 December 2026"],
    title="Subject: Documents required to process your hospitalisation claim",
    to=["Bhaskar Rao", "Plot 61, Sector 9, Vidya Nagar", "Chandanpur 480 006"],
    blocks=[
        ("p", "Dear Mr. Rao,"),
        ("p", "We have received your claim for hospitalisation from 02/12/2026 to 06/12/2026. The claimed amount is "
              "₹ 62,300.00. To process the claim we need the following documents, which were not enclosed:"),
        ("list", ["Discharge summary in original, signed by the treating doctor", "Final hospital bill with break-up and payment receipt",
                  "Cancelled cheque of the policyholder's bank account"]),
        ("p", "Please submit these documents within 15 days of this letter, that is by [[date:9 January 2027]], at "
              "[[place:our Claims Department, 4th Floor, Trade Centre, Chandanpur]], or send them by registered post to the same "
              "address."),
        ("p", "If the documents are not received by this date, the claim will be closed as 'documents not submitted'. "
              "A closed claim can be re-opened on request within 90 days."),
        ("sign", ["Yours sincerely,", "Manager, Claims", "Suraksha Kavach Life Insurance"]),
    ],
    truth=dict(sender="Suraksha Kavach Life Insurance", addressee="Bhaskar Rao", action="submit", date="2027-01-09",
               place=["claims department"]))

# ---------------------------------------------------------------- water bills
add(id="water-01", type="water bill", skin="utility", emblem="J",
    org="Chandanpur Jal Board", org_lines=["Zone 2 Office, Reservoir Road, Chandanpur 480 003 · Complaints 1916"],
    title="WATER AND SEWERAGE BILL", title_right="Period: 01/10/2026 to 30/11/2026",
    refs=["Connection No. (K. No.): [[p:CJB-2-0447193]]", "Bill No.: 26110098412", "Bill Date: 10/12/2026",
          "Category: Domestic, 15 mm"],
    to=["Anjali Mehta", "B-204, Parijat Apartments, Lake Road", "Chandanpur 480 002"],
    blocks=[
        ("table", ["Meter reading", "Previous", "Present", "Consumption (kL)"], [["Reading", "1,204", "1,236", "32"]]),
        ("table", ["Charges", "Amount (₹)"],
         [["Water charges", "256.00"], ["Sewerage charges (30%)", "76.80"], ["Service charge", "60.00"], ["Meter rent", "20.00"],
          ["Arrears", "0.00"], ["Rebate for timely payment last cycle", "-12.80"]]),
        ("box", "Amount payable: [[amount:₹ 400.00]]        Due date: [[date:07/01/2027]]"),
        ("p", "Amount payable after due date: ₹ 420.00."),
        ("small", "Pay at Jal Board counters, e-Mitra kiosks or online. Previous bill of ₹ 372.00 was paid on 14/10/2026."),
    ],
    truth=dict(sender="Chandanpur Jal Board", addressee="Anjali Mehta", action="pay", date="2027-01-07", amount=400))

add(id="water-02", type="water bill", skin="printed",
    org="Nagar Palika Parishad Devgarh", org_lines=["JAL PRADAYA SHAKHA (WATER SUPPLY SECTION)"], title="JAL KAR BILL / WATER TAX BILL",
    refs=["NAL CONNECTION NO : [[p:W09/N/0771]]        BILL NO : 4418        DINANK : 16/12/2026"],
    to=["Harpreet Kaur", "Ward 9, Gurudwara Gali", "Devgarh 464 228"], to_label="UPBHOKTA KA NAAM",
    blocks=[
        ("table", ["VIVARAN", "RASHI RS."],
         [["JAL KAR OCT-2026", "190.00"], ["JAL KAR NOV-2026", "190.00"], ["JAL KAR DEC-2026", "190.00"],
          ["PICHHLA BAKAYA", "150.00"], ["ADHIBHAR (SURCHARGE)", "40.00"]]),
        ("box", "KUL DEY RASHI   : [[amount:RS. 760.00]]\nANTIM TITHI     : [[date:15/01/2027]]"),
        ("p", "ANTIM TITHI KE BAAD 10 PRATISHAT ADHIBHAR DEY HOGA. BHUGTAN NAGAR PALIKA KE CASH COUNTER PAR KAREIN."),
        ("p", "TEEN MAAH SE ADHIK BAKAYA HONE PAR NAL CONNECTION KAAT DIYA JAYEGA."),
        ("sign", ["RAJASVA NIRIKSHAK", "NAGAR PALIKA PARISHAD DEVGARH"]),
    ],
    truth=dict(sender="Nagar Palika Parishad Devgarh", aliases=["Nagar Palika Parishad"], addressee="Harpreet Kaur",
               action="pay", date="2027-01-15", amount=760))

add(id="water-03", type="water bill", skin="utility", emblem="J", hide={"date": "hole"},
    org="Chandanpur Jal Board", org_lines=["Zone 4 Office, Ring Road, Chandanpur 480 006 · Complaints 1916"],
    title="WATER AND SEWERAGE BILL", title_right="Period: 01/10/2026 to 30/11/2026",
    refs=["Connection No. (K. No.): [[p:CJB-4-0120877]]", "Bill No.: 26110231190", "Bill Date: 11/12/2026",
          "Category: Domestic, 15 mm"],
    to=["Bhaskar Rao", "Plot 61, Sector 9, Vidya Nagar", "Chandanpur 480 006"],
    blocks=[
        ("table", ["Meter reading", "Previous", "Present", "Consumption (kL)"], [["Reading", "884", "931", "47"]]),
        ("table", ["Charges", "Amount (₹)"],
         [["Water charges", "423.00"], ["Sewerage charges (30%)", "126.90"], ["Service charge", "60.00"], ["Meter rent", "20.00"],
          ["Arrears", "310.00"], ["Rounding", "0.10"]]),
        ("box", "Amount payable: [[amount:₹ 940.00]]        Due date: [[date:08/01/2027]]"),
        ("p", "A late fee of 5% is added to bills paid after the due date."),
        ("small", "Pay at Jal Board counters, e-Mitra kiosks or online. Previous bill of ₹ 310.00 is unpaid."),
    ],
    truth=dict(sender="Chandanpur Jal Board", addressee="Bhaskar Rao", action="pay", date="2027-01-08", amount=940))

# ---------------------------------------------------------------- other payments
add(id="fee-01", type="school fee notice", skin="letter",
    org="Saraswati Gyan Mandir Higher Secondary School", org_lines=["Station Road, Wadgaon 412 106", "Accounts Office"],
    refs=["Circular No. SGM/ACC/2026-27/41", "Date: 19 December 2026"], title="Fee reminder: fourth quarter (January to March 2027)",
    to=["Kavita Patil (parent of Rohan Patil, Class VII-A)", "At Post Malwadi, Tal. Wadgaon", "Dist. Pune 412 106"],
    blocks=[
        ("p", "Dear Parent,"),
        ("p", "Admission No. [[p:SGM/2021/0412]]. The fee for the fourth quarter is now due."),
        ("table", ["Head", "Amount (₹)"], [["Tuition fee (3 months)", "6,300.00"], ["Computer lab fee", "450.00"],
                                          ["Examination fee", "400.00"], ["Bus fee", "Not opted"], ["Total", "7,150.00"]]),
        ("p", "Kindly pay [[amount:₹ 7,150.00]] on or before [[date:10 January 2027]] at the school accounts office (9:00 a.m. "
              "to 1:00 p.m. on working days) or through the parent portal."),
        ("p", "A late fine of ₹ 50.00 per day is charged after the last date. Admit cards for the annual examination "
              "are issued only to students with no fee dues."),
        ("sign", ["Accounts Officer", "Saraswati Gyan Mandir Higher Secondary School"]),
    ],
    truth=dict(sender="Saraswati Gyan Mandir Higher Secondary School", aliases=["Saraswati Gyan Mandir"],
               addressee="Kavita Patil", action="pay", date="2027-01-10", amount=7150))

add(id="fee-02", type="insurance premium notice", skin="utility", emblem="S",
    org="Suraksha Kavach Life Insurance", org_lines=["Policy Servicing, 4th Floor, Trade Centre, Chandanpur 480 001"],
    title="PREMIUM DUE NOTICE", title_right="Notice date: 20/12/2026",
    refs=["Policy No.: [[p:SK 5510 8842 17]]", "Plan: Jeevan Suraksha Endowment (20 years)", "Sum assured: ₹ 3,00,000",
          "Mode: Yearly", "Policy start: 28/01/2019", "Agent code: [[p:CHP-00418]]"],
    to=["Lakshmi Narayanan", "No. 18, 2nd Cross, Temple Street", "Chandanpur 480 004"],
    blocks=[
        ("table", ["Particulars", "Amount (₹)"], [["Premium", "12,094.00"], ["GST @ 4.5%", "544.00"], ["Late fee", "0.00"],
                                                  ["Total premium payable", "12,638.00"]]),
        ("box", "Premium payable: [[amount:₹ 12,638.00]]        Due date: [[date:28/01/2027]]"),
        ("p", "Days of grace: 30. If the premium is not paid by the end of the grace period on 27/02/2027, the policy "
              "will lapse and the life cover will stop."),
        ("small", "Pay at any branch, through your agent or online. Please quote the policy number. Ignore this notice "
                  "if the premium is already paid."),
    ],
    truth=dict(sender="Suraksha Kavach Life Insurance", addressee="Lakshmi Narayanan", action="pay", date="2027-01-28",
               amount=12638))

add(id="fee-03", type="broadband bill", skin="utility", emblem="T",
    org="Tarang Broadband Pvt Ltd", org_lines=["Customer care 1800 555 0199 · care@tarang.example"],
    title="TAX INVOICE", title_right="Invoice date: 18/12/2026",
    refs=["Account ID: [[p:TBB10447193]]", "Invoice No.: TB/2612/0098871", "Plan: Fibre 100 Mbps Unlimited",
          "Billing period: 18/12/2026 to 17/01/2027", "Registered mobile: [[p:55502 71188]]", "GSTIN: 23AAAAA0000A1Z5"],
    to=["Joseph D'Souza", "House No. 9, Mission Compound, Lake Road", "Chandanpur 480 002"],
    blocks=[
        ("table", ["Description", "Amount (₹)"], [["Monthly plan charges", "699.00"], ["CGST 9%", "62.91"], ["SGST 9%", "62.91"],
                                                  ["Previous balance", "0.00"], ["Adjustment", "-1.18"]]),
        ("box", "Amount due: [[amount:₹ 823.64]]        Pay by: [[date:03/01/2027]]"),
        ("p", "Services are suspended if the invoice is unpaid 7 days after the pay-by date. A reactivation fee of "
              "₹ 100.00 applies."),
        ("small", "Pay on the Tarang app, by UPI to the ID printed on your welcome letter, or at partner stores."),
    ],
    truth=dict(sender="Tarang Broadband Pvt Ltd", aliases=["Tarang Broadband"], addressee="Joseph D'Souza",
               action="pay", date="2027-01-03", amount=823.64))

add(id="fee-04", type="society maintenance bill", skin="printed",
    org="Shanti Kunj Co-operative Housing Society Ltd", org_lines=["REGN. NO. PNA/HSG/4417/2009", "LAKE ROAD, CHANDANPUR 480 002"],
    title="MAINTENANCE BILL - QUARTER JAN-MAR 2027", refs=["BILL NO : SK/26-27/Q4/118          DATE : 20/12/2026"],
    to=["Anjali Mehta", "FLAT NO. [[p:B-204]]"], to_label="MEMBER",
    blocks=[
        ("table", ["PARTICULARS", "RS."],
         [["MAINTENANCE CHARGES", "3,600.00"], ["SINKING FUND", "450.00"], ["WATER CHARGES", "300.00"],
          ["PARKING (ONE TWO-WHEELER)", "150.00"], ["ARREARS", "0.00"], ["TOTAL", "4,500.00"]]),
        ("box", "AMOUNT PAYABLE : [[amount:RS. 4,500.00]]\nPAY ON OR BEFORE : [[date:10/01/2027]]"),
        ("p", "INTEREST AT 18% P.A. WILL BE CHARGED ON DUES AFTER THE ABOVE DATE AS PER BYE-LAW 71. PAY BY CHEQUE IN "
              "THE NAME OF THE SOCIETY OR BY BANK TRANSFER. CASH IS NOT ACCEPTED."),
        ("sign", ["HON. SECRETARY", "SHANTI KUNJ CO-OPERATIVE HOUSING SOCIETY LTD"]),
    ],
    truth=dict(sender="Shanti Kunj Co-operative Housing Society Ltd", aliases=["Shanti Kunj Co-operative Housing Society",
                                                                                "Shanti Kunj Cooperative Housing Society"],
               addressee="Anjali Mehta", action="pay", date="2027-01-10", amount=4500))

# ---------------------------------------------------------------- things to collect
add(id="coll-01", type="missed delivery card", skin="receipt",
    org="FastDak Couriers", org_lines=["Subhash Nagar Hub, Chandanpur", "Hub phone 0755 555 0108"],
    title="WE MISSED YOU", refs=["AWB No: [[p:FD 7741 0092 2281]]", "Date of visit: 23-12-2026, 3:40 PM"],
    to=["Mohammed Irfan", "Shop No. 7, Sadar Bazaar, Chandanpur"],
    blocks=[
        ("p", "We came to deliver your parcel but the premises were closed. This was our second attempt."),
        ("box", "COLLECT FROM : [[place:FASTDAK SUBHASH NAGAR HUB, OPP. PETROL PUMP]]\nCOLLECT BY   : [[date:30-12-2026]]\n"
                "CASH ON DELIVERY : [[amount:₹ 1,299.00]]"),
        ("p", "Bring this card and a photo ID. After 30-12-2026 the parcel will be returned to the sender."),
        ("small", "Sender: Kisan Tools Online. Weight 2.4 kg. To ask for one more delivery attempt, call the hub."),
        ("sign", ["Delivery staff code 4418"]),
    ],
    truth=dict(sender="FastDak Couriers", aliases=["FastDak"], addressee="Mohammed Irfan", action="collect",
               date="2026-12-30", place=["subhash nagar"], amount=1299))

add(id="coll-02", type="post office intimation", skin="govt", emblem="✉",
    org="Rampur Kalan Sub Post Office", org_lines=["PIN 244 901"],
    refs=["Intimation No. 3 / 1187", "Date: 26.12.2026"], title="INTIMATION OF A REGISTERED ARTICLE / पंजीकृत डाक की सूचना",
    to=["Harpreet Kaur", "House No. 233, Guru Nanak Colony", "Rampur Kalan 244 901"],
    blocks=[
        ("p", "A registered letter No. [[p:RU 4417 0921 3 IN]] addressed to you could not be delivered on 24.12.2026 and "
              "26.12.2026 because the door was locked."),
        ("p", "The article is kept at [[place:Counter No. 3, Rampur Kalan Sub Post Office]]. Please collect it on any "
              "working day up to [[date:02.01.2027]] on showing this intimation and proof of identity."),
        ("hi", "निर्धारित तिथि तक डाक न लेने पर उसे प्रेषक को वापस भेज दिया जाएगा।"),
        ("p", "Articles not collected by this date are returned to the sender. No charge is payable."),
        ("sign", ["Postman, Beat No. 4", "Sub Postmaster, Rampur Kalan"]),
    ],
    truth=dict(sender="Rampur Kalan Sub Post Office", aliases=["Sub Post Office, Rampur Kalan", "Rampur Kalan Post Office"],
               addressee="Harpreet Kaur", action="collect", date="2027-01-02", place=["counter no. 3"]))

add(id="coll-03", type="bank letter", skin="letter",
    org="Bank of Aravalli", org_lines=["Station Road Branch", "Opp. Railway Station, Narmadapur 461 001"],
    refs=["Ref: BOA/NMP/DC/2026/2204", "Date: 22.12.2026"], title="Subject: Your new debit card is ready for collection",
    to=["Ramesh Kumar Yadav", "Ward 11, Kisan Mohalla", "Narmadapur 461 001"],
    blocks=[
        ("p", "Dear Customer,"),
        ("p", "Your debit card for Savings Account No. [[p:6031 0118 2204]] expires on 31.12.2026. A new card ending "
              "[[p:4471]] has been received at the branch. It could not be sent by post because the address on our "
              "records is incomplete."),
        ("p", "Please collect the card in person from [[place:Station Road Branch, Narmadapur]] on or before "
              "[[date:12 January 2027]]. Bring your passbook and an identity proof in original."),
        ("p", "Cards not collected by this date are destroyed as per Bank policy, and a fresh card will then cost "
              "₹ 150.00 plus GST. There is no charge for collecting this card."),
        ("sign", ["Yours faithfully,", "Branch Manager", "Bank of Aravalli, Station Road Branch"]),
    ],
    truth=dict(sender="Bank of Aravalli", addressee="Ramesh Kumar Yadav", action="collect", date="2027-01-12",
               place=["station road"]))

add(id="coll-04", type="lab report slip", skin="receipt", hide={"amount": "marker"},
    org="Nidaan Diagnostics", org_lines=["Near District Hospital, Sehore 466 001"], title="SAMPLE RECEIPT",
    refs=["Lab No: [[p:ND/2612/0418]]    Date: 26-12-2026  08:10", "Patient: [[addressee:Meenakshi Iyer]]   Age/Sex: [[p:61 / F]]",
          "Ref. by: [[p:Dr. S. Kulkarni]]"],
    blocks=[
        ("table", ["Test", "Rs."], [["[[p:HbA1c]]", "450.00"], ["[[p:Lipid profile]]", "600.00"], ["[[p:Serum creatinine]]", "200.00"],
                                    ["Total", "1,250.00"], ["Paid (advance)", "900.00"]]),
        ("box", "BALANCE DUE : [[amount:₹ 350.00]]"),
        ("p", "REPORT READY : [[date:27-12-2026]] after [[time:5:00 PM]]\nCOLLECT AT   : [[place:LAB RECEPTION]]"),
        ("small", "Balance to be paid when you collect the report. Reports are also sent by SMS link to the registered "
                  "mobile after full payment."),
    ],
    truth=dict(sender="Nidaan Diagnostics", addressee="Meenakshi Iyer", action="collect", date="2026-12-27", time="17:00",
               place=["reception"], amount=350))

# ---------------------------------------------------------------- nothing to do
add(id="info-01", type="bank letter", skin="letter",
    org="Suvarna Rekha Bank", org_lines=["Customer Communications", "Head Office, Chandanpur 480 001"],
    refs=["Ref: SRB/HO/CC/2026/118", "Date: 15 December 2026"], title="Subject: Change in savings account interest rate",
    to=["Anjali Mehta", "B-204, Parijat Apartments, Lake Road", "Chandanpur 480 002"],
    blocks=[
        ("p", "Dear Customer,"),
        ("p", "This is to inform you that with effect from 1 January 2027 the rate of interest on savings accounts "
              "with a balance up to ₹ 1,00,000 will be 2.75% per annum, in place of 3.00% per annum. The rate on balances "
              "above ₹ 1,00,000 is unchanged."),
        ("p", "Interest will continue to be calculated on the daily balance and credited every quarter. The minimum "
              "balance for your account remains ₹ 1,000.00."),
        ("p", "This letter is for your information. You do not need to do anything, and you need not visit the branch."),
        ("sign", ["Yours faithfully,", "Deputy General Manager", "Suvarna Rekha Bank"]),
    ],
    truth=dict(sender="Suvarna Rekha Bank", addressee="Anjali Mehta", action="none"))

add(id="info-02", type="payment receipt", skin="govt", emblem="C",
    org="Chandanpur Municipal Corporation", org_lines=["Revenue Department (Property Tax), Zone 3 Office, Lake Road, Chandanpur"],
    refs=["Receipt No. CMC/PT/R/2026/771204", "Date: 14/12/2026"], title="RECEIPT OF PROPERTY TAX 2026-27",
    to=["Lakshmi Narayanan", "No. 18, 2nd Cross, Temple Street", "Chandanpur 480 004"], to_label="Received from",
    blocks=[
        ("p", "Property ID: [[p:Z3-W09-002118]]."),
        ("table", ["Head", "Amount (₹)"], [["Property tax 2026-27", "4,620.00"], ["Education cess", "462.00"],
                                          ["Solid waste user charge", "480.00"], ["Total received", "5,562.00"]]),
        ("p", "Received with thanks ₹ 5,562.00 (Rupees five thousand five hundred sixty-two only) by UPI on 14/12/2026 "
              "towards property tax for the year 2026-27."),
        ("box", "Balance due: NIL. The property tax for 2026-27 is paid in full."),
        ("p", "The next demand will be raised in April 2027. Please keep this receipt for your records."),
        ("sign", ["Cashier, Zone 3", "Chandanpur Municipal Corporation"]),
    ],
    truth=dict(sender="Chandanpur Municipal Corporation", addressee="Lakshmi Narayanan", action="none"))

add(id="info-03", type="scholarship letter", skin="govt", emblem="स",
    org="District Social Welfare Office, Narmadapur", org_hi="जिला समाज कल्याण कार्यालय, नर्मदापुर", org_lines=["Old Collectorate Building, Narmadapur"],
    refs=["No. DSW/NMP/SCH/2026/3318", "Date: 21/12/2026"], title="SANCTION OF SCHOLARSHIP FOR STUDENTS WITH DISABILITIES 2026-27",
    to=["Fatima Sheikh", "Makaan No. 14, Idgah Road", "Narmadapur 461 001"],
    blocks=[
        ("p", "Application ID: [[p:SWD/2627/NMP/00418]]. Course: B.A. III Semester, Narmada Valley University."),
        ("p", "We are glad to inform you that a scholarship of ₹ 6,000.00 for the year 2026-27 has been sanctioned to "
              "you. The amount was credited to your bank account ending [[p:7782]] on 18/12/2026."),
        ("hi", "छात्रवृत्ति की राशि आपके बैंक खाते में जमा कर दी गई है। आपको कोई कार्यवाही नहीं करनी है।"),
        ("p", "No further action is required from you for this year. Applications for 2027-28 will open on the portal "
              "in July 2027."),
        ("sign", ["Sd/-", "District Social Welfare Officer", "Narmadapur"]),
    ],
    truth=dict(sender="District Social Welfare Office, Narmadapur", aliases=["District Social Welfare Office",
                                                                              "जिला समाज कल्याण कार्यालय, नर्मदापुर",
                                                                              "District Social Welfare Officer"],
               addressee="Fatima Sheikh", action="none"))

# the second test set has its own file; it was written after the first test set had been run once
FIRST_SET = len(N)
try:
    import specs2  # noqa: F401,E402  (adds its notices through add())
except ImportError:
    pass

# how each page is photographed or scanned; hidden and cropped pages keep a light treatment so
# that only the chosen field is lost
LOOKS = ["scan", "photo", "photocopy", "tilted", "dim", "lowres"]
for i, spec in enumerate(N):
    spec.setdefault("look", "photo" if spec["crop"] else ("scan" if spec["hide"] else LOOKS[i % len(LOOKS)]))

# development set: used while writing the prompts. Everything else is the test set, run once.
DEV = {"elec-02", "disc-01", "kyc-01", "loan-03", "admit-02", "ptax-04", "med-02", "govt-01", "water-03", "fee-03",
       "coll-01", "info-02"}
for i, spec in enumerate(N):
    spec["split"] = "test2" if i >= FIRST_SET else ("dev" if spec["id"] in DEV else "test")
