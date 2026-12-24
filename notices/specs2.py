"""The second test set: 36 more synthetic notices and their answers.

Written by hand on 24 December 2026, after the first test set had been run once and before the
second version of Sunao's checks was run on anything. Same rules as specs.py: every sender,
person, address and number is invented.
"""
from specs import add  # noqa: F401

# ================================================================ pay
add(id="b-elec-01", type="electricity bill", skin="utility", emblem="S",
    org="Saptagiri Electricity Distribution Ltd",
    org_lines=["Kanakpet Circle · Section Office: Tank Bund Road, Kanakpet 515 801 · Complaints 1912"],
    title="ELECTRICITY BILL CUM DEMAND NOTICE", title_hi="बिजली बिल", title_right="Bill Month: DEC-2026",
    refs=["Consumer No. / उपभोक्ता सं.: [[p:1120 4418 7702]]", "Bill No.: SED/KNP/2612/004471",
          "Bill Date: 20 Dec 2026", "Category: LT-I(A) Domestic", "Meter No.: [[p:SE-2290417]]",
          "Contracted Load: 3 kW"],
    to=["Rekha Bhandari", "H. No. 3-118, Kummari Street", "Kanakpet 515 801"], to_label="Name and address / नाम और पता",
    blocks=[
        ("table", ["Reading", "Previous (18 Nov 2026)", "Present (18 Dec 2026)", "Units"],
         [["kWh", "6,214", "6,402", "188"]]),
        ("table", ["Charges", "Amount (₹)"],
         [["Energy charges (0-100 @ 4.50, 101-188 @ 6.00)", "978.00"], ["Fixed charges", "120.00"],
          ["Customer charges", "40.00"], ["Electricity duty", "58.68"], ["Fuel and power purchase cost adj.", "41.36"],
          ["Current month charges", "1,238.04"], ["Arrears (Nov 2026 bill, unpaid)", "1,104.00"],
          ["Surcharge on arrears", "16.56"], ["Rounding", "0.40"]]),
        ("box", "Total amount payable incl. arrears / बकाया सहित कुल देय राशि: [[amount:₹ 2,359.00]]\n"
                "Due date / देय तिथि: [[date:07 Jan 2027]]\nDisconnection date (if arrears unpaid): 22 Jan 2027"),
        ("p", "Amount payable after due date: ₹ 2,398.00. Paying only the current month charges of ₹ 1,238.04 does not "
              "clear the arrears, and supply to a service with arrears is liable to be disconnected on the date shown."),
        ("hi", "बकाया सहित पूरी राशि देय तिथि तक जमा करें, अन्यथा 22 जनवरी 2027 के बाद कनेक्शन काटा जा सकता है।"),
        ("small", "Last payment received: ₹ 980.00 on 04 Nov 2026. Pay at any Saptagiri collection centre, e-Seva centre, "
                  "by UPI or on the Saptagiri Power app."),
    ],
    truth=dict(sender="Saptagiri Electricity Distribution Ltd",
               aliases=["Saptagiri Electricity Distribution", "Saptagiri Electricity"],
               addressee="Rekha Bhandari", action="pay", date="2027-01-07", amount=2359))

add(id="b-elec-02", type="electricity bill", skin="utility", emblem="भो",
    org="Bhoj Vidyut Vitaran Company Ltd", org_hi="भोज विद्युत वितरण कंपनी लिमिटेड",
    org_lines=["जोन कार्यालय: सेमलबर्डी (ग्रामीण) · शिकायत हेतु 1912"],
    title="विद्युत देयक", title_hi="बिजली बिल", title_right="बिल माह: दिसंबर 2026",
    refs=["उपभोक्ता क्रमांक: [[p:K7731 042 118]]", "बिल क्रमांक: 2612-0558143", "बिल दिनांक: 22.12.2026",
          "श्रेणी: घरेलू (एलवी-1.2)", "मीटर क्रमांक: [[p:BV-3310728]]", "स्वीकृत भार: 0.5 किलोवाट"],
    to=["Sarita Kumari", "ग्राम कुसुमखेड़ी, पोस्ट सेमलबर्डी", "तहसील चंपावती 452 790"], to_label="उपभोक्ता का नाम एवं पता",
    blocks=[
        ("table", ["रीडिंग", "पिछली (20.11.2026)", "वर्तमान (20.12.2026)", "खपत (यूनिट)"], [["kWh", "3,108", "3,172", "64"]]),
        ("table", ["विवरण", "राशि (₹)"],
         [["ऊर्जा प्रभार (64 यूनिट)", "268.80"], ["नियत प्रभार", "76.00"], ["विद्युत शुल्क", "26.88"],
          ["मीटर किराया", "10.00"], ["शासकीय सब्सिडी (गृह ज्योति)", "-150.00"], ["पिछला बकाया", "0.00"],
          ["समायोजन (राउंडिंग)", "0.32"]]),
        ("box", "कुल देय राशि: [[amount:₹ 232.00]]\nदेय तिथि: [[date:12 जनवरी 2027]]"),
        ("hi", "देय तिथि के बाद भुगतान करने पर देय राशि ₹ 237.00 होगी। बिल का भुगतान ऑनलाइन, कियोस्क अथवा जोन "
               "कार्यालय के काउंटर पर किया जा सकता है।"),
        ("hi", "सब्सिडी केवल 100 यूनिट तक की मासिक खपत पर मिलती है। बिजली की बचत करें।"),
        ("small", "पिछला भुगतान: ₹ 214.00, दिनांक 05.12.2026, रसीद क्र. 77104। अगली रीडिंग लगभग 20.01.2027 को होगी।"),
    ],
    truth=dict(sender="Bhoj Vidyut Vitaran Company Ltd",
               aliases=["Bhoj Vidyut Vitaran Company", "Bhoj Vidyut Vitaran", "भोज विद्युत वितरण कंपनी लिमिटेड",
                        "भोज विद्युत वितरण कंपनी"],
               addressee="Sarita Kumari", action="pay", date="2027-01-12", amount=232))

add(id="b-disc-01", type="disconnection notice", skin="govt", emblem="P", hide={"date": "stain"},
    org="Pushpak Power Distribution Ltd",
    org_lines=["Office of the Assistant Engineer (O&M), Haripur Khurd Sub-Division"],
    refs=["No. PPDL/HK/DN/2026-27/0611", "Date: 21.12.2026"],
    title="NOTICE UNDER SECTION 56 OF THE ELECTRICITY ACT, 2003",
    to=["Gurmeet Singh Sandhu", "Shop No. 14, Anaj Mandi Road", "Haripur Khurd 134 118"],
    blocks=[
        ("p", "Account No. [[p:7702 4419 0086]]. Category: Non-domestic (NDS), sanctioned load 6 kW."),
        ("p", "It is seen from the records of this office that the electricity bills of the above connection have not "
              "been paid in full, as shown below:"),
        ("table", ["Bill month", "Bill amount (Rs.)", "Paid (Rs.)", "Balance (Rs.)"],
         [["Sep 2026", "4,860.00", "4,860.00", "0.00"], ["Oct 2026", "5,212.00", "2,000.00", "3,212.00"],
          ["Nov 2026", "4,977.00", "0.00", "4,977.00"], ["Late payment surcharge", "", "", "211.00"]]),
        ("p", "Total outstanding: [[amount:Rs. 8,400/-]]"),
        ("box", "You are hereby directed to pay the above dues on or before [[date:04.01.2027]]."),
        ("p", "If the dues are not paid by that date, the supply to your premises will be disconnected on or after "
              "11.01.2027 without any further notice. Supply will be restored only after payment of the full dues and "
              "a reconnection fee of Rs. 600/-."),
        ("p", "Dues can be paid at the sub-division cash counter, at any Jan Seva Kendra or through the Pushpak Power "
              "app. If you have already paid, please show the receipt at this office."),
        ("hi", "निर्धारित तिथि तक भुगतान न होने पर बिना किसी अन्य सूचना के बिजली आपूर्ति काट दी जाएगी।"),
        ("sign", ["Sd/-", "Assistant Engineer (O&M)", "Pushpak Power Distribution Ltd, Haripur Khurd"]),
    ],
    truth=dict(sender="Pushpak Power Distribution Ltd", aliases=["Pushpak Power Distribution", "Pushpak Power"],
               addressee="Gurmeet Singh Sandhu", action="pay", date="2027-01-04", amount=8400))

add(id="b-water-01", type="water bill", skin="utility", emblem="K", crop=("right", "amount"),
    org="Kanakpet Jal Nigam", org_lines=["Ward Office 3, Tank Bund Road, Kanakpet 515 801"],
    title="WATER CHARGES BILL", title_right="Period: Oct-Nov 2026",
    refs=["Consumer No.: [[p:KJN-3-118204]]", "Bill No.: 3/26/0044172", "Bill Date: 12/12/2026",
          "Connection: Domestic, 20 mm", "Meter No.: [[p:WM 448812]]", "Last payment: ₹ 518.00 on 16/10/2026"],
    to=["Thomas Varghese", "Door No. 7-112, Church Street", "Kanakpet 515 801"],
    blocks=[
        ("table", ["Meter reading", "Previous (10/10/2026)", "Present (10/12/2026)", "Consumption"],
         [["kilolitres", "2,318", "2,361", "43 kL"]]),
        ("table", ["Charges", "Amount (₹)"],
         [["Water charges (43 kL, slab rate)", "602.00"], ["Sewerage cess (20%)", "120.40"], ["Meter rent", "25.00"],
          ["Arrears (Aug-Sep 2026 bill)", "312.00"], ["Interest on arrears", "16.60"]]),
        ("table", ["Bill No.", "Bill date", "Total payable", "Pay by"],
         [["3/26/0044172", "12/12/2026", "[[amount:Rs. 1,076.00]]", "[[date:09/01/2027]]"]]),
        ("p", "Amount payable after due date: ₹ 1,130.00 (late fee 5%)."),
        ("p", "Supply may be cut if two bills remain unpaid."),
        ("small", "Pay at Jal Nigam counters, e-Seva centres or online on the Kanakpet Jal Nigam portal."),
    ],
    truth=dict(sender="Kanakpet Jal Nigam", addressee="Thomas Varghese", action="pay", date="2027-01-09",
               amount=1076))

add(id="b-water-02", type="water tax camp notice", skin="govt", emblem="न",
    org="Nagar Parishad Ketakinagar", org_hi="नगर परिषद केतकीनगर", org_lines=["जल प्रदाय शाखा / Water Supply Section"],
    refs=["क्रमांक: नप/केत/जल/2026/1418", "दिनांक: 23.12.2026"], title="जलकर वसूली शिविर की सूचना",
    to=["Shankar Lal Meena", "मकान नं. 56, वार्ड क्र. 11, घंटाघर चौक", "केतकीनगर 458 990"], to_label="प्रति,",
    blocks=[
        ("p", "नल कनेक्शन क्रमांक / Connection No.: [[p:KTN/W11/0392]]"),
        ("hi", "आपके नल कनेक्शन पर अप्रैल 2026 से दिसंबर 2026 तक का जलकर बकाया है, जिसका विवरण नीचे दिया गया है।"),
        ("table", ["अवधि / Period", "राशि (₹)"],
         [["अप्रैल से सितंबर 2026 (6 माह × ₹ 150)", "900.00"], ["अक्टूबर से दिसंबर 2026 (3 माह × ₹ 150)", "450.00"],
          ["अधिभार / Surcharge", "135.00"], ["कुल / Total", "1,485.00"]]),
        ("hi", "वार्ड क्र. 11 के लिए जलकर वसूली शिविर लगाया जा रहा है। शिविर में पूरा बकाया जमा करने पर अधिभार "
               "₹ 135.00 माफ़ किया जाएगा। बकाया केवल शिविर में ही जमा होगा; रसीद मौके पर दी जाएगी।"),
        ("box", "शिविर की तिथि: [[date:16 जनवरी 2027]] (शनिवार)\nउपस्थित होने का समय: [[time:सुबह 10:30 बजे]]\n"
                "स्थान / Venue: [[place:Mangal Bhavan, Ward 11, Ghanta Ghar Chowk]]\n"
                "शिविर में जमा करने योग्य राशि: [[amount:₹ 1,350.00]]"),
        ("hi", "शिविर के बाद भी बकाया जमा न करने पर 1 फरवरी 2027 से नल कनेक्शन काट दिया जाएगा तथा पुनः जोड़ने का "
               "शुल्क ₹ 500.00 अलग से लिया जाएगा।"),
        ("sign", ["मुख्य नगर पालिका अधिकारी / Chief Municipal Officer", "नगर परिषद केतकीनगर"]),
    ],
    truth=dict(sender="Nagar Parishad Ketakinagar", aliases=["नगर परिषद केतकीनगर", "Nagar Parishad, Ketakinagar"],
               addressee="Shankar Lal Meena", action="pay", date="2027-01-16", time="10:30",
               place=["mangal bhavan"], amount=1350))

add(id="b-ptax-01", type="property tax notice", skin="govt", emblem="च", crop=("bottom", "amount"),
    org="Champavati Municipal Corporation",
    org_lines=["Property Tax Department, Ward Office No. 5, Station Road, Champavati 452 777"],
    refs=["Notice No. CPMC/PTX/W5/ARR/2026/0883", "Date: 19/12/2026"],
    title="FINAL NOTICE FOR ARREARS OF PROPERTY TAX",
    to=["Nazia Parveen", "H. No. 31/B, Teen Batti Road", "Champavati 452 777"],
    blocks=[
        ("p", "Property No. [[p:W05/C/01182]]. Annual rateable value: ₹ 18,400. Use: Residential, ground plus one floor."),
        ("p", "Our records show that the property tax for the following years has not been paid, although demand "
              "notices were served on 14/05/2025 and 12/05/2026 and a reminder on 02/09/2026:"),
        ("table", ["Year", "Tax (₹)", "Interest up to 31/12/2026 (₹)"],
         [["2024-25", "2,760.00", "662.40"], ["2025-26", "2,940.00", "352.80"], ["2026-27", "3,120.00", "93.60"]]),
        ("p", "Interest at 1% per month continues to run on the unpaid tax. The amount below includes interest up to "
              "the last date and the notice fee."),
        ("p", "This is the last notice before coercive recovery. Tax can be paid at any ward office, at a citizen "
              "facilitation centre or online on the Corporation's portal."),
        ("box", "Total amount to be paid: [[amount:₹ 10,068.00]]\nLast date for payment: [[date:31-01-2027]]"),
        ("p", "If the arrears are not paid by the last date, movable property in the premises will be attached under "
              "the Municipal Corporation Act and sold by public auction on or after 15-02-2027, and the cost of the "
              "attachment will be recovered from you."),
        ("sign", ["Sd/-", "Assistant Commissioner (Revenue)", "Champavati Municipal Corporation"]),
    ],
    truth=dict(sender="Champavati Municipal Corporation", addressee="Nazia Parveen", action="pay", date="2027-01-31",
               amount=10068))

add(id="b-loan-01", type="loan dues notice", skin="letter",
    org="Neelkamal Commercial Bank", org_lines=["Retail Assets Centre", "Civil Court Road, Ketakinagar 458 990",
                                                "Tel. 0742 555 0164"],
    refs=["Ref: NCB/RAC/EDU/2026-27/1142", "Date: 18 December 2026"],
    title="Subject: Overdue instalments in your education loan account",
    to=["Vikram Solanki", "42, Sindhi Colony, Near Water Tank", "Ketakinagar 458 990"],
    blocks=[
        ("p", "Dear Customer,"),
        ("p", "Education Loan Account No. [[p:EL 3307 1180 4426]], sanctioned for ₹ 4,50,000.00 on 09/07/2021. The "
              "moratorium ended on 30/06/2025 and repayment by monthly instalments (EMI) of ₹ 7,940.00 began on 05/08/2025."),
        ("table", ["Particulars", "Amount (₹)"],
         [["EMI due 05/11/2026 (not received)", "7,940.00"], ["EMI due 05/12/2026 (not received)", "7,940.00"],
          ["Penal interest", "186.00"], ["Total overdue", "16,066.00"],
          ["Principal outstanding (not yet due)", "3,62,418.00"]]),
        ("p", "Please pay the overdue amount of [[amount:₹ 16,066.00]] on or before [[date:5th January 2027]] at any of "
              "our branches or through net banking. The EMI of 05/01/2027 is separate and will be debited from your "
              "savings account on that date as usual under the standing instruction."),
        ("p", "If the overdue amount is not paid by that date, the account will be classified as a Non-Performing Asset "
              "on 03/02/2027, reported to credit information companies, and recovery action will be started against "
              "you and the co-borrower."),
        ("sign", ["Yours faithfully,", "Senior Manager, Retail Assets Centre", "Neelkamal Commercial Bank"]),
    ],
    truth=dict(sender="Neelkamal Commercial Bank", addressee="Vikram Solanki", action="pay", date="2027-01-05",
               amount=16066))

add(id="b-fee-01", type="school fee notice", skin="printed",
    org="Navankur Public School", org_lines=["SENIOR SECONDARY · MADHUVAN NAGAR 226 990", "ACCOUNTS SECTION"],
    title="FEE DEMAND SLIP - TERM III (JAN-MAR 2027)",
    refs=["SLIP NO : NPS/FD/26-27/T3/0391        DATE : 21/12/2026", "ADM NO  : [[p:NPS/2019/1187]]      CLASS : VI-C"],
    to=["Ritu Agarwal (mother of Kabir Agarwal)", "12, Gulab Vatika, Sector 3", "Madhuvan Nagar 226 990"],
    to_label="PARENT / GUARDIAN",
    blocks=[
        ("table", ["FEE HEAD", "RS."],
         [["TUITION FEE (JAN-MAR)", "7,800.00"], ["SMART CLASS FEE", "600.00"], ["ANNUAL EXAMINATION FEE", "500.00"],
          ["TRANSPORT (ROUTE 4, OPTED)", "2,700.00"], ["LESS: SIBLING CONCESSION 10% ON TUITION", "-780.00"],
          ["TOTAL", "10,820.00"]]),
        ("box", "AMOUNT PAYABLE   : [[amount:RS 10,820 ONLY]]\nLAST DATE        : [[date:15/01/27]]\n"
                "WITH LATE FINE   : RS 11,320 (16/01/27 TO 31/01/27)"),
        ("p", "AFTER 31/01/27 THE STUDENT'S NAME WILL BE STRUCK OFF THE ROLLS. RE-ADMISSION FEE RS. 2,000/-."),
        ("p", "PAY AT THE SCHOOL ACCOUNTS WINDOW (8:00 TO 11:30 AM) OR ON THE PARENT APP. CHEQUE IN FAVOUR OF "
              "'NAVANKUR PUBLIC SCHOOL'. LAST TERM'S FEE RS 10,820 RECEIVED ON 08/10/26."),
        ("p", "OPTIONAL: CLASS VI TRIP TO THE REGIONAL SCIENCE PARK ON 05/02/27, RS 900. PAY SEPARATELY AT THE CLASS "
              "TEACHER'S DESK ONLY IF YOUR WARD IS GOING."),
        ("sign", ["ACCOUNTANT", "NAVANKUR PUBLIC SCHOOL"]),
    ],
    truth=dict(sender="Navankur Public School", addressee="Ritu Agarwal", action="pay", date="2027-01-15",
               amount=10820))

add(id="b-ins-01", type="insurance premium notice", skin="utility", emblem="H", hide={"date": "hole"},
    org="Dhruv Tara Health Insurance Co. Ltd",
    org_lines=["Renewals Desk, 2nd Floor, Anand Plaza, Ketakinagar 458 990 · Toll-free 1800 555 0147"],
    title="RENEWAL NOTICE - FAMILY HEALTH POLICY", title_right="Notice date: 17/12/2026",
    refs=["Policy No.: [[p:DTH/FH/2024/0091187]]", "Plan: Parivar Raksha Floater", "Sum insured: ₹ 5,00,000",
          "Members covered: 3 (self, spouse, son)", "First issued: 2024 (renewed yearly)", "Agent code: [[p:DT-7718]]"],
    to=["Mahesh Chaudhary", "C-17, Shivalik Enclave", "Ketakinagar 458 990"],
    blocks=[
        ("table", ["Premium details", "Amount (₹)"],
         [["Base premium (3 members)", "18,420.00"], ["Loading for age band change (61+)", "2,210.00"],
          ["No-claim discount (5%)", "-1,031.50"], ["GST @ 18%", "3,527.73"], ["Rounding", "-0.23"]]),
        ("p", "No-claim bonus earned: sum insured increased by ₹ 50,000 for the next year at no cost."),
        ("box", "Renewal premium payable: [[amount:₹ 23,126.00]]\nRenewal due date: [[date:18-Jan-2027]]"),
        ("p", "If you cannot renew by the due date you may still renew up to 17-Feb-2027, but any illness or "
              "hospitalisation during the break is not covered. After 17-Feb-2027 the policy cannot be renewed and "
              "the waiting periods for existing illnesses will start again on a new policy."),
        ("small", "Pay online, by UPI, at any Dhruv Tara branch or through your agent. Ignore this notice if already paid. "
                  "Premium paid is eligible for deduction under Section 80D of the Income-tax Act."),
    ],
    truth=dict(sender="Dhruv Tara Health Insurance Co. Ltd",
               aliases=["Dhruv Tara Health Insurance", "Dhruv Tara Health Insurance Co."],
               addressee="Mahesh Chaudhary", action="pay", date="2027-01-18", amount=23126))

add(id="b-soc-01", type="society maintenance bill", skin="printed", hide={"amount": "stain"},
    org="Neelgagan Co-operative Housing Society Ltd",
    org_lines=["REGD. NO. KTN/HSG/1093/2011", "PLOT 4, SECTOR 2, MADHUVAN NAGAR 226 990"],
    title="MAINTENANCE BILL - JANUARY TO MARCH 2027",
    refs=["BILL NO : NG/Q4/2026-27/061        BILL DATE : 15/12/2026"],
    to=["Prakash Jadhav", "Flat C-302, Wing C"], to_label="MEMBER",
    blocks=[
        ("table", ["PARTICULARS", "RS."],
         [["MAINTENANCE @ RS 1,450 X 3 MONTHS", "4,350.00"], ["SINKING FUND", "300.00"], ["REPAIR FUND", "600.00"],
          ["NON-OCCUPANCY CHARGES", "0.00"], ["LIFT AMC SHARE", "420.00"], ["ARREARS (OCT-DEC 2026)", "1,890.00"],
          ["INTEREST ON ARREARS @ 21% P.A.", "66.00"]]),
        ("box", "DUE DATE         : [[date:10.01.2027]]\nTOTAL PAYABLE    : [[amount:RS. 7,626/-]]"),
        ("p", "\nINTEREST @ 21% P.A. IS CHARGED ON DUES NOT PAID BY THE DUE DATE (BYE-LAW 72). MEMBERS WITH DUES OF "
              "MORE THAN TWO QUARTERS CANNOT VOTE AT THE AGM ON 14.02.2027."),
        ("p", "PAY BY CHEQUE, NEFT OR UPI TO THE SOCIETY ACCOUNT NO. [[p:5512 0098 4471]]. QUOTE YOUR FLAT NO."),
        ("p", "LAST RECEIPT : NO. 0412 DATED 05.10.2026 FOR RS. 3,780/-."),
        ("sign", ["HON. TREASURER", "NEELGAGAN CO-OPERATIVE HOUSING SOCIETY LTD"]),
    ],
    truth=dict(sender="Neelgagan Co-operative Housing Society Ltd",
               aliases=["Neelgagan Co-operative Housing Society", "Neelgagan Cooperative Housing Society"],
               addressee="Prakash Jadhav", action="pay", date="2027-01-10", amount=7626))

add(id="b-med-01", type="pharmacy credit statement", skin="receipt",
    org="Amrit Dhara Chemists", org_lines=["Shop 2, Civil Hospital Road, Haripur Khurd 134 118",
                                           "D.L. No. 21B/HK/0447  GSTIN 06AAAAA0000A1Z2"],
    title="CREDIT ACCOUNT STATEMENT - DEC 2026",
    refs=["A/c holder: [[addressee:Om Prakash Saini]]", "Credit A/c No: [[p:AD-CR-0218]]",
          "Statement date: 24-12-2026"],
    blocks=[
        ("table", ["Date", "Bill No", "Rs."],
         [["03-12-2026", "AD/4471", "642.00"], ["10-12-2026", "AD/4602", "1,180.50"], ["17-12-2026", "AD/4755", "388.00"],
          ["22-12-2026", "AD/4890", "915.50"]]),
        ("p", "Purchases in December       3,126.00\nOpening balance (Nov)       1,204.00\nPaid 08-12-2026 (cash)     -1,204.00"),
        ("box", "AMOUNT DUE    [[amount:Rs. 3,126.00]]\nPAY BY        [[date:10-01-2027]]"),
        ("p", "Credit is stopped if the dues are not cleared by the 10th. Next statement on 31-01-2027."),
        ("small", "Pay in cash at the counter or by UPI to the QR code at the counter. Medicines on the list above were "
                  "billed against your credit account."),
        ("sign", ["For Amrit Dhara Chemists"]),
    ],
    truth=dict(sender="Amrit Dhara Chemists", addressee="Om Prakash Saini", action="pay", date="2027-01-10",
               amount=3126))

add(id="b-mob-01", type="mobile phone bill", skin="utility", emblem="V", hide={"amount": "marker"},
    org="Vaayu Telecom Ltd", org_lines=["Postpaid Services · Customer care 1800 555 0123 (toll-free)"],
    title="POSTPAID BILL / TAX INVOICE", title_right="Bill period: 08-Nov-2026 to 07-Dec-2026",
    refs=["Mobile No.: [[p:55418 20937]]", "Relationship No.: [[p:1.2299104]]", "Bill No.: VT/PP/2612/88140217",
          "Bill date: 09-Dec-2026", "Plan: Vaayu Family 599 (2 connections)", "Credit limit: ₹ 3,000"],
    to=["Deepa Nair", "Flat 9, Lakshmi Niwas, 4th Main Road", "Kanakpet 515 801"],
    blocks=[
        ("table", ["Account summary", "Amount (₹)"],
         [["Previous bill (07-Nov-2026)", "707.82"], ["Payment received 16-Nov-2026, thank you", "-707.82"],
          ["Monthly rental (Family 599)", "599.00"], ["Add-on connection [[p:55418 20941]]", "149.00"],
          ["International roaming pack (7 days)", "1,299.00"], ["Late payment fee", "0.00"]]),
        ("p", "Taxes and one-time charges for this period are itemised on page 2 of this bill."),
        ("box", "Amount payable: [[amount:₹ 2,416.00]]\nPay by: [[date:02 Jan 2027]]"),
        ("p", "If paid after the due date a late fee of ₹ 100 plus GST is added. Outgoing calls are barred if the bill "
              "is still unpaid 10 days after the due date."),
        ("small", "Pay on the Vaayu app, by UPI, net banking or at any Vaayu store. Auto-pay is not active on this account."),
    ],
    truth=dict(sender="Vaayu Telecom Ltd", aliases=["Vaayu Telecom", "Vaayu"], addressee="Deepa Nair",
               action="pay", date="2027-01-02", amount=2416))

add(id="b-chal-01", type="traffic challan", skin="printed",
    org="Kanakpet Traffic Police", org_lines=["E-CHALLAN NOTICE UNDER THE MOTOR VEHICLES ACT",
                                              "TRAFFIC CONTROL ROOM, COLLECTORATE CIRCLE, KANAKPET 515 801"],
    title="NOTICE FOR PAYMENT OF COMPOUNDING FEE",
    refs=["CHALLAN NO : KNP-TR-2612-044718      DATE : 14/12/2026",
          "VEHICLE NO : [[p:XY 07 QK 4418]]          TYPE : TWO-WHEELER"],
    to=["Imran Qureshi", "H. No. 2-41, Masjid Lane", "Kanakpet 515 801"], to_label="REGISTERED OWNER",
    blocks=[
        ("table", ["OFFENCE", "PLACE / DATE / TIME", "FINE RS."],
         [["RIDING WITHOUT HELMET", "CLOCK TOWER JN, 13/12/2026 09:42", "1,000.00"],
          ["WRONG-SIDE RIDING", "CLOCK TOWER JN, 13/12/2026 09:42", "1,500.00"]]),
        ("box", "TOTAL FINE        : [[amount:RS. 2,500/-]]\nPAY ON OR BEFORE  : [[date:22/02/2027]]"),
        ("p", "IF NOT PAID BY THE ABOVE DATE THE CHALLAN WILL BE SENT TO THE VIRTUAL COURT ON 01/03/2027 AND THE FINE "
              "WILL THEN BE DECIDED BY THE COURT. UNPAID CHALLANS ALSO BLOCK THE SALE OR TRANSFER OF THE VEHICLE."),
        ("p", "PAY ONLINE ON THE E-CHALLAN PORTAL, BY UPI, OR AT THE TRAFFIC CONTROL ROOM COUNTER (10 AM TO 5 PM). "
              "PHOTOGRAPHS OF THE OFFENCE CAN BE SEEN ON THE PORTAL."),
        ("p", "IF YOU WERE NOT RIDING THE VEHICLE AT THE TIME, YOU MAY FILE AN OBJECTION ONLINE WITHIN 30 DAYS OF "
              "THIS NOTICE."),
        ("sign", ["TRAFFIC INSPECTOR (E-CHALLAN CELL)", "KANAKPET TRAFFIC POLICE"]),
    ],
    truth=dict(sender="Kanakpet Traffic Police", aliases=["Traffic Police, Kanakpet", "Traffic Police Kanakpet"],
               addressee="Imran Qureshi", action="pay", date="2027-02-22", amount=2500))

add(id="b-cc-01", type="credit card statement", skin="utility", emblem="A",
    org="Aakashganga Bank", org_lines=["Credit Cards Division · Card services 1800 555 0186 (toll-free)"],
    title="CREDIT CARD STATEMENT", title_right="Statement date: 20 DEC 2026",
    refs=["Card No.: [[p:XXXX XXXX XXXX 4417]]", "Card type: Aakash Classic",
          "Statement period: 21 NOV 2026 to 20 DEC 2026", "Credit limit: ₹ 60,000",
          "Available credit: ₹ 51,158", "Cash limit: ₹ 12,000"],
    to=["Priya Raghavan", "12, Lotus Apartments, 3rd Cross", "Madhuvan Nagar 226 990"],
    blocks=[
        ("table", ["Date", "Transaction", "Amount (₹)"],
         [["24 NOV", "Kirana Bazaar, Madhuvan Nagar", "2,318.00"], ["02 DEC", "Railway reservation, Kanakpet Jn", "1,465.00"],
          ["05 DEC", "Payment received, thank you", "6,214.00 (credit)"], ["09 DEC", "Fuel station, NH bypass", "2,000.00"],
          ["14 DEC", "Mobile recharge", "599.00"], ["18 DEC", "Saree Sadan, Main Market", "2,460.00"]]),
        ("table", ["Previous balance", "Payments", "Purchases", "Fees and interest"],
         [["6,214.00", "6,214.00", "8,842.00", "0.00"]]),
        ("box", "Total amount due: [[amount:₹ 8,842.00]]\nPayment due date: [[date:14 JAN 2027]]\n"
                "Minimum amount due: ₹ 450.00"),
        ("p", "Pay the total amount due by the payment due date to pay no interest. If you pay only the minimum amount "
              "due, the card stays active but interest at 3.6% a month is charged on the unpaid balance from the date "
              "of each purchase. A late payment fee of ₹ 500 applies if less than the minimum is received."),
        ("small", "Pay by net banking, UPI, at any Aakashganga Bank branch or through the card app."),
    ],
    truth=dict(sender="Aakashganga Bank", addressee="Priya Raghavan", action="pay", date="2027-01-14", amount=8842))

add(id="b-tl-01", type="trade licence renewal notice", skin="govt", emblem="म",
    org="Madhuvan Nagar Municipal Council",
    org_lines=["Health and Licensing Section, Nagar Bhavan, Madhuvan Nagar 226 990"],
    refs=["No. MNMC/HL/TL/2026/2291", "Date: 16.12.2026"], title="NOTICE FOR RENEWAL OF TRADE LICENCE FOR 2027",
    to=["Abdul Kareem", "Kareem Tailors and Uniforms", "Shop No. 18, Kapda Bazaar", "Madhuvan Nagar 226 990"],
    blocks=[
        ("p", "Trade Licence No. [[p:MN/TL/2019/00841]]. Trade: Tailoring and readymade garments. "
              "Licence valid up to 31.12.2026."),
        ("p", "Your trade licence expires on 31.12.2026. You are requested to renew it for the calendar year 2027 by "
              "paying the renewal fee shown below."),
        ("table", ["Head", "Amount (Rs.)"],
         [["Renewal fee (shop up to 25 sq. m.)", "1,200.00"], ["Solid waste user charge 2027", "600.00"],
          ["Signboard fee", "250.00"], ["Total", "2,050.00"]]),
        ("box", "Pay the renewal fee of [[amount:Rs. 2,050/-]] on or before [[date:31st January 2027]] without late fee."),
        ("p", "From 1st February 2027 a late fee of Rs. 100/- per month will be added. A shop whose licence is not "
              "renewed by 31st March 2027 is liable to be sealed under the municipal bye-laws."),
        ("p", "The fee can be paid online on the Council's portal or at the Nagar Bhavan cash counter. Keep the "
              "receipt at the shop and show it to the Sanitary Inspector when asked."),
        ("hi", "निर्धारित तिथि तक नवीनीकरण शुल्क जमा न करने पर विलंब शुल्क देय होगा।"),
        ("sign", ["Sd/-", "Licensing Officer", "Madhuvan Nagar Municipal Council"]),
    ],
    truth=dict(sender="Madhuvan Nagar Municipal Council", addressee="Abdul Kareem", action="pay", date="2027-01-31",
               amount=2050))

add(id="b-hostel-01", type="hostel dues notice", skin="letter",
    org="Vasundhara Kanya Mahavidyalaya", org_lines=["Girls' Hostel Office", "College Road, Champavati 452 777",
                                                     "Warden 0731 555 0192"],
    refs=["Ref: VKM/HST/2026-27/188", "Date: 22 December 2026"],
    title="Subject: Hostel and mess dues for the even semester (January to May 2027)",
    to=["Jyoti Prajapati", "B.Sc. II Year, Room No. 214", "Girls' Hostel"],
    blocks=[
        ("p", "Dear Student,"),
        ("p", "Hostel ID [[p:GH/2025/0214]]. The hostel reopens after the winter break on 4 January 2027. The dues for "
              "the even semester are given below."),
        ("table", ["Head", "Amount (₹)"],
         [["Room rent (5 months × ₹ 700)", "3,500.00"], ["Mess advance (5 months × ₹ 2,300)", "11,500.00"],
          ["Electricity and water", "750.00"], ["Mess dues of the odd semester (balance)", "1,180.00"]]),
        ("box", "Total to be paid: [[amount:₹ 16,930.00]]\nLast date: [[date:8 January 2027]]"),
        ("p", "After the last date a fine of ₹ 20 per day is charged. Students whose dues are not cleared by "
              "31 January 2027 will have to vacate the hostel, and their admit cards for the semester examinations "
              "will be withheld."),
        ("p", "Pay on the college fee portal, or by demand draft at the Hostel Office (11 a.m. to 3 p.m.). Cash is not "
              "accepted."),
        ("sign", ["Yours sincerely,", "Chief Warden", "Vasundhara Kanya Mahavidyalaya"]),
    ],
    truth=dict(sender="Vasundhara Kanya Mahavidyalaya", addressee="Jyoti Prajapati", action="pay", date="2027-01-08",
               amount=16930))

add(id="b-coop-01", type="cooperative society dues notice", skin="printed",
    org="Ekta Nagrik Sahakari Sakh Sanstha Maryadit",
    org_lines=["PANJIYAN KR. KTN/SAKH/0418 · BAZAR CHOWK, KETAKINAGAR 458 990"],
    title="SADASYA SUCHNA - SHARE RASHI EVAM KISHT BAKAYA",
    refs=["PATRA KR. : ENS/2026-27/317         DINANK : 19/12/2026",
          "SADASYA KR. : [[p:M-04418]]      RIN KHATA KR. : [[p:L/2025/0771]]"],
    to=["Manoj Baghel", "Gram Semalbardi, Kumhar Mohalla", "Tehsil Ketakinagar"], to_label="SADASYA",
    blocks=[
        ("p", "AADARNIYA SADASYA, SANSTHA KI AAMSABHA (12/10/2026) KE NIRNAY KE ANUSAR HAR SADASYA KI SHARE RASHI "
              "KAM SE KAM RS. 2,000 HONI CHAHIYE. AAPKI SHARE RASHI ABHI RS. 1,000 HAI."),
        ("table", ["VIVARAN", "RASHI RS."],
         [["SHARE RASHI (KAMI)", "1,000.00"], ["RIN KISHT NOV-2026 (BAKAYA)", "2,450.00"],
          ["RIN KISHT DEC-2026 (BAKAYA)", "2,450.00"], ["DAND BYAJ", "98.00"], ["KUL", "5,998.00"]]),
        ("p", "GRAM SEMALBARDI KE SADASYON KE LIYE VASOOLI SHIVIR NEECHE DIYE DIN AUR SAMAY PAR LAGEGA. RASHI SIRF "
              "SHIVIR MEIN SANSTHA KE CASHIER KO HI DEIN, KISI AGENT KO NAHIN. RASEED AVASHYA LEIN."),
        ("box", "SHIVIR DINANK : [[date:20/01/2027]]     SAMAY : [[time:11:00 BAJE]]\n"
                "STHAN         : [[place:PANCHAYAT BHAVAN, SEMALBARDI]]\n"
                "JAMA KARNE YOGYA RASHI : [[amount:Rs 5,998 only]]"),
        ("p", "SHIVIR MEIN BAKAYA JAMA NA HONE PAR 10/02/2027 KO VASOOLI KARYAVAHI SHURU HOGI AUR JAMANATDAR KO BHI "
              "SUCHNA DI JAYEGI."),
        ("p", "AAPKA PICHHLA BHUGTAN : RS 2,450 DINANK 07/10/2026."),
        ("sign", ["PRABANDHAK", "EKTA NAGRIK SAHAKARI SAKH SANSTHA MARYADIT"]),
    ],
    truth=dict(sender="Ekta Nagrik Sahakari Sakh Sanstha Maryadit", aliases=["Ekta Nagrik Sahakari Sakh Sanstha"],
               addressee="Manoj Baghel", action="pay", date="2027-01-20", time="11:00", place=["panchayat bhavan"],
               amount=5998))

# ================================================================ submit
add(id="b-kyc-01", type="bank PAN letter", skin="letter",
    org="Swarnadeep Bank", org_lines=["Tank Bund Road Branch", "Kanakpet 515 801", "Branch code 1180 · Tel. 08554 555 0117"],
    refs=["Ref: SDB/1180/PAN/2026/074", "Date: 17 December 2026"],
    title="Subject: PAN not available in your account - submit PAN or Form 60",
    to=["Rajesh Gowda", "No. 44, 1st Cross, Teachers' Layout", "Kanakpet 515 801"],
    blocks=[
        ("p", "Dear Customer,"),
        ("p", "Savings Account No. [[p:1180 1012 0044 7193]] and Fixed Deposit No. [[p:FD 1180 0091 2287]]. Your PAN "
              "(Permanent Account Number) is not on our records."),
        ("p", "Interest of ₹ 21,480.00 is payable on your fixed deposit at maturity on 31/03/2027. Without a PAN, tax "
              "(TDS) is deducted at 20% instead of 10%, that is ₹ 4,296.00 in place of ₹ 2,148.00."),
        ("p", "Please visit [[place:Tank Bund Road Branch, Kanakpet]] and submit a self-attested copy of your PAN card, "
              "or Form 60 if you do not have a PAN, along with your passbook, on or before [[date:28 February 2027]]."),
        ("p", "If the PAN or Form 60 is not received by that date, the higher rate of TDS will apply and cash deposits of "
              "₹ 50,000 or more in a day cannot be accepted in your account. No charges are payable for updating the PAN."),
        ("sign", ["Yours faithfully,", "Branch Manager", "Swarnadeep Bank, Tank Bund Road Branch"]),
    ],
    truth=dict(sender="Swarnadeep Bank", addressee="Rajesh Gowda", action="submit", date="2027-02-28",
               place=["tank bund road"]))

add(id="b-pen-01", type="pension notice", skin="govt", emblem="को",
    org="District Treasury Office, Champavati", org_hi="जिला कोषालय, चंपावती",
    org_lines=["पेंशन शाखा / Pension Section · कलेक्टोरेट परिसर, चंपावती"],
    refs=["क्रमांक / No. को/पें/2026/4471", "दिनांक / Date: 20.12.2026"],
    title="जीवन प्रमाण पत्र जमा करने हेतु सूचना / LIFE CERTIFICATE NOTICE",
    to=["Arvind Tiwari", "सेवानिवृत्त प्रधानाध्यापक, मकान नं. 9, शिवाजी वार्ड", "चंपावती 452 777"], to_label="प्रति,",
    blocks=[
        ("p", "पी.पी.ओ. क्रमांक / PPO No.: [[p:PPO/CHV/2014/01187]]\nमासिक पेंशन / Monthly pension: ₹ 31,450"),
        ("hi", "शासन के नियमानुसार प्रत्येक पेंशनभोगी को प्रति वर्ष जीवन प्रमाण पत्र देना अनिवार्य है। हमारे अभिलेख के "
               "अनुसार वर्ष 2026-27 का आपका जीवन प्रमाण पत्र अभी तक प्राप्त नहीं हुआ है।"),
        ("hi", "कृपया अपना जीवन प्रमाण पत्र [[date:31.01.2027]] तक जमा करें। जीवन प्रमाण पत्र उस बैंक शाखा में जहाँ आपकी "
               "पेंशन जमा होती है, या जिला कोषालय में, या आधार से ऑनलाइन (डिजिटल जीवन प्रमाण) — किसी भी तरीके से "
               "दिया जा सकता है।"),
        ("hi", "निर्धारित तिथि तक जीवन प्रमाण पत्र प्राप्त न होने पर फरवरी 2027 की पेंशन, जो 01.03.2027 को देय है, "
               "रोक दी जाएगी। जनवरी 2027 की पेंशन 01.02.2027 को सामान्य रूप से दी जाएगी।"),
        ("hi", "यदि आपने जीवन प्रमाण पत्र पहले ही जमा कर दिया है तो इस सूचना पर ध्यान न दें। इस कार्य के लिए कोई शुल्क "
               "नहीं है।"),
        ("sign", ["जिला कोषालय अधिकारी / District Treasury Officer", "चंपावती"]),
    ],
    truth=dict(sender="District Treasury Office, Champavati",
               aliases=["जिला कोषालय, चंपावती", "जिला कोषालय चंपावती", "District Treasury Office",
                        "District Treasury Officer, Champavati", "District Treasury, Champavati"],
               addressee="Arvind Tiwari", action="submit", date="2027-01-31"))

add(id="b-schol-01", type="scholarship notice", skin="printed",
    org="District Backward Classes Welfare Office, Kanakpet",
    org_lines=["OLD TALUK OFFICE BUILDING, KANAKPET 515 801", "SCHOLARSHIP SECTION"],
    title="NOTICE - SCHOLARSHIP NOT PAID: BANK ACCOUNT NOT SEEDED",
    refs=["NO : DBCWO/KNP/SCH/2026-27/0812        DATE : 23/12/2026"],
    to=["Rina Mondal", "B.COM II YEAR, GOVT. DEGREE COLLEGE", "KANAKPET 515 801"], to_label="TO",
    blocks=[
        ("p", "APPLICATION ID : [[p:PMS/KNP/2627/0044182]]    SCHEME : POST-MATRIC SCHOLARSHIP (BC)"),
        ("p", "YOUR SCHOLARSHIP OF RS. 12,500.00 FOR 2026-27 WAS SANCTIONED ON 28/11/2026. THE PAYMENT SENT ON "
              "05/12/2026 FAILED BECAUSE YOUR BANK ACCOUNT IS NOT LINKED (SEEDED) WITH YOUR AADHAAR."),
        ("list", ["GET YOUR AADHAAR LINKED TO YOUR BANK ACCOUNT AT YOUR OWN BANK BRANCH.",
                  "OBTAIN THE BANK'S LETTER OR A STAMPED PASSBOOK PAGE SHOWING 'AADHAAR SEEDED'.",
                  "SUBMIT A COPY OF IT WITH THIS NOTICE AT THE SCHOLARSHIP SECTION."]),
        ("box", "SUBMIT AT  : [[place:SCHOLARSHIP SECTION, ROOM 6, DBCW OFFICE]]\nLAST DATE  : [[date:15.01.27]]"),
        ("p", "IF THE PROOF IS NOT SUBMITTED BY THE LAST DATE, THE AMOUNT WILL BE RETURNED TO THE GOVERNMENT ACCOUNT "
              "ON 31/01/2027 AND CAN BE CLAIMED ONLY NEXT YEAR. NO FEE IS CHARGED. OFFICE HOURS 10.30 AM TO 5 PM."),
        ("sign", ["SCHOLARSHIP OFFICER", "DISTRICT BACKWARD CLASSES WELFARE OFFICE, KANAKPET"]),
    ],
    truth=dict(sender="District Backward Classes Welfare Office, Kanakpet",
               aliases=["District Backward Classes Welfare Office", "DBCW Office, Kanakpet", "DBCW Office"],
               addressee="Rina Mondal", action="submit", date="2027-01-15", place=["scholarship section"]))

add(id="b-ptax-02", type="property tax return notice", skin="govt", emblem="ह",
    org="Haripur Khurd Nagar Panchayat", org_lines=["Tax Branch, Panchayat Bhawan, Haripur Khurd 134 118"],
    refs=["No. HKNP/TAX/SAS/2026/0417", "Date: 22.12.2026"],
    title="NOTICE TO FILE SELF-ASSESSMENT RETURN OF PROPERTY TAX 2027-28",
    to=["Satish Verma", "House No. 118, Ward 3, Mandi Road", "Haripur Khurd 134 118"],
    blocks=[
        ("p", "Property ID [[p:HK/W03/0418]]. Under the self-assessment scheme every owner has to declare the details "
              "of the property in Form SA-1 every year."),
        ("kv", [("Plot area (as per our records)", "180 sq. yards"),
                ("Covered area", "1,450 sq. ft. (ground + first floor)"), ("Use", "Residential"),
                ("Tax paid for 2026-27", "₹ 3,860.00 on 18.06.2026")]),
        ("p", "You are required to fill Form SA-1 for the year 2027-28 and submit it, with a copy of your latest "
              "electricity bill and your identity proof, at [[place:the Tax Branch counter, Panchayat Bhawan]] on or "
              "before [[date:15/02/2027]]."),
        ("p", "Tax for 2027-28 will be worked out from your return and the demand will be sent to you in April 2027. "
              "Do not pay any tax with this return. A return filed after the last date attracts a fee of ₹ 500.00."),
        ("hi", "निर्धारित तिथि तक विवरणी जमा न करने पर आपकी संपत्ति का कर निर्धारण नगर पंचायत द्वारा स्वयं किया जाएगा।"),
        ("sign", ["Sd/-", "Tax Superintendent", "Haripur Khurd Nagar Panchayat"]),
    ],
    truth=dict(sender="Haripur Khurd Nagar Panchayat", aliases=["Nagar Panchayat Haripur Khurd"],
               addressee="Satish Verma", action="submit", date="2027-02-15", place=["tax branch"]))

add(id="b-gst-01", type="GST scrutiny notice", skin="govt", emblem="CT",
    org="Office of the Superintendent of Central Tax, Range IV, Ketakinagar",
    org_lines=["Ketakinagar Division · GST Bhawan, Station Road, Ketakinagar 458 990"],
    refs=["Reference No. KTN/R-IV/ASMT-10/2026/1182", "Date: 21.12.2026"],
    title="FORM GST ASMT-10: NOTICE OF DISCREPANCIES FOUND IN SCRUTINY OF RETURNS",
    to=["Sangeeta Mishra", "Proprietor, Mishra Stationery Mart", "Shop 6, Station Road, Ketakinagar 458 990"],
    blocks=[
        ("p", "GSTIN: [[p:23ZZZZZ9999Z1Z0]]. Tax period: April 2025 to March 2026 (FY 2025-26)."),
        ("p", "The returns filed by you for the above period have been scrutinised under Section 61 of the CGST Act, "
              "2017, and the following discrepancies have been noticed:"),
        ("table", ["Discrepancy", "Amount (₹)"],
         [["Input tax credit claimed in GSTR-3B in excess of GSTR-2B", "38,412.00"],
          ["Outward supply shown in GSTR-1 but not in GSTR-3B", "1,26,500.00"],
          ["Tax on the unreported supply (CGST + SGST @ 12%)", "15,180.00"]]),
        ("box", "You are requested to explain the above discrepancies and file your reply in Form GST ASMT-11 on the "
                "GST portal on or before [[date:27.01.2027]]."),
        ("p", "If you accept any discrepancy, you may pay the tax with interest through Form GST DRC-03 and mention the "
              "payment in your reply. If no satisfactory explanation is received by the above date, proceedings under "
              "Section 73 will be started without further notice."),
        ("p", "The reply is to be filed online only. You need not appear in person."),
        ("sign", ["Superintendent", "Central Tax, Range IV, Ketakinagar"]),
    ],
    truth=dict(sender="Office of the Superintendent of Central Tax, Range IV, Ketakinagar",
               aliases=["Superintendent of Central Tax, Range IV, Ketakinagar", "Central Tax, Range IV, Ketakinagar",
                        "Central Tax Range IV Ketakinagar", "Superintendent of Central Tax"],
               addressee="Sangeeta Mishra", action="submit", date="2027-01-27"))

add(id="b-ration-01", type="ration card e-KYC notice", skin="printed",
    org="Food and Civil Supplies Office, Champavati Block", org_hi="खाद्य एवं नागरिक आपूर्ति कार्यालय, विकासखंड चंपावती",
    org_lines=["खाद्य निरीक्षक कार्यालय, तहसील परिसर, चंपावती"],
    title="राशन कार्ड ई-केवाईसी सूचना",
    refs=["क्रमांक : खाद्य/चं/ईकेवाईसी/2026/0291        दिनांक : 24/12/2026"],
    to=["Shabnam Bano", "वार्ड 7, ईदगाह मोहल्ला", "चंपावती 452 777"], to_label="राशन कार्डधारी",
    blocks=[
        ("p", "राशन कार्ड क्रमांक : [[p:1104 8823 0917]]      श्रेणी : प्राथमिकता परिवार (PHH)"),
        ("hi", "आपके राशन कार्ड में दर्ज 5 सदस्यों में से 2 सदस्यों का ई-केवाईसी (आधार सत्यापन) अभी तक नहीं हुआ है।"),
        ("table", ["सदस्य", "आयु", "ई-केवाईसी"],
         [["सदस्य 1 (मुखिया)", "41", "पूर्ण"], ["सदस्य 2", "38", "पूर्ण"], ["सदस्य 3", "17", "शेष"],
          ["सदस्य 4", "12", "पूर्ण"], ["सदस्य 5", "68", "शेष"]]),
        ("hi", "शेष सदस्यों के आधार कार्ड की स्व-सत्यापित प्रति, राशन कार्ड की प्रति तथा भरा हुआ घोषणा पत्र नीचे दिए "
               "स्थान पर जमा करें।"),
        ("box", "जमा करने का स्थान : [[place:उचित मूल्य दुकान क्र. 14, घंटाघर चौक]]\nअंतिम तिथि        : [[date:10 फरवरी 2027]]"),
        ("hi", "निर्धारित तिथि तक दस्तावेज़ जमा न करने पर मार्च 2027 से इन सदस्यों का राशन (प्रति सदस्य 5 किलो अनाज) बंद "
               "कर दिया जाएगा। दस्तावेज़ जमा करने का कोई शुल्क नहीं है।"),
        ("p", "दुकान खुलने का समय : सुबह 8 से दोपहर 12 बजे (सोमवार अवकाश)"),
        ("sign", ["खाद्य निरीक्षक / Food Inspector", "विकासखंड चंपावती"]),
    ],
    truth=dict(sender="Food and Civil Supplies Office, Champavati Block",
               aliases=["खाद्य एवं नागरिक आपूर्ति कार्यालय, विकासखंड चंपावती", "खाद्य एवं नागरिक आपूर्ति कार्यालय",
                        "Food and Civil Supplies Office", "Food Inspector, Champavati"],
               addressee="Shabnam Bano", action="submit", date="2027-02-10", place=["14"]))

# ================================================================ go
add(id="b-admit-01", type="admit card", skin="card", emblem="R", photo=True,
    org="Rajya Gramin Sewa Chayan Mandal", org_lines=["Chayan Bhavan, Civil Lines, Ketakinagar 458 990"],
    title="E-ADMIT CARD - GRAM SEWAK EXAMINATION 2026",
    blocks=[
        ("kv", [("Roll No.", "70412286"), ("Application No.", "[[p:GS26/118204477]]"),
                ("Candidate's Name", "[[addressee:Ganesh Murthy]]"), ("Gender / Category", "Male / OBC"),
                ("Exam Date", "[[date:07-02-2027]] (Sunday)"), ("Shift", "II (Afternoon)"),
                ("Reporting / Entry Time", "[[time:12:30 PM]]"), ("Gate Closes", "01:30 PM"),
                ("Exam Time", "02:00 PM to 04:00 PM"),
                ("Exam Centre", "[[place:Ketakinagar Polytechnic College, Lab Block 2, Bypass Road, Ketakinagar]]")]),
        ("box", "Biometric attendance and photo capture begin at the reporting time. Candidates arriving after the "
                "gate closes will not be let in."),
        ("list", ["Bring a printout of this e-admit card and one original photo ID (voter ID, PAN, passport or "
                  "driving licence).",
                  "Examination fee of ₹ 600 was received on 14/11/2026. No fee is payable at the centre.",
                  "The exam city slip issued on 10/01/2027 was for information only; this admit card is needed for entry.",
                  "Mobile phones, smart watches, bags and calculators are not allowed."]),
        ("sign", ["Exam Controller", "Rajya Gramin Sewa Chayan Mandal"]),
    ],
    truth=dict(sender="Rajya Gramin Sewa Chayan Mandal", addressee="Ganesh Murthy", action="go", date="2027-02-07",
               time="12:30", place=["polytechnic", "lab block 2"]))

add(id="b-appt-01", type="hospital admission slip", skin="receipt",
    org="Shubhankar Surgical Hospital", org_lines=["Station Road, Haripur Khurd 134 118", "ADMISSION DESK 0171 555 0133"],
    title="ADMISSION ADVICE",
    refs=["UHID: [[p:SSH-26-07741]]", "Patient: [[addressee:Geeta Rani]]   Age/Sex: [[p:63 / F]]",
          "Procedure: [[p:Right knee replacement]]", "Surgeon: [[p:Dr. P. Sethi]]"],
    blocks=[
        ("box", "REPORT FOR ADMISSION ON : [[date:11/01/2027]] (Monday)\nREPORTING TIME          : [[time:07:30 AM]]\n"
                "REPORT AT : [[place:ADMISSION DESK, GROUND FLOOR, BLOCK A]]"),
        ("p", "Nothing to eat or drink after 10 PM on 10/01/2027.\nBring all reports, X-rays and current medicines."),
        ("table", ["PACKAGE", "Rs."],
         [["Knee replacement package, general ward", "1,45,000.00"], ["Advance paid 18/12/2026 (Rcpt 8812)", "-50,000.00"],
          ["Balance, payable at discharge", "95,000.00"]]),
        ("p", "Surgery is planned for 12/01/2027. Expected stay 5 days. The balance is paid at the billing counter on "
              "the day of discharge, after insurance approval if any."),
        ("small", "If you cannot come on this date, call the admission desk at least 2 days before so that the bed can "
                  "be given to another patient."),
    ],
    truth=dict(sender="Shubhankar Surgical Hospital", addressee="Geeta Rani", action="go", date="2027-01-11",
               time="07:30", place=["admission desk"]))

add(id="b-dv-01", type="document verification letter", skin="letter",
    org="Zila Panchayat Kanakpet", org_lines=["Establishment Section", "Collectorate Campus, Kanakpet 515 801"],
    refs=["No. ZPK/EST/DV/2026/0441", "Date: 23 December 2026"],
    title="Subject: Call letter for document verification - Data Entry Operator (contract)",
    to=["Farida Khatun", "Flat 6, Noor Manzil, Station Road", "Kanakpet 515 801"],
    blocks=[
        ("p", "Dear Candidate,"),
        ("p", "With reference to your application no. [[p:ZPK/DEO/2026/1187]] and the skill test held on "
              "6 December 2026, you have been provisionally shortlisted for the post of Data Entry Operator on contract "
              "(consolidated pay ₹ 18,500 per month)."),
        ("p", "You are asked to appear in person for verification of documents on [[date:19 January 2027]] at "
              "[[time:10:30 AM]] in [[place:the Meeting Hall, First Floor, Zila Panchayat Office, Collectorate Campus]]."),
        ("list", ["Original certificates of age, education and caste (if claimed), with one set of self-attested copies",
                  "Two passport-size photographs",
                  "Receipt of the application fee of ₹ 500 paid online on 12/11/2026",
                  "This call letter"]),
        ("p", "No travelling allowance will be paid. A candidate who does not appear on the date fixed loses the claim "
              "to the post, and the next candidate on the merit list will be called on 27 January 2027."),
        ("sign", ["Yours faithfully,", "Chief Executive Officer", "Zila Panchayat Kanakpet"]),
    ],
    truth=dict(sender="Zila Panchayat Kanakpet", aliases=["Zila Panchayat, Kanakpet"], addressee="Farida Khatun",
               action="go", date="2027-01-19", time="10:30", place=["meeting hall", "zila panchayat"]))

add(id="b-court-01", type="consumer commission hearing notice", skin="govt", emblem="C", hide={"time": "worn"},
    org="District Consumer Disputes Redressal Commission, Champavati",
    org_lines=["Collectorate Annexe, Ground Floor, Champavati 452 777"],
    refs=["Consumer Complaint No. CC/118/2026", "Date: 18.12.2026"], title="NOTICE OF HEARING",
    to=["Hemant Joshi", "C-41, Saket Nagar", "Champavati 452 777"],
    blocks=[
        ("p", "In the matter of: Hemant Joshi (Complainant) versus Neelam Electronics and Appliances and another "
              "(Opposite Parties)."),
        ("p", "Whereas the above complaint about a defective refrigerator, claiming a refund of ₹ 48,500 and "
              "compensation of ₹ 10,000, has been admitted by this Commission, you are informed that the matter is "
              "listed for hearing as below:"),
        ("box", "Date of hearing: [[date:02.02.2027]]\nTime: [[time:11:30 AM]]\n"
                "Place: [[place:Court Hall, District Consumer Commission, Collectorate Annexe]]"),
        ("p", "You are required to appear in person or through an authorised representative, with the original bill, "
              "the warranty card and all letters exchanged with the opposite parties."),
        ("p", "If you do not appear on the date of hearing, the complaint may be dismissed for default. The previous "
              "date, 05.01.2027, was adjourned at the request of the opposite parties."),
        ("hi", "नियत तिथि पर उपस्थित न होने पर परिवाद अनुपस्थिति में खारिज किया जा सकता है।"),
        ("sign", ["By order", "Registrar", "District Consumer Disputes Redressal Commission, Champavati"]),
    ],
    truth=dict(sender="District Consumer Disputes Redressal Commission, Champavati",
               aliases=["District Consumer Disputes Redressal Commission", "District Consumer Commission, Champavati",
                        "District Consumer Commission"],
               addressee="Hemant Joshi", action="go", date="2027-02-02", time="11:30", place=["court hall"]))

add(id="b-pv-01", type="police verification appointment", skin="card", emblem="P",
    org="Office of the Superintendent of Police, Ketakinagar",
    org_lines=["Passport Verification Cell (District Special Branch), Police Lines, Ketakinagar 458 990"],
    title="APPOINTMENT SLIP - POLICE VERIFICATION FOR PASSPORT",
    blocks=[
        ("kv", [("File No.", "[[p:KT1077411289026]]"), ("Applicant", "[[addressee:Nirmala Hansda]]"),
                ("Application type", "Fresh passport, normal"), ("Applied on", "09/12/2026"),
                ("Verification date", "[[date:06-01-2027]] (Wednesday)"), ("Report at", "[[time:3:00 PM]]"),
                ("Venue", "[[place:Verification Room, Police Station Kotwali, Ketakinagar]]"),
                ("Verifying officer", "[[p:SI R. K. Tomar]]")]),
        ("box", "The applicant must come in person. Home verification is not done for this police station area."),
        ("list", ["Bring originals and one self-attested copy of: proof of address for the last 12 months, proof of "
                  "date of birth, and this slip.",
                  "Two people from your locality who know you may be asked to sign as references.",
                  "There is no fee for police verification. Do not pay anyone. Complaints: [[p:0742 555 0100]]."]),
        ("p", "If you miss this appointment, the report will be sent as 'applicant not available' on 20-01-2027 and the "
              "passport office may put your application on hold."),
        ("sign", ["In-charge, Passport Verification Cell", "District Special Branch, Ketakinagar"]),
    ],
    truth=dict(sender="Office of the Superintendent of Police, Ketakinagar",
               aliases=["Superintendent of Police, Ketakinagar", "Passport Verification Cell, Ketakinagar",
                        "Passport Verification Cell", "District Special Branch, Ketakinagar"],
               addressee="Nirmala Hansda", action="go", date="2027-01-06", time="15:00", place=["kotwali"]))

add(id="b-vacc-01", type="vaccination camp slip", skin="card", emblem="+",
    org="Prathmik Swasthya Kendra Kusumkhedi", org_lines=["Vikaskhand Champavati · Swasthya Vibhag"],
    title="TEEKAKARAN AVAM SWASTHYA SHIVIR - PARCHI",
    blocks=[
        ("kv", [("Mata ka naam", "[[addressee:Asha Kumari Sahu]]"), ("Bachche ki umra", "9 maah"),
                ("MCP card kr.", "[[p:MCP/KSK/2026/0418]]"), ("Teeka", "Khasra-Rubella (MR-1), Vitamin A pehli khurak"),
                ("Shivir ki tareekh", "[[date:29/12/2026]] (Mangalvar)"),
                ("Pahunchne ka samay", "[[time:subah 9:30 baje]]"),
                ("Sthan", "[[place:Anganwadi Kendra No. 3, Kusumkhedi]]")]),
        ("box", "Teekakaran muft hai. Koi shulk nahin dena hai."),
        ("list", ["MCP card (Mamta card) saath laayein.", "Bachche ko halka khana khila kar laayein.",
                  "Teeke ke baad 30 minute kendra par rukna zaroori hai.",
                  "Agla teeka (DPT booster) 16 maah ki umra par lagega."]),
        ("p", "Agar is din na aa sakein to agla shivir 12/01/2027 ko lagega. Jaankari ke liye ASHA karyakarta se "
              "sampark karein: [[p:55320 88147]]."),
        ("sign", ["ANM / Swasthya Karyakarta", "Prathmik Swasthya Kendra Kusumkhedi"]),
    ],
    truth=dict(sender="Prathmik Swasthya Kendra Kusumkhedi",
               aliases=["Primary Health Centre Kusumkhedi", "PHC Kusumkhedi", "Prathmik Swasthya Kendra, Kusumkhedi"],
               addressee="Asha Kumari Sahu", action="go", date="2026-12-29", time="09:30",
               place=["anganwadi", "kusumkhedi"]))

# ================================================================ collect
add(id="b-post-01", type="post office intimation", skin="card", emblem="HPO",
    org="Kanakpet Head Post Office", org_lines=["PIN 515 801 · Delivery Branch, Counter Hall"],
    title="INTIMATION: FOREIGN PARCEL HELD FOR CUSTOMS DUTY",
    blocks=[
        ("kv", [("Addressee", "[[addressee:Dolly Fernandes]]"), ("Address", "[[p:D-9, Bethany Colony, Kanakpet 515 801]]"),
                ("Article No.", "[[p:CP 441 820 937 XY]]"), ("From", "Dubai, United Arab Emirates"),
                ("Contents (as declared)", "Clothes and dry fruits, gift"), ("Declared value", "AED 600 (₹ 13,560)"),
                ("Customs assessment date", "21/12/2026")]),
        ("box", "CUSTOMS DUTY TO BE PAID AT DELIVERY: [[amount:Rs. 1,764/-]]\n"
                "COLLECT FROM: [[place:Counter 7 (Foreign Post), Kanakpet Head Post Office]]\n"
                "COLLECT BY: [[date:02.01.2027]]"),
        ("p", "Delivery was attempted on 22/12/2026 and 23/12/2026; the addressee was not at home."),
        ("p", "Bring this intimation and a photo identity proof. Duty is payable in cash or by UPI at the counter. "
              "Parcels not collected by the date above are returned to the sender on 04.01.2027."),
        ("sign", ["Postmaster", "Kanakpet Head Post Office"]),
    ],
    truth=dict(sender="Kanakpet Head Post Office", aliases=["Head Post Office, Kanakpet", "Kanakpet Post Office"],
               addressee="Dolly Fernandes", action="collect", date="2027-01-02", place=["counter 7"], amount=1764))

add(id="b-opt-01", type="spectacles delivery slip", skin="receipt",
    org="Netraprabha Eye Care and Opticals", org_lines=["1st Floor, Gupta Complex, Main Bazaar, Madhuvan Nagar",
                                                        "Ph. 0522 555 0161"],
    title="ORDER RECEIPT / DELIVERY SLIP",
    refs=["Order No: NP/OPT/2612/0337   Date: 19-12-2026", "Customer: [[addressee:Parveen Akhtar]]",
          "Mobile: [[p:55190 44721]]"],
    blocks=[
        ("table", ["Item", "Rs."],
         [["Frame (metal, full rim)", "1,450.00"], ["Progressive lenses, anti-glare (pair)", "3,800.00"],
          ["Eye test", "0.00"], ["Total", "5,250.00"], ["Advance paid 19-12-2026", "-2,000.00"]]),
        ("p", "Lens power: [[p:R -1.75 / L -2.00, Add +2.00]]"),
        ("box", "READY FOR DELIVERY ON : [[date:30-12-2026]]\nCOLLECT AT : [[place:OPTICAL COUNTER, 1ST FLOOR, GUPTA COMPLEX]]\n"
                "BALANCE PAYABLE AT DELIVERY : [[amount:Rs 3,250 only]]"),
        ("p", "Please bring this slip. Shop hours 10:30 AM to 8:30 PM, Tuesday closed."),
        ("small", "Orders not collected within 3 months are not our responsibility. Lenses once fitted cannot be "
                  "exchanged."),
        ("sign", ["For Netraprabha Opticals"]),
    ],
    truth=dict(sender="Netraprabha Eye Care and Opticals", aliases=["Netraprabha Eye Care", "Netraprabha Opticals",
                                                                     "Netraprabha"],
               addressee="Parveen Akhtar", action="collect", date="2026-12-30", place=["gupta complex"], amount=3250))

add(id="b-cour-01", type="courier pickup notice", skin="receipt",
    org="DakRath Express Logistics", org_lines=["Pickup Point Partner Network", "Madhuvan Nagar Zone"],
    title="YOUR PARCEL IS AT A PICKUP POINT",
    refs=["Shipment ID: [[p:DRX 2207 4418 1093]]", "To: [[addressee:Harish Bhatt]]",
          "Arrived at pickup point: 24-12-2026 11:05"],
    blocks=[
        ("p", "Delivery to your door failed on 23-12-2026: address not found (house number missing)."),
        ("box", "COLLECT FROM : [[place:SHREE BALAJI KIRANA, SHOP 3, SECTOR 5 MARKET]]\nLAST DATE    : [[date:03 Jan 2027]]\n"
                "PAYMENT      : PREPAID - NOTHING TO PAY"),
        ("p", "Show the 4-digit pickup code sent by SMS to your registered mobile, and a photo ID. Pickup point open "
              "8 AM to 9 PM."),
        ("p", "Parcels not collected by the last date go back to the seller on 04 Jan 2027, and the refund of "
              "Rs. 2,349.00 is made to the original payment method within 7 days."),
        ("small", "Seller: Rangoli Handloom Store. Weight 1.1 kg. Cash on delivery: No."),
        ("sign", ["DakRath Express Logistics"]),
    ],
    truth=dict(sender="DakRath Express Logistics", aliases=["DakRath Express", "DakRath"], addressee="Harish Bhatt",
               action="collect", date="2027-01-03", place=["balaji kirana"]))

# ================================================================ nothing to do
add(id="b-gas-01", type="piped gas bill", skin="utility", emblem="G",
    org="Tejomaya City Gas Ltd",
    org_lines=["Piped Natural Gas · Customer Zone 2, Madhuvan Nagar · Gas leak emergency 1800 555 0106"],
    title="PNG BILL CUM PAYMENT STATEMENT", title_right="Bill period: 01/10/2026 - 30/11/2026",
    refs=["BP No.: [[p:5100 4471 2280]]", "Bill No.: TCG/D/2612/0098813", "Bill Date: 05/12/2026",
          "Statement printed: 22/12/2026", "Meter No.: [[p:GM-77104]]", "Security deposit held: ₹ 6,000.00"],
    to=["Usha Kiran Das", "Flat 402, Tower B, Kesar Residency", "Madhuvan Nagar 226 990"],
    blocks=[
        ("table", ["Meter reading", "Previous (30/09/2026)", "Present (30/11/2026)", "Consumption (SCM)"],
         [["Actual", "1,118.42", "1,151.06", "32.64"]]),
        ("table", ["Charges", "Amount (₹)"],
         [["Gas charges (32.64 SCM × ₹ 49.50)", "1,615.68"], ["Fixed charges", "60.00"], ["VAT @ 5%", "83.78"],
          ["Rounding", "0.54"], ["Bill amount", "1,760.00"]]),
        ("box", "Bill amount: ₹ 1,760.00\nDue date: 26/12/2026\n"
                "Payment received on 17/12/2026 (UPI): ₹ 1,760.00\n"
                "Balance payable: ₹ 0.00 - PAID IN FULL, THANK YOU"),
        ("p", "The next meter reading will be taken between 25/01/2027 and 31/01/2027. If nobody is at home, the "
              "reading will be estimated."),
        ("small", "This statement is for your records. No payment is due on this bill."),
    ],
    truth=dict(sender="Tejomaya City Gas Ltd", aliases=["Tejomaya City Gas", "Tejomaya"], addressee="Usha Kiran Das",
               action="none"))

add(id="b-itr-01", type="income tax intimation", skin="letter",
    org="Income Tax Office, Ward 2(1), Ketakinagar", org_lines=["Aaykar Bhawan, Civil Lines", "Ketakinagar 458 990"],
    refs=["Ref: ITO/W2(1)/KTN/143(1)/2026-27/5518", "Date: 16 December 2026"],
    title="Subject: Intimation under Section 143(1) for Assessment Year 2026-27",
    to=["Jagdish Prasad Nema", "17, Shanti Vihar, Bairagarh Road", "Ketakinagar 458 990"],
    blocks=[
        ("p", "PAN: [[p:ZZZZZ9999Z]]. Status: Individual. Return filed on 28/07/2026, acknowledgement no. "
              "[[p:118204477150726]]."),
        ("p", "Your return of income for the assessment year 2026-27 has been processed. The figures as per your "
              "return and as processed are given below."),
        ("table", ["Particulars", "As per return (₹)", "As processed (₹)"],
         [["Gross total income", "7,84,300", "7,84,300"], ["Deductions (Chapter VI-A)", "1,50,000", "1,50,000"],
          ["Total income", "6,34,300", "6,34,300"], ["Tax payable including cess", "18,894", "18,894"],
          ["TDS and advance tax paid", "23,104", "23,104"], ["Refund due", "4,210", "4,210"]]),
        ("box", "Net amount refundable: ₹ 4,210, with interest under Section 244A of ₹ 126. No demand is payable."),
        ("p", "The refund of ₹ 4,336 will be credited to your pre-validated bank account ending [[p:2287]] within "
              "30 days. You do not need to reply to this intimation or visit this office."),
        ("p", "If you disagree with the computation you may file a rectification request online; otherwise no action "
              "is required from you."),
        ("sign", ["Income Tax Officer", "Ward 2(1), Ketakinagar"]),
    ],
    truth=dict(sender="Income Tax Office, Ward 2(1), Ketakinagar",
               aliases=["Income Tax Office", "Income Tax Officer, Ward 2(1), Ketakinagar", "Income Tax Department",
                        "Income Tax Officer"],
               addressee="Jagdish Prasad Nema", action="none"))

add(id="b-fee-02", type="school fee receipt", skin="receipt",
    org="Prerna Bal Vikas Higher Secondary School", org_lines=["Kusumkhedi Road, Champavati 452 777", "FEES COUNTER"],
    title="FEE RECEIPT",
    refs=["Receipt No: PBV/26-27/2214   Date: 23-12-2026", "Received from: [[addressee:Kishore Lal Rathore]]",
          "Student: [[p:Kunal Rathore]], Class VIII-B", "Adm No: [[p:PBV/2020/0391]]"],
    blocks=[
        ("table", ["Fee head", "Rs."],
         [["Tuition fee Jan-Mar 2027", "5,400.00"], ["Computer fee", "450.00"], ["Annual function", "300.00"],
          ["Late fine", "0.00"], ["Total", "6,150.00"]]),
        ("box", "AMOUNT RECEIVED   Rs. 6,150/-\nMODE              CASH\nBALANCE DUE       NIL"),
        ("p", "Rupees six thousand one hundred fifty only received towards the fee for the quarter January to March "
              "2027, due by 10-01-2027."),
        ("small", "Fee once paid is not refundable. Keep this receipt safe; it may be asked for before the annual "
                  "examination."),
        ("sign", ["Cashier"]),
    ],
    truth=dict(sender="Prerna Bal Vikas Higher Secondary School", aliases=["Prerna Bal Vikas"],
               addressee="Kishore Lal Rathore", action="none"))

add(id="b-loan-02", type="loan closure letter", skin="letter",
    org="Champak Finance and Leasing Ltd", org_lines=["Two-Wheeler Loans", "Opp. Bus Stand, Haripur Khurd 134 118",
                                                      "Care: 0171 555 0172"],
    refs=["Ref: CFL/HK/NOC/2026/1093", "Date: 21 December 2026"],
    title="Subject: Loan closure and No Objection Certificate - two-wheeler loan",
    to=["Vinod Kumar Saxena", "Ward 9, Purani Mandi", "Haripur Khurd 134 118"],
    blocks=[
        ("p", "Dear Customer,"),
        ("p", "Loan Account No. [[p:TW/HK/2023/04418]]. Vehicle No. [[p:XY 21 BK 7731]]. We are pleased to confirm that "
              "your two-wheeler loan of ₹ 68,000.00 taken on 15/01/2024 has been repaid in full."),
        ("table", ["Particulars", "Amount (₹)"],
         [["EMIs paid (36 × ₹ 2,310.00)", "83,160.00"], ["Last EMI received on 15/12/2026", "2,310.00"],
          ["Foreclosure charges", "0.00"], ["Outstanding balance", "0.00"]]),
        ("box", "Loan status: CLOSED. Amount outstanding: NIL."),
        ("p", "We have sent the No Objection Certificate and Form 35 directly to the Regional Transport Office "
              "electronically. The hypothecation will be removed from your vehicle's registration certificate within "
              "30 days. You need not do anything."),
        ("p", "The undated cheques you gave us at the time of the loan have been cancelled. Thank you for choosing us."),
        ("sign", ["Yours faithfully,", "Branch Manager", "Champak Finance and Leasing Ltd, Haripur Khurd"]),
    ],
    truth=dict(sender="Champak Finance and Leasing Ltd", aliases=["Champak Finance and Leasing", "Champak Finance"],
               addressee="Vinod Kumar Saxena", action="none"))
