# karimi-rouzbahani-2025 · verifier-1 · run 53140873972

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '/dev/null' | head -80; wc -c paper/* *.py *.y* *.ipynb
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 30000 karimi-rouzbahani-2025.yaml
```

```
# Claims for Karimi-Rouzbahani & McGonigal (2025), "Directionality of neural activity in and out of
# the seizure onset zone in focal epilepsy", Network Neuroscience, doi:10.1162/netn_a_00454, tested
# on OpenNeuro ds004100 (the paper cites version 1.1.3).
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md. Nothing of the dataset's files was looked at.
#
# TEXT READ. The full text as served by PubMed Central (PMC12226147, JATS flattened): main text,
# Methods, legends. The supplement (PDF: Table S1, Text S1, Figures S1 to S5), read in full, with the
# Bayes factors (BF) and medians printed in Figures S1 to S5 read from the page images. The PDF of the
# main article was not supplied, so the numbers printed inside Figures 3 to 6 (each BF, each r and P of
# Figure 4, the median AUCs of Figure 6A) were not read. Claims on those figures rest on the text.
#
# CODE READ. github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity, commit
# 0ffc3fb5fc4d6cbc449b42e7ab4c3b57104fdc1e: ten MATLAB scripts (Pap_*.m) for plotting, statistics and
# classification, and Pap_method_visulisation.m, which repeats the preprocessing for one patient. It
# does NOT hold the scripts that ran PySpi, drew the channels or computed the node metrics. To see what
# the named toolboxes do, their public code was read: PySpi (github.com/DynamicsAndNeuralSystems/pyspi,
# tags v0.4 and v1.1.1, and CHANGELOG.md at 23d2e9f), the Brain Connectivity Toolbox (BCT, copy at
# github.com/brainlife/BCT 049f05b) and bayesFactor (github.com/klabhub/bayesFactor 8253c13).
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30001 karimi-rouzbahani-2025.yaml
```

```
es in terms of first passage time
    and clustering coefficient , with two connectivity measures higher for SOZ and one higher for
    non-SOZ
  data: with_labels
  criterion: Ictal first passage time and clustering coefficient by M1 to M6, tested by M7, counting
    measures with BF > 10 in each direction. The measures are named only in Figure 5B, which was not
    read. The counts can be read as (a) two and one for each metric, or (b) two and one over the two
    metrics together. Reproduced when the counts match under either; partially reproduced when, for at
    least one metric, measures with BF > 10 exist in both directions. Run under both readings of O1, O3
    and O4.
- id: fig6a-interictal-above-chance
  statement: A random forest on the six node metrics of the 13 measures tells SOZ from non-SOZ contacts
    above chance from interictal data, at the group level.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 1; Figure 6A
  quote: There was evidence (BF > 10) for above-chance (i.e., AUC > 0.5) localisation of the SOZ in both
    interictal and ictal periods at the group level
  data: with_labels
  criterion: Within each patient, the 78 absolute metrics of M5 per contact, with the contacts of all
    interictal recordings and epochs pooled as observations
    (Pap_Classification_of_channels_usampling_pooled_trials_epchs.m) and z-scored. Random forest of 50
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt | head -c 29500
```

**Agent calls Bash**

```bash
cat seeg_flow.py
```

Result: not kept, because it reads the paper's text.

```
"""Loading, contact selection, network metrics and statistics for OpenNeuro ds004100 (v1.1.3).

Karimi-Rouzbahani & McGonigal (2025), Network Neuroscience, doi:10.1162/netn_a_00454. Everything is
streamed from the snapshot's pinned addresses; nothing is written to disk.

Where the parameters come from (claims file, M1 to M7, which cites the paper and its code
github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity at 0ffc3fb):
- 256 Hz, 55 to 65 Hz bandstop after resampling, on the window the code cuts (the first 120 s of an
  interictal file; an ictal file from 4 s before onset to 4 s after the end): Methods, Preprocessing,
  and Pap_method_visulisation.m. The filter's design is a standard choice: a zero-phase Kaiser FIR with
  60 dB stopband and 0.75 Hz transitions, which are MATLAB bandstop's defaults as understood here.
- Three 2 s epochs per recording: Methods, Calculation of Directed Connectivity Measures.
- Contacts: good status, with coordinates; SOZ when status_description contains "soz"; non-SOZ ones from
  grey matter at 10 mm or more from contacts kept before them in file order; 30 in all, 10 random
  draws: Methods, Preprocessing, and Pap_method_visulisation.m.
- Grey matter: the Harvard-Oxford subcortical atlas (atlas 3 of mni2atlas), most probable label at the
  contact's voxel, not white matter and not unlabelled, as the code does. Here the same FSL atlas's
  maximum-probability volume (threshold 0, 1 mm) comes from TemplateFlow, pinned by object version.
- Node metrics: BCT's strengths_dir, mean_first_passage_time, clustering_coef_wd, charpath on
  distance_wei, betweenness_wei (Methods, Node Metrics).
[... 497 more lines not kept]
```

**Agent calls Bash**

```bash
cat study.py forest.py
```

**Agent calls Bash**

```bash
cat pairwise.py
```

```
"""From node metrics to the tested numbers: group values, correlations, classification, contributions.

Works on the dictionaries seeg_flow.analyse_patient returns. Definitions are those of the claims file
(M5 to M7 and the readings O1 to O4, which cite the paper and its code). A reading is a short string:
"" is the main one, and the letters it holds switch a detail to its reading (b): "1" PySpi's old
orientation of DTF, DCOH, PDCOH and SGC; "2" weights passed as lengths; "3" passage time to the contact;
"4" a random 30 contacts for the patient with 30 or more SOZ contacts.
"""
import numpy as np
import pandas as pd
from scipy.stats import pearsonr

import forest
import pairwise as pw
import seeg_flow as sf

M13 = pw.MEASURES                                   # the paper's measures; sf.MEASURES adds variants
NODE = ["in", "out", "fpt", "cc", "ecc", "btw"]     # the paper's six node metrics
FREQ = ["GD", "PSI", "DTF", "DCOH", "PDCOH", "SGC"]
SPEC = np.array([m in pw.SPECTRAL_T for m in sf.MEASURES])
[... 444 more lines not kept]
```

```
"""The 13 directed connectivity measures of PySpi, rewritten for speed (Karimi-Rouzbahani 2025).

Each function gives, for one 2 s epoch of N contacts, an N x N matrix W with W[i, j] the measure from
contact i to contact j. They follow PySpi v1.1.0 (2024-05-21, the last release before the paper's code
was uploaded on 2024-07-31; its definitions of these measures are the same in v0.4 to v1.1.1) and the
packages it calls: cdt 0.5.23 (ANM, CDS, IGCI, RECI) and spectral_connectivity 1.1.2 (the spectral
measures). Agreement with those packages was checked while preparing the entry and is not run here; the
notebook checks on simulated signals that W[i, j] is the influence of i on j.

Where the parameters come from:
- z-scoring (ddof 1) and linear detrending of each epoch: PySpi's default (pyspi/data.py).
- CCE and DI: Gaussian estimator and history length 10, from the paper's Text S1 (PySpi's default is 5,
  kept as the variants CCE5 and DI5).
- SGC: nonparametric, mean over frequencies (Text S1 and Methods).
- All spectral measures: full band, averaged over frequency (Methods, Calculation of Directed
  Connectivity Measures). Tapers (time half-bandwidth 3, 5 tapers) are the packages' defaults.
- LMFIT: ridge regression with penalty 1 (Text S1, scikit-learn's default penalty).
"""
import numpy as np
from numba import njit
[... 523 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json
nb=json.load(open('reproduce_karimi_rouzbahani_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- OUT', list(o.get('data',{}).keys())); print(t)
E
python3 $TMPDIR/nb.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
2778  26098 200450 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Karimi-Rouzbahani & McGonigal (2025) from OpenNeuro ds004100

Paper. Karimi-Rouzbahani H, McGonigal A (2025), "Directionality of neural activity in and out of the seizure onset zone in focal epilepsy", Network Neuroscience, [doi:10.1162/netn_a_00454](https://doi.org/10.1162/netn_a_00454).

Dataset. OpenNeuro ds004100, the HUP intracranial EEG dataset, snapshot 1.1.3 ([doi:10.18112/openneuro.ds004100.v1.1.3](https://doi.org/10.18112/openneuro.ds004100.v1.1.3)). It is the version the paper cites and also the newest published one. Every file is streamed from the snapshot's pinned addresses.

Claims file. `claims/karimi-rouzbahani-2025.yaml`, written from the full text on PubMed Central (PMC12226147), the supplement (Table S1, Text S1, Figures S1 to S5) and the authors' code at commit 0ffc3fb. The numbers printed inside Figures 3 to 6 were not available to its writer.

Outside inputs. The Harvard-Oxford subcortical atlas (from TemplateFlow, pinned by object version) labels the tissue at each contact, as the paper's method asks. Public code was read to rewrite the measures: PySpi v1.1.0, cdt 0.5.23, spectral_connectivity 1.1.2, the Brain Connectivity Toolbox (BCT) and bayesFactor.

The idea. In each 2 s epoch, 13 directed connectivity measures give a contact by contact matrix. Node metrics of that matrix (in strength, out strength and four others) are compared between the seizure onset zone (SOZ) and other contacts. The paper reports that the SOZ receives more between seizures ("sink") and sends more during them ("source").

Readings. The claims file names details the paper leaves open. They are written below as:
- O1, the direction of the matrices of DTF, DCOH, PDCOH and SGC. (a) in strength is what a contact receives, as the Methods define it; (b) PySpi's output of the time, which is the transpose for these four, is used unchanged, so in and out are exchanged.
- O2, lengths for shortest paths.
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29500
```

```
s in mid file, status good

--- OUT []
HUP160 ictal 1: RL1 ranges -34844.0 to -34844.0 uV over 10 s in mid file, status good

--- OUT []
HUP160 ictal 2: RL1 ranges -34844.0 to -34844.0 uV over 10 s in mid file, status good

--- OUT []
HUP160 ictal 3: RL1 ranges -34844.0 to -34844.0 uV over 10 s in mid file, status good

--- OUT []
HUP160 interictal 1: RL1 ranges -169.4 to 614.9 uV over 10 s in mid file, status good

--- OUT []
HUP160 interictal 2: RL1 ranges -264.0 to 259.4 uV over 10 s in mid file, status good


##### [16] markdown
### One recording of HUP180 lists two SOZ contacts where the others list eight
[... 476 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/nb.txt | head -c 29500
```

```
if m == "PDCOH":                                            # the same point as DTF
            continue
        named = (p, k, m) in EIGHT
        a.plot(x[m], y[m], "o", color=ORANGE if named else GREY)
        a.annotate("DTF, PDCOH" if m == "DTF" else m, (x[m], y[m]), xytext=(4, 3) if m not in ("DI", "DTF", "RECI", "SGC") else (4, -9), textcoords="offset points", fontsize=8)
    l = 1.15 * max(x.abs().max(), y.abs().max())
    a.plot([-l, l], [-l, l], color="k", lw=.6, ls="--"); a.axhline(0, lw=.6, color="k"); a.axvline(0, lw=.6, color="k")
    a.set(xlabel="Engel I, SOZ minus non-SOZ", ylabel="Engel II-IV, SOZ minus non-SOZ")
    a.set_title(f"{p} {k} strength (orange: the paper's effects)", fontsize=10)
plt.tight_layout(); plt.show()
--- OUT []
patients: 36 Engel I, 19 Engel II-IV

interictal in strength, signed BF and difference
         I BF  I diff II-IV BF  II-IV diff
ANM      6.6+   0.062    17.1+       0.060
IGCI   0.263-  -0.006   0.449-      -0.021
CDS     7.44-  -0.071     2.8-      -0.066
RECI   0.366+   0.027   0.502+       0.034
CCE    0.424+   0.032    7.02+       0.080
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/nb.txt | head -c 29500
```

```
3                     0            0.537+
IGCI     -0.118                     1                     1            0.154-
CDS       0.154                     8                     0             2.19+
RECI      0.258                     7                     0             1.76+
CCE       0.221                     7                     1              1.6+
DI        0.564                    13                     0            2e+05+
GD        0.175                     8                     0            0.515+
PSI       0.213                     5                     1             1.98+
DTF      -0.400                     1                     2             8.95-
DCOH     -0.005                     2                     1            0.151+
PDCOH    -0.400                     1                     2             8.95-
SGC      -0.066                     1                     2            0.161-
LMFIT     0.690                    17                     0            3e+08+

--- OUT ['image/png', 'text/plain']
<Figure size 576x216 with 1 Axes>

##### [37] code
def f(r, s):
    hi, lo = higher(G("interictal", "fpt", r, s)[1])
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +117501 $TMPDIR/nb.txt | head -c 29500
```

```
5+     0.274+       0.168+      0.012         30/54
criterion applied to each reading (claim's own seed):
  main (all a)     partially_reproduced  passage time higher ['ANM', 'RECI', 'SGC', 'LMFIT'], lower ['IGCI', 'CDS']; clustering higher ['ANM', 'RECI', 'DCOH', 'SGC', 'LMFIT'], lower ['IGCI']
  1b               partially_reproduced  passage time higher ['ANM', 'RECI', 'LMFIT'], lower ['IGCI', 'CDS']; clustering higher ['ANM', 'RECI', 'DCOH', 'SGC', 'LMFIT'], lower ['IGCI']
  3b               partially_reproduced  passage time higher ['IGCI', 'CDS'], lower ['ANM', 'RECI', 'SGC', 'LMFIT']; clustering higher ['ANM', 'RECI', 'DCOH', 'SGC', 'LMFIT'], lower ['IGCI']
  4b               partially_reproduced  passage time higher ['ANM', 'RECI', 'SGC', 'LMFIT'], lower ['IGCI', 'CDS']; clustering higher ['ANM', 'RECI', 'DTF', 'DCOH', 'PDCOH', 'SGC', 'LMFIT'], lower ['IGCI']
  1b 3b            partially_reproduced  passage time higher ['IGCI', 'CDS'], lower ['ANM', 'RECI', 'LMFIT']; clustering higher ['ANM', 'RECI', 'DCOH', 'SGC', 'LMFIT'], lower ['IGCI']
  1b 4b            partially_reproduced  passage time higher ['ANM', 'RECI', 'DCOH', 'LMFIT'], lower ['IGCI', 'CDS']; clustering higher ['ANM', 'RECI', 'DTF', 'DCOH', 'PDCOH', 'SGC', 'LMFIT'], lower ['IGCI']
  3b 4b            partially_reproduced  passage time higher ['IGCI', 'CDS'], lower ['ANM', 'RECI', 'SGC', 'LMFIT']; clustering higher ['ANM', 'RECI', 'DTF', 'DCOH', 'PDCOH', 'SGC', 'LMFIT'], lower ['IGCI']
  1b 3b 4b         partially_reproduced  passage time higher ['IGCI', 'CDS'], lower ['ANM', 'RECI', 'LMFIT']; clustering higher ['ANM', 'RECI', 'DTF', 'DCOH', 'PDCOH', 'SGC', 'LMFIT'], lower ['IGCI']
five seeds, deciding reading:
  seed +0     partially_reproduced  passage time higher ['ANM', 'RECI', 'SGC', 'LMFIT'], lower ['IGCI', 'CDS']; clustering higher ['ANM', 'RECI', 'DCOH', 'SGC', 'LMFIT'], lower ['IGCI']
  seed +1000  partially_reproduced  passage time higher ['ANM', 'RECI', 'SGC', 'LMFIT'], lower ['IGCI', 'C
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +147001 $TMPDIR/nb.txt | head -c 29500
```

```
no outlier rule  median (d)  BF (a,c)  BF (b,c)  BF (a,d)   median (c), five seeds
interictal    1 early 52   0.69       0.732            0.731       0.785  4.41e+12  1.66e+09  5.53e+15 0.73 0.71 0.71 0.72 0.70
interictal    1   mid 52   0.76       0.752            0.752       0.835  1.35e+15  5.68e+12  1.65e+17 0.75 0.75 0.77 0.79 0.77
interictal    1  late 52   0.71       0.778            0.778       0.792  5.03e+18  1.47e+13  3.89e+22 0.78 0.78 0.76 0.76 0.76
interictal    2 early 51   0.69       0.738            0.738       0.785   6.8e+12  4.42e+09  3.41e+15 0.74 0.73 0.72 0.72 0.73
interictal    2   mid 51   0.69       0.733            0.733       0.789  1.73e+14  6.41e+10  9.36e+16 0.73 0.75 0.71 0.72 0.72
interictal    2  late 51   0.67       0.725            0.725       0.793  2.64e+15   1.7e+12  1.74e+18 0.72 0.74 0.73 0.73 0.75
     ictal    1 early 52   0.77       0.815            0.815       0.843  1.15e+15  5.57e+11     8e+17 0.81 0.82 0.80 0.82 0.78
     ictal    1   mid 52   0.72       0.789            0.789       0.853  6.31e+17  1.24e+13   6.4e+22 0.79 0.79 0.80 0.79 0.78
     ictal    1  late 52   0.72       0.813            0.813       0.852  3.36e+17  1.04e+13  2.48e+19 0.81 0.82 0.82 0.83 0.82
     ictal    2 early 49   0.77       0.758            0.758       0.825  3.34e+17  9.47e+12   1.9e+20 0.76 0.77 0.75 0.76 0.74
     ictal    2   mid 49   0.78       0.793            0.769       0.856  3.62e+14  1.33e+10  9.11e+13 0.79 0.80 0.80 0.82 0.78
     ictal    2  late 49   0.71       0.812            0.812       0.828  3.78e+14  3.68e+11  1.38e+17 0.81 0.78 0.81 0.79 0.78
     ictal    3 early 44    0.8       0.797            0.797       0.836  5.71e+12  7.69e+09  2.86e+13 0.80 0.80 0.80 0.78 0.81
     ictal    3   mid 44   0.78       0.796            0.796       0.882  1.79e+17   8.6e+11  1.19e+18 0.80 0.81 0.82 0.80 0.80
     ictal    3  late 44   0.76       0.761            0.761       0.822  3.55e+15  4.14e+11   1.4e+19 0.76 0.76 0.77 0.79 0.
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +176501 $TMPDIR/nb.txt
```

```
88     2e+02  4.6e+04          
values per group and dropped as outliers: {'ANM': (322, 2), 'IGCI': (324, 0), 'CDS': (324, 0), 'RECI': (323, 1), 'CCE': (323, 1), 'DI': (324, 0), 'GD': (324, 0), 'PSI': (323, 1), 'DTF': (324, 0), 'DCOH': (321, 3), 'PDCOH': (324, 0), 'SGC': (324, 0), 'LMFIT': (316, 8)}
criterion applied to each reading (claim's own seed):

--- OUT []
  main (all a)     not_reproduced        DI beats ['IGCI', 'GD'], ANM beats ['IGCI', 'GD'], two highest medians ['LMFIT', 'DCOH'], SGC below ['DCOH', 'LMFIT']
  1b               not_reproduced        DI beats ['GD'], ANM beats ['IGCI', 'GD', 'PSI'], two highest medians ['LMFIT', 'DCOH'], SGC below ['DCOH', 'LMFIT']
  2b               not_reproduced        DI beats ['IGCI'], ANM beats ['IGCI', 'CCE', 'GD', 'PSI'], two highest medians ['LMFIT', 'DI'], SGC below ['LMFIT']
  3b               not_reproduced        DI beats ['IGCI', 'GD'], ANM beats ['IGCI', 'GD', 'PSI'], two highest medians ['LMFIT', 'DCOH'], SGC below ['DCOH', 'LMFIT']
  4b               not_reproduced        DI beats ['IGCI', 'GD'], ANM beats ['IGCI', 'GD'], two highest medians ['LMFIT', 'DCOH'], SGC below ['DCOH', 'LMFIT']
five seeds, deciding reading:
  seed +0     not_reproduced        DI beats ['IGCI', 'GD'], ANM beats ['IGCI', 'GD'], two highest medians ['LMFIT', 'DCOH'], SGC below ['DCOH', 'LMFIT']
  seed +1000  not_reproduced        DI beats ['GD'], ANM beats ['IGCI', 'GD'], two highest medians ['LMFIT', 'DI'], SGC below ['DCOH', 'LMFIT']
  seed +2000  not_reproduced        DI beats ['IGCI', 'GD'], ANM beats ['IGCI', 'GD', 'PSI'], two highest medians ['LMFIT', 'DI'], SGC below ['DCOH', 'LMFIT']
  seed +3000  not_reproduced        DI beats ['GD'], ANM beats ['IGCI', 'GD'], two highest medians ['LMFIT', 'DI'], SGC below ['DCOH', 'LMFIT']
  seed +4000  not_reproduced        DI beats ['GD'], ANM beats ['IGCI', 'GD', 'PSI'], two highest medians ['LMFIT', 'DI'], SGC below ['DCOH', 'LMFIT']

--- OUT []
OUTCOME fig6b-measures-di-anm not_reprod
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import numpy,scipy,numba,pandas,nibabel,sklearn;print('ok')"; pip list 2>/dev/null | egrep -i 'numba|nibabel|scikit|pyspi|pingouin|spectral'
mkdir -p $TMPDIR/gh; cd $TMPDIR/gh
B=https://raw.githubusercontent.com
curl -sS -m 30 -o m.m "$B/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity/0ffc3fb5fc4d6cbc449b42e7ab4c3b57104fdc1e/Pap_method_visulisation.m"; wc m.m
curl -sS -m 30 -o anova.m "$B/klabhub/bayesFactor/8253c13/+bf/anova.m"; wc anova.m
curl -sS -m 30 -o inv.m "$B/klabhub/bayesFactor/8253c13/+bf/+internal/scaledInverseChiPdf.m"; head -c 1500 inv.m
curl -sS -m 30 -o an.m "$B/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity/0ffc3fb5fc4d6cbc449b42e7ab4c3b57104fdc1e/Pap_Classification_of_channels_usampling_plotting_ANOVA.m"; wc an.m
curl -sS -m 30 -o info.py "$B/DynamicsAndNeuralSystems/pyspi/v1.1.0/pyspi/statistics/infotheory.py"; wc info.py
curl -sS -m 30 -o graphql.json -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds004100\",tag:\"1.1.3\"){files(recursive:true){filename size directory urls}}}"}' https://openneuro.org/crn/graphql; wc -c graphql.json
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/gh; grep -n -i "scale" anova.m | head -30; echo ----; cat m.m | sed -n 1,330p
```

```
46:% 'scale' - The scale of the distribution of the prior effects. [sqrt(2)/2)
47:% 'randomEffectsScale' - The scale of the distribution of prior random
49:%           effects so the scale defaults to sqrt(2).
50:% 'continuousScale' The scale of the distribution of the prior effects for
60:% Note on Scales:
61:% Either a single scale should be specified, or one scale per group of covariates
62:% that share a prior.  Also note that the definition of scale is not the
63:% same in every paper and other software packages (e.g. JASP) may parameterize a scale 
89:p.addParameter('scale',sqrt(2)/2,@isnumeric);
90:p.addParameter('randomEffectsScale',sqrt(2),@isnumeric); % Wide scale by default for RE.
91:p.addParameter('continuousScale',1,@(x) (isscalar(x) && isnumeric(x))); % Default for continuous
155:if isscalar(p.Results.randomEffectsScale)
156:    reScale= cell(1,nrRePriors);
157:    [reScale{:}]= deal(p.Results.randomEffectsScale);% separate effects, but same scale
159:    reScale = num2cell(p.Results.randomEffectsScale); % One scale for each effect
160:    assert(numel(reScale)==nrRePriors,'The number of randomEffectScales (%d) should match the number of random effects grouping variables (%d) (or be a scalar)',numel(reScale),nrRePriors);
187:if isscalar(p.Results.scale)
188:    categoricalScale= cell(1,nrCategoricalSharedPriors);
189:    [categoricalScale{:}] =deal(p.Results.scale);
191:    categoricalScale = num2cell(p.Results.scale);
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gh; sed -n 1,239p an.m | cut -c1-220; echo; grep -n "class\|def \|return\|entropy" info.py | head -150
```

```
%% BF Anova 4 factors
clc;
clear all;
close all;
addpath(genpath('bayesFactor-master'))
participants_info=tdfread(['F:\RESEARCH\Hamid\Multicentre dataset\ds004100\participants.tsv']);
subjects_analysed=[1:25 27:40 42:45 47:58]; % already remove 41 becuase "data" does not exist

ictal_or_inter='ictal';
t=0;
if strcmp(ictal_or_inter,'ictal')
    load(['Connectiv_classif_oversamp_pooled_Seizure.mat']);
elseif strcmp(ictal_or_inter,'interictal')
    load(['Connectiv_classif_oversamp_pooled_Interictal.mat']);
end

t=t+1;
ff=1; % 1= all feaures included
iter_equalis=1;
iter_rand=1;
[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v && v/bin/pip -q install numpy scipy numba pandas nibabel requests scikit-learn 2>&1 | tail -2; v/bin/python -c "import numpy,numba,sklearn;print(numpy.__version__)"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
2.5.5
Shell cwd was reset to
```

**Agent**

The code, Bayes-factor scale and DI/CCE definitions match so far. Next I'm checking contact selection, archive metadata and the helper functions.

**Agent calls Bash**

```bash
cd $TMPDIR/gh; sed -n 330,634p m.m
```

```
end

%% Removing extra charecters from channel names: both spike detected and original ones
% From the channels included in spike detection
for ch=1:length(channels_id)
    newStr = erase(channels_id{1,ch},"EEG ");
    channels_id_pruned{1,ch} = erase(newStr,"-Ref");
end
clearvars newStr
% now from the original data labels
for ch=1:size(electrode_loc_info.x0xEF0xBB0xBFname,1)
    newStr = erase((electrode_loc_info.x0xEF0xBB0xBFname(ch,:)),"EEG ");
    rsd_str=erase(newStr,"-Ref");
    electrode_loc_info_pruned.x0xEF0xBB0xBFname(ch,1:length(rsd_str)) = rsd_str;
end
channels_id=channels_id_pruned;
electrode_loc_info.x0xEF0xBB0xBFname=electrode_loc_info_pruned.x0xEF0xBB0xBFname;
clearvars channels_id_pruned electrode_loc_info_pruned

%% First finding channels used in analysis
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/meta.py <<'E'
import json,io,sys,collections
from concurrent.futures import ThreadPoolExecutor
import pandas as pd, requests, numpy as np
F={f['filename']:f for f in json.load(open(sys.argv[1]))['data']['snapshot']['files'] if not f['directory']}
g=lambda n: pd.read_csv(io.BytesIO(requests.get(F[n]['urls'][0],timeout=60).content),sep='\t',encoding='utf-8-sig')
p=g('participants.tsv'); print(p.columns.tolist()); print(p.target.value_counts(dropna=False).to_dict())
print(p[~p.target.isin(['FRONTAL','TEMPORAL','MTL'])].to_string())
edf=[n for n in F if n.endswith('_ieeg.edf')]
print(len(edf), sum('ictal' in n and 'interictal' not in n for n in edf))
subs=sorted({n[4:10] for n in edf})
def one(s):
    ch=sorted(n for n in F if n.startswith(f'sub-{s}/') and n.endswith('_channels.tsv'))[0]
    el=[n for n in F if n.startswith(f'sub-{s}/') and n.endswith('electrodes.tsv')][0]
    c,e=g(ch),g(el); d=c.merge(e[['name','x','y','z']],on='name',how='left')
    z=d.status_description.astype(str).str.contains('soz'); good=d.status=='good'
    q=good&d.x.notna()
    X=d.loc[q,['x','y','z']].to_numpy(float); zz=z[q].to_numpy()
    nn=np.nan
    if zz.sum()>1:
        D=np.linalg.norm(X[zz][:,None]-X[zz][None],axis=2); np.fill_diagonal(D,np.inf); nn=np.median(D.min(1))
    return s,int(z.sum()),int((z&good).sum()),int((z&q).sum()),nn
with ThreadPoolExecutor(12) as ex: R=list(ex.map(one,subs))
t=pd.DataFrame(R,columns=['sub','soz','soz_good','soz_used','nn_mm']).set_index('sub')
print(t[t.soz_good!=t.soz_used].to_string()); print('bad soz',t[t.soz!=t.soz_good].to_string())
print('median nearest SOZ-SOZ distance mm',t.nn_mm.median(), 'patients under 10mm',(t.nn_mm<10).sum())
E
$TMPDIR/v/bin/python -I $TMPDIR/meta.py $TMPDIR/gh/graphql.json
```

```
['participant_id', 'age', 'sex', 'hand', 'outcome', 'engel', 'therapy', 'implant', 'target', 'lesion_status', 'age_onset']
{'TEMPORAL': 25, 'MTL': 17, 'FRONTAL': 10, 'MFL': 2, 'INSULAR': 2, 'FP': 1, 'PARIETAL': 1}
   participant_id  age sex hand outcome engel    therapy implant    target lesion_status  age_onset
3      sub-HUP070   33   M    L       S    1B  RESECTION    ECOG        FP  NON-LESIONAL         12
24     sub-HUP130   46   F    L       S    1B   ABLATION    SEEG       MFL  NON-LESIONAL         20
30     sub-HUP139   20   M    L       S    1A   ABLATION    SEEG  PARIETAL      LESIONAL          0
37     sub-HUP150   17   M    R       S    1B   ABLATION    SEEG   INSULAR      LESIONAL          4
38    sub-HUP151    33   M    R       F    2A   ABLATION    SEEG       MFL  NON-LESIONAL          6
40     sub-HUP158   32   M    R       F    3A   ABLATION    SEEG   INSULAR  NON-LESIONAL          7
319 208
Empty DataFrame
Columns: [soz, soz_good, soz_used, nn_mm]
Index: []
bad soz         soz  soz_good  soz_used     nn_mm
sub                                      
HUP065   21        14        14  8.783869
HUP087   12        11        11  8.221159
HUP133    6         5         5  5.087778
HUP160   21        20        20  5.179048
HUP171   14        13        13  5.901001
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, warnings; warnings.filterwarnings('ignore')
import seeg_flow as sf, pairwise as pw, forest, study as st
rng=np.random.default_rng(0)
# BF vs independent g-prior-free integration over delta (Cauchy prior, noncentral t)
from scipy.stats import nct,t as T,cauchy; from scipy.integrate import quad
def ref(t,neff,df): return quad(lambda d:nct.pdf(t,df,d*np.sqrt(neff))*cauchy.pdf(d,0,2**.5/2),-5,5,limit=400,points=[0,t/np.sqrt(neff)])[0]/T.pdf(t,df)
for t,ne,df in((2.,20,19),(3.5,27,106),(.3,27,106)): print('jzs',sf._jzs(t,ne,df),ref(t,ne,df))
# anova MC error at n=48, BF about 10
L=lambda k:rng.integers(0,k,48); F=[L(2),L(3),L(2),L(2)]
for eff in (.06,.08,.1):
    y=rng.normal(.68,.1,48)+eff*(F[1]==1)
    b=[sf.bf_anova(y,F,np.random.default_rng(s))/sf.bf_anova(y,[F[0],F[2],F[3]],np.random.default_rng(s)) for s in range(12)]
    print('anova region BF mean %.3g rel sd %.3f'%(np.mean(b),np.std(b)/np.mean(b)))
# node metrics vs plain references
n=12; W=rng.random((n,n))*(1-np.eye(n)); v=sf._node(W,True)
def sp(L):
    D=np.where(L>0,L,np.inf); np.fill_diagonal(D,0)
    for k in range(n): D=np.minimum(D,D[:,k:k+1]+D[k:k+1])
    return D
Li=np.divide(1,W,out=np.zeros_like(W),where=W>0)
print('ecc',np.allclose(v[7],sp(Li).max(1)),np.allclose(v[9],sp(W).max(1)),np.allclose(v[8],sp(Li.T).max(1)))
P=W/W.sum(1,keepdims=True); M=np.zeros((n,n))
for j in range(n):
    k=[i for i in range(n) if i!=j]; M[k,j]=np.linalg.solve(np.eye(n-1)-P[np.ix_(k,k)],np.ones(n-1))
print('fpt',np.allclose(v[2],M.mean(1)),np.allclose(v[3],M.mean(0)))
D=sp(Li); bt=np.array([sum(np.isclose(D[i,k]+D[k,j],D[i,j]) for i in range(n) for j in range(n) if len({i,j,k})==3) for k in range(n)]); print('btw',np.allclose(v[11],bt))
print('in/out',np.allclose(v[0],W.sum(0)),np.allclose(v[1],W.sum(1)))
# classical measures vs sklearn as cdt does
from sklearn.linear_model import Ridge,LinearRegression
from sklearn.gaussian_process import GaussianProcessRegressor as GP
e=rng.normal(size=(4,612)); x=e.copy()
for k in range(2,612): x[:,k]+=.5*x[:,k-1]; x[1,k]+=.6*x[0,k-2]; x[2,k]+=.7*x[0,k]
z=pw.normalise(x[:,100:])
r=Ridge(alpha=1).fit(z[0][:,None],z[2]); print('lmfit',pw.lmfit(z)[0,2],np.mean((r.predict(z[0][:,None])-z[2])**2))
mm=lambda a:(a-a.min())/(a.max()-a.min()); c=(mm(z[0])**3)[:,None]; print('reci',pw.reci(z)[0,2],np.mean((LinearRegression().fit(c,mm(z[2])).predict(c)-mm(z[2]))**2))
# DI by direct covariance log-determinants, source i -> target j
def H(Y): Y=np.atleast_2d(Y); return .5*np.linalg.slogdet(2*np.pi*np.e*np.atleast_2d(np.cov(Y)))[1]
def di(a,b,N=10):
    c=h=0
    for L in range(1,N+1):
        E=lambda s,lo:np.array([s[L-1-q:512-q] for q in range(lo,L)])
        XY=np.vstack([E(a,0)]+([E(b,1)] if L>1 else [])); c+=H(np.vstack([XY,E(b,0)[:1]]))-H(XY); h+=H(E(b,0))/L
    return h-c
print('DI',pw.cce_di(z)[10][1][0,1],di(z[0],z[1]))
# forest against sklearn, and null AUC
from sklearn.ensemble import RandomForestClassifier as RF
X=rng.normal(size=(400,78)); y=(rng.random(400)<.3).astype(float); X[y>0,:5]+=.6
s,im=forest._forest(X[:200],y[:200],np.ones(200,np.int64),X[200:],9,True)
from sklearn.metrics import roc_auc_score as A
sk=np.mean([A(y[200:],RF(50,max_features=9,random_state=q).fit(X[:200],y[:200]).predict_proba(X[200:])[:,1]) for q in range(10)])
me=np.mean([A(y[200:],forest._forest(X[:200],y[:200],np.ones(200,np.int64),X[200:],9,False)[0]) for q in range(10)]); print('forest AUC',me,'sklearn',sk,'imp signal/noise',im[:5].mean(),im[5:].mean())
# notch: DC offset at the file edge
t=np.arange(0,6*512)/512
for dc in (0,1000,5000):
    from scipy.signal import resample_poly,fftconvolve
    xx=dc+0*t; d=resample_poly(xx[None],1,2,axis=1,window=('kaiser',5.)); yy=fftconvolve(d,sf.BANDSTOP[None],mode='same',axes=1)[0,:512]
    print('DC',dc,'sd of 0-2 s epoch after filter %.1f, without first 50 ms %.1f'%(yy.std(),yy[13:].std()))
E
NUMBA_CACHE_DIR=$TMPDIR/nc timeout 600 $TMPDIR/v/bin/python $TMPDIR/t.py "$PWD"
```

```
jzs 1.20577260166213 1.2057726015859949
jzs 40.712016840014506 40.712016840015785
jzs 0.2121363644722118 0.21213636447247208
anova region BF mean 4.06 rel sd 0.009
anova region BF mean 1.74 rel sd 0.008
anova region BF mean 0.773 rel sd 0.008
ecc True True True
fpt True True
btw True
in/out True True
lmfit 0.6029378143279269 0.6029378143279268
reci 0.025640915328180858 0.025640915328180885
DI 2.1906715126350544 2.190671512635056
forest AUC 0.6723877980364656 sklearn 0.6388674614305749 imp signal/noise 0.19761164188684124 0.007511406425934468
DC 0 sd of 0-2 s epoch after filter 0.0, without first 50 ms 0.0
DC 1000 sd of 0-2 s epoch after filter 13.2, without first 50 ms 2.8
DC 5000 sd of 0-2 s epoch after filter 65.9, without first 50 ms 13.8
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, forest
from sklearn.ensemble import RandomForestClassifier as RF
from sklearn.metrics import roc_auc_score as A
rng=np.random.default_rng(1); d=[]
for k in range(30):
    X=rng.normal(size=(300,78)); y=(rng.random(300)<.4).astype(float); X[y>0,:5]+=.6
    a=A(y[150:],forest._forest(X[:150],y[:150],np.ones(150,np.int64),X[150:],9,False)[0])
    b=A(y[150:],RF(50,max_features=9,random_state=k).fit(X[:150],y[:150]).predict_proba(X[150:])[:,1]); d.append((a,b))
d=np.array(d); print('forest,sklearn',d.mean(0),'diff se',np.diff(d).std()/30**.5)
# null: single window (30 contacts, 8 SOZ) and pooled with contact-level structure but random labels
def run(nc,ns,rep,by):
    r=[]
    for k in range(40):
        c=rng.normal(size=(nc,78)); X=np.concatenate([c+.5*rng.normal(size=c.shape) for _ in range(rep)])
        y0=np.zeros(nc); y0[rng.permutation(nc)[:ns]]=1; y=np.tile(y0,rep); u=np.tile(np.arange(nc),rep)
        t,s,_=forest.classify(X[None],y[None],rng,2,2,10,u[None] if by else None); r.append(np.r_[np.nanmean(t[0,:,:2],0),np.nanmean(s[0,:,:2],0)])
    return np.mean(r,0).round(3)
print('null labels: AUC class, score, shuffled class, score')
print(' single window',run(30,8,1,False)); print(' 6 epochs pooled, folds by row',run(30,8,6,False)); print(' 6 epochs pooled, folds by contact',run(30,8,6,True))
E
NUMBA_CACHE_DIR=$TMPDIR/nc timeout 300 $TMPDIR/v/bin/python $TMPDIR/t2.py "$PWD"; rm -rf __pycache__
python3 - <<'E'
import re
t=open('karimi-rouzbahani-2025.yaml').read(); print('claims',len(re.findall(r'^- id:',t,re.M)))
E
ls docs 2>&1 | head; pdftotext -v 2>&1 | head -1
```

```
forest,sklearn [0.68663696 0.69331289] diff se 0.008047742530440839
null labels: AUC class, score, shuffled class, score
 single window [0.514 0.511 0.503 0.488]
 6 epochs pooled, folds by row [0.982 0.998 0.498 0.488]
 6 epochs pooled, folds by contact [0.502 0.498 0.5   0.504]
claims 35
ls: cannot access 'docs': No such file or directory
/bin/bash: line 28: pdftotext: command not found
```

**Agent**

# Verifier report, round 1: doi:10.1162/netn_a_00454 on ds004100 v1.1.3

**Blinding failed.** Cell 63 still holds the author's outcome table and discussion, and cells 23–60 print an `OUTCOME` line per claim. I decided each claim from the printed Bayes factors (BFs) and the criteria, but I had seen those outcomes. `docs/protocol.md`, `docs/archives/` and the attempt record were not among the materials.

My outcomes use the claims file's main reading, (a) for O1–O4, and the claim's own seed. Signs are + for SOZ higher and − for SOZ lower. "1b" means reading (b) of O1, and so on.

## A. Outcomes

The claims file has 35 claims. I find 14 reproduced, 6 partially reproduced, 15 not reproduced and none blocked.

| Claim | Outcome | Reason |
|---|---|---|
| fig3a-sink-five-measures | not_reproduced | ANM 142+ and DI 4e6+ hold; DTF and PDCOH 2.22−, DCOH 0.32− (cell 23). All five hold under 1b, so this rests on O1. |
| fig3a-cds-opposite | reproduced | CDS 77.1− and no other measure is lower, in all readings and seeds (cell 24). The sign flips without the 1/\|value\| conversion (184+). |
| fig3a-seven-insufficient | not_reproduced | SGC 380+ and LMFIT 4.1e3+ (cell 25). LMFIT exceeds 10 in every reading. |
| fig3b-source-anm-sgc | partially_reproduced | ANM 2.9e3+, SGC 0.375+ (cell 26). Under 1b both hold (SGC 8e11+). |
| fig3b-eleven-insufficient | not_reproduced | RECI 228+, DCOH 33.6+ and LMFIT 1.2e4+ (cell 27). RECI and LMFIT exceed 10 in every reading. |
| fig3-anm-supports-both | partially_reproduced | ANM supports both hypotheses, but so does LMFIT, in every reading and seed (cell 28). |
| figs1-engel-groups-similar | reproduced | Same sign for 8 of 8 effects and no contradictions (cell 29). In both groups DTF, DCOH and PDCOH share the sign opposite to the paper's. |
| figs2-in-strength-stable | not_reproduced | Only DI has BF > 10 in all three epochs, and three of six directions hold (cell 30). Partial under 1b. |
| figs2-out-strength-stable | not_reproduced | SGC 1.98+, 0.405−, 0.549+ (cell 31). Reproduced under 1b. |
| figs3-interictal-out-strength | not_reproduced | Only ANM of the three named effects holds; CDS 1.88−, SGC 0.20+ (cell 32). Partial under 1b. |
| figs3-ictal-in-strength | reproduced | CDS 25.4− is the only lower measure; ANM 1e4+ (cell 33). RECI, SGC and LMFIT are also higher, unlike Figure S3, but the criterion allows that. |
| fig4a-cross-patient-correlation | partially_reproduced | 10 positive where the paper has 8; 5 at p < 0.01; no negative one at p < 0.01 (cell 34). |
| fig4b-within-patient-correlation | reproduced | 9 positive by the mean r, 8 by the median (cell 35). Fragile: partial under 1b, at seed +3000, and with at least 3 contacts (8 and 8). |
| fig4b-negative-frequency-domain | not_reproduced | IGCI, not a frequency-domain measure, is negative by median and by mean (cell 36). |
| fig5a-first-passage-time | not_reproduced | Only ANM and DI of five hold, and CDS is opposite at 75.9− (cell 37). Under 1b all five hold, but CDS still fails it. |
| fig5a-eccentricity | not_reproduced | None of the five is higher, and ANM is 51.3− (cell 38). All five hold under 1b+2b, so this rests on O1 and O2. |
| fig5a-clustering-coefficient | reproduced | ANM 5.1e3+, DI 4e4+, DCOH 3e4+, CDS 70.3− (cell 39). |
| fig5a-betweenness | not_reproduced | RECI and LMFIT hold; ANM 5.46+ and CDS 6.31− fall short (cell 40). Unstable: two of five seeds reproduce it and one is partial. |
| fig5b-eccentricity | not_reproduced | None of the five is higher (cell 41). At most two hold under any reading. |
| fig5b-betweenness | partially_reproduced | RECI, DCOH and SGC hold; IGCI is only 2.57− (cell 42). Not reproduced under 2b. |
| fig5b-passage-clustering-inconsistent | partially_reproduced | Counts are 4 up and 2 down (passage time) and 5 up and 1 down (clustering), not 2 and 1 (cell 43). |
| fig6a-interictal-above-chance | reproduced | Median AUC 0.685 against chance 0.501, BF 7.9e19 (cell 46). Folds split by contact still give 2.1e16. |
| fig6a-ictal-above-chance | reproduced | Median AUC 0.669 against 0.498, BF 5.2e18 (cell 47). Folds by contact give 4.8e16. |
| fig6a-patient-range | reproduced | 0.468–0.909 interictal and 0.471–0.922 ictal (cell 48). The upper end is only just met. |
| fig6a-interictal-as-good-as-ictal | reproduced | Both periods are above chance, BF between them is 0.21, and medians are 0.685 and 0.669 (cell 49). |
| figs4-no-demographic-effects | reproduced | Largest BF is 9.8, ictal region (cell 50). Fragile: 390 from class scores and 21 per recording. |
| figs5-epochs-above-chance | reproduced | 21 of 21 sets are above chance and 19 of 21 medians are within 10% (cell 51). Class scores match only 7 medians, which is partial. |
| figs5-interictal-epochs-equal | reproduced | All six BFs are at most 0.29 (cell 52). |
| figs5-ictal-early-higher | not_reproduced | No recording has BF > 10; the largest is 0.32, or 0.35 paired (cell 53). |
| fig6-separate-windows-better | reproduced | All 6 and all 15 window medians exceed the pooled 0.685 and 0.669 (cell 54). Partial with class scores (4 of 6 interictal). |
| fig6b-eccentricity-highest | not_reproduced | BF 0.42 against passage time and 0.06 against clustering; out and in strength rank above it (cell 55). |
| fig6b-betweenness-lowest | reproduced | Lower than all five others with BF > 1e42 (cell 56). |
| fig6b-measures-di-anm | not_reproduced | DI and ANM each beat only two measures, the top two are LMFIT and DCOH, and SGC is below only two (cell 57). |
| fig6c-metrics-ictal | partially_reproduced | Betweenness is lowest, but in strength is highest (cell 58). |
| fig6c-measures-ictal | not_reproduced | The top two are LMFIT and SGC; DI beats none (cell 59). |

The paper's stated chance level is 0.5, and the notebook's shuffled medians (0.494–0.503) match it.

## B. Problems

1. **[affects a conclusion] Outcomes depend on O1 and O2 (cells 23, 26, 30–32, 35, 38, 42).**
   - Changing O1 and/or O2 changes the outcome of eight claims.
   - Cell 62 shows 1b+2b matching the paper on 97 of 130 entries, against 73 for the main reading, and on all 13 measures for interictal eccentricity.
   - Those "not reproduced" results should be worded as holding under the claims file's main reading, not as evidence against the paper.
2. **[affects a conclusion] Betweenness is decided by one seed (cell 40).** Five seeds give two reproduced, one partial and two not reproduced.
3. **[affects a conclusion] Joint readings were not run for the classifier (cell 44).** Only single-letter readings were run. The combination 1b+2b, which best matches the paper, was not. It bears most on fig6b-eccentricity-highest and fig6c-metrics-ictal. Neither 1b nor 2b alone puts eccentricity first.
4. **[affects a conclusion] Class scores as an open reading (cells 50, 51, 54, 60).**
   - The claims file lists class scores as reading (d).
   - Under (d), figs4 becomes not reproduced, and figs5-epochs and fig6-separate-windows become partial.
   - The text prints this, but cell 60's "readings_that_differ" column leaves it out.
5. **[does not affect a conclusion] Leakage in the pooled classifier (`forest._cv`, cell 44).**
   - Epochs of one contact fall in both training and test folds, and labels are shuffled by row.
   - In my simulation with random contact labels and stable contact features, this gave AUC 0.98 against a shuffled 0.50. Folds by contact gave 0.50.
   - The pooled null is therefore invalid. The conclusion stands on the folds-by-contact variant.
6. **[does not affect a conclusion] Spacing differs by group (`contact_table`).** Non-SOZ contacts are at least 10 mm apart. SOZ contacts are exempt, with a median nearest neighbour of about 5.8 mm in the archive's coordinates. Distance-dependent coupling could raise SOZ strength. This is the paper's design, but the notebook does not mention it.
7. **[does not affect a conclusion] Data exclusions lack a sensitivity check (cells 5, 13).** HUP111 run 4 was dropped with good reason. The one-signal pairs in HUP133 and HUP144 were kept, where 1/error for LMFIT becomes extreme. Neither choice was tested the other way.
8. **[does not affect a conclusion] Filter edge (`load_epochs`).** The first interictal epoch starts at the file edge, with zero padding. In my test a 1000 µV offset left ringing of about 13 µV SD in that epoch. The authors' code also cuts at the file start.
9. **[does not affect a conclusion] A named variant was skipped (cell 63).** PySpi's "kernel" estimator for CCE and DI was not run because of cost. This is stated.
10. **[does not affect a conclusion] Few repeats.** Ten runs and ten shuffles per patient were used where the Methods give 1,000. This is stated and allowed.
11. **[does not affect a conclusion] Some measures cannot tell in from out.** IGCI, GD and PSI have identical in and out strength after the absolute value (cells 23, 32), and DTF equals PDCOH. They are not independent tests of direction. Only the DTF and PDCOH identity is stated.

**Places where the claims file is wrong or incomplete**

12. **[does not affect a conclusion] figs4.** It says the code's dropped positions leave an insular patient in. In the archive's `participants.tsv` the second insular patient is HUP158, who is not among the 55. The code's five positions are exactly the five other-target patients, as cell 50 shows.
13. **[affects a conclusion] O1.** It omits that `Pap_method_visulisation.m` labels the columns of the untransposed PDCOH matrix "From" and the rows "To". The authors therefore knew that orientation. Whether they transposed before BCT is still unknown.

**Checks that passed**
- The t-test BF matches an independent integration.
- Eccentricity, passage time, betweenness and strengths match reference code. LMFIT, RECI and DI match direct computation.
- The forest matches scikit-learn: AUC 0.687 against 0.693, standard error 0.008.
- ANOVA Monte Carlo error is about 1%, and its prior scale matches bayesFactor's default.
- No good SOZ contact lacks coordinates.
- The archive holds 319 EDF files, 208 of them ictal, as the notebook says.
- I found no hard-coded result. The paper's Figure S5 medians are typed in for comparison only.

**Blocked claims.** The notebook treats none as blocked, so there was nothing to check in the archive.

## C. What I could not check

- **Agreement with PySpi, cdt and spectral_connectivity.** `pairwise.py` says this was checked but not run in the notebook. I did not verify ANM, CDS, IGCI, GD, PSI or the spectral measures against the packages. A table of maximum differences on one real epoch would settle it.
- **Classifier claims under 1b+2b,** and with lengths as weights for eccentricity only. Contribution medians and BFs for those runs are needed.
- **Stability of betweenness.** The BF from patient values averaged over all 50 draws would help.
- **Effect of the kept duplicates and the dropped run.** BF tables without HUP133 and HUP144, and with HUP111 run 4, are needed.
- **Size of the filter-edge effect.** The per-contact offset at 0 s in interictal files would show it.
- **The paper's printed values in Figures 3–6.** The main article PDF was not supplied, so the claims file's gaps there remain.

## End of run

24 turns, 4 minutes, $2.30 at API prices, result: success.
