"""Group means printed in Supplementary Table 1 of Velasquez et al. (2024), as reference values.

Copied from the paper's Table_1.xlsx (sheets Comparison Waves and Difference waves), rounded to
four figures. They are shown beside this attempt's values and enter no result. `high` is the
supplement's `mus` and `low` its `nm`. Columns: task, wave, component, site, group, mean amplitude
(uV), peak amplitude (uV), latency (ms), slope (uV per ms), area under the curve (uV ms).
"""

import io

import pandas as pd

TEXT = """\
task,wave,component,site,group,mean,peak,latency,slope,area
Simon,congruent,N100,Cz,high,-2.21,-3.27,100.7,-0.08,52.07
Stroop,congruent,N100,Cz,high,-2.02,-3.36,106.9,-0.07,55.52
Simon,congruent,N100,Cz,low,-2.17,-3.46,107.7,-0.1,63.75
Stroop,congruent,N100,Cz,low,-1.79,-3.4,109.7,-0.09,51.39
Simon,congruent,N100,Fz,high,-2.11,-3.48,106.4,-0.07,44.04
Stroop,congruent,N100,Fz,high,-1.74,-3.26,107.6,-0.06,44.53
Simon,congruent,N100,Fz,low,-2.15,-3.83,110.2,-0.09,53.64
Stroop,congruent,N100,Fz,low,-1.8,-3.63,104.2,-0.12,44.32
Simon,congruent,N100,Pz,high,-0.34,-1.63,96.55,-0.1,43.63
Stroop,congruent,N100,Pz,high,-0.11,-1.5,99.82,-0.15,28.55
Simon,congruent,N100,Pz,low,-0.3,-1.96,95,-0.13,37.06
Stroop,congruent,N100,Pz,low,-0.53,-2.2,108.5,-0.12,41.62
Simon,incongruent,N100,Cz,high,-1.54,-2.87,109.1,-0.11,43.66
Stroop,incongruent,N100,Cz,high,-1.79,-3.66,119.1,-0.13,68.42
Simon,incongruent,N100,Cz,low,-2.43,-4.18,119.8,-0.1,78.06
Stroop,incongruent,N100,Cz,low,-2.24,-4.48,107.2,-0.08,66.31
Simon,incongruent,N100,Fz,high,-1.62,-3.38,115.3,-0.06,52.26
Stroop,incongruent,N100,Fz,high,-1.31,-3.65,120,-0.13,57.92
Simon,incongruent,N100,Fz,low,-2.1,-4.21,108.5,-0.11,70.95
Stroop,incongruent,N100,Fz,low,-2.38,-4.69,97.33,-0.14,60.57
Simon,incongruent,N100,Pz,high,0.15,-1.24,96.18,-0.12,39.69
Stroop,incongruent,N100,Pz,high,0.12,-1.83,108.7,-0.19,40.59
Simon,incongruent,N100,Pz,low,-0.68,-2.67,105,-0.16,40.59
Stroop,incongruent,N100,Pz,low,-0.65,-2.68,105.5,-0.08,59.41
Simon,congruent,P200,Cz,high,-0.14,1.22,184.2,0.08,185.7
Stroop,congruent,P200,Cz,high,3.9,5.47,205.3,0.17,282.9
Simon,congruent,P200,Cz,low,0.29,1.51,189.5,0.1,172.9
Stroop,congruent,P200,Cz,low,3.22,4.96,199.3,0.14,237.4
Simon,congruent,P200,Fz,high,-1.29,-0.31,176.4,0.05,136.7
Stroop,congruent,P200,Fz,high,4.02,5.56,205.8,0.2,313.7
Simon,congruent,P200,Fz,low,-0.96,0.05,180.8,0.09,162.6
Stroop,congruent,P200,Fz,low,3.25,4.75,200,0.11,191.8
Simon,congruent,P200,Pz,high,0.78,2.39,177.8,0.08,154.9
Stroop,congruent,P200,Pz,high,3.77,5.33,193.6,0.1,179.1
Simon,congruent,P200,Pz,low,0.62,2.48,175.8,0.08,131.7
Stroop,congruent,P200,Pz,low,3.34,5.17,191.7,0.11,223.4
Simon,incongruent,P200,Cz,high,0.44,2.01,186.4,0.1,182.3
Stroop,incongruent,P200,Cz,high,4.06,5.62,204.6,0.22,358.1
Simon,incongruent,P200,Cz,low,0.58,1.87,193.7,0.14,184
Stroop,incongruent,P200,Cz,low,3.12,4.91,197.2,0.14,230.8
Simon,incongruent,P200,Fz,high,-1.05,0.66,180.6,0.1,180
Stroop,incongruent,P200,Fz,high,4.23,6.44,214.6,0.22,366.4
Simon,incongruent,P200,Fz,low,-0.56,0.71,196,0.08,139.5
Stroop,incongruent,P200,Fz,low,3.1,4.85,187.2,0.14,175.8
Simon,incongruent,P200,Pz,high,1.26,3.2,179.1,0.07,165.2
Stroop,incongruent,P200,Pz,high,3.93,5.68,194.9,0.11,191.9
Simon,incongruent,P200,Pz,low,0.48,2.11,187.8,0.11,127.3
Stroop,incongruent,P200,Pz,low,3.38,5.07,188,0.14,221.8
Simon,congruent,P300,Cz,high,5.98,7.72,337.3,0.19,429.6
Stroop,congruent,P300,Cz,high,2.68,4.23,332,0.09,320.2
Simon,congruent,P300,Cz,low,5.92,6.9,356.3,0.13,411.4
Stroop,congruent,P300,Cz,low,3.09,4.79,354.8,0.08,451.6
Simon,congruent,P300,Fz,high,2.9,4.61,344.6,0.15,243.5
Stroop,congruent,P300,Fz,high,0.2,2.73,327.8,0.09,305.9
Simon,congruent,P300,Fz,low,2.03,3.26,341,0.11,215.7
Stroop,congruent,P300,Fz,low,0.04,2.18,345.7,0.06,399.7
Simon,congruent,P300,Pz,high,7.33,8.56,336.2,0.19,490.4
Stroop,congruent,P300,Pz,high,4.16,5.31,328.9,0.15,345.4
Simon,congruent,P300,Pz,low,7.22,8.41,359.5,0.15,480.1
Stroop,congruent,P300,Pz,low,4.8,6.31,359.2,0.11,445.2
Simon,incongruent,P300,Cz,high,3.53,6.22,344.4,0.15,322.3
Stroop,incongruent,P300,Cz,high,2.43,4.88,358.2,0.05,330.5
Simon,incongruent,P300,Cz,low,3.98,5.6,353.5,0.13,317.7
Stroop,incongruent,P300,Cz,low,2.23,4.06,339,0.07,391
Simon,incongruent,P300,Fz,high,0.34,3.16,343.8,0.15,192.1
Stroop,incongruent,P300,Fz,high,0.19,3.22,351.8,0.05,326.9
Simon,incongruent,P300,Fz,low,0.48,2.21,348,0.1,200.3
Stroop,incongruent,P300,Fz,low,-0.22,2.07,338.7,0.07,381.3
Simon,incongruent,P300,Pz,high,5.44,7.63,367.3,0.15,408
Stroop,incongruent,P300,Pz,high,3.8,5.79,353.8,0.06,342.4
Simon,incongruent,P300,Pz,low,5.43,7,354.8,0.17,402.6
Stroop,incongruent,P300,Pz,low,4.08,5.57,347,0.12,414
Simon,congruent,N450,Cz,high,-0.32,-0.89,433.3,-0.16,291.6
Stroop,congruent,N450,Cz,high,-0.4,-0.83,421.6,-0.1,268
Simon,congruent,N450,Cz,low,1.04,0.81,463.7,-0.12,285.6
Stroop,congruent,N450,Cz,low,-1.54,-1.13,463,-0.12,434.3
Simon,congruent,N450,Fz,high,-2.17,-2.75,443.1,-0.16,227.9
Stroop,congruent,N450,Fz,high,-3.83,-4.41,443.6,-0.12,265.9
Simon,congruent,N450,Fz,low,-1.49,-2.29,450.5,-0.11,203.2
Stroop,congruent,N450,Fz,low,-5.8,-5.33,449.2,-0.13,415.8
Simon,congruent,N450,Pz,high,1.41,1.22,473.6,-0.12,372.3
Stroop,congruent,N450,Pz,high,1.33,0.85,434.2,-0.08,327.2
Simon,congruent,N450,Pz,low,2.36,2.27,460.2,-0.11,404.7
Stroop,congruent,N450,Pz,low,0.92,1.48,469.3,-0.09,443.4
Simon,incongruent,N450,Cz,high,2.46,0.64,425.4,-0.12,281.9
Stroop,incongruent,N450,Cz,high,-0.08,-1.64,454,-0.11,290.4
Simon,incongruent,N450,Cz,low,2.57,1.15,438.5,-0.1,297.4
Stroop,incongruent,N450,Cz,low,-0.86,-2.68,439.5,-0.09,365.1
Simon,incongruent,N450,Fz,high,-0.31,-2.22,419.1,-0.17,171.5
Stroop,incongruent,N450,Fz,high,-3.55,-5.23,448,-0.14,309.5
Simon,incongruent,N450,Fz,low,-0.72,-3.03,430.2,-0.09,225.6
Stroop,incongruent,N450,Fz,low,-4.54,-6.2,437.7,-0.13,383.7
Simon,incongruent,N450,Pz,high,3.81,2.38,435.4,-0.14,408.9
Stroop,incongruent,N450,Pz,high,1.43,0.11,453.4,-0.09,307.1
Simon,incongruent,N450,Pz,low,3.52,2.4,447.7,-0.08,400.7
Stroop,incongruent,N450,Pz,low,1.44,0.02,438.5,-0.09,412.3
Simon,difference,N100,Cz,high,0.6651,0.6951,107.6,0.02247,83.94
Stroop,difference,N100,Cz,high,0.2287,0.3609,108.5,-0.003429,85.48
Simon,difference,N100,Cz,low,-0.2598,-0.6527,93.82,-0.08004,72.87
Stroop,difference,N100,Cz,low,-0.4488,-0.9328,110,-0.03131,74.68
Simon,difference,N100,Fz,high,0.4907,0.5996,109.1,0.003673,93.5
Stroop,difference,N100,Fz,high,0.4233,-0.06427,109.8,-0.02991,111.6
Simon,difference,N100,Fz,low,0.04947,0.2387,107.1,0.009459,91.21
Stroop,difference,N100,Fz,low,-0.5822,-1.06,99.17,-0.04416,86.82
Simon,difference,N100,Pz,high,0.4889,0.7112,107.6,0.04038,95.4
Stroop,difference,N100,Pz,high,0.2318,0.266,88.36,-0.01293,70.95
Simon,difference,N100,Pz,low,-0.3812,-0.6478,104.4,-0.01275,78.21
Stroop,difference,N100,Pz,low,-0.1229,-0.1777,104.8,-0.0303,74.72
Simon,difference,P200,Cz,high,0.5718,1.155,203.1,0.0418,154.2
Stroop,difference,P200,Cz,high,0.1543,0.07988,203.6,-0.03025,93.12
Simon,difference,P200,Cz,low,0.2819,1.073,195.6,0.03122,88.61
Stroop,difference,P200,Cz,low,-0.09499,0.4113,215.8,0.02135,85.89
Simon,difference,P200,Fz,high,0.2406,0.4686,215.1,0.01946,146.5
Stroop,difference,P200,Fz,high,0.2181,0.4604,198.7,0.03089,104.5
Simon,difference,P200,Fz,low,0.3956,1.057,200.9,0.05349,97.91
Stroop,difference,P200,Fz,low,-0.1479,-0.5885,221.7,-0.07108,94.66
Simon,difference,P200,Pz,high,0.4839,0.6587,217.3,-0.01187,142.1
Stroop,difference,P200,Pz,high,0.1582,0.4212,198.5,0.09871,81.35
Simon,difference,P200,Pz,low,-0.1458,-0.6637,220.2,-0.03053,127.3
Stroop,difference,P200,Pz,low,0.04224,0.4346,195,0.01995,81.83
Simon,difference,P300,Cz,high,-2.449,-3.116,341.5,-0.06374,214.9
Stroop,difference,P300,Cz,high,-0.2498,-0.811,352.7,0.002029,101.3
Simon,difference,P300,Cz,low,-1.937,-2.892,352.9,-0.04346,147.8
Stroop,difference,P300,Cz,low,-0.8555,-0.9817,356,0.003835,135.5
Simon,difference,P300,Fz,high,-2.553,-3.26,347.1,-0.06776,208
Stroop,difference,P300,Fz,high,-0.01156,-0.7511,356.2,0.02093,105.8
Simon,difference,P300,Fz,low,-1.551,-2.091,353.8,-0.0444,159.1
Stroop,difference,P300,Fz,low,-0.2606,0.6665,368,0.01827,140.1
Simon,difference,P300,Pz,high,-1.897,-2.777,336.4,-0.07008,168.4
Stroop,difference,P300,Pz,high,-0.3636,-1.166,362.4,-0.02837,80.75
Simon,difference,P300,Pz,low,-1.792,-2.767,345.3,-0.02199,157
Stroop,difference,P300,Pz,low,-0.7162,-1.121,350.8,-0.003134,94.36
Simon,difference,N450,Cz,high,2.782,4.518,493.6,0.1161,93.77
Stroop,difference,N450,Cz,high,0.326,0.6912,488.9,0.02736,88.84
Simon,difference,N450,Cz,low,1.528,2.025,485.1,0.06306,71
Stroop,difference,N450,Cz,low,0.6825,0.9245,492,0.004087,72.88
Simon,difference,N450,Fz,high,1.862,3.084,481.5,0.1158,101.5
Stroop,difference,N450,Fz,high,0.2776,1.024,472.9,0.05004,112.3
Simon,difference,N450,Fz,low,0.7725,1.522,466.5,0.0373,96.78
Stroop,difference,N450,Fz,low,1.254,1.756,486.3,0.008946,82.59
Simon,difference,N450,Pz,high,2.404,2.72,485.1,0.05572,94.28
Stroop,difference,N450,Pz,high,0.1042,-0.01149,482.7,0.006725,75.76
Simon,difference,N450,Pz,low,1.164,1.413,502.2,0.03611,88.08
Stroop,difference,N450,Pz,low,0.5194,0.5778,491.3,0.01735,76.59
"""


def table():
    return pd.read_csv(io.StringIO(TEXT))
