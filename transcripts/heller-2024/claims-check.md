# heller-2024 · claims-check · run 52446082313

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; python tools/claims_check.py claims/heller-2024.yaml paper/*.txt; wc paper/*.txt claims/heller-2024.yaml
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/heller-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Heller, Hamersky & David (2024), "Task-specific invariant representation in auditory
2	# cortex" (eLife), doi:10.7554/elife.89936 (heller-2024), whose data are in DRYAD:z08kprrp4.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# Text read. The version of record from PubMed Central (PMC11341091, JATS flattened, in
7	# paper/10.7554-elife.89936.txt): main text, Methods, and the legends of Figures 1 to 5 and of all
8	# their figure supplements, which are the paper's whole supplement. No PDF was supplied. The images
9	# of Figures 1 to 5, Figure 2-S2, 3-S1, 3-S2, 4-S1, 5-S1 and 5-S2 were viewed on eLife's image
10	# server (version 1 files) for the counts, directions and significance marks printed in the panels
11	# only. "Figure 3-S1" below means Figure 3, figure supplement 1, and so on.
12	#
13	# Code read. https://github.com/crheller/eLife2024_Task, commit
14	# 1e9dea8e63d63f4f5fd2d18d0455ce215aad7e9a (cache scripts for the analyses, one script per figure,
15	# helpers), and the package it uses for dimensionality reduction and d-prime,
16	# https://github.com/crheller/dDR (master branch, dDR/dDR.py and dDR/utils/decoding.py; the paper's
17	# environment file does not pin a commit). The repository holds no data and no printed outputs.
18	#
19	# The dataset, by its archive title and description only: spike-sorted data of all the
20	# electrophysiology experiments as spike counts at 10 Hz and 50 Hz, in the NEMS recording format,
[... 599 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.89936.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && for r in eLife2024_Task dDR; do git clone -q https://github.com/crheller/$r 2>&1 | tail -2; done; ls *; git -C eLife2024_Task log -1 --format=%H; find eLife2024_Task -name '*.py' | xargs wc -l; ls paper; grep -ln "^checks:" claims/*.yaml | head -3
```

```
error: unexpected argument '-e' found

  tip: to pass '-e' as a value, use '-- -e'

Usage: ls [OPTION]... [FILE]...

For more information, try '--help'.
1e9dea8e63d63f4f5fd2d18d0455ce215aad7e9a
    28 eLife2024_Task/settings.py
   300 eLife2024_Task/cacheScripts/cache_FA.py
   265 eLife2024_Task/cacheScripts/cache_popDecoding.py
   153 eLife2024_Task/cacheScripts/cache_singleNeuronDprime.py
    82 eLife2024_Task/cacheScripts/cache_uTar_uCat.py
   409 eLife2024_Task/cacheScripts/cache_popChoiceDecoding.py
    99 eLife2024_Task/figure_scripts/fig1/fig1_and_S1.py
   155 eLife2024_Task/figure_scripts/fig4/fig4a-b.py
   137 eLife2024_Task/figure_scripts/fig4/S1.py
    66 eLife2024_Task/figure_scripts/fig5/S1.py
    83 eLife2024_Task/figure_scripts/fig5/fig5b.py
   171 eLife2024_Task/figure_scripts/fig5/fig5c-d_and_S2.py
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/eLife2024_Task && command cat cacheScripts/cache_singleNeuronDprime.py cacheScripts/cache_popDecoding.py helpers/decoding.py helpers/preprocessing.py helpers/fametrics.py
```

```
"""
Quick analysis to calculate d-prime between each target and catch
for each neuron. Save in one big dataframe.
"""
import os
rdir = os.path.dirname(os.path.dirname(__file__))
import sys
sys.path.append(rdir)

from nems.tools import recording

from itertools import combinations
from dDR.utils.decoding import compute_dprime
import helpers.tin_helpers as thelp
from settings import RESULTS_DIR
import numpy as np
import pandas as pd

min_trials = 5
n_resamples = 100
[... 645 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/eLife2024_Task && command cat helpers/loaders.py cacheScripts/cache_FA.py figure_scripts/fig5/*.py
```

```
<persisted-output>
Output too large (45.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/87cc66d0-e403-40ab-9714-c8d263ca8204/tool-results/bio4iqkex.txt

Preview (first 2KB):
import os
rdir = os.path.dirname(__file__)
import sys
sys.path.append(rdir)

from nems.tools import recording

from settings import RESULTS_DIR
import preprocessing as preproc
import tin_helpers as thelp
import numpy as np
import pandas as pd
import pickle
import logging

log = logging.getLogger(__name__)
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/eLife2024_Task && command cat figure_scripts/fig1/fig1_and_S1.py figure_scripts/fig2/fig2b-e_and_S2.py figure_scripts/fig3/fig3bc,ef_and_S2.py figure_scripts/fig3/S1.py
```

```
"""
Summary of behavior performance across all training (on real task)
for each animal

RT plots for each animal (for a supplmental)
d' performance across all animals as summary
"""
# set up python path to access helper functions
import os
rdir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
import sys
sys.path.append(rdir)

from settings import RESULTS_DIR
import json
import helpers.tin_helpers as thelp
from helpers.plotting import plot_RT_histogram
import numpy as np
import matplotlib.pyplot as plt

[... 673 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/eLife2024_Task && command cat figure_scripts/fig4/*.py cacheScripts/cache_popChoiceDecoding.py; command cat ../dDR/dDR/utils/decoding.py ../dDR/dDR/dDR.py; command tail -60 $OLDPWD/claims/abramson-2023.yaml
```

```
<persisted-output>
Output too large (46.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/87cc66d0-e403-40ab-9714-c8d263ca8204/tool-results/bb1pawpc9.txt

Preview (first 2KB):
"""
Summary figure of choice decoding

Show early / late trial choice decoding for hit vs. miss (don't use correct reject for this)
Break up my SNR and by brain region.

Point is that choice decoding does not change signficantly over the course of the trial.
This suggests that "choice" decoder readout is probably more like impulsivity (see pupil results -
we have a per trial baseline difference in pupil between hit and miss trials
"""
import os
rdir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
import sys
sys.path.append(rdir)

import matplotlib.pyplot as plt
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/eLife2024_Task && command sed -n 28,424p helpers/loaders.py
```

```
balance: If true, on a per stimulus basis, make sure there are equal number of 
        active and passive trials (using random subsampling of larger category)

    regresspupil: If true, use linear regression to remove anything that can be explained with first order pupil

    pupexclude: If true and mask=["PASSIVE_EXPERIMENT"], exclude trials where pupil size does
        not match active distribution of pupil size.

    get_full_trials: If true, in the returned dictionary also return full trials, with labels matching the
        respective stim of interest on that trial. For example, if I wanted all full catch trials, by returned
        X dict would have a field called X["TRIAL_<catch token>"].
        Only do this for CAT_ and TAR_ stim, though. Otherwise going to be a crazy big dictionary

    return: 
        X - neuron x rep x time bin (spike counts dictionary for each epoch)
        Xp - 1 x rep x time bin (pupil size dict)
    """     

    if from_trial_start & (get_full_trials==False):
        raise ValueError("To reference from trial start, get_full_trials must be True")
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/eLife2024_Task && command cat cacheScripts/cache_FA.py figure_scripts/fig5/S1.py figure_scripts/fig5/fig5b.py
```

```
"""
Cache FA model and metrics for all sites.

Inspired by Umakanthan 2021 neuron paper -- bridging neuronal correlations / dim reduction
Cache script --  
for each site, calculate:
    - % shared variance
    - loading similarity
    - dimensionality
    - also compute dimensionality / components of full space, including stimuli, using PCA (trial-averaged or raw data?)
        - think raw data is okay, but we'll do both. The point we want to make is that variability coflucates in a space with dim < total dim
"""
import os
rdir = os.path.dirname(os.path.dirname(__file__))
import sys
sys.path.append(rdir)

import helpers.fametrics as fhelp
from settings import RESULTS_DIR
import pandas as pd
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/eLife2024_Task && command cat figure_scripts/fig5/fig5c-d_and_S2.py; command cat figure_scripts/fig4/S1.py | command tail -85;
```

```
import os
rdir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
import sys
sys.path.append(rdir)

from settings import RESULTS_DIR

from helpers.path_helpers import local_results_file
import scipy.stats as ss
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

nboots = 1000 # for sig testing

batch = 324
sqrt = True
db = pd.read_csv(os.path.join(RESULTS_DIR, "db.csv"), index_col=0)
sites = db.site

[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/eLife2024_Task && command cat figure_scripts/fig4/fig4a-b.py; command sed -n 1,130p ../dDR/dDR/utils/decoding.py;  command sed -n 1,200p ../dDR/dDR/dDR.py
```

```
"""
Compare behavioral vs. neural dprimes
"""
import os
rdir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
import sys
sys.path.append(rdir)

from helpers.path_helpers import local_results_file
from settings import RESULTS_DIR
import scipy.stats as ss
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

sqrt = True
db = pd.read_csv(os.path.join(RESULTS_DIR, "db.csv"), index_col=0)
sites = db.site

# load neural dprime
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/eLife2024_Task && command sed -n 60,409p cacheScripts/cache_popChoiceDecoding.py; command grep -n "def get_sound_labels" -A45 helpers/tin_helpers.py; command cat README.md; command tail -45 ~/work/encore-registry/encore-registry/claims/abramson-2023.yaml
```

```
if mo=="fa":
            mask.append("FALSE_ALARM_TRIAL")
        if mo=="pa":
            mask.append("PASSIVE_EXPERIMENT")
        if mo=="paB":
            mask.append("PASSIVE_EXPERIMENT")
            pup_match_active = True
    return mask, pup_match_active


for site in sites:
    print(f"\n\n {site} \n\n")
    for modelname in modellist:
        try:
            # STEP 2: Read / parse system arguments
            mask = []
            method = "unknown"
            ndims = 2
            factorAnalysis = False
            fa_perstim = False
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/img && cd $TMPDIR/img && for f in fig2 fig3 fig5 fig2-figsupp2 fig3-figsupp1 fig3-figsupp2 fig4-figsupp1 fig5-figsupp1 fig5-figsupp2; do curl -sS -m 60 -o $f.jpg -w "$f %{http_code} %{size_download}\n" "https://iiif.elifesciences.org/lax/89936%2Felife-89936-$f-v1.tif/full/1500,/0/default.jpg"; done; pwd; file *
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/fig2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/fig2-figsupp2.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/fig3.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/fig5.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/fig3-figsupp1.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/fig3-figsupp2.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/fig4-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/fig5-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/fig5-figsupp2.jpg"
}
```

Result: no output.

**Agent**

The panel counts, directions and significance marks all match the figures. Now I'll make the corrections.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
p='claims/heller-2024.yaml'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("""#    target vs. catch (T vs. C). Each stimulus needs at least 5 active and 5 passive trials.
""","""#    target vs. catch (T vs. C). Each stimulus needs at least 5 active and 5 passive trials. The legend
#    of Figure 1 calls the catch a distractor too; the code puts pairs of a distractor with the catch in
#    a class of their own, which no figure uses, so D vs. D leaves them out.
""")
r("""#    pairs of a category within a session. Tests are two-sided Wilcoxon signed-rank tests across
#    sessions, alpha 0.05 (Methods, Statistical tests). No correction is mentioned.
""","""#    pairs of a category within a session. Tests are Wilcoxon signed-rank tests across sessions, alpha
#    0.05 (Methods, Statistical tests), two-sided as in the code (the scipy default; the text does not
#    say). No correction is mentioned.
""")
r("""    from near chance at the lowest SNR to its highest""","""    approaching chance at lower SNRs and at its highest""")
r("""approaching chance at lower SNRs and at its highest value for the pure tone""","""from values approaching chance at low SNR to its highest value for the pure tone""")
r("""    and is its highest. Partially reproduced when only the mean over animals behaves so. The paper
""","""    and is its highest. Partially reproduced when only the mean over animals behaves so. The paper sets
    no bound for "approached the chance level", so the mean at each SNR is reported beside 0. The paper
""")
r("""    the dDR package). Significant when""","""    the dDR package). The Methods and the Figure 2D legend give d-prime as the difference of the mean
    z-scored responses, without saying over which trials the z-score is taken; the code settles it, and
    the difference of means after z-scoring each neuron over all its single-trial responses is shown as
    a variant. Significant when""")
r("""    lick window opens, which are 0 to 0.1 s and 0.1 to 0.2 s of the epoch (fig4/S1.py), for the first
    distractor and for the target.""","""    lick window opens, which are 0 to 0.1 s and 0.1 to 0.2 s of the epoch (fig4/S1.py), for the first
    distractor and for the target. The Methods open the lick window 0.2 s after target onset, and the
    epoch starts 0.1 s before the sound (D1), so the window from 0.2 to 0.3 s also precedes licking; the
    result with it included is shown as a variant.""")
a=s.index("    discrimination axis is open. Readings (a) the optimal"); b=s.index("- id: fig5b-dpeg-alignment-unchanged")
s=s[:a]+"""    axis is the difference of the mean responses to target and catch, which the Methods name the "sound
    discrimination axis (signal axis)", the term the Results use for this figure, and which fig5b.py
    uses. The Methods also call the optimal linear axis of D5 a discrimination axis. Readings (a) the
    difference of the mean responses; (b) the optimal linear axis of D5 taken back to neuron space. In
    both, each state has its own axis. Variants from the code are the difference of means projected on
    the dDR plane (D4), the active state's axis used for both states, and target-catch pairs as samples
    (F1).
"""+s[b:]
r("""signed-rank test across sessions. The
    axis is""","""signed-rank test across sessions. The
    discrimination axis is""")
r("""    judged on reading (a) of the discrimination axis, with""","""    judged on reading (a) of the discrimination axis (the difference of the mean responses), with""")
a=s.index("  criterion: The paper gives no test. Simulations S (header) as in"); b=s.index("- id: choice-gain-sufficient")
s=s[:a]+"""  criterion: A claim of absence for which the paper reports no test of its own. Simulations S (header)
    as in fig5s2-a1-covariability-improves-prediction, on the A1 sessions, comparing the predicted change
    with covariability fixed (independent variance model) and with it changing (shared variance model).
    Each session's value is the mean of its T vs. T and T vs. C changes. Judged on the paper's test for
    pairwise comparisons in Figure 5 (Methods, Statistical tests). Reproduced when the two models do not
    differ across sessions by a Wilcoxon signed-rank test (p of 0.05 or more), not reproduced when they
    do. The two means, their difference and their standard errors, which the shading of panel A
    displays, are reported. The gain only model against the shared variance model is shown as well.
"""+s[b:]
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-29
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Checked against the text, the code at the commit named in the header, and the version 1 images of Figures 2, 3 and 5 and of supplements 2-S2, 3-S1, 3-S2, 4-S1, 5-S1 and 5-S2. The counts, directions and significance marks the claims read from these panels are right.
  - fig5b-a1-alignment-increases, criterion. The two readings of the discrimination axis were in the wrong order. The Methods name the difference of means the "sound discrimination axis (signal axis)", the Results use that term for Figure 5B, and fig5b.py computes it, so it is now reading (a) and the optimal linear axis is (b). The code's projection on the dDR plane was added as a variant.
  - fig5b-dpeg-alignment-unchanged, criterion. As a claim of absence it is judged on reading (a), which was the optimal linear axis. It is now judged on the difference of means, for the reason above.
  - fig5s2a-a1-mean-gain-without-covariability, criterion. It offered two readings, which the protocol does not allow for a claim of absence, and never said when the claim is reproduced. It is now judged on the paper's pairwise test for Figure 5, on one value per session, and the standard errors are reported.
  - fig2bc-a1-discriminable-neurons, criterion (used by the other three count claims of Figure 2). It did not say that the paper defines d-prime as a difference of mean z-scored responses. The code's formula stays the main result, as the Methods leave the z-score open, and the text's form is a variant.
  - fig4s1-choice-early-late-same, criterion. The script stops at 0.2 s of the epoch, but by the Methods licks count from 0.2 s after target onset, which is 0.3 s of the epoch. The third window was added as a variant.
  - fig1b-psychometric-dependence, statement and criterion. "Near chance at the lowest SNR" said more than the paper's "approached the chance level" for lower SNR targets. The wording was changed, and the mean at each SNR is now reported.
  - Header D7. The text does not say that the Wilcoxon tests are two-sided. This is now credited to the code.
  - Header D6. Added that pairs of a distractor with the catch are left out of D vs. D, as in the code.
  - Not settled, header D3. The Methods z-score the population activity without saying over which trials, and the code does not z-score. Both readings are run.
  - Not settled, fig5s1a-loading-similarity. The p-value printed for dPEG cannot come from a two-sided exact test on 12 sessions, which contradicts the Methods and the n in the legend. The code tests single stimuli.
  - Not settled, fig2de-bidirectional. The paper gives no count per direction. At a two-sided 5% threshold about 24 of 481 and 19 of 377 neurons are expected by chance, on both sides, so a reproduced outcome is weak evidence.
  - Not settled, choice-gain-sufficient. The paper shows no figure, number or test, and the repository lacks load_choice_FA_model, so most of the method is a reading. It may have to be blocked as methods_underspecified.
  - Not settled, fig4-dpeg-behavior-correlation and fig4-a1-no-behavior-correlation. The paper does not say whether pupil correction applies in Figure 4. The code applies none, and that is followed.
"""
open(p,'w',encoding='utf-8').write(s)
E
python $TMPDIR/fix.py && python tools/claims_check.py claims/heller-2024.yaml paper/10.7554-elife.89936.txt; git status --short; git diff | command grep '^[-+]' | command head -150; command grep -nE '—|–|\brather\b' claims/heller-2024.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/heller-2024.yaml'));print(len(d['claims']),d['checks'][0]['date'],all(isinstance(c,str) for c in d['checks'][0]['changes']))"; rm -rf $TMPDIR/img $TMPDIR/fix.py
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/heller-2024.yaml: 31 claims, 30 quotes, 18 statistical values, 0 problems`. The result was the same before and after my edits.

I checked the file against the full text, the authors' code at the cited commit, and eLife's images of the panels the claims read numbers or marks from. I did not open any data. All printed counts, directions and significance marks are right, and no expected value or recorded statistic needed changing. Every main finding has a claim, and none comes from outside the paper.

## Changes
- **`fig5b-a1-alignment-increases`**: the two readings of the discrimination axis were in the wrong order. The Methods, the Results wording and `fig5b.py` all support the difference of mean responses, so that is now reading (a).
- **`fig5b-dpeg-alignment-unchanged`**: this absence claim was judged on the less supported axis. It is now judged on the difference of means.
- **`fig5s2a-a1-mean-gain-without-covariability`**: it had two readings, which the protocol does not allow for an absence claim, and no rule for "reproduced". It now rests on the paper's Wilcoxon test across sessions.
- **`fig2bc-a1-discriminable-neurons`** (also used by the other three Figure 2 count claims): the paper's own z-score definition of d-prime was missing. It is now a variant beside the code's formula.
- **`fig4s1-choice-early-late-same`**: a third time window that also comes before licking is allowed is now a variant.
- **`fig1b-psychometric-dependence`**: "near chance at the lowest SNR" said more than the paper does, so I reworded it. The mean at each SNR is now reported.
- **Header**: two-sided testing is now credited to the code, since the paper does not state it. Distractor vs. distractor now explicitly leaves out pairs with the catch.

## Still open
- **Z-scoring for population decoding:** the Methods use it without saying over which trials, and the code does not do it. Both are run.
- **`fig5s1a-loading-similarity`:** the dPEG p-value (6.9e-5) is impossible for an exact two-sided test on 12 sessions. The code tests single stimuli instead.
- **`fig2de-bidirectional`:** chance alone would give significant neurons in both directions, so reproducing it is weak evidence.
- **`choice-gain-sufficient`:** the paper gives no figure, number or test, and a function the code needs is missing. It may end up blocked as `methods_underspecified`.
- **Figure 4:** the paper does not say whether pupil correction applies. The file follows the code, which applies none.

**Ready for an attempt:** yes (`ready: true`). Nothing was committed or pushed.

## End of run

26 turns, 2 minutes, $1.94 at API prices, result: success.
