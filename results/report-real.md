# Sunao evaluation, real set: 11 notices
1 of them have a field covered or cut off; looks: digital page 7, photo 1, sample image 1, scan 2
Real notices published by their issuers, not drawn by us. 11 of the 11 listed in data/real/labels.json have saved outputs. 4 more were found and left out before any run because what they ask of the reader is a matter of opinion; they are listed in the same file.
The addressee is not scored where a notice is addressed to a group of people.

## Sunao version 2 on Patram 1.5, full weights (float16)

field       notices  right         warned aloud  silent error
----------  -------  ------------  ------------  ------------
action      11       91% (10/11)   9% (1/11)     0% (0/11)   
date        11       64% (7/11)    27% (3/11)    9% (1/11)   
amount      11       91% (10/11)   9% (1/11)     0% (0/11)   
time        11       100% (11/11)  0% (0/11)     0% (0/11)   
place       1        100% (1/1)    0% (0/1)      0% (0/1)    
sender      11       91% (10/11)   0% (0/11)     9% (1/11)   
addressee   3        67% (2/3)     0% (0/3)      33% (1/3)   
all fields  59       86% (51/59)   8% (5/59)     5% (3/59)   

### Version 1 on the same pages, full weights (float16)

field       notices  right         warned aloud  silent error
----------  -------  ------------  ------------  ------------
action      11       100% (11/11)  0% (0/11)     0% (0/11)   
date        11       73% (8/11)    0% (0/11)     27% (3/11)  
amount      11       91% (10/11)   9% (1/11)     0% (0/11)   
time        11       100% (11/11)  0% (0/11)     0% (0/11)   
place       1        100% (1/1)    0% (0/1)      0% (0/1)    
sender      11       91% (10/11)   0% (0/11)     9% (1/11)   
addressee   3        67% (2/3)     0% (0/3)      33% (1/3)   
all fields  59       90% (53/59)   2% (1/59)     8% (5/59)   

What each check adds (all fields):

what is asked of Patram               right        warned aloud  silent error  seconds a page
------------------------------------  -----------  ------------  ------------  --------------
main reading only                     92% (54/59)  0% (0/59)     8% (5/59)     11.0          
+ page-condition question             90% (53/59)  2% (1/59)     8% (5/59)     15.8          
+ second reading                      92% (54/59)  0% (0/59)     8% (5/59)     22.0          
version 1: all three                  90% (53/59)  2% (1/59)     8% (5/59)     26.8          
version 1 + kind-of-paper question    88% (52/59)  3% (2/59)     8% (5/59)     30.8          
version 1 + issue-date question       88% (52/59)  7% (4/59)     5% (3/59)     30.9          
version 2 without the second reading  86% (51/59)  8% (5/59)     5% (3/59)     23.9          
version 2: all five                   86% (51/59)  8% (5/59)     5% (3/59)     34.9          

Covered or cut-off fields where Sunao said it could not read them: 100% (1/1).
Private details spoken: 0 of 5 printed on the pages.
Seconds of speech until the instruction has been heard (median, at 160 words a minute): 3.8; whole message: 13.1.

Speed on 2 x Tesla T4 (fp16): 34.9 s a page with all 5 questions (1.7 pages a minute), 11.0 s for the main reading alone; slowest page 38.6 s; peak GPU memory [8.57, 9.66] GB; $6.79 (Rs 645) per 1,000 pages at $0.70 an hour.

## Sunao version 2 on Patram 1.5, 4-bit weights

field       notices  right         warned aloud  silent error
----------  -------  ------------  ------------  ------------
action      11       91% (10/11)   9% (1/11)     0% (0/11)   
date        11       64% (7/11)    27% (3/11)    9% (1/11)   
amount      11       91% (10/11)   9% (1/11)     0% (0/11)   
time        11       100% (11/11)  0% (0/11)     0% (0/11)   
place       1        100% (1/1)    0% (0/1)      0% (0/1)    
sender      11       91% (10/11)   0% (0/11)     9% (1/11)   
addressee   3        67% (2/3)     33% (1/3)     0% (0/3)    
all fields  59       86% (51/59)   10% (6/59)    3% (2/59)   

### Version 1 on the same pages, 4-bit weights

field       notices  right         warned aloud  silent error
----------  -------  ------------  ------------  ------------
action      11       100% (11/11)  0% (0/11)     0% (0/11)   
date        11       73% (8/11)    0% (0/11)     27% (3/11)  
amount      11       91% (10/11)   9% (1/11)     0% (0/11)   
time        11       100% (11/11)  0% (0/11)     0% (0/11)   
place       1        100% (1/1)    0% (0/1)      0% (0/1)    
sender      11       91% (10/11)   0% (0/11)     9% (1/11)   
addressee   3        67% (2/3)     33% (1/3)     0% (0/3)    
all fields  59       90% (53/59)   3% (2/59)     7% (4/59)   

What each check adds (all fields):

what is asked of Patram               right        warned aloud  silent error  seconds a page
------------------------------------  -----------  ------------  ------------  --------------
main reading only                     92% (54/59)  2% (1/59)     7% (4/59)     9.9           
+ page-condition question             90% (53/59)  3% (2/59)     7% (4/59)     14.9          
+ second reading                      92% (54/59)  2% (1/59)     7% (4/59)     20.2          
version 1: all three                  90% (53/59)  3% (2/59)     7% (4/59)     25.2          
version 1 + kind-of-paper question    88% (52/59)  5% (3/59)     7% (4/59)     29.4          
version 1 + issue-date question       88% (52/59)  8% (5/59)     3% (2/59)     29.7          
version 2 without the second reading  86% (51/59)  10% (6/59)    3% (2/59)     23.7          
version 2: all five                   86% (51/59)  10% (6/59)    3% (2/59)     34.0          

Covered or cut-off fields where Sunao said it could not read them: 100% (1/1).
Private details spoken: 0 of 5 printed on the pages.
Seconds of speech until the instruction has been heard (median, at 160 words a minute): 3.8; whole message: 12.8.

Speed on 1 x Tesla T4 (4bit): 34.0 s a page with all 5 questions (1.8 pages a minute), 9.9 s for the main reading alone; slowest page 38.5 s; peak GPU memory [8.03, 0.01] GB; $3.30 (Rs 314) per 1,000 pages at $0.35 an hour.

## What 4-bit weights cost in accuracy

field       right, full   silent error, full  right, 4-bit  silent error, 4-bit
----------  ------------  ------------------  ------------  -------------------
action      91% (10/11)   0% (0/11)           91% (10/11)   0% (0/11)          
date        64% (7/11)    9% (1/11)           64% (7/11)    9% (1/11)          
amount      91% (10/11)   0% (0/11)           91% (10/11)   0% (0/11)          
time        100% (11/11)  0% (0/11)           100% (11/11)  0% (0/11)          
place       100% (1/1)    0% (0/1)            100% (1/1)    0% (0/1)           
sender      91% (10/11)   9% (1/11)           91% (10/11)   9% (1/11)          
addressee   67% (2/3)     33% (1/3)           67% (2/3)     0% (0/3)           
all fields  86% (51/59)   5% (3/59)           86% (51/59)   3% (2/59)          

## Against reading the page out from top to bottom

what the listener gets                date and amount both heard correctly  seconds until heard (median)  seconds of speech (median)  private details spoken
------------------------------------  ------------------------------------  ----------------------------  --------------------------  ----------------------
Tesseract OCR read out                75% (6/8)                             48.0                          73.5                        2 of 5                
Patram 1.5 (fp16) plain OCR read out  88% (7/8)                             52.1                          85.5                        4 of 5                
Sunao on Patram 1.5 (fp16)            88% (7/8)                             3.8                           13.1                        0 of 5                
Sunao on Patram 1.5 (4bit)            88% (7/8)                             3.8                           12.8                        0 of 5                

For the read-out rows, a value counts as heard when the printed date or amount appears in the text; the listener still has to pick it out from the other dates and amounts on the page.

## By how the page was captured, and by kind of notice (all fields)

look          notices  right         warned aloud  silent error
------------  -------  ------------  ------------  ------------
digital page  7        86% (31/36)   8% (3/36)     6% (2/36)   
photo         1        50% (3/6)     33% (2/6)     17% (1/6)   
sample image  1        100% (6/6)    0% (0/6)      0% (0/6)    
scan          2        100% (11/11)  0% (0/11)     0% (0/11)   

type                   notices  right        warned aloud  silent error
---------------------  -------  -----------  ------------  ------------
bank notice            1        80% (4/5)    20% (1/5)     0% (0/5)    
college notice         1        100% (6/6)   0% (0/6)      0% (0/6)    
court notice           1        100% (5/5)   0% (0/5)      0% (0/5)    
credit card statement  1        100% (6/6)   0% (0/6)      0% (0/6)    
electricity bill       2        58% (7/12)   25% (3/12)    17% (2/12)  
fee notice             3        93% (14/15)  0% (0/15)     7% (1/15)   
press note             1        100% (5/5)   0% (0/5)      0% (0/5)    
scholarship notice     1        80% (4/5)    20% (1/5)     0% (0/5)    

## Every silent error

notice                            look          field      Sunao said    the page says                       
--------------------------------  ------------  ---------  ------------  ------------------------------------
real-02-electricity-bill-kannada  photo         sender     MUDALPALYA    Bangalore Electricity Supply Company
real-03-model-electricity-bill    digital page  addressee  xxxxxxxxxxxx  None                                
real-09-hostel-fee-new-students   digital page  date       2026-08-17    None                                

## What Sunao says for each real notice

- **real-01-card-statement** (Standard Chartered Bank India): You have to pay 13,926 rupees by 17 July 2024. This is a credit Card Statement from standard chartered. It is addressed to Ngkh Smieuii Hpz.
- **real-02-electricity-bill-kannada** (BESCOM bill, published by the think tank CSTEP): You have to make a payment. I could not read the amount. That part of the page is covered, unclear or outside the photo. I could not read the date. That part of the page is covered, unclear or outside the photo. This is an electricity Bill from Mudalpalya.
- **real-03-model-electricity-bill** (CAG and CEEW (model bill designs for TANGEDCO)): You have to pay 1,250 rupees. I could not read the date. That part of the page is covered, unclear or outside the photo. This is an electricity bill for Tamil Nadu from Tangedco. It is addressed to xxxxxxxxxxxx.
- **real-04-bank-kyc-notice** (State Bank of India): You have to hand in documents. I could not read the date. That part of the page is covered, unclear or outside the photo. This is an inoperative Regular Savings Bank Account Holders from State Bank of India. It is addressed to Savings Bank (Regular) Account holders whose accounts have become 'Inoperative'.
- **real-07-hostel-fee-notice** (DAV University): You have to pay 21,000 rupees by 20 January 2026. This is a hostel fee for the 2025-26 session from DAV University. It is addressed to Students availing hostel facility for academic session 2025-26.
- **real-08-mess-fee-notice** (Himachal Pradesh National Law University, Shimla): You have to pay 28,596 rupees by 20 July 2026. This is a mess Fees Notice from Himachal Pradesh National Law University, Shimla. It is addressed to Newly admitted students of B.A./B.B.A. LL.B. and LL.M.
- **real-09-hostel-fee-new-students** (National Institute of Technology Tiruchirappalli): You have to pay 59,950 rupees by 17 August 2026. This is a hostel fees for odd semester 2026-27 from National Institute of Technology - Tiruchirappalli. It is addressed to UG Newly Admitted Students.
- **real-10-water-shutdown-press-note** (Delhi Jal Board): You do not have to do anything. This is a water supply shutdown due to leakage repair from Delhi Jal Board, Govt. of NCT of Delhi. It is addressed to For favour of publication.
- **real-13-lok-adalat-postponed** (Delhi State Legal Services Authority): You do not have to do anything. This is a postponement of National Lok Adalat from Delhi State Legal Services Authority. It is addressed to Hon'ble the Executive Chairman, DSLSA.
- **real-14-scholarship-press-note** (Department of Information and Publicity, Government of Goa): I am not sure what this notice asks of you: two readings of it did not agree. Please ask someone to check. This is my first reading. You have to hand in documents by 30 November 2026. This is a scholarship schemes applications through online mode from Directorate of Social Welfare. It is addressed to Institute Nodal Officers (INOs).
- **real-15-health-camp-notice** (Ananda Mohan College, Kolkata): You have to be at Room No. 16 & 17 on 7 January 2026 at 5 o'clock in the evening. This is a health Check Up and Blood Donation Camp from Ananda Mohan College. It is addressed to all students, and all members of the teaching and non-teaching staff.
