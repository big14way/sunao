# Sunao evaluation, dev set: 12 notices
2 of them have a field covered or cut off; looks: dim 1, lowres 3, photo 1, scan 3, tilted 4

## Sunao version 2 on Patram 1.5, full weights (float16)

field       notices  right         warned aloud  silent error
----------  -------  ------------  ------------  ------------
action      12       100% (12/12)  0% (0/12)     0% (0/12)   
date        12       100% (12/12)  0% (0/12)     0% (0/12)   
amount      12       100% (12/12)  0% (0/12)     0% (0/12)   
time        12       100% (12/12)  0% (0/12)     0% (0/12)   
place       4        100% (4/4)    0% (0/4)      0% (0/4)    
sender      12       100% (12/12)  0% (0/12)     0% (0/12)   
addressee   12       100% (12/12)  0% (0/12)     0% (0/12)   
all fields  76       100% (76/76)  0% (0/76)     0% (0/76)   

Version 2 was written after these pages had been seen, so the table above is not a test of it. This set tested version 1, below; version 2 is tested on the test2 set.

### Version 1 on the same pages, full weights (float16)

field       notices  right         warned aloud  silent error
----------  -------  ------------  ------------  ------------
action      12       100% (12/12)  0% (0/12)     0% (0/12)   
date        12       100% (12/12)  0% (0/12)     0% (0/12)   
amount      12       100% (12/12)  0% (0/12)     0% (0/12)   
time        12       100% (12/12)  0% (0/12)     0% (0/12)   
place       4        100% (4/4)    0% (0/4)      0% (0/4)    
sender      12       100% (12/12)  0% (0/12)     0% (0/12)   
addressee   12       100% (12/12)  0% (0/12)     0% (0/12)   
all fields  76       100% (76/76)  0% (0/76)     0% (0/76)   

What each check adds (all fields):

what is asked of Patram               right         warned aloud  silent error  seconds a page
------------------------------------  ------------  ------------  ------------  --------------
main reading only                     99% (75/76)   0% (0/76)     1% (1/76)     10.5          
+ page-condition question             100% (76/76)  0% (0/76)     0% (0/76)     14.9          
+ second reading                      100% (76/76)  0% (0/76)     0% (0/76)     21.7          
version 1: all three                  100% (76/76)  0% (0/76)     0% (0/76)     26.1          
version 1 + kind-of-paper question    100% (76/76)  0% (0/76)     0% (0/76)     29.2          
version 1 + issue-date question       100% (76/76)  0% (0/76)     0% (0/76)     29.4          
version 2 without the second reading  100% (76/76)  0% (0/76)     0% (0/76)     21.2          
version 2: all five                   100% (76/76)  0% (0/76)     0% (0/76)     32.4          

Covered or cut-off fields where Sunao said it could not read them: 100% (2/2).
Private details spoken: 0 of 35 printed on the pages.
Seconds of speech until the instruction has been heard (median, at 160 words a minute): 5.2; whole message: 13.2.

Speed on 2 x Tesla T4 (fp16): 32.4 s a page with all 5 questions (1.9 pages a minute), 10.5 s for the main reading alone; slowest page 37.2 s; peak GPU memory [8.64, 9.66] GB; $6.30 (Rs 598) per 1,000 pages at $0.70 an hour.

## Sunao version 2 on Patram 1.5, 4-bit weights

field       notices  right         warned aloud  silent error
----------  -------  ------------  ------------  ------------
action      12       100% (12/12)  0% (0/12)     0% (0/12)   
date        12       100% (12/12)  0% (0/12)     0% (0/12)   
amount      12       100% (12/12)  0% (0/12)     0% (0/12)   
time        12       100% (12/12)  0% (0/12)     0% (0/12)   
place       4        100% (4/4)    0% (0/4)      0% (0/4)    
sender      12       100% (12/12)  0% (0/12)     0% (0/12)   
addressee   12       100% (12/12)  0% (0/12)     0% (0/12)   
all fields  76       100% (76/76)  0% (0/76)     0% (0/76)   

Version 2 was written after these pages had been seen, so the table above is not a test of it. This set tested version 1, below; version 2 is tested on the test2 set.

### Version 1 on the same pages, 4-bit weights

field       notices  right         warned aloud  silent error
----------  -------  ------------  ------------  ------------
action      12       100% (12/12)  0% (0/12)     0% (0/12)   
date        12       100% (12/12)  0% (0/12)     0% (0/12)   
amount      12       100% (12/12)  0% (0/12)     0% (0/12)   
time        12       100% (12/12)  0% (0/12)     0% (0/12)   
place       4        100% (4/4)    0% (0/4)      0% (0/4)    
sender      12       100% (12/12)  0% (0/12)     0% (0/12)   
addressee   12       100% (12/12)  0% (0/12)     0% (0/12)   
all fields  76       100% (76/76)  0% (0/76)     0% (0/76)   

What each check adds (all fields):

what is asked of Patram               right         warned aloud  silent error  seconds a page
------------------------------------  ------------  ------------  ------------  --------------
main reading only                     99% (75/76)   0% (0/76)     1% (1/76)     8.9           
+ page-condition question             100% (76/76)  0% (0/76)     0% (0/76)     12.8          
+ second reading                      100% (76/76)  0% (0/76)     0% (0/76)     18.3          
version 1: all three                  100% (76/76)  0% (0/76)     0% (0/76)     22.3          
version 1 + kind-of-paper question    100% (76/76)  0% (0/76)     0% (0/76)     25.9          
version 1 + issue-date question       100% (76/76)  0% (0/76)     0% (0/76)     26.0          
version 2 without the second reading  100% (76/76)  0% (0/76)     0% (0/76)     20.0          
version 2: all five                   100% (76/76)  0% (0/76)     0% (0/76)     29.5          

Covered or cut-off fields where Sunao said it could not read them: 100% (2/2).
Private details spoken: 0 of 35 printed on the pages.
Seconds of speech until the instruction has been heard (median, at 160 words a minute): 5.2; whole message: 12.8.

Speed on 1 x Tesla T4 (4bit): 29.5 s a page with all 5 questions (2.0 pages a minute), 8.9 s for the main reading alone; slowest page 34.5 s; peak GPU memory [8.14, 0.01] GB; $2.87 (Rs 273) per 1,000 pages at $0.35 an hour.

## What 4-bit weights cost in accuracy

field       right, full   silent error, full  right, 4-bit  silent error, 4-bit
----------  ------------  ------------------  ------------  -------------------
action      100% (12/12)  0% (0/12)           100% (12/12)  0% (0/12)          
date        100% (12/12)  0% (0/12)           100% (12/12)  0% (0/12)          
amount      100% (12/12)  0% (0/12)           100% (12/12)  0% (0/12)          
time        100% (12/12)  0% (0/12)           100% (12/12)  0% (0/12)          
place       100% (4/4)    0% (0/4)            100% (4/4)    0% (0/4)           
sender      100% (12/12)  0% (0/12)           100% (12/12)  0% (0/12)          
addressee   100% (12/12)  0% (0/12)           100% (12/12)  0% (0/12)          
all fields  100% (76/76)  0% (0/76)           100% (76/76)  0% (0/76)          

## Against reading the page out from top to bottom

what the listener gets                date and amount both heard correctly  seconds until heard (median)  seconds of speech (median)  private details spoken
------------------------------------  ------------------------------------  ----------------------------  --------------------------  ----------------------
Tesseract OCR read out                82% (9/11)                            32.9                          47.0                        23 of 35              
Patram 1.5 (fp16) plain OCR read out  100% (11/11)                          33.2                          49.9                        34 of 35              
Sunao on Patram 1.5 (fp16)            100% (11/11)                          5.2                           13.2                        0 of 35               
Sunao on Patram 1.5 (4bit)            100% (11/11)                          5.2                           12.8                        0 of 35               

For the read-out rows, a value counts as heard when the printed date or amount appears in the text; the listener still has to pick it out from the other dates and amounts on the page.

## By how the page was captured, and by kind of notice (all fields)

look    notices  right         warned aloud  silent error
------  -------  ------------  ------------  ------------
dim     1        100% (6/6)    0% (0/6)      0% (0/6)    
lowres  3        100% (20/20)  0% (0/20)     0% (0/20)   
photo   1        100% (6/6)    0% (0/6)      0% (0/6)    
scan    3        100% (19/19)  0% (0/19)     0% (0/19)   
tilted  4        100% (25/25)  0% (0/25)     0% (0/25)   

type                  notices  right       warned aloud  silent error
--------------------  -------  ----------  ------------  ------------
admit card            1        100% (7/7)  0% (0/7)      0% (0/7)    
bank KYC letter       1        100% (7/7)  0% (0/7)      0% (0/7)    
broadband bill        1        100% (6/6)  0% (0/6)      0% (0/6)    
disconnection notice  1        100% (6/6)  0% (0/6)      0% (0/6)    
electricity bill      1        100% (6/6)  0% (0/6)      0% (0/6)    
hearing notice        1        100% (7/7)  0% (0/7)      0% (0/7)    
hospital bill         1        100% (6/6)  0% (0/6)      0% (0/6)    
loan dues notice      1        100% (6/6)  0% (0/6)      0% (0/6)    
missed delivery card  1        100% (7/7)  0% (0/7)      0% (0/7)    
payment receipt       1        100% (6/6)  0% (0/6)      0% (0/6)    
property tax notice   1        100% (6/6)  0% (0/6)      0% (0/6)    
water bill            1        100% (6/6)  0% (0/6)      0% (0/6)    

## Every silent error

None.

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
