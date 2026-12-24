# Sunao evaluation, test set: 36 notices
7 of them have a field covered or cut off; looks: dim 6, lowres 5, photo 7, photocopy 6, scan 10, tilted 2

## Sunao version 2 on Patram 1.5, full weights (float16)

field       notices  right          warned aloud  silent error
----------  -------  -------------  ------------  ------------
action      36       92% (33/36)    6% (2/36)     3% (1/36)   
date        36       89% (32/36)    11% (4/36)    0% (0/36)   
amount      36       94% (34/36)    0% (0/36)     6% (2/36)   
time        36       94% (34/36)    0% (0/36)     6% (2/36)   
place       16       88% (14/16)    0% (0/16)     12% (2/16)  
sender      36       100% (36/36)   0% (0/36)     0% (0/36)   
addressee   36       100% (36/36)   0% (0/36)     0% (0/36)   
all fields  232      94% (219/232)  3% (6/232)    3% (7/232)  

Version 2 was written after these pages had been seen, so the table above is not a test of it. This set tested version 1, below; version 2 is tested on the test2 set.

### Version 1 on the same pages, full weights (float16)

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

what is asked of Patram               right          warned aloud  silent error  seconds a page
------------------------------------  -------------  ------------  ------------  --------------
main reading only                     90% (208/232)  0% (0/232)    10% (24/232)  10.6          
+ page-condition question             91% (210/232)  0% (0/232)    9% (22/232)   15.1          
+ second reading                      90% (208/232)  1% (3/232)    9% (21/232)   21.6          
version 1: all three                  91% (210/232)  1% (3/232)    8% (19/232)   26.0          
version 1 + kind-of-paper question    94% (217/232)  2% (5/232)    4% (10/232)   29.3          
version 1 + issue-date question       93% (216/232)  2% (4/232)    5% (12/232)   29.3          
version 2 without the second reading  94% (219/232)  2% (4/232)    4% (9/232)    21.6          
version 2: all five                   94% (219/232)  3% (6/232)    3% (7/232)    32.5          

Covered or cut-off fields where Sunao said it could not read them: 100% (9/9).
Private details spoken: 0 of 115 printed on the pages.
Seconds of speech until the instruction has been heard (median, at 160 words a minute): 7.7; whole message: 15.4.

Speed on 2 x Tesla T4 (fp16): 32.5 s a page with all 5 questions (1.8 pages a minute), 10.6 s for the main reading alone; slowest page 38.0 s; peak GPU memory [8.64, 9.66] GB; $6.33 (Rs 601) per 1,000 pages at $0.70 an hour.

## Sunao version 2 on Patram 1.5, 4-bit weights

field       notices  right          warned aloud  silent error
----------  -------  -------------  ------------  ------------
action      36       89% (32/36)    11% (4/36)    0% (0/36)   
date        36       86% (31/36)    11% (4/36)    3% (1/36)   
amount      36       94% (34/36)    0% (0/36)     6% (2/36)   
time        36       89% (32/36)    3% (1/36)     8% (3/36)   
place       16       81% (13/16)    0% (0/16)     19% (3/16)  
sender      36       100% (36/36)   0% (0/36)     0% (0/36)   
addressee   36       100% (36/36)   0% (0/36)     0% (0/36)   
all fields  232      92% (214/232)  4% (9/232)    4% (9/232)  

Version 2 was written after these pages had been seen, so the table above is not a test of it. This set tested version 1, below; version 2 is tested on the test2 set.

### Version 1 on the same pages, 4-bit weights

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

what is asked of Patram               right          warned aloud  silent error  seconds a page
------------------------------------  -------------  ------------  ------------  --------------
main reading only                     88% (204/232)  0% (0/232)    12% (28/232)  8.8           
+ page-condition question             88% (205/232)  0% (0/232)    12% (27/232)  12.9          
+ second reading                      88% (205/232)  1% (3/232)    10% (24/232)  18.0          
version 1: all three                  88% (205/232)  1% (3/232)    10% (24/232)  22.1          
version 1 + kind-of-paper question    91% (212/232)  3% (8/232)    5% (12/232)   25.7          
version 1 + issue-date question       91% (210/232)  2% (4/232)    8% (18/232)   25.8          
version 2 without the second reading  92% (214/232)  3% (6/232)    5% (12/232)   20.2          
version 2: all five                   92% (214/232)  4% (9/232)    4% (9/232)    29.4          

Covered or cut-off fields where Sunao said it could not read them: 100% (9/9).
Private details spoken: 0 of 115 printed on the pages.
Seconds of speech until the instruction has been heard (median, at 160 words a minute): 7.5; whole message: 14.8.

Speed on 1 x Tesla T4 (4bit): 29.4 s a page with all 5 questions (2.0 pages a minute), 8.8 s for the main reading alone; slowest page 34.9 s; peak GPU memory [8.14, 0.01] GB; $2.86 (Rs 272) per 1,000 pages at $0.35 an hour.

## What 4-bit weights cost in accuracy

field       right, full    silent error, full  right, 4-bit   silent error, 4-bit
----------  -------------  ------------------  -------------  -------------------
action      92% (33/36)    3% (1/36)           89% (32/36)    0% (0/36)          
date        89% (32/36)    0% (0/36)           86% (31/36)    3% (1/36)          
amount      94% (34/36)    6% (2/36)           94% (34/36)    6% (2/36)          
time        94% (34/36)    6% (2/36)           89% (32/36)    8% (3/36)          
place       88% (14/16)    12% (2/16)          81% (13/16)    19% (3/16)         
sender      100% (36/36)   0% (0/36)           100% (36/36)   0% (0/36)          
addressee   100% (36/36)   0% (0/36)           100% (36/36)   0% (0/36)          
all fields  94% (219/232)  3% (7/232)          92% (214/232)  4% (9/232)         

## Against reading the page out from top to bottom

what the listener gets                date and amount both heard correctly  seconds until heard (median)  seconds of speech (median)  private details spoken
------------------------------------  ------------------------------------  ----------------------------  --------------------------  ----------------------
Tesseract OCR read out                83% (24/29)                           31.5                          45.4                        79 of 115             
Patram 1.5 (fp16) plain OCR read out  100% (29/29)                          30.6                          52.1                        109 of 115            
Sunao on Patram 1.5 (fp16)            90% (26/29)                           7.7                           15.4                        0 of 115              
Sunao on Patram 1.5 (4bit)            86% (25/29)                           7.5                           14.8                        0 of 115              

For the read-out rows, a value counts as heard when the printed date or amount appears in the text; the listener still has to pick it out from the other dates and amounts on the page.

## By how the page was captured, and by kind of notice (all fields)

look       notices  right         warned aloud  silent error
---------  -------  ------------  ------------  ------------
dim        6        100% (38/38)  0% (0/38)     0% (0/38)   
lowres     5        91% (29/32)   9% (3/32)     0% (0/32)   
photo      7        98% (44/45)   0% (0/45)     2% (1/45)   
photocopy  6        85% (33/39)   8% (3/39)     8% (3/39)   
scan       10       95% (62/65)   0% (0/65)     5% (3/65)   
tilted     2        100% (13/13)  0% (0/13)     0% (0/13)   

type                      notices  right         warned aloud  silent error
------------------------  -------  ------------  ------------  ------------
admit card                3        100% (21/21)  0% (0/21)     0% (0/21)   
appointment slip          2        93% (13/14)   7% (1/14)     0% (0/14)   
assessment camp notice    1        100% (7/7)    0% (0/7)      0% (0/7)    
bank KYC letter           3        95% (20/21)   5% (1/21)     0% (0/21)   
bank letter               2        92% (12/13)   0% (0/13)     8% (1/13)   
disconnection notice      3        100% (18/18)  0% (0/18)     0% (0/18)   
electricity bill          4        100% (24/24)  0% (0/24)     0% (0/24)   
insurance claim letter    1        100% (7/7)    0% (0/7)      0% (0/7)    
insurance premium notice  1        100% (6/6)    0% (0/6)      0% (0/6)    
lab report slip           1        57% (4/7)     0% (0/7)      43% (3/7)   
loan dues notice          3        95% (18/19)   0% (0/19)     5% (1/19)   
pension notice            1        100% (7/7)    0% (0/7)      0% (0/7)    
pharmacy bill             1        33% (2/6)     33% (2/6)     33% (2/6)   
post office intimation    1        100% (7/7)    0% (0/7)      0% (0/7)    
property tax notice       3        94% (17/18)   6% (1/18)     0% (0/18)   
scholarship letter        1        100% (6/6)    0% (0/6)      0% (0/6)    
scholarship memo          1        100% (7/7)    0% (0/7)      0% (0/7)    
school fee notice         1        100% (6/6)    0% (0/6)      0% (0/6)    
society maintenance bill  1        100% (6/6)    0% (0/6)      0% (0/6)    
water bill                2        92% (11/12)   8% (1/12)     0% (0/12)   

## Every silent error

notice   look       field   Sunao said  the page says
-------  ---------  ------  ----------  -------------
loan-02  photocopy  place   None        ['anganwadi']
med-01   photocopy  amount  486.0       None         
med-01   photocopy  time    18:42       None         
coll-03  photo      amount  150.0       None         
coll-04  scan       action  pay         collect      
coll-04  scan       time    None        17:00        
coll-04  scan       place   None        ['reception']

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
