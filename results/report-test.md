# Sunao evaluation, test set: 36 notices
7 of them have a field covered or cut off; looks: dim 6, lowres 5, photo 7, photocopy 6, scan 10, tilted 2

## Sunao on Patram 1.5, full weights (float16)

field       notices  right          warned aloud  silent error
----------  -------  -------------  ------------  ------------
action      36       92% (33/36)    0% (0/36)     8% (3/36)   
date        36       81% (29/36)    8% (3/36)     11% (4/36)  
amount      36       83% (30/36)    0% (0/36)     17% (6/36)  
time        36       92% (33/36)    0% (0/36)     8% (3/36)   
place       16       81% (13/16)    0% (0/16)     19% (3/16)  
sender      36       100% (36/36)   0% (0/36)     0% (0/36)   
addressee   36       100% (36/36)   0% (0/36)     0% (0/36)   
all fields  232      91% (210/232)  1% (3/232)    8% (19/232) 

What each check adds (all fields):

what is asked of Patram    right          warned aloud  silent error  seconds a page
-------------------------  -------------  ------------  ------------  --------------
main reading only          90% (208/232)  0% (0/232)    10% (24/232)  10.6          
+ page-condition question  91% (210/232)  0% (0/232)    9% (22/232)   15.1          
+ second reading           90% (208/232)  1% (3/232)    9% (21/232)   21.6          
all three (Sunao)          91% (210/232)  1% (3/232)    8% (19/232)   26.0          

Covered or cut-off fields where Sunao said it could not read them: 78% (7/9).
Private details spoken: 0 of 115 printed on the pages.
Seconds of speech until the instruction has been heard (median, at 160 words a minute): 6.4; whole message: 13.8.

Speed on 2 x Tesla T4 (fp16): 26.0 s a page with all three questions (2.3 pages a minute), 10.6 s for the main reading alone; slowest page 30.3 s; peak GPU memory [8.64, 9.66] GB; $5.07 (Rs 481) per 1,000 pages at $0.70 an hour.

## Sunao on Patram 1.5, 4-bit weights

field       notices  right          warned aloud  silent error
----------  -------  -------------  ------------  ------------
action      36       89% (32/36)    0% (0/36)     11% (4/36)  
date        36       75% (27/36)    8% (3/36)     17% (6/36)  
amount      36       86% (31/36)    0% (0/36)     14% (5/36)  
time        36       86% (31/36)    0% (0/36)     14% (5/36)  
place       16       75% (12/16)    0% (0/16)     25% (4/16)  
sender      36       100% (36/36)   0% (0/36)     0% (0/36)   
addressee   36       100% (36/36)   0% (0/36)     0% (0/36)   
all fields  232      88% (205/232)  1% (3/232)    10% (24/232)

What each check adds (all fields):

what is asked of Patram    right          warned aloud  silent error  seconds a page
-------------------------  -------------  ------------  ------------  --------------
main reading only          88% (204/232)  0% (0/232)    12% (28/232)  8.8           
+ page-condition question  88% (205/232)  0% (0/232)    12% (27/232)  12.9          
+ second reading           88% (205/232)  1% (3/232)    10% (24/232)  18.0          
all three (Sunao)          88% (205/232)  1% (3/232)    10% (24/232)  22.1          

Covered or cut-off fields where Sunao said it could not read them: 78% (7/9).
Private details spoken: 0 of 115 printed on the pages.
Seconds of speech until the instruction has been heard (median, at 160 words a minute): 5.8; whole message: 13.3.

Speed on 1 x Tesla T4 (4bit): 22.1 s a page with all three questions (2.7 pages a minute), 8.8 s for the main reading alone; slowest page 26.0 s; peak GPU memory [8.14, 0.01] GB; $2.14 (Rs 204) per 1,000 pages at $0.35 an hour.

## What 4-bit weights cost in accuracy

field       right, full    silent error, full  right, 4-bit   silent error, 4-bit
----------  -------------  ------------------  -------------  -------------------
action      92% (33/36)    8% (3/36)           89% (32/36)    11% (4/36)         
date        81% (29/36)    11% (4/36)          75% (27/36)    17% (6/36)         
amount      83% (30/36)    17% (6/36)          86% (31/36)    14% (5/36)         
time        92% (33/36)    8% (3/36)           86% (31/36)    14% (5/36)         
place       81% (13/16)    19% (3/16)          75% (12/16)    25% (4/16)         
sender      100% (36/36)   0% (0/36)           100% (36/36)   0% (0/36)          
addressee   100% (36/36)   0% (0/36)           100% (36/36)   0% (0/36)          
all fields  91% (210/232)  8% (19/232)         88% (205/232)  10% (24/232)       

## Against reading the page out from top to bottom

what the listener gets                date and amount both heard correctly  seconds until heard (median)  seconds of speech (median)  private details spoken
------------------------------------  ------------------------------------  ----------------------------  --------------------------  ----------------------
Tesseract OCR read out                83% (24/29)                           31.5                          45.4                        79 of 115             
Patram 1.5 (fp16) plain OCR read out  100% (29/29)                          30.6                          52.1                        109 of 115            
Sunao on Patram 1.5 (fp16)            86% (25/29)                           6.4                           13.8                        0 of 115              
Sunao on Patram 1.5 (4bit)            79% (23/29)                           5.8                           13.3                        0 of 115              

For the read-out rows, a value counts as heard when the printed date or amount appears in the text; the listener still has to pick it out from the other dates and amounts on the page.

## By how the page was captured, and by kind of notice (all fields)

look       notices  right         warned aloud  silent error
---------  -------  ------------  ------------  ------------
dim        6        100% (38/38)  0% (0/38)     0% (0/38)   
lowres     5        88% (28/32)   9% (3/32)     3% (1/32)   
photo      7        93% (42/45)   0% (0/45)     7% (3/45)   
photocopy  6        74% (29/39)   0% (0/39)     26% (10/39) 
scan       10       94% (61/65)   0% (0/65)     6% (4/65)   
tilted     2        92% (12/13)   0% (0/13)     8% (1/13)   

type                      notices  right         warned aloud  silent error
------------------------  -------  ------------  ------------  ------------
admit card                3        100% (21/21)  0% (0/21)     0% (0/21)   
appointment slip          2        71% (10/14)   0% (0/14)     29% (4/14)  
assessment camp notice    1        100% (7/7)    0% (0/7)      0% (0/7)    
bank KYC letter           3        86% (18/21)   5% (1/21)     10% (2/21)  
bank letter               2        92% (12/13)   0% (0/13)     8% (1/13)   
disconnection notice      3        94% (17/18)   0% (0/18)     6% (1/18)   
electricity bill          4        100% (24/24)  0% (0/24)     0% (0/24)   
insurance claim letter    1        86% (6/7)     0% (0/7)      14% (1/7)   
insurance premium notice  1        100% (6/6)    0% (0/6)      0% (0/6)    
lab report slip           1        57% (4/7)     0% (0/7)      43% (3/7)   
loan dues notice          3        95% (18/19)   0% (0/19)     5% (1/19)   
pension notice            1        86% (6/7)     0% (0/7)      14% (1/7)   
pharmacy bill             1        33% (2/6)     0% (0/6)      67% (4/6)   
post office intimation    1        100% (7/7)    0% (0/7)      0% (0/7)    
property tax notice       3        94% (17/18)   6% (1/18)     0% (0/18)   
scholarship letter        1        100% (6/6)    0% (0/6)      0% (0/6)    
scholarship memo          1        86% (6/7)     0% (0/7)      14% (1/7)   
school fee notice         1        100% (6/6)    0% (0/6)      0% (0/6)    
society maintenance bill  1        100% (6/6)    0% (0/6)      0% (0/6)    
water bill                2        92% (11/12)   8% (1/12)     0% (0/12)   

## Every silent error

notice    look       field   Sunao said  the page says                      
--------  ---------  ------  ----------  -----------------------------------
disc-04   photo      date    2026-12-22  cannot be read (covered or cut off)
kyc-03    lowres     amount  1204.55     None                               
kyc-04    scan       date    2026-12-18  cannot be read (covered or cut off)
loan-02   photocopy  place   None        ['anganwadi']                      
admit-04  photocopy  action  none        go                                 
admit-04  photocopy  date    None        2027-01-08                         
admit-04  photocopy  time    None        11:30                              
admit-04  photocopy  place   None        ['regional transport office']      
med-01    photocopy  action  pay         none                               
med-01    photocopy  date    2026-12-21  None                               
med-01    photocopy  amount  486.0       None                               
med-01    photocopy  time    18:42       None                               
govt-03   photo      amount  1000.0      None                               
govt-04   photocopy  amount  3000.0      None                               
govt-05   tilted     amount  62300.0     None                               
coll-03   photo      amount  150.0       None                               
coll-04   scan       action  pay         collect                            
coll-04   scan       time    None        17:00                              
coll-04   scan       place   None        ['reception']                      

## Public benchmark: SROIE receipts, first 150 of the test split, Patram 1.5 fp16

field     F1, exact text  precision  recall  F1, same value
--------  --------------  ---------  ------  --------------
company   84.0            84.0       84.0    85.3          
date      67.3            67.3       67.3    96.0          
address   69.3            69.3       69.3    84.0          
total     85.3            85.3       85.3    90.7          
all four  76.5            76.5       76.5    89.0          

## Public benchmark: SROIE receipts, first 150 of the test split, Patram 1.5 4bit

field     F1, exact text  precision  recall  F1, same value
--------  --------------  ---------  ------  --------------
company   82.7            82.7       82.7    84.0          
date      66.7            66.7       66.7    96.0          
address   68.0            68.0       68.0    83.3          
total     86.0            86.0       86.0    90.7          
all four  75.8            75.8       75.8    88.5          
