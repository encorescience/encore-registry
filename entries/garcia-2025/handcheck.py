"""A check by eye of what the detector finds, and the rule for a labelled cell learned from it.

For each dandiset spots were drawn at random from those the detector found, the same number per division and group of
injections. Each was looked at in a crop of 90 um around it, in random order and without its mouse, group or division,
and judged a labelled cell (+) or not (-: the edge of the tissue or of a vessel, a bubble, a fold, fibres, texture). This
was done by the author of this attempt, an AI agent, in reply to the first round of verification. It is annotation of the
images, not a result. The paper does not describe how the cells of 001344, 001345 and 001346 were counted.
"""
import re

import numpy as np
from scipy import ndimage as ndi
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import LeaveOneGroupOut
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Each line: mouse, sample and objective of the image, channel, then the verdict and the x,y in um of each spot.
# 001344, MGN after tracer in A1 or A2: 30 spots per division and rule in the L6 mice, 14 per area and division in the L4 mice
_THALAMUS = """
DN220323 slide1section10MGN 20x 1 -876,1063 -471,1006 -677,1229 -789,1232
DN220323 slide1section11MGN 20x 1 -951,799 -961,628
DN220323 slide1section8MGN 20x 1 +573,906 +593,421 -854,956 -961,511 +881,745 -896,824 -899,712
DN220323 slide1section9MGN 20x 1 -583,623 +431,1088 +493,938
DN220323 slide2section1MGN 20x 1 -675,871
DN220323 slide2section2MGN 20x 1 -797,623 -563,953 -623,1018 -690,996 +968,648 -924,938 -690,794
DN220323 slide2section3MGN 20x 1 -774,1093 -1035,1098 -1003,983 -730,1078
HK190801 section10MGN 20x 1 +767,389 +754,319
HK190801 section11MGN 20x 1 -349,1115
HK190801 section5MGN 20x 1 +498,884 -476,431
HK190801 section7MGN 20x 1 -503,662
HK190801 section8MGN 20x 1 -354,357 -503,319 -317,158 -1,792
HK190801 section9MGN 20x 1 -655,464 -608,471
HK190804 section10MGN 20x 1 -846,889 -928,551 -809,655 -583,461 +377,859
HK190804 section11MGN 20x 1 -382,307 -387,608 -307,521
HK190804 section12MGN 20x 1 +595,943 -720,1167 -757,672
HK190804 section13MGN 20x 1 -571,493
HK190804 section14MGN 20x 1 -578,459 -456,491 -690,613
HK190804 section4MGN 20x 1 -464,662 -106,332 +379,436 -406,640 -11,605
HK190804 section5MGN 20x 1 +635,769 +595,1068 +551,832 +705,516
HK190804 section6MGN 20x 1 -506,1150 -640,849 -464,1020
HK190804 section7MGN 20x 1 -777,1050 -618,807 -300,1107 -638,526 -757,658 -571,675
HK190804 section8MGN 20x 1 +503,1085 -389,566 -175,861 -401,643
HK190804 section9MGN 20x 1 +662,665 -563,904 -677,1209 +769,715 +861,727 -710,707 -727,461
HK190804B section10MGN 20x 1 -282,372 -272,832
HK190804B section11MGN 20x 1 +638,856
HK190804B section12MGN 20x 1 -327,844 -546,844
HK190804B section3MGN 20x 1 -262,740
HK190804B section4MGN 20x 1 +367,571 -324,757 +387,364
HK190804B section5MGN 20x 1 -240,737 +411,707
HK190804B section6MGN 20x 1 -387,344
HK190804B section7MGN 20x 1 +501,389 -546,416 +650,548 -190,568 +705,670
HK190804B section8MGN 20x 1 -762,245 +702,449 -337,401 +764,397 +747,633 +752,439
HK190804B section9MGN 20x 1 -518,1190 +625,613 -608,508 +710,488 -618,466 +772,670
HK191004 section10MGN 20x 1 -546,1075 -503,779 +561,774 +608,866 -531,705
HK191004 section11MGN 20x 1 -662,742 -247,911
HK191004 section12MGN 20x 1 -608,737 -88,1050 +695,919 +690,864 +389,615 +764,846
HK191004 section13MGN 20x 1 -319,640 +317,1003 -168,819 +812,757 +797,754
HK191004 section14MGN 20x 1 +772,871 -692,1172 -218,1418 +894,938 -347,1416
HK191004 section15MGN 20x 1 -561,1165 -745,886
HK191004 section16MGN 20x 1 -314,1088
HK191004 section9MGN 20x 1 -548,697
HK191006 section10MGN 20x 1 -707,933 -968,1304 -1043,936 -498,625 -869,1152 -551,966 -675,797
HK191006 section11MGN 20x 1 +829,837 +924,740 -730,769 -297,799
HK191006 section12MGN 20x 1 -705,958
HK191006 section8MGN 20x 1 -593,725 -227,722 -506,884 -496,1035 -421,717 -359,553 -314,933 -397,1035
HK191006 section9MGN 20x 1 +754,658 -508,717 -789,610 -814,645 -630,1145
HK191006B section10MGN 20x 1 -707,526 -715,625 -484,899
HK191006B section11MGN 20x 1 -618,662 +697,725 +667,737 +740,856 +812,779
HK191006B section12MGN 20x 1 +660,901 -747,851 +961,812 -414,837
HK191006B section13MGN 20x 1 -700,725
HK191006B section7MGN 20x 1 -215,720 +275,886 -170,1175 -237,667
HK191006B section8MGN 20x 1 -250,1060 -459,531
HK191006B section9MGN 20x 1 +464,392 -700,414 +285,931 +772,861
HK191007 section10MGN 20x 1 -585,896 -648,496 +628,737 -337,347 -595,538 -384,568 +640,1011
HK191007 section11MGN 20x 1 -804,824 -695,578 -362,722
HK191007 section12MGN 20x 1 -526,794 -884,568 -717,692 -242,1063 -225,623 -677,814
HK191007 section13MGN 20x 1 -404,444 -1038,558 -546,242 +1053,449 -623,369 -580,372
HK191007 section14MGN 20x 1 -993,603 +319,829 -578,1185 -722,690 +357,322
HK191007 section7MGN 20x 1 -590,1132 -630,553
HK191007 section8MGN 20x 1 -230,759
HK191007 section9MGN 20x 1 +481,630
HK210611 slide1section11MGN 20x 1 +493,928 -300,690
HK210611 slide1section12MGN 20x 1 +936,633
HK210611 slide1section7MGN 20x 1 -558,275 -379,541 -213,215
HK210611 slide1section8MGN 20x 1 -357,720 +439,566 +580,237
HK210611 slide1section9MGN 20x 1 -300,563 +436,817 +692,653
HK210611 slide2section1MGN 20x 1 -1117,633
MG221018 slide2section1MGN 20x 1 -658,754 -732,1269
MG221018 slide2section2MGN 20x 1 -372,1242
MG221018 slide2section3MGN 20x 1 -879,764 -1028,1421 -523,779
MG221018 slide2section4MGN 20x 1 -983,1152 -933,1020
MG221018 slide2section5MGN 20x 1 -275,976 -879,1659 +896,1247 -881,871 -812,774 -700,1652 -451,1080 -267,392
MG221018 slide2section6MGN 20x 1 -580,1135 -379,948 -543,1356 -426,841 -777,889 -180,1324 +623,409
MG221018 slide2section7MGN 20x 1 -590,486 -968,1239 -633,672
MG221018 slide2section8MGN 20x 1 -307,991 -941,933 -951,1187 -971,558 -824,742 -401,921 -382,648
MG221018 slide2section9MGN 20x 1 -471,670 -471,1232 -682,1202 -680,1242 -961,717
DN220324 slide1section10MGN 20x 1 +630,1065 +812,834
DN220324 slide1section11MGN 20x 1 +1088,807
DN220324 slide1section12MGN 20x 1 +1137,1590 +1160,1625 +1155,998 +1443,1219
DN220324 slide1section7MGN 20x 1 +851,973
DN220324 slide1section8MGN 20x 1 +779,583
DN220324 slide1section9MGN 20x 1 +466,807 +710,672
HK190914 section10MGN 20x 1 +285,488 +222,625 +260,536 +322,832
HK190914 section11MGN 20x 1 +598,469 +531,590
HK190914 section12MGN 20x 1 +305,645 +558,553 +747,548
HK190914 section13MGN 20x 1 +804,474
HK190914 section14MGN 20x 1 +986,677
HK190914 section15MGN 20x 1 +1351,996
HK190914 section9MGN 20x 1 +531,737
HK190917B section12MGN 20x 1 +618,1140
HK190917B section13MGN 20x 1 +807,1043
HK190917B section7MGN 20x 1 +635,844
HK210603 slide1section10MGN 20x 1 -508,1237 +620,692
HK210603 slide1section11MGN 20x 1 +275,436 +802,685 +354,394
HK210603 slide1section7MGN 20x 1 +479,658
HK210603 slide1section8MGN 20x 1 -282,675 +334,832 +484,884
HK210603 slide1section9MGN 20x 1 +324,456
HK210604 slide1section10MGN 20x 1 +648,707 +799,456
HK210604 slide1section11MGN 20x 1 +317,690
HK210604 slide1section12MGN 20x 1 +411,464
HK210604 slide2section1MGN 20x 1 +501,556
HK210604 slide2section2MGN 20x 1 -459,603 -327,737
HK210604 slide3section10MGN 20x 1 +399,819
HK210604 slide3section7MGN 20x 1 +374,924 +610,474 +518,372 +327,784
HK210604 slide3section8MGN 20x 1 +794,516
HK210604 slide3section9MGN 20x 1 +526,374 +352,568
HK210610 slide1section10MGN 20x 1 +521,759
HK210610 slide1section11MGN 20x 1 +658,598 +968,757 +745,571
HK210610 slide1section12MGN 20x 1 +595,501
HK210610 slide1section9MGN 20x 1 +322,488
KO220210 slide2section6MGN 20x 1 +140,963
KO220210 slide2section8MGN 20x 1 -270,523
MG220818 slide1section10MGN 20x 1 -536,486
MG220818 slide1section11MGN 20x 1 +849,914 +943,1013 -705,745
MG220818 slide1section12MGN 20x 1 +578,725
MG220818 slide1section8MGN 20x 1 +764,1112
MG220818 slide1section9MGN 20x 1 +608,715
MG220818 slide2section1MGN 20x 1 -481,1185 -498,1185 +700,1003
MG221018B slide3section1MGN 20x 1 +802,904
MG221018B slide3section2MGN 20x 1 +648,1048 +1132,901
MG221018B slide3section3MGN 20x 1 +1093,1202 +896,1073
MG221018B slide3section4MGN 20x 1 +1142,1030 +1055,1093 +710,1433 -662,1557
MG221018B slide3section5MGN 20x 1 +1262,991
MG221018B slide3section6MGN 20x 1 -834,879
MG221018B slide3section7MGN 20x 1 +802,824 +690,1038
MG221018B slide3section8MGN 20x 1 -580,593
"""

# 001345, IC after tracer in the MGN: two draws; the mice of all three groups and channels without a tracer
_COLLICULUS = """
HK220615 slide1section6IC 20x 1 -1975,1127 -1100,1023 -1090,1346
HK220615 slide1section6IC 20x 2 +1498,809
HK220615 slide1section7IC 20x 1 +590,653 -1001,1324 -1257,185 +658,874 -1543,936 +1341,1428
HK220615 slide1section7IC 20x 2 +615,580 +588,1244 -1145,638 +936,1605 +1386,814 +1336,1020
HK220615 slide1section8IC 20x 1 -1204,1863 +911,891 -764,481 +824,1465 +777,1267
HK220615 slide2section1IC 20x 1 -1194,1709 +444,1018 -1006,1935 -1252,1341 +441,1572
HK220615 slide2section1IC 20x 2 +1249,747
HK220615 slide2section2IC 20x 1 +1048,1756 +1910,797 -1272,1813 -1572,946 +700,1674 -685,1152 -834,854 -981,762
HK220615 slide2section2IC 20x 1 -1381,1408 +737,1436 +1065,2015 -1620,1028 -1272,1980
HK220615 slide2section2IC 20x 2 -1068,603 -1617,1040 -1262,653 -871,1622
HK220615 slide2section3IC 20x 1 +426,1122 +1011,1460 +588,909 +1033,1289 -367,1605 -1095,1364
HK220615 slide2section3IC 20x 2 +406,1883 -1423,638
HK220615 slide2section4IC 20x 1 -1354,794 -931,909 -1341,1232 -603,1910 -697,2224
HK220615 slide2section4IC 20x 2 -491,2129 -1008,1376
HK220615 slide2section5IC 20x 1 -988,1851 -1244,1095 -1418,809 -740,1987 -1326,951 -1202,978 -1152,1657
HK220615 slide2section5IC 20x 2 -1098,993 +1371,1011 -1423,1006 +1284,2196 -1264,807
MG220216 slide2section2IC 20x 1 +1881,426
MG220216 slide2section2IC 20x 2 +2674,914 -1597,367
MG220216 slide2section3IC 20x 1 +1634,1557 -1187,329
MG220216 slide2section3IC 20x 2 +809,680
MG220216 slide2section4IC 20x 1 +1137,705 +1652,1058
MG220216 slide2section4IC 20x 2 -1416,1281 -1505,1679 -1334,1172
MG220216 slide2section5IC 20x 1 -1689,317 +740,981 +1403,1311 -1992,745
MG220216 slide2section5IC 20x 2 -1142,1567 -2268,359
MG220216 slide2section6IC 20x 1 -926,943 +1070,1105 +1130,782 +1023,943 -1341,573 +991,1030 -327,1662 +1175,1632
MG220216 slide2section6IC 20x 1 -1040,973
MG220216 slide2section6IC 20x 2 +976,1160 -1709,454 -1033,747 -978,1689 -1286,1272 -1359,372 +1145,650 +1490,658
MG220216 slide2section6IC 20x 2 -1199,575
MG220216 slide2section7IC 20x 1 -1483,933
MG220216 slide2section7IC 20x 2 -1187,1028 +1068,1881 -1513,754 -817,1234 -1309,1336 +1667,608 +996,1023
MG220301B slide2section2IC 20x 2 +924,707 -1620,1023
MG220301B slide2section4IC 20x 1 +904,2065
MG220301B slide2section4IC 20x 2 +1249,1304
MG220301B slide2section5IC 20x 1 -861,1443 +1107,787 +1249,742
MG220301B slide2section5IC 20x 2 +1103,1473 +16,1980 -1687,436 +1060,1107
MG220301B slide2section6IC 20x 1 +879,881 +988,732 +454,1381
MG220301B slide2section6IC 20x 2 +1078,717 +1378,613 -1100,792 -1580,538
MG220301B slide2section7IC 20x 1 -1630,237 -1219,163 +914,1028
MG220301B slide2section7IC 20x 2 +252,958
MG220301B slide2section8IC 20x 1 +774,973 -71,1533
MG220301B slide2section8IC 20x 2 +732,829
MG220301B slide2section9IC 20x 1 +787,1590
MG220318 slide1section10IC 20x 2 +1190,1346 +1418,608 +1103,1356 +1692,653
MG220318 slide1section9IC 20x 1 -444,613
MG220318 slide1section9IC 20x 2 +958,464 +1080,1048 -1053,1401 -720,1334
MG220318 slide2section1IC 20x 1 -1145,1075
MG220318 slide2section1IC 20x 2 +1560,625 +1938,844 +1194,1209
MG220318 slide2section2IC 20x 2 +1319,871 +1075,1595 +2010,362
MG220318 slide2section3IC 20x 2 +648,909
MG220405 slide1section2IC 20x 1 -1371,665 -1122,727
MG220405 slide1section4IC 20x 1 +829,459 +899,946 +1408,1495 +983,382 -1470,277 -1505,464
MG220405 slide1section5IC 20x 1 -1001,414 -1110,419 -1617,379 +946,451 +866,692
MG220405 slide1section6IC 20x 1 +1095,548 +342,1083 +1490,498 -1339,996 -305,1078
MG220405 slide1section7IC 20x 1 +1861,844 +1632,769 -799,563 +1304,469
MG220405 slide1section8IC 20x 1 -1304,789 -1669,807 -943,812 -1408,841
MG220512 slide1section10IC 20x 1 -1403,742 -583,1587 +1035,1789 -466,1557
MG220512 slide1section4IC 20x 1 -2114,1242 -2037,705
MG220512 slide1section4IC 20x 2 -2127,1222
MG220512 slide1section5IC 20x 1 -2390,1426 -1192,1468
MG220512 slide1section5IC 20x 2 +1876,1234
MG220512 slide1section6IC 20x 1 -484,1547 -1222,1664 -1160,1535 +909,1607 -543,1567 +1055,1319
MG220512 slide1section7IC 20x 1 +1088,1518 -1122,486 -1451,1185
MG220512 slide1section7IC 20x 2 -1080,461 -812,610
MG220512 slide1section8IC 20x 1 -1264,625 -1289,337 +1192,1145 -687,1438 -538,1020 -1080,1460 -449,1274
MG220512 slide1section8IC 20x 2 -1552,377 -1219,971 -1359,339
MG220512 slide1section9IC 20x 1 -856,1289 -1689,518 -1043,1011 -1030,1505 -1605,553 -1550,526 -563,1702
MG220513 slide1section3IC 20x 1 -11,1070 -1329,459 -1662,827 -148,894 -764,548 -163,730 -551,578 -24,1933 -183,834
MG220513 slide1section3IC 20x 1 -1100,474
MG220513 slide1section3IC 20x 2 -1294,449 -1746,841 -1759,986 -83,866 -548,578 -1759,951 -63,928 -1493,513 -11,1117
MG220513 slide1section3IC 20x 2 -150,866 -180,740 -1451,1550 -103,827 -26,1910
MG220513 slide1section4IC 20x 1 -2191,764 -1816,1620 -1592,1905
MG220513 slide1section4IC 20x 2 -859,1391
MG220513 slide1section5IC 20x 1 -789,523 -461,1247 -1329,230
MG220513 slide1section5IC 20x 2 -809,501
MG220513 slide1section6IC 20x 1 +1453,541 -1547,493
MG220513 slide1section6IC 20x 2 +921,1219
MG220513 slide1section7IC 20x 1 +1311,822 -1513,347 -1607,809
MG220615 slide1section10IC 20x 1 +1983,854 -2326,1289 -1843,431
MG220615 slide1section10IC 20x 2 -2388,630 -1809,1739 -2050,1766 -1900,1784 +901,2045 -1229,1702 -1928,1771 -1826,1821
MG220615 slide1section8IC 20x 1 +1043,889 +854,891
MG220615 slide1section8IC 20x 2 -1219,1063 -966,1078 -1562,961 +782,986 -1219,1386 -1421,963
MG220615 slide1section9IC 20x 1 -227,799
MG220615 slide1section9IC 20x 2 -1463,946 -804,513 +1649,1418 -595,1712 -1366,605
MG220615 slide2section1IC 20x 1 -1242,1881 -190,1272
MG220615 slide2section1IC 20x 2 +329,1366 +772,1744 -571,938 +546,1970 -14,1630 -526,1249 +988,1853 -1053,1401
MG220615 slide2section1IC 20x 2 +1157,1351
MG220615 slide2section2IC 20x 1 -518,1861 -720,1958
MG220615 slide2section2IC 20x 2 -1841,516 +844,1125 +518,1704 +1132,1247
MG220615 slide2section3IC 20x 2 -1378,575 -1804,2027 -1533,2040 -1518,1530 -1187,536 +1470,1704 +1587,1973 -1816,1254
MG220615 slide2section3IC 20x 2 +1043,998 -926,446
MG220615 slide2section4IC 20x 1 +906,896
MG220615 slide2section4IC 20x 2 -1155,558 -1070,1217 -814,1605 -802,1948 -1065,1547 -1095,1480 +1242,722 -1416,566
MG220615 slide2section4IC 20x 2 +682,1580
MG220615 slide4section3IC 20x 1 +968,387 +332,628 -588,414 -1756,849 -1577,752 -436,513 -518,655 +1702,680
MG220615 slide4section3IC 20x 2 -1771,1043
HK220615 slide1section6IC 20x 1 -685,1068
HK220615 slide1section6IC 20x 2 +1316,1001 -1441,1083
HK220615 slide1section7IC 20x 1 -1577,553 +558,1649
HK220615 slide1section7IC 20x 2 +1214,613 +1388,571 +697,1453 +1269,958 +938,814 +431,777 -1117,640 +1190,1364
HK220615 slide1section7IC 20x 2 +797,1694
HK220615 slide1section8IC 20x 1 +1679,1073 +745,1100 -1446,1451
HK220615 slide1section8IC 20x 2 -1167,399
HK220615 slide2section1IC 20x 1 -1110,1575 -1264,1759 -1199,1776 +1035,1615
HK220615 slide2section1IC 20x 2 -377,1896
HK220615 slide2section2IC 20x 1 -1595,1296 +516,1453 +1182,1625 +1229,1734 -827,866
HK220615 slide2section2IC 20x 2 -466,1533 -1145,541 +1712,1018 -1776,777 +1896,1048 -1915,675 -401,1823 -943,1329
HK220615 slide2section3IC 20x 1 +946,1080 +906,998 -334,1726
HK220615 slide2section3IC 20x 2 +948,1754 -411,968 -1127,571 +208,1525
HK220615 slide2section4IC 20x 1 -508,1769 -665,1503 -1237,1020 -1396,797 -1344,896
HK220615 slide2section4IC 20x 2 -874,1269 +1001,1704 -941,1475
HK220615 slide2section5IC 20x 1 -809,1873 -1306,953 -807,1997 -1190,869 -774,1985 -1187,933 -1192,1045 -1150,1043
HK220615 slide2section5IC 20x 1 -692,2162 -600,1756 -1373,919
HK220615 slide2section5IC 20x 2 -802,1284 -543,1781 +1279,2055 -677,1617 -1187,869 +759,1811 -717,1592 +1130,2231
HK220615 slide2section5IC 20x 2 -841,1667 -1132,1717 -812,1674 +496,1910 +817,1871
MG220216 slide2section2IC 20x 1 +2216,1060 +1436,1523 +1761,496 -1401,911 +1162,1391
MG220216 slide2section3IC 20x 1 -849,568 -1707,364 +1406,374 +2114,558 +648,819 -2007,953 +1851,1346
MG220216 slide2section4IC 20x 1 +2186,603 -2174,1055 -1262,695 -2122,948 -799,809 +1761,1219 +1550,479 +1702,1110
MG220216 slide2section5IC 20x 1 +1349,1582 +1503,1687 +1582,409 +1314,1085 +1351,1274 +1431,1632 +1515,1025 -1443,1468
MG220216 slide2section5IC 20x 1 -1590,426 +1381,682 -1779,933 +1433,1232 -1746,653 +1736,899 +1508,1237 +1540,481
MG220216 slide2section5IC 20x 1 +1085,901
MG220216 slide2section6IC 20x 1 +1766,648 -1286,481 +1217,630 +1120,1279 -1120,1361 -1011,1356 -1018,1480 +899,1107
MG220216 slide2section6IC 20x 1 +1416,496 +963,919 -1053,1122 +956,1170 +1150,598 -595,851
MG220216 slide2section7IC 20x 1 -824,854 +1070,1881 -983,839
MG220301B slide2section1IC 20x 2 +996,578 +655,705 -981,615
MG220301B slide2section2IC 20x 2 -1597,762 +1286,506
MG220301B slide2section3IC 20x 2 +1127,1498 +1881,822 +1498,556 +1786,1381 +1610,777 +1697,1075
MG220301B slide2section4IC 20x 2 -1324,1279 +1142,434 -1503,1505 +1943,886 +1796,827
MG220301B slide2section5IC 20x 2 -1279,1063 +1595,685 -1020,1659 +1605,819 +988,953
MG220301B slide2section6IC 20x 2 +1040,1003 +1836,566 +859,526 +1088,618 +1110,936 -56,1796 +1083,1040 +991,784
MG220301B slide2section7IC 20x 2 +938,474
MG220301B slide2section8IC 20x 2 +655,625 +774,787 +777,665
MG220301B slide2section9IC 20x 2 +653,685
MG220318 slide1section10IC 20x 2 +754,737 +1851,1214 -933,1523 +1505,834 -1058,1761 -1180,1495
MG220318 slide1section8IC 20x 2 +608,615 +767,710
MG220318 slide1section9IC 20x 2 -1008,1299
MG220318 slide2section1IC 20x 2 +1694,1602 -1403,1712 -1264,1905 -1764,1324 -439,2032
MG220318 slide2section2IC 20x 2 +1209,1493 +1987,633 -829,588
MG220318 slide2section3IC 20x 2 +1386,558 -1694,653 +1150,680
MG220405 slide1section2IC 20x 1 +665,1172 +1015,220 +650,339
MG220405 slide1section3IC 20x 1 +757,834 +1361,705 +1649,1510 +1649,620 +1207,638 -1644,1262 +1610,571 +1848,1035
MG220405 slide1section4IC 20x 1 +702,451 +841,382 +491,561 +511,566 +1630,841 -789,526 -1155,660
MG220405 slide1section5IC 20x 1 -1836,1137 +1704,484 -1712,839 -1505,1600 +1083,563 -1813,837 +1349,754 -1940,451
MG220405 slide1section5IC 20x 1 -841,434
MG220405 slide1section6IC 20x 1 +573,1008 +1279,1354 -1582,1073 +754,712 -1833,640 -484,973 +1033,551 +1478,789
MG220405 slide1section6IC 20x 1 -1557,827 +148,1987
MG220405 slide1section7IC 20x 1 +792,1891 -1403,419 -2067,491
MG220405 slide1section8IC 20x 1 -1008,715 -1799,593 -675,1006 -971,1321 -1339,1180
MG220405 slide1section9IC 20x 1 -526,931
MG220512 slide1section10IC 20x 1 -948,1851 -1371,807
MG220512 slide1section4IC 20x 1 -1920,1451 +921,1659
MG220512 slide1section4IC 20x 2 -2134,1229
MG220512 slide1section6IC 20x 1 -220,1518 -528,1257 -237,1356 -633,1610
MG220512 slide1section6IC 20x 2 -245,1267 -1078,1423 +329,1664
MG220512 slide1section7IC 20x 1 -772,1152 +1257,1543 +662,1545 -1070,1453 +1247,1580
MG220512 slide1section7IC 20x 2 -856,566
MG220512 slide1section8IC 20x 1 -1587,372 -1137,777 -943,1068 -1570,658 -643,998 +886,1262 -1100,921 -1088,715
MG220512 slide1section8IC 20x 1 +1222,971
MG220512 slide1section8IC 20x 2 -978,421 +1127,1595 -1465,364 -1567,379
MG220512 slide1section9IC 20x 1 -740,1147 -1669,675 -1448,556 -1627,397 -1523,531 -1520,561 -1585,528
MG220513 slide1section3IC 20x 2 -16,1008 -170,953
MG220513 slide1section4IC 20x 2 -1597,302 -1120,956 -1853,262 -1873,242
MG220513 slide1section5IC 20x 2 -1239,1234 -658,1351 -1326,1147 -1013,1274 -978,1388
MG220513 slide1section6IC 20x 2 +993,1739
MG220513 slide1section7IC 20x 2 -1647,329
MG220615 slide1section10IC 20x 1 +1418,1311 -1826,1821 +2423,1396 -1500,1704 -1903,1786 +2119,1033
MG220615 slide1section10IC 20x 2 +1684,1567 -1933,1639 -1796,1085
MG220615 slide1section8IC 20x 2 -772,603 -1244,802 -675,871 -1324,924
MG220615 slide1section9IC 20x 2 +1093,1391 -603,702 +1682,1575 +1791,1008 -1234,1254 +1823,1684 -1475,1789
MG220615 slide2section1IC 20x 1 +2000,794 +1761,424 +1973,973 +1222,2035
MG220615 slide2section1IC 20x 2 +640,1712 -921,1684 +1040,961 -2087,566 -426,630 -1043,1423 -1682,218
MG220615 slide2section2IC 20x 1 +1488,824 +1983,411 -1751,384 +794,2099 +807,496
MG220615 slide2section2IC 20x 2 +436,1453 +822,1349 +968,1712 -794,1550 +764,1239 +508,1547 -548,1674 +827,1669
MG220615 slide2section3IC 20x 1 +814,789 +1369,891 +1194,851
MG220615 slide2section3IC 20x 2 -916,638 -1908,1418 +1426,807 +1453,1707 -774,660 -1433,1309 +1177,1672
MG220615 slide2section4IC 20x 1 -459,1406 +1127,1702 -740,1612 +349,1590
MG220615 slide2section4IC 20x 2 -695,1958 -1167,620 +1045,837 -623,2025 +998,648 -1433,608 -996,824
MG220615 slide4section3IC 20x 1 -1580,1142 -1003,342 -354,660 -1667,484 -2040,834 -1264,1267 -1433,513 -1754,986
MG220615 slide4section3IC 20x 1 +1709,605 -1324,1344 -1048,695 -1050,928 -1774,1043 -1137,976
MG220615 slide4section3IC 20x 2 +523,1115
"""

# 001346, cochlear nucleus after tracer in the IC: 21 per group and nucleus
_COCHLEAR = """
HA240924 slide1section10contraCN 10x 0 -978,772
HA240924 slide1section10contraCN 10x 1 +908,673 -734,587 -959,799
HA240924 slide1section8contraCN 10x 0 -542,336
HA240924 slide1section8contraCN 10x 1 -815,593
HA240924 slide1section9contraCN 10x 0 +654,435 -547,317 +561,357 +922,437 -1026,796
HA240924 slide1section9contraCN 10x 1 +959,590 +561,357 -801,459 +999,499 -930,593
HA240924 slide2section1contraCN 10x 0 -841,670
HA240924 slide2section1contraCN 10x 1 +694,405 -579,250
HA240924 slide2section2contraCN 10x 0 -863,721 -874,1069
HA240924 slide2section2contraCN 10x 1 -1034,1072 +938,1141
HA240924 slide2section4contraCN 10x 0 +930,1294 -871,849 -892,954
HA240924 slide2section4contraCN 10x 1 +978,1334 +804,1486
HA240924 slide2section5contraCN 10x 0 -617,547 +678,1208 -684,617 -523,614 -906,1580
HA240924 slide2section5contraCN 10x 1 +681,1042 -718,1684 -938,1125
HA240924 slide2section6contraCN 10x 0 -215,1296 -191,1339
HA240924 slide2section6contraCN 10x 1 +194,785 -552,288 -191,1336 +138,900 +445,1005 +440,785 +148,737
HA240924 slide2section7contraCN 10x 0 +734,1138
HA240924 slide2section7contraCN 10x 1 -550,767
HA240924 slide2section8contraCN 10x 1 +338,994
HA240924 slide2section9contraCN 10x 1 +520,649 +301,459
HA241008 slide1section10contraCN 10x 0 -943,1090
HA241008 slide1section8contraCN 10x 0 -684,678
HA241008 slide1section9contraCN 10x 0 -1270,520 +777,670 +547,999
HA241008 slide2section10contraCN 10x 0 -1002,748
HA241008 slide2section1contraCN 10x 0 +978,1494 +849,421 -1034,1500
HA241008 slide2section2contraCN 10x 0 +871,705 +908,855 +847,1047 -986,1117 -852,759
HA241008 slide2section3contraCN 10x 0 +1021,1312 +935,1508 +839,1283 +943,689
HA241008 slide2section4contraCN 10x 0 +681,1933 +970,991 -1037,1088 -882,898
HA241008 slide2section5contraCN 10x 0 -1042,1173 -1047,1045 -991,1390
HA241008 slide2section6contraCN 10x 0 -1042,1513 -1050,1403
HA241115 slide1section10contraCN 10x 0 +991,1893
HA241115 slide1section6contraCN 10x 0 +1104,1429
HA241115 slide1section7contraCN 10x 0 -1207,1116
HA241115 slide1section8contraCN 10x 0 +217,439
HA241115 slide2section1contraCN 10x 0 -425,1172
HA241115 slide2section3contraCN 10x 0 +287,1265 -259,1020
HK210303 slide2section10CN 20x 0 +521,496
HK210303 slide2section8CN 20x 0 +491,779 -257,849
HK210303 slide2section9CN 20x 0 -1008,1080 -909,471
HK210303 slide3section3CN 20x 0 -444,556
HK210303 slide3section6CN 20x 0 -526,332
HK210304 slide3section3CN 20x 1 +252,1630
HK210304 slide3section4CN 20x 1 +799,1759
HK210304 slide3section6CN 20x 1 +752,702 -702,620
HK210304 slide3section8CN 20x 1 -702,1625
HK210304 slide3section9CN 20x 1 +583,1227
HK210304B slide2section10CN 20x 0 -300,247 +700,946
HK210304B slide2section4CN 20x 0 +444,971
HK210304B slide2section5CN 20x 0 +481,444
HK210304B slide2section9CN 20x 0 +894,844
HK241225 slide1section10contraCN 10x 0 -646,1195
HK241225 slide1section5contraCN 10x 0 +737,603 -510,443 -464,445 -1227,1021 -1023,761 -724,411
HK241225 slide1section7contraCN 10x 0 +1344,1320 +1262,1310
HK241225 slide1section8contraCN 10x 0 -486,1278
HK241225 slide1section9contraCN 10x 0 -954,1037
HK241225 slide2section2contraCN 10x 0 +844,1005
HK241227 slide1section10contraCN 10x 0 +801,1053 -922,930
HK241227 slide1section7contraCN 10x 0 -868,389 -531,325
HK241227 slide1section8contraCN 10x 0 +956,828 +716,440
HK241227 slide1section9contraCN 10x 0 +761,694 -686,791 -531,467
HK241227 slide2section1contraCN 10x 0 +403,804
HK241227 slide2section2contraCN 10x 0 -515,633 -381,935 +258,1039
HK241227 slide2section3contraCN 10x 0 +282,991 +352,365
HK241227 slide2section4contraCN 10x 0 +708,999
HK241227 slide2section5contraCN 10x 0 +930,769
HK241227 slide2section6contraCN 10x 0 +638,464 +716,973
HK241227 slide2section7contraCN 10x 0 +927,1446 +922,750
HK241227 slide2section9contraCN 10x 0 +333,973 +566,884
MG211106 slide1section4CN 20x 1 -707,1346 -364,397
MG211106 slide1section8CN 20x 1 -834,1294
MG230523 slide1section3contraCN 10x 0 -793,694
MG230523 slide1section5contraCN 10x 0 +562,923
MG230523 slide1section7contraCN 10x 0 -885,1092
MG230523 slide1section8contraCN 10x 0 -537,551 -617,890
MG230523B slide1section10contraCN 10x 0 -553,490 -639,763 -807,1420 -658,793 +774,1094 -559,457 +774,1530 -788,457
MG230523B slide1section10contraCN 10x 1 -771,1216 +945,998
MG230523B slide1section7contraCN 10x 0 -846,694 +818,1116
MG230523B slide1section7contraCN 10x 1 +807,763 -785,545 -744,647
MG230523B slide1section9contraCN 10x 0 -965,1144 -774,443 -656,1023 +744,1003
MG230523B slide1section9contraCN 10x 1 -821,368 -631,564 -711,407
MG230523B slide2section1contraCN 10x 0 -909,316
"""

# 001353, IC of the TRIO mice, spots above 15 SD: 14 per group and division
_TRIO = """
MG240214 slide1section8IC 5x 0 +3465,930 +2796,1203 +3454,560 +3166,1262
MG240214 slide2section2IC 5x 0 +3158,1332 +3638,582 +2669,250 +1430,1262
MG240214 slide2section4IC 5x 0 +2950,1011 +3174,630 +3004,585 +3363,1413 +4057,1216 +474,1200
MG240214 slide2section6IC 5x 0 +3881,1222 +3419,1230 +3687,998 +3457,965
MG240214 slide2section7ipsiIC 5x 0 +865,728
MG240607 slide4section7IC 5x 0 +4121,1160
MG240607 slide4section8IC 5x 0 +4035,1772 +3608,609
MG240607 slide5section2IC 5x 0 +2825,633 +2844,981 +2680,657
MG240607 slide5section3IC 5x 0 +3195,1462 +3905,1740
MG240609 slide1section6IC 5x 0 +1367,971 +647,1238 +784,911
MG240609 slide1section9IC 5x 0 +900,990 +401,1049 +317,1394 +852,2051 +3371,647 -1103,1902 +1071,1894 +331,1138
MG240609 slide1section9IC 5x 0 +641,547 +1808,1211
MG240609 slide2section1IC 5x 0 +855,1303 +3787,2118 +3174,512 +906,2183 -1154,1265 +1943,536
MG240609 slide2section5IC 5x 0 +919,1022
MG240609 slide2section7ipsiIC 5x 0 +544,520
MG240609 slide2section9ipsiIC 5x 0 +714,552
MG240903 slide2section2IC 5x 0 +3079,1124
MG240903 slide2section5IC 5x 0 +3781,768 +2466,593 +3090,1651 +4084,1249 +2863,1400
MG240903 slide2section6IC 5x 0 +1662,1011 +3168,1619 +4151,1592 +3525,1286 +4202,1802 +3241,1044
MG240920 slide1section7IC 5x 0 +2782,479 +2191,728 +2933,749 +2977,1268
MG240920 slide1section9IC 5x 0 +3506,1732 +3023,844 +1403,1362 +749,663 +2526,971
MG240920 slide2section2ipsiIC 5x 0 +1540,1916 +1324,749 +1340,657 +1367,701
MG240920 slide2section3ipsiIC 5x 0 +406,1071 +1286,1702 +738,625 +574,574
MG240920 slide2section5ipsiIC 5x 0 +703,668 +360,1400 +428,1430
MG240920 slide2section7ipsiIC 5x 0 +436,1035
MG240920 slide2section8ipsiIC 5x 0 +917,622 +709,641
"""


def _read(text):
    out = {}
    for l in text.strip().split("\n"):
        m, sample, acq, c, *p = l.split()
        xy, yes = out.setdefault((m, sample, acq, int(c)), ([], []))
        xy += [[float(v) for v in q[1:].split(",")] for q in p]
        yes += [q[0] == "+" for q in p]
    return {k: (np.array(a), np.array(b)) for k, (a, b) in out.items()}


SEEN = {"001344": _read(_THALAMUS), "001345": _read(_COLLICULUS), "001346": _read(_COCHLEAR), "001353": _read(_TRIO)}


def seen(d, n, c, xy):
    """Which of the detected spots `xy` (um) of channel `c` of image `n` were judged by eye, and the verdicts."""
    m, sample, acq = re.match(r"sub-(.*?)_sample-(.*?)_acq-(\d+x)", n).groups()
    p, yes = SEEN[d].get((m, sample, acq, c), (np.zeros((0, 2)), np.zeros(0, bool)))
    if not len(p) or not len(xy):
        return np.zeros(0, int), np.zeros(0, bool)
    r = np.hypot(*(p[:, None] - xy[None]).transpose(2, 0, 1))
    ok = r.min(1) < 2
    return r.argmin(1)[ok], yes[ok]


def features(x, px, xy, sd):
    """Nine measures of each spot that set a labelled cell apart from an edge, a vessel or texture: height in SD of the
    section; height over the noise within 40 um; height over the brightness of the section; how far the peak stands above
    the brightest point of a ring of 12 um and of 20 um; the brightness gradient across a ring of 35 um; the unevenness
    of the ring of 20 um; the darkest point of the ring of 35 um (tissue edge); and roundness."""
    if not len(xy):
        return np.zeros((0, 9))
    x = x.astype(np.float32)
    r, c = [np.clip((xy[:, i] / px).astype(int), 0, x.shape[1 - i] - 1) for i in (1, 0)]
    g = lambda s, **k: ndi.gaussian_filter(x, s / px, **k)
    d, soft, wide = g(3.5) - g(14), g(2.5), g(6)
    noise = np.sqrt(np.maximum(ndi.gaussian_filter(np.minimum(np.abs(d), np.percentile(np.abs(d), 99)) ** 2, 40 / px), 1e-6))
    t = np.linspace(0, 2 * np.pi, 16, endpoint=False)

    def ring(a, R):
        rr = np.clip((r[:, None] + R / px * np.sin(t)).round().astype(int), 0, x.shape[0] - 1)
        cc = np.clip((c[:, None] + R / px * np.cos(t)).round().astype(int), 0, x.shape[1] - 1)
        return a[rr, cc]
    near, mid, far = ring(soft, 12), ring(soft, 20), ring(wide, 35)
    peak, med = ndi.maximum_filter(soft, int(2 * round(4 / px) + 1))[r, c], np.median(x[x > 0])
    e = 1e-3 * med
    h = peak - np.median(mid, 1)
    H = [g(3.5, order=o)[r, c] for o in ((2, 0), (1, 1), (0, 2))]
    a, b = (H[0] + H[2]) / 2, np.sqrt(((H[0] - H[2]) / 2) ** 2 + H[1] ** 2)
    v = np.maximum(h, e)
    F = [np.log(sd), np.log(np.maximum(d[r, c], e) / noise[r, c]), np.log(v / med), (peak - near.max(1)) / v,
         (peak - mid.max(1)) / v, np.log((np.ptp(far, 1) + e) / v), np.log(mid.std(1) / v + .01),
         np.minimum(far.min(1) / med, 1.5), (a + b) / np.minimum(a - b, -1e-6)]
    return np.clip(np.array(F).T, -8, 8)


class Judge:
    """Logistic regression of the verdicts on the measures. `check` leaves each mouse out in turn."""

    def __init__(self, F, yes, mice):
        self.F, self.yes, self.mice = np.asarray(F), np.asarray(yes, bool), np.asarray(mice)
        self.model = self._fit(slice(None))

    def _fit(self, i):
        return make_pipeline(StandardScaler(), LogisticRegression()).fit(self.F[i], self.yes[i])

    def __call__(self, F):
        """Probability that each spot is a labelled cell."""
        return self.model.predict_proba(F)[:, 1] if len(F) else np.zeros(0)

    def check(self, name, among=slice(None)):
        p = np.zeros(len(self.yes))
        for a, b in LeaveOneGroupOut().split(self.F, self.yes, self.mice):
            p[b] = self._fit(a).predict_proba(self.F[b])[:, 1]
        y, q = self.yes[among], p[among] > .5
        print(f"{name}: {len(y)} spots judged by eye, {y.sum()} of them cells ({y.mean():.0%}); the learned rule on mice it "
              f"did not see: area under the curve {roc_auc_score(y, p[among]):.2f}, precision {y[q].mean():.2f}, recall {q[y].mean():.2f}")
        return p


def crop(a, x, px, xy, half=45.):
    """Draw 90 um around a spot, scaled to its peak, as it was seen when judged."""
    r, c, h = int(xy[1] / px), int(xy[0] / px), int(half / px)
    q = x[max(r - h, 0):r + h + 1, max(c - h, 0):c + h + 1].astype(float)
    r, c = min(r, h), min(c, h)
    a.imshow(q, cmap="gray", vmin=np.percentile(q, 2), vmax=q[max(0, r - 3):r + 4, max(0, c - 3):c + 4].max())


def crops(items, title, columns=30, most=30):
    """Two rows of crops, judged cells above and rejected spots below. items: channel image, um per pixel, x and y, verdict."""
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(2, columns, figsize=(columns * .62, 1.6))
    [a.axis("off") for a in ax.flat]
    for row, v in zip(ax, (True, False)):
        some = [q for q in items if q[3] == v]
        for a, q in zip(row, some[::max(1, len(some) // most)]):
            crop(a, *q[:3])
    fig.suptitle(title, fontsize=8)
    plt.subplots_adjust(0, 0, 1, .86, .04, .04)
    plt.show()


def edges(mask, step):
    """Outline of a mask on a grid of `step` um, as lines of points in um."""
    from skimage.measure import find_contours
    return [(q[:, ::-1] - 1) * step for q in find_contours(np.pad(mask, 1).astype(float), .5)] if mask.any() else []


def sheet(panels, title, columns=14, high=1.25, dpi=100):
    """A contact sheet. panels: image, um per pixel, percentile taken as white, lines [(points in um, colour)],
    dots [(points in um, colour)], text."""
    import matplotlib.pyplot as plt
    rows = -(-len(panels) // columns)
    fig, ax = plt.subplots(rows, columns, figsize=(18, rows * high * 18 / columns + .25), dpi=dpi, squeeze=False)
    [a.axis("off") for a in ax.flat]
    for a, (x, px, white, lines, dots, text) in zip(ax.flat, panels):
        f = max(1, int(8 / px))
        y = x[:x.shape[0] // f * f, :x.shape[1] // f * f].reshape(x.shape[0] // f, f, x.shape[1] // f, f).mean((1, 3))
        a.imshow(y, cmap="gray", vmin=np.percentile(y, 3), vmax=np.percentile(y, white), extent=(0, x.shape[1] * px, x.shape[0] * px, 0))
        for p, col in lines:
            a.plot(*np.asarray(p).T, color=col, lw=.6)
        for p, col in dots:
            if len(p):
                a.plot(*np.asarray(p).T, ".", color=col, ms=1.6)
        a.set_xlim(0, x.shape[1] * px); a.set_ylim(x.shape[0] * px, 0)
        a.set_title(text, fontsize=6, pad=1)
    fig.suptitle(title, fontsize=9)
    plt.subplots_adjust(0, 0, 1, 1 - .5 / (rows * high * 18 / columns + .25), .02, .1)
    plt.show()


def lead(a, b=None):
    """Mean lead and its standard error over mice: a[:, 0] over a[:, 1] in the same mice, or a over b in different mice."""
    if b is None:
        d = a[:, 0] - a[:, 1]
        return d.mean(), d.std(ddof=1) / len(d) ** .5
    return a.mean() - b.mean(), np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
