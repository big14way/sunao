# Sunao evaluation, test2 set: 36 notices
7 of them have a field covered or cut off; looks: dim 6, lowres 4, photo 8, photocopy 3, scan 11, tilted 4

## Sunao version 2 on Patram 1.5, full weights (float16)

field       notices  right          warned aloud  silent error
----------  -------  -------------  ------------  ------------
action      36       81% (29/36)    19% (7/36)    0% (0/36)   
date        36       78% (28/36)    8% (3/36)     14% (5/36)  
amount      36       83% (30/36)    6% (2/36)     11% (4/36)  
time        36       92% (33/36)    3% (1/36)     6% (2/36)   
place       15       80% (12/15)    0% (0/15)     20% (3/15)  
sender      36       100% (36/36)   0% (0/36)     0% (0/36)   
addressee   36       97% (35/36)    0% (0/36)     3% (1/36)   
all fields  231      88% (203/231)  6% (13/231)   6% (15/231) 

### Version 1 on the same pages, full weights (float16)

field       notices  right          warned aloud  silent error
----------  -------  -------------  ------------  ------------
action      36       92% (33/36)    3% (1/36)     6% (2/36)   
date        36       75% (27/36)    8% (3/36)     17% (6/36)  
amount      36       78% (28/36)    8% (3/36)     14% (5/36)  
time        36       92% (33/36)    3% (1/36)     6% (2/36)   
place       15       80% (12/15)    0% (0/15)     20% (3/15)  
sender      36       100% (36/36)   0% (0/36)     0% (0/36)   
addressee   36       97% (35/36)    0% (0/36)     3% (1/36)   
all fields  231      88% (204/231)  3% (8/231)    8% (19/231) 

What each check adds (all fields):

what is asked of Patram               right          warned aloud  silent error  seconds a page
------------------------------------  -------------  ------------  ------------  --------------
main reading only                     88% (204/231)  0% (0/231)    12% (27/231)  10.6          
+ page-condition question             89% (206/231)  0% (1/231)    10% (24/231)  14.9          
+ second reading                      87% (202/231)  3% (7/231)    10% (22/231)  21.5          
version 1: all three                  88% (204/231)  3% (8/231)    8% (19/231)   25.7          
version 1 + kind-of-paper question    87% (202/231)  6% (13/231)   7% (16/231)   29.0          
version 1 + issue-date question       90% (208/231)  3% (6/231)    7% (17/231)   29.1          
version 2 without the second reading  89% (206/231)  3% (8/231)    7% (17/231)   21.6          
version 2: all five                   88% (203/231)  6% (13/231)   6% (15/231)   32.4          

Covered or cut-off fields where Sunao said it could not read them: 67% (6/9).
Private details spoken: 0 of 110 printed on the pages.
Seconds of speech until the instruction has been heard (median, at 160 words a minute): 9.6; whole message: 17.2.

Speed on 2 x Tesla T4 (fp16): 32.4 s a page with all 5 questions (1.9 pages a minute), 10.6 s for the main reading alone; slowest page 38.9 s; peak GPU memory [8.64, 9.66] GB; $6.30 (Rs 599) per 1,000 pages at $0.70 an hour.

## Sunao version 2 on Patram 1.5, 4-bit weights

field       notices  right          warned aloud  silent error
----------  -------  -------------  ------------  ------------
action      36       83% (30/36)    17% (6/36)    0% (0/36)   
date        36       78% (28/36)    3% (1/36)     19% (7/36)  
amount      36       89% (32/36)    3% (1/36)     8% (3/36)   
time        36       92% (33/36)    0% (0/36)     8% (3/36)   
place       15       80% (12/15)    0% (0/15)     20% (3/15)  
sender      36       100% (36/36)   0% (0/36)     0% (0/36)   
addressee   36       97% (35/36)    0% (0/36)     3% (1/36)   
all fields  231      89% (206/231)  3% (8/231)    7% (17/231) 

### Version 1 on the same pages, 4-bit weights

field       notices  right          warned aloud  silent error
----------  -------  -------------  ------------  ------------
action      36       92% (33/36)    3% (1/36)     6% (2/36)   
date        36       75% (27/36)    3% (1/36)     22% (8/36)  
amount      36       83% (30/36)    6% (2/36)     11% (4/36)  
time        36       92% (33/36)    0% (0/36)     8% (3/36)   
place       15       80% (12/15)    0% (0/15)     20% (3/15)  
sender      36       100% (36/36)   0% (0/36)     0% (0/36)   
addressee   36       97% (35/36)    0% (0/36)     3% (1/36)   
all fields  231      89% (206/231)  2% (4/231)    9% (21/231) 

What each check adds (all fields):

what is asked of Patram               right          warned aloud  silent error  seconds a page
------------------------------------  -------------  ------------  ------------  --------------
main reading only                     89% (205/231)  0% (0/231)    11% (26/231)  9.7           
+ page-condition question             89% (206/231)  0% (1/231)    10% (24/231)  14.1          
+ second reading                      89% (205/231)  1% (3/231)    10% (23/231)  19.7          
version 1: all three                  89% (206/231)  2% (4/231)    9% (21/231)   24.1          
version 1 + kind-of-paper question    89% (205/231)  3% (8/231)    8% (18/231)   27.9          
version 1 + issue-date question       90% (209/231)  1% (3/231)    8% (19/231)   27.9          
version 2 without the second reading  90% (207/231)  3% (6/231)    8% (18/231)   21.7          
version 2: all five                   89% (206/231)  3% (8/231)    7% (17/231)   31.7          

Covered or cut-off fields where Sunao said it could not read them: 67% (6/9).
Private details spoken: 1 of 110 printed on the pages.
Seconds of speech until the instruction has been heard (median, at 160 words a minute): 6.9; whole message: 14.6.

Speed on 1 x Tesla T4 (4bit): 31.7 s a page with all 5 questions (1.9 pages a minute), 9.7 s for the main reading alone; slowest page 37.6 s; peak GPU memory [8.14, 0.01] GB; $3.08 (Rs 293) per 1,000 pages at $0.35 an hour.

## What 4-bit weights cost in accuracy

field       right, full    silent error, full  right, 4-bit   silent error, 4-bit
----------  -------------  ------------------  -------------  -------------------
action      81% (29/36)    0% (0/36)           83% (30/36)    0% (0/36)          
date        78% (28/36)    14% (5/36)          78% (28/36)    19% (7/36)         
amount      83% (30/36)    11% (4/36)          89% (32/36)    8% (3/36)          
time        92% (33/36)    6% (2/36)           92% (33/36)    8% (3/36)          
place       80% (12/15)    20% (3/15)          80% (12/15)    20% (3/15)         
sender      100% (36/36)   0% (0/36)           100% (36/36)   0% (0/36)          
addressee   97% (35/36)    3% (1/36)           97% (35/36)    3% (1/36)          
all fields  88% (203/231)  6% (15/231)         89% (206/231)  7% (17/231)        

## Against reading the page out from top to bottom

what the listener gets                date and amount both heard correctly  seconds until heard (median)  seconds of speech (median)  private details spoken
------------------------------------  ------------------------------------  ----------------------------  --------------------------  ----------------------
Tesseract OCR read out                83% (25/30)                           36.8                          58.0                        73 of 110             
Patram 1.5 (fp16) plain OCR read out  100% (30/30)                          39.6                          69.0                        106 of 110            
Sunao on Patram 1.5 (fp16)            80% (24/30)                           9.6                           17.2                        0 of 110              
Sunao on Patram 1.5 (4bit)            80% (24/30)                           6.9                           14.6                        1 of 110              

For the read-out rows, a value counts as heard when the printed date or amount appears in the text; the listener still has to pick it out from the other dates and amounts on the page.

## By how the page was captured, and by kind of notice (all fields)

look       notices  right         warned aloud  silent error
---------  -------  ------------  ------------  ------------
dim        6        68% (27/40)   12% (5/40)    20% (8/40)  
lowres     4        96% (26/27)   4% (1/27)     0% (0/27)   
photo      8        92% (47/51)   4% (2/51)     4% (2/51)   
photocopy  3        100% (19/19)  0% (0/19)     0% (0/19)   
scan       11       90% (62/69)   4% (3/69)     6% (4/69)   
tilted     4        88% (22/25)   8% (2/25)     4% (1/25)   

type                                notices  right        warned aloud  silent error
----------------------------------  -------  -----------  ------------  ------------
GST scrutiny notice                 1        67% (4/6)    33% (2/6)     0% (0/6)    
admit card                          1        86% (6/7)    14% (1/7)     0% (0/7)    
bank PAN letter                     1        100% (7/7)   0% (0/7)      0% (0/7)    
consumer commission hearing notice  1        71% (5/7)    14% (1/7)     14% (1/7)   
cooperative society dues notice     1        29% (2/7)    14% (1/7)     57% (4/7)   
courier pickup notice               1        100% (7/7)   0% (0/7)      0% (0/7)    
credit card statement               1        100% (6/6)   0% (0/6)      0% (0/6)    
disconnection notice                1        100% (6/6)   0% (0/6)      0% (0/6)    
document verification letter        1        86% (6/7)    14% (1/7)     0% (0/7)    
electricity bill                    2        92% (11/12)  8% (1/12)     0% (0/12)   
hospital admission slip             1        71% (5/7)    14% (1/7)     14% (1/7)   
hostel dues notice                  1        100% (6/6)   0% (0/6)      0% (0/6)    
income tax intimation               1        100% (6/6)   0% (0/6)      0% (0/6)    
insurance premium notice            1        100% (6/6)   0% (0/6)      0% (0/6)    
loan closure letter                 1        100% (6/6)   0% (0/6)      0% (0/6)    
loan dues notice                    1        100% (6/6)   0% (0/6)      0% (0/6)    
mobile phone bill                   1        100% (6/6)   0% (0/6)      0% (0/6)    
pension notice                      1        50% (3/6)    17% (1/6)     33% (2/6)   
pharmacy credit statement           1        100% (6/6)   0% (0/6)      0% (0/6)    
piped gas bill                      1        100% (6/6)   0% (0/6)      0% (0/6)    
police verification appointment     1        86% (6/7)    0% (0/7)      14% (1/7)   
post office intimation              1        100% (7/7)   0% (0/7)      0% (0/7)    
property tax notice                 1        67% (4/6)    0% (0/6)      33% (2/6)   
property tax return notice          1        100% (7/7)   0% (0/7)      0% (0/7)    
ration card e-KYC notice            1        43% (3/7)    14% (1/7)     43% (3/7)   
scholarship notice                  1        100% (7/7)   0% (0/7)      0% (0/7)    
school fee notice                   1        100% (6/6)   0% (0/6)      0% (0/6)    
school fee receipt                  1        67% (4/6)    17% (1/6)     17% (1/6)   
society maintenance bill            1        100% (6/6)   0% (0/6)      0% (0/6)    
spectacles delivery slip            1        100% (7/7)   0% (0/7)      0% (0/7)    
trade licence renewal notice        1        100% (6/6)   0% (0/6)      0% (0/6)    
traffic challan                     1        100% (6/6)   0% (0/6)      0% (0/6)    
vaccination camp slip               1        86% (6/7)    14% (1/7)     0% (0/7)    
water bill                          1        100% (6/6)   0% (0/6)      0% (0/6)    
water tax camp notice               1        86% (6/7)    14% (1/7)     0% (0/7)    

## Every silent error

notice       look    field      Sunao said                                              the page says                      
-----------  ------  ---------  ------------------------------------------------------  -----------------------------------
b-ptax-01    photo   date       2026-12-31                                              cannot be read (covered or cut off)
b-ptax-01    photo   amount     6000.0                                                  cannot be read (covered or cut off)
b-coop-01    dim     date       2027-02-10                                              2027-01-20                         
b-coop-01    dim     time       None                                                    11:00                              
b-coop-01    dim     place      None                                                    ['panchayat bhavan']               
b-coop-01    dim     addressee  SADASYA                                                 Manoj Baghel                       
b-pen-01     scan    date       2027-01-02                                              2027-01-31                         
b-pen-01     scan    amount     31450.0                                                 None                               
b-ration-01  dim     date       2027-04-10                                              2027-02-10                         
b-ration-01  dim     amount     14.0                                                    None                               
b-ration-01  dim     place      Dhokar Chowk                                            ['14']                             
b-appt-01    scan    amount     95000.0                                                 None                               
b-court-01   scan    time       None                                                    cannot be read (covered or cut off)
b-pv-01      tilted  place      Verification Room, Police Station Kotwall, Ketakinagar  ['kotwali']                        
b-fee-02     dim     date       2027-01-10                                              None                               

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
