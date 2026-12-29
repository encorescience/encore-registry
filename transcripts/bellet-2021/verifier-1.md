# bellet-2021 · verifier-1 · run 51001935568

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; cat docs/protocol.md 2>/dev/null | head -5
```

```
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 07:36 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 07:36 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 22 08:15 ./.env
-rw-r--r-- 1 runner runner        0 Dec 22 08:15 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 22 08:15 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 22 08:15 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 22 08:15 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 22 08:15 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 22 08:15 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 22 08:15 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 07:36 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 07:36 ./.github
-rw-r--r-- 1 runner runner        0 Dec 22 08:15 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 07:36 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 07:36 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 22 08:15 ./.npmrc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 07:36 ./.profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 07:36 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 07:36 ./.vscode
-rw-r--r-- 1 runner runner        0 Dec 22 08:15 ./.yarnrc
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 48000 bellet-2021.yaml
```

**Agent calls Bash**

```bash
cd  tail -c +48001 bellet-2021.yaml
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ebfb992c-2928-4ca1-9c67-244fb3b28abf/tool-results/bz23iszmn.txt

Preview (first 2KB):
# Claims for Bellet et al. (2024), Cell Reports 43, 113952, first posted as bioRxiv 2021.10.04.463064,
# "Spontaneously emerging internal models of visual sequences combine abstract and event-specific
# information in the prefrontal cortex".
# Written by an agent (model claude-opus-5-6, Claude Code, runner GitHub Actions), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: paper/10.1101-2021.10.04.463064.txt. Its header calls it a preprint, but the PDF is the
# version of record (Cell Reports 43, 113952, March 26, 2024), with STAR Methods, and the supplement
# (Figures S1 to S6, Tables S1 to S4). The second supplement PDF repeats the article and the
# supplement. Figures 3, 4, 5, 6, S3, S4, S5 and S6 were looked at in the PDF.
#
# Code read: github.com/mebellet/PFCSequenceModels, tag v1.2 (commit a799d3e), which Zenodo record
# 10665315 (the paper's key resources table) archives. One notebook per figure (preprocessing,
# Figure 2, Figure 2_supplement, Figure 3, Figure 3_supplement, Figure 3-supplement2, Figure 4,
# Figure 5, Figure 6). It has no code for the eye movements (Figure S5A,B), the incomplete trials
# (Figure S3), the cross-condition decoder (Figure S4E,F), the local-axis decoding of global
[... 12 more lines not kept]
```

```
ickly restored within the following 1-2 standard
    trials
  depends_on:
  - fig4ef-context-weakened
  criterion: A claim of absence of a lasting drop, judged on the paired t test of fig4ef-context-weakened
    at p < 0.05, uncorrected as in the code. Trial 1 still carries the drop, so one or two standard
    trials later is trial 2 or 3. Reproduced when in all four cases trial 3 does not differ significantly
    from trial 0 in the direction of a weaker signal; not reproduced when it does in any. Results for
    trial 2 are shown; Figure 4F marks one that is still significant.
- id: fig4gh-habituation-slope
  statement: The separation of xx and xY blocks along the context axis grew over the 50 habituation
    trials, with slopes of 0.0069 (monkey A) and 0.0031 (monkey H) per trial.
  source: Results, The representation of global context is learned spontaneously during habituation
    and is updated upon errors, paragraph 2; Figure 4G and 4H
  quote: 'The divergence between xx and xY blocks increased continuously through the habituation period
    of 50 trials (linear regression of the average difference between xY and xx blocks onto the trial
    number for monkeys A and H, respectively: slope mean, 0.0069 and 0.0031; confidence interval, ±0.0015
    and ±0.0007'
  statistics:
  - about: monkey A
[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat localglobal.py
```

```
"""Loading and measures for Bellet et al. (2024) on EBRAINS CJ9N-6CZ (visual local-global paradigm).

Where each parameter comes from is said where it is used. "Methods" is the STAR Methods of the paper
(Cell Reports 43, 113952), "code" is github.com/mebellet/PFCSequenceModels at tag v1.2, M1 to M5,
O1 to O6 and V1 to V6 are the numbered items in the header of claims/bellet-2021.yaml.

Time is in seconds from the onset of the first item; the last item starts at 1.8 s. A bin is named
by its end, as in the code's figures (M1).
"""
import io
import pickle
import zlib

import fsspec
import numpy as np
import pandas as pd
from scipy.ndimage import convolve1d, label
from scipy.stats import rankdata
from sklearn.linear_model import LogisticRegression

[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat claims_mua.py
```

```
"""One function per claim on the multi-unit data. Each takes the two prepared monkeys and a seed and
returns (outcome, lines to print, measured values). The criteria are those of claims/bellet-2021.yaml;
the outcome is computed by its rule, so that it can be computed again under other seeds."""
import numpy as np
from scipy import stats
from scipy.stats import linregress, ttest_ind, ttest_rel
from sklearn.linear_model import LogisticRegression
from statsmodels.stats.multitest import multipletests

import localglobal as lg
from localglobal import LAST, SOA, Curve, auroc, fmt, sign

R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
CORR = {"BH": "fdr_bh", "Holm-Sidak": "hs"}  # O1: the Methods cite the first, the code runs the second


def correct(p, how):
    return multipletests(p, method=CORR[how])[1]


[... 560 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat claims_more.py control.py
```

```
"""Claims on the serial position decoder, the participation ratio and the isolated neurons, with the
criteria of claims/bellet-2021.yaml. Same form as claims_mua.py."""
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy.stats import f as fdist
from scipy.stats import ttest_rel
from sklearn.linear_model import LogisticRegression

import localglobal as lg
from claims_mua import CORR, N, P, R, channel_tests, correct, verdict
from localglobal import LAST, SOA, sign


# ---------------------------------------------------------------- serial position
def _fit_position(X4):
    """X4: trials x channels x 4 items. Multinomial, L2 with C = 1, no intercept (O6)."""
    n = len(X4)
    return LogisticRegression(fit_intercept=False, max_iter=1000).fit(
        np.moveaxis(X4, 2, 1).reshape(n * 4, -1), np.tile(np.arange(4), n)).coef_
[... 540 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- OUT:\n'+''.join(o['text']))
        elif 'data' in o:
            print('--- OUT:', list(o['data'])); print(''.join(o['data'].get('text/plain',''))[:6000])
        else: print('--- ERR',str(o)[:2000])
E
python3 $TMPDIR/d.py reproduce_bellet_2021.ipynb > $TMPDIR/main.txt; python3 $TMPDIR/d.py control_experiment.ipynb > $TMPDIR/ctl.txt; wc $TMPDIR/*.txt; head -c 48000 $TMPDIR/main.txt
```

```
<persisted-output>
Output too large (47KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ebfb992c-2928-4ca1-9c67-244fb3b28abf/tool-results/b9gv33cwv.txt

Preview (first 2KB):
   269   2046  14044 /tmp/claude-1001/ctl.txt
  1373  14576  92957 /tmp/claude-1001/main.txt
  1642  16622 107001 total

=== [0] markdown
# Reproducing Bellet et al. (2024) from EBRAINS CJ9N-6CZ

**Paper.** Bellet ME, Gay M, Bellet J, Jarraya B, Dehaene S, van Kerkoerle T, Panagiotaropoulos TI
(2024). Spontaneously emerging internal models of visual sequences combine abstract and
event-specific information in the prefrontal cortex. *Cell Reports* 43, 113952. First posted as
[bioRxiv 2021.10.04.463064](https://doi.org/10.1101/2021.10.04.463064). The claims file was written
from the version of record with its supplement, and the paper's code
(github.com/mebellet/PFCSequenceModels, tag v1.2).

**Dataset.** [EBRAINS CJ9N-6CZ](https://doi.org/10.25493/CJ9N-6CZ), version v1, read from the EBRAINS
data proxy. It is the only version found (its record is titled v1 and no other is registered), and so the one
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 24000 bellet-2021.yaml
```

**Agent calls Bash**

```bash
cd  tail -c +24001 bellet-2021.yaml | head -c 24500
```

```
# Claims for Bellet et al. (2024), Cell Reports 43, 113952, first posted as bioRxiv 2021.10.04.463064,
# "Spontaneously emerging internal models of visual sequences combine abstract and event-specific
# information in the prefrontal cortex".
# Written by an agent (model claude-opus-5-6, Claude Code, runner GitHub Actions), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: paper/10.1101-2021.10.04.463064.txt. Its header calls it a preprint, but the PDF is the
# version of record (Cell Reports 43, 113952, March 26, 2024), with STAR Methods, and the supplement
# (Figures S1 to S6, Tables S1 to S4). The second supplement PDF repeats the article and the
# supplement. Figures 3, 4, 5, 6, S3, S4, S5 and S6 were looked at in the PDF.
#
# Code read: github.com/mebellet/PFCSequenceModels, tag v1.2 (commit a799d3e), which Zenodo record
# 10665315 (the paper's key resources table) archives. One notebook per figure (preprocessing,
# Figure 2, Figure 2_supplement, Figure 3, Figure 3_supplement, Figure 3-supplement2, Figure 4,
# Figure 5, Figure 6). It has no code for the eye movements (Figure S5A,B), the incomplete trials
# (Figure S3), the cross-condition decoder (Figure S4E,F), the local-axis decoding of global
# deviance (Figure S4G,H), spike sorting, or the MUA channel tests of Tables S3 and S4.
# The notebooks keep some printed outputs, for monkey A only.
#
# Data the paper used.
[... 325 more lines not kept]
```

```
othed
    rates, as the code uses for responsiveness. Correction O1, with two readings; test trials only (O2).
    Counts are averaged over sessions. Reproduced when under one combination all eight are within tolerance;
    partially reproduced when, under one, both directions occur in both monkeys but some counts are
    outside. Tolerance of 1 where the count is small, because the paper drops the decimals (Tables S3
    and S4 list 76 and 66 channels, 12.7 and 6.6 per session).
- id: figs4ab-example-channels
  statement: Example channels with opposite context effects during the first three stimuli are channel
    54 in monkey A and 45 in monkey H, which fire more in xY blocks, and channel 18 in both, which fires
    more in xx blocks.
  source: Figure S4A and S4B
  quote: Channel 54 (monkey A) and channel 45 (monkey H) show increased firing in xY blocks compared
    to xx blocks. Channels 18 (in both animals) show the opposite effect. Effects hold for both stimulus
    A and B.
  statistics:
  - test: independent t-test
    p: 0.01
    p_relation: <
    corrected: multiple comparisons (false discovery rate in the Methods)
  depends_on:
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24500 $TMPDIR/main.txt | tail -c +2000
```

```
t-channels | dataset | tested |
| figs4ab-example-channels | dataset | tested |
| fig3di-local-deviance | dataset | tested |
| figs4gh-unpredicted-local-deviants | dataset | tested |
| fig3ej-global-deviance | dataset | tested |
| fig3ej-biphasic | dataset | tested |
| figs4cd-global-deviance-by-sequence | dataset | tested |
| figs4ef-cross-condition | dataset | tested |
| figs4gh-local-axis-no-global | dataset | tested |
| figs5ab-eye-velocity-local | dataset | blocked: data missing |
| figs5ab-eye-velocity-global | dataset | blocked: data missing |
| figs5ab-deviance-without-eye-movements | dataset | blocked: data missing |
| participation-ratio | dataset | tested |
| figs5cd-interactions-main-effects | dataset | tested |
| figs5cd-interactions-decoded | dataset | tested |
| fig4a-d-context-after-any-trial | dataset | tested |
| fig4ef-context-weakened | dataset | tested |
| fig4ef-context-restored | dataset | tested |
| fig4gh-habituation-slope | dataset | tested |
| fig4ij-context-on-deviance-axis | dataset | tested |
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 48500 $TMPDIR/main.txt | tail -c +24501
```

```
43     35    186    184     30     38    168    857       657         200
20191122    204     36     32    184    202     35     33    171    897       697         200
20191127    188     28     45    306    208     39     27    176   1017       817         200
20191128    185     38     46    213    190     20     24    176    892       692         200
20191129    183     33     49    233    181     40     26    178    923       723         200
20200624    202     35     32    201    190     29     34    217    940       740         200
20200625    184     28     31    178    177     28     37    175    838       638         200
20200626    195     20     50    225    192     30     27    192    931       731         200
20200701    182     33     26    195    194     28     47    249    954       754         200
20200702    225     30     27    180    199     37     41    278   1017       817         200
with habituation (variant, does not decide): 0 of 16 session totals and 64 of 128 counts by trial type equal Table S2



=== [16] markdown
## Isolated neurons (Figure 2)

No test of the notebook uses the neurons of monkey H, as in the paper.

=== [17] markdown
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 72000 $TMPDIR/main.txt | tail -c +48501
```

**Agent calls Bash**

```bash
tail -c +72001 $TMPDIR/main.txt
```

```
reproduced
  range of the measured values over the seeds: 0.1081 to 0.1089; 0.1081 to 0.1095; 0.09806 to 0.09957; 0.07686 to 0.07737; 0.04685 to 0.04728; -0.02133 to -0.02041; 0.0343 to 0.03532; 0.04168 to 0.04264; 0.1019 to 0.1034; -0.009366 to -0.008545; -0.01097 to -0.01034; -0.06455 to -0.06351



=== [37] markdown
## Deviance after the last onset (Figure 3D,E,I,J, S4)

=== [38] markdown
### fig3di-local-deviance

> Local deviance (xY against xx) was decoded almost perfectly on single trials, with an early peak about 200 ms after the last onset.

*Results, vlPFC ensembles form a rich representation of visual sequences, paragraph 6; Figure 3D and 3I.*

=== [39] code
r = report("fig3di-local-deviance", mua.local_dev, ms)
report("fig3di-local-deviance", mua.local_dev, ms, "variant V1, cluster threshold 4", (0,), thr=4.0)
report("fig3di-local-deviance", mua.local_dev, ms, "variant V2, balanced over 4 cells", (0,), bal=4);
--- OUT:
[... 325 more lines not kept]
```

```
350 to 0.360, 0.470 to 0.770, 0.800 to 0.800, 0.830 to 0.830 s; peak 0.623 at 0.590 s (sessions 0.55 to 0.69)
    peak without interactions 0.666, difference -6.4%
  A11 stimulus, with interactions: significant above 0.5 0.070 to 0.890, 0.920 to 0.970 s; peak 0.797 at 0.220 s (sessions 0.71 to 0.96)
    peak without interactions 0.913, difference -12.8%
  H07 local, with interactions: significant above 0.5 0.070 to 1.300, 1.360 to 1.400 s; peak 0.835 at 0.150 s (sessions 0.71 to 0.91)
    peak without interactions 0.900, difference -7.2%
  H07 global, with interactions: significant above 0.5 0.220 to 0.220, 0.240 to 0.240, 0.300 to 0.390, 0.490 to 0.550, 0.580 to 0.580, 0.650 to 0.660, 0.730 to 0.730, 0.790 to 0.790 s; peak 0.550 at 0.540 s (sessions 0.51 to 0.63)
    peak without interactions 0.606, difference -9.2%
  H07 stimulus, with interactions: significant above 0.5 0.080 to 0.990, 1.010 to 1.050, 1.080 to 1.080, 1.110 to 1.200, 1.270 to 1.270, 1.360 to 1.400 s; peak 0.794 at 0.170 s (sessions 0.67 to 0.94)
    peak without interactions 0.895, difference -11.3%



=== [60] markdown
### figs5cd-interactions-decoded

> All pairwise interactions (local by global, stimulus by local, stimulus by global) could be decoded from the population.

*Results, vlPFC ensembles form a rich representation of visual sequences, paragraph 9; Figure S5C and S5D.*

[... 297 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/ctl.txt
```

```
=== [0] markdown
# The control experiment of Bellet et al. (2024): deviance or adaptation (Figures 6 and S6)

**Paper.** Bellet ME, Gay M, Bellet J, Jarraya B, Dehaene S, van Kerkoerle T, Panagiotaropoulos TI
(2024). Spontaneously emerging internal models of visual sequences combine abstract and
event-specific information in the prefrontal cortex. *Cell Reports* 43, 113952. First posted as
[bioRxiv 2021.10.04.463064](https://doi.org/10.1101/2021.10.04.463064). The claims file was written
from the version of record with its supplement, and the paper's code
(github.com/mebellet/PFCSequenceModels, tag v1.2).

**Data.** These claims do not rest on EBRAINS CJ9N-6CZ. The paper deposited the control experiment (two sessions of
monkey A) at Figshare, [10.6084/m9.figshare.24311929.v1](https://doi.org/10.6084/m9.figshare.24311929.v1),
the version the paper cites and the only one. It is one archive of 7.3 GB; each file in it is
streamed into memory and checked against its checksum, and only spike times are kept.

Each claim's random numbers start from the seed `crc32("bellet-2021/<claim>")`; every result that
draws random numbers is computed again under that seed plus 1000, 2000, 3000 and 4000.

| Claim | Data | Status |
|---|---|---|
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n "STAR\|METHOD DETAILS\|Random permutation test\|Data preprocessing\|Participation ratio\|QUANTIF\|Assessment of learning" *.txt | head -40; wc -l *.txt
```

```
241:whole sequence pattern (STAR Methods).
258:selectivity (NMS) (STAR Methods). The total degree of freedom
292:(STAR Methods). This approach allowed us to determine which
334:obtain p values for each tested time bin (STAR Methods). Bins
365:(STAR Methods). For channels with a p value of <0.01, we
471:significantly to the subspace(STAR Methods).The PR for the stimulus subspace was 73% in monkey A and 74% in monkey H, for
558:STAR Methods). It is important to note that, conversely, this effect of context cannot entirely explain the deviance response to
1021:STAR+METHODS
1038:d METHOD DETAILS
1042:B Data preprocessing
1044:d QUANTIFICATION AND STATISTICAL ANALYSIS
1048:B Participation ratio
1049:B Assessment of learning effects during the habituation
1052:B Random permutation test
1398:STAR+METHODS
1486:METHOD DETAILS
1545:Data preprocessing
1563:QUANTIFICATION AND STATISTICAL ANALYSIS
1690:Participation ratio
1697:Assessment of learning effects during the habituation period
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd  curl -s -m 60 "https://data-proxy.ebrains.eu/api/v1/public/datasets/c1f8fad9-0ea8-4a15-aace-e1c11c418f10?limit=200" | head -c 6000; echo; curl -s -m 60 "https://api.figshare.com/v2/articles/24311767" | head -c 5000; echo; curl -s -m 60 "https://api.figshare.com/v2/articles/24311929" | head -c 4000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd paper; sed -n 1486,1780p *.txt
```

```
METHOD DETAILS
Sequence paradigm
We used an adaptation of the local-global paradigm17 with visual stimuli. The stimuli were 10 colored images of objects, matched in
luminance (Figure 1D). Fixed pairs of images were used in every experiment, here denoted as stimulus A and B. The paradigm consisted in the presentation of binary visual sequences composed of 4 items. Each item was displayed for 300 ms, with an inter-stimulus
interval (isi) of 300 ms (stimulus onset asynchrony, SOA - 600ms). The sequence could be one of four: aaaa or bbbb, denoted as xxxx;
and aaaB or bbbA, denoted as xxxY, where the capital letter indicates a local deviant item. One sequence was presented per trial
which were organized in blocks of 200 trials. During each block, one sequence was used as the frequent, global standard sequence
which was established during 50 habituation trials at the beginning of the block. 80% of the remaining 150 trials were global standards and 20% were global deviants, which differed in the last position compared to the standard. Each of the four sequence types
was used as the global standard sequence in one block. We will denote a global context according to its global standard sequence:
xxxx block for aaaa-frequent and bbbb-frequent or xxxY block for aaaB-frequent and bbbA-frequent. We will furthermore denote
trials according to their context: xY|xx indicates a trial with a local deviant that occurs in a block of frequent xxxx sequences. The
four trial types are thus xx|xx, xY|xY (global standards) and xx|xY, xY|xx (global deviants).
This two-by-two design enabled us to study effects of lower-order (local) and higher- order (global) sequence regularity. Consider
for instance a single xxxY sequence: it ends with a local deviant, an image that violates the repeated structure of the previous three
images. However, assuming that monkeys quickly detected the global sequence regularity in a block, the same local deviant, occurring within a block of similar xY global stand
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 225,620p *.txt
```

```
trial, the monkeys received a liquid reward 100 ms after offset of
a sequence. A sequence consisted either of four repeats of the
same stimulus (xxxx sequence, abbreviated as xx) or of three repeats and one local deviant in the last position (xxxY sequence,
abbreviated as xY; Figure 1C). We presented these sequences in
blocks of 200 trials where one sequence type (xx or xY) was the
frequent sequence (global standard). The global standard
sequence was presented in the first 50 trials of each block. Of
the remaining 150 test trials, 80% were global standards and
20% were global deviants, which differed only in the last position
compared to the standard. We will use a notation that indicates
trials according to their local structure and global context: e.g., a
rare xY trial (in an xx block) will be denoted as xY|xx. The first two
letters indicate the current trial and the last two letters the global
context in which it occurred (Table 1). The design enabled us
to distinguish the effects of first-order (local) vs. higher-order
(global) sequence regularity, which requires representing the
whole sequence pattern (STAR Methods).
In each recording session, a specific pair of images (A and B)
was chosen out of five possible pairs (Figures 1C and 1D), and
four blocks were run with this picture pair in random order (two
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dd; cd $TMPDIR/dd; curl -s -m 60 -o d.pdf "https://data-proxy.ebrains.eu/api/v1/public/datasets/c1f8fad9-0ea8-4a15-aace-e1c11c418f10/data-descriptor_e1c11c418f10.pdf"; pdftotext -layout d.pdf - 2>/dev/null | head -150 || python3 -c "import pypdf"; cd ..; mkdir -p code; cd code; for f in "Figure 4" "Figure 3" "Figure 6" "Figure 3_supplement" "Figure 2" "Figure 5" "Figure 3-supplement2"; do curl -s -m 60 -o "$f.ipynb" "https://raw.githubusercontent.com/mebellet/PFCSequenceModels/v1.2/$(echo $f | sed 's/ /%20/g').ipynb"; done; ls -la; curl -s "https://api.github.com/repos/mebellet/PFCSequenceModels/git/trees/v1.2?recursive=1" | grep path
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat > $TMPDIR/s.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print(f"\n=== [{i}]"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- OUT:\n'+''.join(o['text'])[:1200])
E
python3 -I $TMPDIR/s.py "Figure 4.ipynb" | head -c 30000
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ebfb992c-2928-4ca1-9c67-244fb3b28abf/tool-results/toolu_019Qn7Q77298rEMGeNht4Nxs.txt

Preview (first 2KB):
=== [0]
# imports
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
from glob import glob as glob
import os
from neo import io
import seaborn as sb
from sklearn import preprocessing
import matplotlib as mpl
mpl.rcParams['pdf.fonttype'] = 42
mpl.rcParams['ps.fonttype'] = 42
plt.rcParams["font.size"]= 12
plt.rcParams["font.family"] = "Arial"
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/s.py "Figure 3.ipynb" | head -c 29000
```

```
=== [0]
# imports
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
from glob import glob as glob
import os
from neo import io
import seaborn as sb
from sklearn import preprocessing
import matplotlib as mpl
mpl.rcParams['pdf.fonttype'] = 42
mpl.rcParams['ps.fonttype'] = 42
plt.rcParams["font.size"]= 12
plt.rcParams["font.family"] = "Arial"

# functions 
from sklearn.metrics import roc_auc_score
from skimage.measure import label
[... 765 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/s.py "Figure 6.ipynb" | head -c 29000
```

```
=== [1]
# imports and functions
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
import scipy.io as sio
#from scipy.signal import savgol_filter
from scipy.signal import butter, lfilter
#from sklearn import mixture#
from glob import glob as glob
import os
import scipy.io as io
from scipy.ndimage import gaussian_filter1d
from skimage.measure import label
import seaborn as sb
import h5py
from scipy.signal import gaussian
from scipy.ndimage import filters
from sklearn.metrics import roc_auc_score
[... 845 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/s.py "Figure 3_supplement.ipynb" | head -c 14000; echo =========F2; python3 -I $TMPDIR/s.py "Figure 2.ipynb" | head -c 15000
```

```
=== [0]
# imports
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
from glob import glob as glob
import os
from neo import io
import seaborn as sb
from sklearn import preprocessing
import matplotlib as mpl
mpl.rcParams['pdf.fonttype'] = 42
mpl.rcParams['ps.fonttype'] = 42
plt.rcParams["font.size"]= 12
plt.rcParams["font.family"] = "Arial"


 

[... 709 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; curl -s -m 60 -o prep.ipynb "https://raw.githubusercontent.com/mebellet/PFCSequenceModels/v1.2/preprocessing.ipynb"; python3 -I $TMPDIR/s.py prep.ipynb | head -c 8000; pdftotext -layout ../dd/d.pdf - | head -120
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/s.py "Figure 4.ipynb" > ../f4.txt; grep -n "^=== " ../f4.txt; sed -n 95,700p ../f4.txt | head -c 28000
```

```
2:=== [0]
228:=== [2]
314:=== [4]
467:=== [6]
578:=== [7]
590:=== [9]
709:=== [11]
794:=== [12]
    context = blocks.copy()
    stim = stimulus.copy()
    X = np.vstack((context,stim,np.ones(ntr))).astype(float).T
    return X

def projectMUA(Coef,Y,Sess,Testtrials,compute_matrix = False):
    '''
    Projection of binned population MUA onto coefficient vector from 
    multivariate linear regression with cross-validation
    Projection onto single coefficient vector
    '''
    ntr,nch,nbins = Y.shape
[... 595 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; curl -s -m 60 -o f2s.ipynb "https://raw.githubusercontent.com/mebellet/PFCSequenceModels/v1.2/Figure%202_supplement.ipynb"; python3 -I $TMPDIR/s.py f2s.ipynb | grep -v "^    #" | head -c 16000; echo; echo ======SUPP2; python3 -I $TMPDIR/s.py "Figure 3-supplement2.ipynb" | grep -n "Include==1\|Interact\|threshold\|StimID\[\|designMatrix(" | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/s.py "Figure 6.ipynb" | grep -v "^Stimulus " > ../f6.txt; grep -n "=== \[" ../f6.txt; grep -n "fit_intercept\|threshold\|alpha" ../f6.txt; cd $OLDPWD; grep -n "Figure S3\|Figure S2\|Figure S4\|Figure S5\|Figure S6\|Figure 4\. \|Figure 6\. " paper/*.txt | head -40; python3 -c "import pypdf" ; python3 -c "import fitz"; which mutool pdftoppm
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  pip install -q --target $TMPDIR/pp pypdf 2>&1 | tail -1; PYTHONPATH=$TMPDIR/pp python3 -c "
import pypdf,os
r=pypdf.PdfReader(os.environ['TMPDIR']+'/dd/d.pdf')
print('\n'.join(p.extract_text() for p in r.pages)[:7000])"; sed -n 1925,2010p paper/*.txt; grep -n "Figure S4\." paper/*.txt; sed -n 2200,2300p paper/*.txt; sed -n 715,760p paper/*.txt;  python3 -c "import numpy,scipy,sklearn,statsmodels,fsspec,h5py,pandas;print('ok')"
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/s.py "Figure 5.ipynb" | grep -n "randind\|fold\|Global\|k==0\|threshold\|alpha" | head -40; python3 -I $TMPDIR/s.py "Figure 4.ipynb" | sed -n 700,900p; python3 -I $TMPDIR/s.py "Figure 3-supplement2.ipynb" | sed -n 60,110p
```

Result: not kept, because it reads the paper's text.

```
23:    above_threshold = t_val>thresh
24:    sig_clust = label(above_threshold)
34:        above_threshold = t_val>thresh
35:        sig_clust_rand = label(above_threshold)
51:out_path = '/Volumes/Bellet/Local_Global/processedData/%s/'%animal_id # path to the data
67:Global = []
100:        Global.append((Local[sess]!=Blocktype[sess]).astype(int))
104:        Include.append(np.ones(len(Global[sess])).astype(int))
117:Global = np.concatenate(Global)
144:AUC_glob = np.load(os.path.join(out_path,'AUC_Global_last_True_classical_0.6.npy'))
146:RandAUC_glob = np.load(os.path.join(out_path,'AUCRand_Global_last_classical_0.6.npy'))
176:Vars = ['Block type','Local','Global']
181:threshold = 3
182:alpha = 0.05
200:    ax[v].fill_between(t,av-sem,av+sem,color=colors[0],alpha=.2,linewidth=0)
201:    ax[v].plot(t,av,color=colors[0],alpha=.5,label='Same stimulus pair',linewidth=1)
205:    p = clustertest(av,randav,threshold)
208:        if p[l==j][0]<=alpha:
222:    ax[v].fill_between(t,av-sem,av+sem,color=colors[1],alpha=.2,linewidth=0)
226:    p = clustertest(av,randav,threshold)
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd  U="https://data-proxy.ebrains.eu/api/v1/public/datasets/c1f8fad9-0ea8-4a15-aace-e1c11c418f10/data-descriptor_e1c11c418f10.pdf"; curl -sL -m 60 -w '%{http_code}\n' -o $TMPDIR/dd/d.pdf "$U"; PYTHONPATH=$TMPDIR/pp python3 -c "
import pypdf,os
r=pypdf.PdfReader(os.environ['TMPDIR']+'/dd/d.pdf')
print('\n'.join(p.extract_text() for p in r.pages)[:9000])"; grep -n "^Figure S4" -A 28 paper/*.txt | head -45; pip install -q --target $TMPDIR/pp numpy scipy scikit-learn statsmodels pandas fsspec joblib h5py 2>&1 | tail -2
```

**Agent calls Bash**

```bash
curl -s -m 60 "https://search.kg.ebrains.eu/api/instances/c1f8fad9-0ea8-4a15-aace-e1c11c418f10" | head -c 3000; echo; curl -s -m 60 "https://search.kg.ebrains.eu/api/groups/public/documents/c1f8fad9-0ea8-4a15-aace-e1c11c418f10" | head -c 3000
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent**

Both the file list and the descriptor confirm there is no eye-position file. Next I'm testing the helper functions on synthetic inputs, in parallel.

**Agent calls Bash**

```bash
cd  export PYTHONPATH=$TMPDIR/pp:$PWD OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; cat > $TMPDIR/t1.py <<'E'
import numpy as np, pandas as pd, localglobal as lg, claims_more as cm
from sklearn.metrics import roc_auc_score
import statsmodels.api as sm
from statsmodels.formula.api import ols
rng=np.random.default_rng(0)
x=np.round(rng.normal(size=(200,5)),1); y=rng.integers(0,2,200)
print('auroc maxdiff',np.abs(lg.auroc(y,x)-[roc_auc_score(y,x[:,b]) for b in range(5)]).max())
n=280; s,l,g=(rng.integers(0,2,n) for _ in range(3)); g=((g==1)&(rng.random(n)<.7)).astype(int)
Y=rng.normal(size=(n,2))+(s*l)[:,None]*.4+l[:,None]*.3
P=cm.anova2(Y,s,l,g)
m=ols('r ~ C(s)+C(l)+C(g)+C(l):C(g)+C(l):C(s)+C(s):C(g)',pd.DataFrame(dict(r=Y[:,0],s=s,l=l,g=g))).fit()
a=sm.stats.anova_lm(m,typ=2); print(a.iloc[:,-1].values[:6],P[0])
# false-positive rate of cluster test
fp=0
for k in range(300):
    z=np.cumsum(rng.normal(size=(200,60)),1)*.3+rng.normal(size=(200,60)); yy=rng.integers(0,2,200)
    A,S=lg.auroc(yy,z,rng); p,_=lg.cluster_test(A,S); fp+=np.nanmin(np.r_[p,1])<.05
print('cluster FP',fp/300)
# bin_trials: spike placement incl. missing row
nch=2; rows=[[[ -0.2,0.1],[0.5]],[[0.05,0.61,1.0],[]],[[0.2],[1.5]]]
nn=np.array([len(c) for r in rows for c in r]); ss=np.concatenate([np.array(c,np.float32) for r in rows for c in r])
c=lg.bin_trials(np.array([0]),np.array([3]),np.array([[0,1,-1,2]]),nn,ss,nch)
t=lg.T0+lg.FINE*np.arange(c.shape[2])
print([np.round(t[c[0,i]>0],3) for i in range(2)])
# gauss: impulse at 1.0
C=np.zeros((1,1,c.shape[2]),np.uint8); C[0,0,int(round((1.0-lg.T0)/lg.FINE))]=1
r,tt=lg.rates_gauss(C); print('peak bin end',tt[r[0,0].argmax()],'integral',r.sum()*.025, tt[0],tt[-1])
r,tt=lg.rates_moving(C*0+1); print('moving',tt[0]-1.8,tt[-1]-1.8,r.min(),r.max())
E
cat > $TMPDIR/t2.py <<'E'
# across-session surrogate null: independent vs shared label shuffles over correlated training axes
import numpy as np, localglobal as lg
rng=np.random.default_rng(1)
for rho in (0,.2,.5):
    fp=[0,0]; N=60
    for it in range(N):
        A=[];S1=[];S2=[]
        for te in range(10):
            n=300; y=np.r_[np.zeros(n//2),np.ones(n//2)]
            sm=lambda q:np.apply_along_axis(lambda v:np.convolve(v,np.ones(5)/5,'same'),-1,q)
            com=sm(rng.normal(size=(n,40)))
            perms=np.array([rng.permutation(n) for _ in range(100)]); a=[];s1=[];s2=[]
            for tr in range(7):
                x=np.sqrt(rho)*com+np.sqrt(1-rho)*sm(rng.normal(size=(n,40)))
                u,v=lg.auroc(y,x,rng); a.append(u); s1.append(v)
                from scipy.stats import rankdata
                R=rankdata(x,axis=0); s2.append((y[perms]@R-(n/2)*(n/2+1)/2)/(n*n/4))
            A.append(np.mean(a,0));S1.append(np.mean(s1,0));S2.append(np.mean(s2,0))
        for j,S in enumerate((S1,S2)):
            c=lg.Curve(np.arange(40),A,S); fp[j]+=bool(c.above.any())
    print('rho',rho,'false positive above 0.5: independent shuffles',fp[0]/N,'shared shuffles',fp[1]/N,flush=True)
E
(timeout 100 python3 $TMPDIR/t1.py > $TMPDIR/o1 2>&1 &  timeout 100 python3 $TMPDIR/t2.py > $TMPDIR/o2 2>&1 & wait); cat $TMPDIR/o1; echo ----; cat $TMPDIR/o2; grep -n "S4\. " paper/*.txt | head; grep -n "horizontal\|T-test\|Channel 54" paper/*.txt | head
```

**Agent calls Bash**

```bash
cd  grep -n "Effects hold\|Additional decoding\|local axis\|mismatch response\|cross-condition\|Table S1\|Table S3\|Table S4" paper/*.txt | head -20; sed -n 2150,2200p paper/*.txt; sed -n 822,850p paper/*.txt; grep -n "context violation\|decreased with every" paper/*.txt | head
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 2036,2125p paper/*.txt; sed -n 4540,4575p paper/*.txt; grep -n "activated the\|with every\|still elicited" paper/*.txt | head -5; grep -n "randind = " $TMPDIR/code/"Figure 3.ipynb" | head; sed -n 1,30p $TMPDIR/ctl.txt >/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -c "^- id:" bellet-2021.yaml; grep "^- id:" bellet-2021.yaml | wc -l; grep -c "data: elsewhere" bellet-2021.yaml; sed -n 958,972p paper/*.txt; grep -n "questions/\|assum" $TMPDIR/main.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent**

## A. Outcomes

The claims file has 38 claims. My outcomes are 28 reproduced, 6 partially reproduced, 1 not reproduced and 3 blocked. "Seeds n/5" is the number of the five seeds that gave the outcome in the table.

| Claim | Outcome | Reason |
|---|---|---|
| tables2-trial-counts | reproduced | 16/16 session totals and 128/128 cells equal Table S2 without habituation (cell 15). |
| fig2d-selectivity-types | partially_reproduced | Holm-Sidak gives 25.3 / 5.6 / 36.8 / 32.4% against 28 / 4 / 33 / 35, so 2 of 4 are within tolerance. BH gives 0 of 4 (cell 18). |
| fig2-selectivity-variables | reproduced | The required order holds under both corrections. Under Holm-Sidak, local x global and stimulus alone are outside tolerance; these are listed only (cell 20). |
| figs2-informative-channels | not_reproduced | At best 2 of 6 named channels rank first; at least 3 are needed for partial (cell 54). |
| fig3af-stimulus-identity | partially_reproduced | Items 1–3 peak at 0.93–0.97. The last item peaks at 0.830 in A, below the 0.9 bound, and 0.866 in H. On xY trials alone it reaches 0.716 and 0.822. The first 1–2 bins after the last onset are not significant. Only the xx\|xx variant V3 passes (cell 23). |
| fig3bg-serial-position | reproduced | xx trials give 0.70/0.41/0.34/0.51 in A and 0.64/0.32/0.30/0.43 in H, against chance 0.25, which matches the claims file. Variant V4 drops item 4 in A to 0.240 (cell 32). |
| fig3bg-first-item-reactivation | reproduced | Differences are +0.23 to +0.34, positive in every session (cell 34). |
| figs3-last-item-incomplete-trials | reproduced | Holds for all stop positions in both monkeys under reading (a). Reading (b) fails in H for all three (cell 36). |
| fig3ch-global-context | reproduced | 4/4 bins before onset and 72/72 bins from 0 to 1.8 s are significant in both monkeys (cell 25). |
| tables3-s4-context-channels | reproduced | Holm-Sidak on test trials puts 8 of 8 counts within tolerance; BH puts 0 of 8 (cell 27). |
| figs4ab-example-channels | reproduced | 4 of 4 channels when numbered from 0 (cell 29). |
| fig3di-local-deviance | reproduced | Peaks are 0.992 at 0.200 s and 0.921 at 0.175 s (cell 39). |
| figs4gh-unpredicted-local-deviants | reproduced | Significant clusters peak at 0.726 and 0.592, and both xY types lie above both xx types (cell 41). |
| fig3ej-global-deviance | reproduced (fragile) | Peaks are at 0.550 and 0.475 s, later than local. Seeds 3/5; two seeds put A at 0.575 s, outside ±0.06 (cell 43). |
| fig3ej-biphasic | reproduced | Both phases hold in both monkeys under both readings. Signs are not opposite in A under (a) (cell 46). |
| figs4cd-global-deviance-by-sequence | reproduced | xY starts before xx: 0.05 against 0.10 s in A, 0.10 against 0.175 s in H. Seeds 4/5 (cell 48). |
| figs4ef-cross-condition | partially_reproduced | H passes under both balance readings. A fails under (a), with its cluster at 0.550–0.650 s. Seeds 3/5; the other two give reproduced (cell 50). |
| figs4gh-local-axis-no-global | reproduced | No cluster above 0.5 begins in the late period. In H the early cluster runs to 0.325 s, past the 0.2 s boundary (cell 52). |
| figs5ab-eye-velocity-local | blocked: data_missing | No eye signal in the deposit (see below). |
| figs5ab-eye-velocity-global | blocked: data_missing | Same. |
| figs5ab-deviance-without-eye-movements | blocked: data_missing | Trial removal needs eye velocity. |
| participation-ratio | partially_reproduced | Reading (b) puts 12 of 16 within 10%; the misses are the four item values of H. Reading (a) puts 0 of 16 (cell 57). |
| figs5cd-interactions-main-effects | partially_reproduced | All six are significant, but the stimulus peak falls 12.8% in A and 11.3% in H, over the 10% limit (cell 59). |
| figs5cd-interactions-decoded | reproduced | 6 of 6 are significant (cell 61). |
| fig4a-d-context-after-any-trial | reproduced | 72/72 bins in all four comparisons (cell 64). |
| fig4ef-context-weakened | reproduced | All four cases have p ≤ 0.023. Seeds 4/5 (cell 66). |
| fig4ef-context-restored | reproduced | Trial 3 is not weaker in any case (cell 68). |
| fig4gh-habituation-slope | partially_reproduced | Slopes are positive with Z 8.15 and 9.60, but 0.0127 and 0.0064 are about twice the paper's 0.0069 and 0.0031 (cell 70). |
| fig4ij-context-on-deviance-axis | reproduced | Significant in 67–70 of 72 bins, pooled and session-averaged (cell 73). |
| fig4ij-rare-xx-extra-deviation | reproduced (weak in H) | A is clear. H gives +0.214 against its own mean of +0.187, a margin of 0.027 with no uncertainty shown (cell 75). |
| fig5-generalization-context | reproduced (H depends on the null, B1) | Significant clusters for different pairs; peaks are 0.566 and only 0.521 (cell 78). |
| fig5-generalization-local-deviance | reproduced | Peaks are 0.979 and 0.867 (cell 80). |
| fig5-generalization-global-deviance | reproduced | Peaks are 0.605 and 0.545 (cell 82). |
| fig6b-deviance-decoder | reproduced | Peaks are 0.751, 0.684 and 0.667, all significant at p < 0.01 (control cell 6). |
| fig6c-deviance-not-adaptation | reproduced | Significant from 0.12 to 0.38 s, peak 0.613 (control cell 8). |
| figs6-change-decoder | reproduced | XXXY against XXXX peaks at 0.783 and against WXYZ at 0.604, both significant (control cell 15). |
| fig6a-change-response-declines | reproduced | Reading (b) falls 0.650, 0.585, 0.568, 0.551. Reading (a) rises from position 3 to 4 (control cell 10). |
| fig6d-diverse-mua | reproduced | 3 of the 5 lowest channels fire less and 5 of the 5 highest fire more at p < 0.01 (control cell 13). |

**Blocked claims, checked at the archive.**
- The EBRAINS file list has four pickles, a licence and a data descriptor.
- The descriptor says eye movements were monitored but lists no eye file.
- The paper's Figshare deposit holds the same four pickle names and sizes. The MD5 of the two single-unit files matches the EBRAINS hash.
- The printed columns contain no eye signal, so no part of these claims that involves eye movements can be tested.

## B. Problems

1. **[affects a conclusion] `claims_mua.across`: the surrogate null may be too narrow.**
   - Labels are shuffled independently for each training session, then averaged over training sessions. The same test trials are reused, so the true averages are correlated while the surrogates are not.
   - In my synthetic null (10 test and 7 training sessions), false positives above 0.5 were 22% at a projection correlation of 0.2 and 72% at 0.5. With one shuffle shared across training sessions they were at most 2%.
   - The published code also shuffles per session pair, but the Methods wording allows a shared shuffle. That reading was not run or stated.
   - It matters most for fig5-generalization-context in monkey H (peak 0.521), which could fall to partial. The correlation in the real data is unknown.

2. **[affects a conclusion] `claims_more.participation`, cell 57: reading (b) is not fully "as in the code".**
   - The code's item coefficients come from its own decoder, which uses all trials and 575 ms windows (V4). Its responsive sites come from all completed trials.
   - The notebook uses test trials and 300 ms for the first, and test trials for the second.
   - The only four values outside tolerance are the item values of H, which depend on this decoder. The outcome could change, and the mismatch is not stated.

3. **[does not affect a conclusion] Cells 70–71: the twofold slope is unexplained.** Under V2 the Z values (8.84 and 8.76) nearly match the paper's (8.87 and 8.65), while the slopes are 1.9 and 2.0 times too large. That points to a scale factor, not a different effect. The notebook should say so.

4. **[does not affect a conclusion] `load_units`, cell 18: neuron selection differs from the code's.** It gives 70 responsive neurons (11, 11, 10, 12, 13, 13) where the code prints 67 (11, 12, 9, 13, 11, 11).
   - The code's 25 ms bin indexing appears to shift its response windows by about one bin.
   - The notebook follows the criterion's windows, but two values miss tolerance by only 0.1 and 0.5 points, so the difference deserves a note.

5. **[does not affect a conclusion] Seed dependence.** fig3ej-global-deviance, figs4cd, figs4ef and fig4ef-context-weakened change outcome between seeds. The notebook prints this, and it should accompany those outcomes.

6. **[does not affect a conclusion] Cells 66 and 68: the isolated-deviant variant gives not_reproduced for both claims.** Only H xx blocks show the drop, and there it persists at trial 3 (p = 0.016). The variant is outside the criterion and has far fewer trials (69–119).

7. **[does not affect a conclusion] Context decoding and block structure.** Random folds put trials of the same four blocks in both training and test, and the shuffles ignore slow drift. Decoding before onset could partly reflect drift. The paper does the same, but the notebook does not mention it.

8. **[does not affect a conclusion] `control.diverse`: selection and test share trials.** Channels are ranked by a decoder fitted on the trials then used for the t tests. Across all 96 channels, 22 fire more and only 3 fire less, so "far more diverse" has thin support.

9. **[does not affect a conclusion] Cell 27: Table S3's first row is not matched.** The notebook gives 4.14 and 6.29 spikes/s with T −8.7, against 4.44, 6.49 and −7.97. A window of 0 to 1.5 s fits the xx mean better. This is shown but not discussed.

10. **[does not affect a conclusion] Cells 48 and 52: two details differ from the Figure S4 legend.** The legend has the rare-xx response earlier in H than in A; here it starts at 0.175 s in H and 0.10 s in A. The legend finds the reversed local-axis effect significant only in A; here H is also significant at 1.2–1.4 s.

11. **[does not affect a conclusion] `control.deviance_decoder`: training images.** The Methods say only images occurring in both XXXY and XXXX were used for training. The notebook follows the code, which does not apply that restriction, and does not state the difference.

12. **[does not affect a conclusion] Claims file.**
    - O2 settles test trials for the context test but does not say that the code's responsiveness test uses all completed trials.
    - The "at least 0.9" bounds and most rules for partial reproduction are the reader's own, as the file says.
    - I found no misreading of the paper that changes an outcome.

**Helper functions that passed synthetic tests:**
- `auroc` equals scikit-learn's.
- `anova2` equals statsmodels type II.
- `cluster_test` has a 4% false-positive rate on single-session data.
- `bin_trials` places spikes correctly, including when an item row is missing.
- `rates_gauss` and `rates_moving` have correct units and bin times.

## C. What I could not check

- **Fig. 5 context in monkey H under a shared shuffle.** Add `across` with one label permutation per test session applied to all training axes, with p values and the correlation between projections.
- **Participation ratio under the code's own choices.** Add reading (b) with the V4 item decoder and responsiveness on all completed trials.
- **Source of the slope factor.** Add the norm of the unscaled context axis per session, and the slope computed with a halved difference or 0/1 regressors.
- **Neuron selection.** Add the corrected responsiveness p values per neuron, and the selectivity shares with the code's exact bins.
- **Size of the H effect in fig4ij-rare-xx-extra-deviation.** Add per-session values or a confidence interval.
- **Drift in context decoding.** Add decoding with whole blocks held out.
- **EBRAINS version history.** The Knowledge Graph search API timed out. The descriptor says this is the first version, but I could not confirm that no later one exists.
- **`docs/protocol.md`, `docs/archives/` and `questions/bellet-2021.yaml`** were not among my materials. I relied on the claims file for the O2 amendment.
- **Raw data loading.** I did not download the data or re-run the notebook. The exact match with Table S2 and the control counts (8895 stimuli, 948, 757 and 567 images) support the loading.

## End of run

36 turns, 6 minutes, $2.81 at API prices, result: success.
