# panichello-2024 · claims-check · run 51890297842

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/panichello-2024.yaml $f; done; grep -n "Reader" docs/protocol.md; wc claims/panichello-2024.yaml
```

**Agent calls Read**

```json
{
 "file_path": "claims/panichello-2024.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Panichello, Jonikaitis, Oh, Zhu, Trepka and Moore (2024), Nature, "Intermittent rate
2	# coding and cue-specific ensembles support working memory", tested on DRYAD kkwh70sct.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# Text read: the version of record from PubMed Central (PMC11634780, JATS flattened to
7	# paper/10.1038-s41586-024-08139-9.txt), with main text, Methods, Extended Data legends, the
8	# Reporting Summary and the Peer Review File. No PDF of the article was available, so the plots of
9	# Figs 1 to 6 were not seen. The Peer Review File PDF reprints panels of Extended Data Figs 2, 4,
10	# 5, 6, 7 and 10 as Figs R2 to R15; pages 11, 14 to 19, 21, 27 and 28 were viewed. A value called
11	# "read off the plot" below is approximate and is context, never a target.
12	# Of the dataset, only the title was read for its content; the registry's own listing of the target
13	# also showed its file count, total size, file format and the name of one file. No file was opened,
14	# and nothing below rests on that listing.
15	#
16	# Code read: https://github.com/panichem/SingleTrialDynamics, commit 06492ac. It holds functions,
17	# not scripts that make the figures: task/taskCode.m (the MGS task), clust/clusterMassOneSampZ.m
18	# (On states), bmm/ (beta mixtures) and ccgs/ (CCGs and jitter). The classifier, tuning, population
19	# rate, regression, dPCA, Manhattan distance and joint selectivity code is not there.
20	#
[... 935 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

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

**Agent calls Bash**

```bash
sed -n 1,420p paper/*.txt | cut -c1-6000 | head -c 95000 > $TMPDIR/a; wc $TMPDIR/a; grep -nE "^#|^(Methods|Results|Discussion|References|Extended)" paper/*.txt | head -100; ls -d repos code* 2>/dev/null; tail -c 1500 $(ls claims/*.yaml | head -3 | tail -1)
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08139-9.txt",
 "limit": 330,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && git clone -q https://github.com/panichem/SingleTrialDynamics 2>&1 | tail -3; cd SingleTrialDynamics && git log -1 --format=%H && git ls-files && wc -l clust/*.m bmm/*.m ccgs/*.m
```

```
06492ac8a5fe90315723722c2cde40f0f8b83a65
LICENSE
README.md
bmm/bmmFit.m
bmm/bmmFit_1.m
bmm/bmmPDF.m
bmm/bmmPDF_1.m
bmm/ll_bmmPDF.m
bmm/ll_bmmPDF_1.m
ccgs/analyze_ccgs.m
ccgs/jitter.m
ccgs/xcorr_gm.m
clust/clusterMassOneSampZ.m
clust/getClust.m
task/taskCode.m
  35 clust/clusterMassOneSampZ.m
   6 clust/getClust.m
  41 bmm/bmmFit.m
  40 bmm/bmmFit_1.m
  17 bmm/bmmPDF.m
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08139-9.txt",
 "offset": 330,
 "limit": 720,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08139-9.txt",
 "offset": 1050,
 "limit": 730,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/SingleTrialDynamics; cat README.md clust/*.m bmm/*.m ccgs/*.m; grep -nE "loc|Loc|theta|45|angle|TarN|315" task/taskCode.m | head -80; ls $OLDPWD; which pdftoppm mutool; python -c "import fitz"
```

```
Exit code 1
# SingleTrialDynamics

This repository contains the custom behavioral and analysis functions supporting Panichello, Jonikaitis, Oh, Zhu, Trepka, & Moore, 2024.

./task/taskCode.m presents stimuli and records behavioral responses in the memory-guided saccade task. 

./clust/clusterMassOneSampZ.m is the core function used to identify significant epochs of above-chance confidence ('On states'), corrected for multiple comparisons, as described in Figure 4. 

./bmm/bmmFit.m and ./bmm/bmmFit_1 return the log likehood and parameters of the best-fitting double- and single-component beta mixture models for data with domain [0, 1], as described in Figure ED5. 

./ccgs/analyze_ccgs.m is the core function used to compute the firing-rate normalized and jitter corrected CCGs analyzed in Figures 5 and 6. 
function [pvals, clustMass, clustIdx, rawP] = clusterMassOneSampZ(x,varargin)

[nShuff, nTP] = size(x);

dat = x(1,:);
shuff = x(2:end,:);
z = ( dat - mean(shuff,1) ) ./ std(shuff,[],1);
mask = abs(z) > 1.96;
[... 333 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08139-9.supp2.pdf",
 "pages": "11,14-19"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08139-9.supp2.pdf",
 "pages": "21-28"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; head -45 code/SingleTrialDynamics/ccgs/analyze_ccgs.m; python -m venv v >/dev/null && v/bin/pip -q install pypdfium2 pillow 2>&1 | tail -2; mkdir -p img; v/bin/python - "$OLDPWD/paper/10.1038-s41586-024-08139-9.supp2.pdf" <<'E'
import sys,pypdfium2 as p
d=p.PdfDocument(sys.argv[1]); print(len(d))
for n in (11,14,15,16,17,18,19,21,27): d[n-1].render(scale=1.6).to_pil().save(f"img/p{n}.png")
E
ls $TMPDIR/img; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent**

The mechanical check is clean so far (0 problems), and the paper, peer review file and code are read. Next I'm viewing the plots that the file reads values from.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p14.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p16.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p17.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p18.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p19.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p21.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p27.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 60 https://www.mathworks.com/help/stats/fitclinear.html -o fl.html; wc -c fl.html; sed 's/<[^>]*>//g' fl.html | grep -nE -i "sgd|PassLimit|BatchSize|number of passes|default is|1/n|dual" | cut -c1-400 | head -80
for f in dpca.m dpca_demo.m; do curl -sL -m 60 https://raw.githubusercontent.com/machenslab/dPCA/master/matlab/$f -o $f; done; head -60 dpca.m; grep -n "dpca(" dpca_demo.m; grep -n "lambda" dpca.m | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; sed 's/<[^>]*>//g' fl.html | sed -n '1290,1300p;1343,1362p;1452,1500p;1645,1652p' | cut -c1-700; sed 's/<[^>]*>//g' fl.html | grep -n -i "Lambda is\|FitBias\b" | cut -c1-300 | head; grep -c 'BatchSize = 10\|10 (default)' fl.html
```

```
specifies that the columns of the predictor matrix corresponds to observations, to
                implement logistic regression, to implement 10-fold cross-validation.Linear Classification Optionsexpand allLambda — Regularization term strength
&#34;auto&#34; (default) | nonnegative scalar | vector of nonnegative valuesRegularization term strength, specified as &#34;auto&#34;, a
                        nonnegative scalar, or a vector of nonnegative values.For &#34;auto&#34;, Lambda =
                                                1/n.
If you specify a cross-validation,
                                                  name-value argument (for example,
                                                  CrossVal), then
                                                  n is the number of in-fold
                                                  observations.Otherwise, n is the
                                                  training sample size.
                        Learner must be &#34;svm&#34;.&#34;bfgs&#34;Broyden-Fletcher-Goldfarb-Shanno quasi-Newton algorithm (BFGS) [3]Inefficient if X is very high-dimensional.
                        Regularization must be
                    &#34;ridge&#34;.&#34;lbfgs&#34;Limited-memory BFGS (LBFGS) [3]Regularization must be
                    &#34;ridge&#34;.&#34;sparsa&#34;Sparse Reconstruction by Separable Approximation (SpaRSA) [5]Regularization must be
                    &#34;lasso&#34;.If you specify:
A ridge penalty (see Regularization)
                                        and X contains 100 or fewer predictor
                                        variables, then the default solver is
                                            &#34;bfgs&#34;.An SVM model (see Learner), a ridge
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; grep -n -A14 "^checks" claims/*.yaml | head -50; grep -n -A25 '"checks"' schemas/*claims*
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/panichello-2024.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""probability given to the correct label. The paper names MATLAB's fitclinear and no options, so
#   its documented defaults hold (ridge penalty, lambda 1/n for n training trials, unpenalised
#   bias).
""","""probability given to the correct label. The paper names MATLAB's fitclinear and no options
#   besides logistic regression, so its documented defaults hold (ridge penalty, lambda 1/n for n
#   training trials, unpenalised bias). The default solver depends on the number of units; see O11.
""")
r("""absolute cluster mass. Clusters above the 95th percentile are On states when positive and
""","""absolute cluster mass; that shuffle is z-scored by the other 49 and the real series together, as
#   the code does. Clusters above the 95th percentile are On states when positive and
""")
r("""exceeds the mean of the baseline (lags of absolute value between 50 and 100 ms) by more than 7
#   of its standard deviations.
""","""exceeds the mean of the baseline (lags of absolute value above 50 and below 100 ms) by more than
#   7 of its standard deviations.
""")
r("""it; (b) the first sample whose 100 ms boxcar lies wholly after it.
""","""it; (b) the first sample whose 100 ms boxcar lies wholly after it. States at that point need
#   DECODER and STATES to run past the end of the delay; the paper does not say how far. The series
#   is run to the sample used, and trials that are in neither state there are left out.
""")
r("""needs. (a) trained on correct trials, tested on the error trials; (b) trained on all trials.
""","""needs. (a) trained on correct trials, tested on the error trials; (b) trained on all trials.
# - O11, the solver of fitclinear, for every claim that uses DECODER. Its documentation gives, for
#   logistic regression with a ridge penalty, BFGS at 100 or fewer predictors and stochastic gradient
#   descent (SGD) above 100, and most sessions have more than 100 units. (a) these defaults: above 100
#   units, one pass of SGD through the training trials in random order, batches of 10, learning rate
#   g/(1 + lambda g t) at step t with g = 1/sqrt(1 + the largest sum of squares of a trial's rates),
#   halved if the objective rises at the start; (b) the converged minimum of the same objective. One
#   pass stops short of the minimum, so (a) and (b) can give different confidence values. The
#   documentation read is that of the current release; the paper names R2022a for the task only.
""")
r("""# which illustrate and are not identified in the text.
""","""# which illustrate and are not identified in the text. Also without a claim: remarks with no measure
# or number (transitions not aligned across trials, Fig 3; significant CCGs at all penetration sites;
# no relation of functional class to depth, "not shown"; the same results with zero-lag CCGs) and the
# hidden Markov model comparison, which the Methods name without describing.
""")
r("""  quote: All three monkeys achieved excellent performance (Fig. 1b ).
""","""  quote: All three monkeys achieved excellent performance (Fig. 1b ). ... Incorrect trials were rare
    (Fig. 1b )
""")
r("""Fig 2b (monkey H, MGS, Off; read off the plot in Peer Review File Fig R6). Two""","""Fig 2b (monkey H, MGS, Off; read off the plot in Peer Review File Fig R6). That bound is this
    file's reading of excellent, not the paper's. Two""")
r("""onset of the behavioural response phase predicted behaviour"); (b) the mean over the memory
    delay. How""","""onset of the behavioural response phase predicted behaviour"); (b) the mean over the memory
    delay. The legend's "Shaded area" suggests a coefficient drawn over time, so its time course is
    reported too. How""")
r("""    first holds. O2 is open and both readings are run.
""","""    first holds. More than half and at least two are this file's readings of "often" and "multiple
    times"; the paper gives no count for the delay alone. O2 is open and both readings are run.
""")
r("""    DECODER confidence in the delay is averaged from 100 ms before to 100 ms after each peak, for all
""","""    DECODER confidence in the delay is averaged at each lag from 100 ms before to 100 ms after each
    peak (the axis of Peer Review File Fig R7), for all
""")
r("""the count is at least 17, the
    tolerance's lower end; a larger""","""the count is at least 18, as
    19 less 10% is 17.1; a larger""")
r("""by the same chi-squared test. Equal""","""by the same chi-squared test; the count is reported beside the paper's 25. Equal""")
r("""absence. Reproduced when training on Off and testing on Off is not significantly above 0.5 and
    training and testing on On is; not reproduced when Off to Off is significantly above 0.5;
    partially reproduced when Off to Off is not above chance and On to On is not either. O2 is taken
    at reading (a), with (b) as a variant. Off to On and On to Off are reported.
""","""absence. Reproduced when training and testing on On is significantly above 0.5 and the other three
    pairings (Off to Off, Off to On, On to Off) are not; not reproduced when Off to Off is
    significantly above 0.5; partially reproduced when Off to Off is not above 0.5 but one of the
    other conditions fails. O2 is taken at reading (a), with (b) as a variant. All four means are
    reported.
""")
r("""labels and averaged over channels, then tested against zero over sessions with a cluster-corrected
    randomization test (Phase-state relationships). A claim of absence. Reproduced when no frequency
    cluster is significant at 0.05; not reproduced when one is. The wavelet width and frequency
    spacing are not given.
""","""labels and averaged over channels, then tested for being greater than zero over sessions with a
    cluster-corrected randomization test (Phase-state relationships). The form of that test is not
    described; sign flips of the session scores with a per-point threshold of 1.96, the threshold
    used for states, are used. A claim of absence. Reproduced when no cluster of frequencies above
    zero is significant at 0.05; not reproduced when one is. The wavelet width and frequency spacing
    are not given.
""")
r("""  statement: During On states alone, the ensembles do not differ between remembered locations more than
    chance.
""","""  statement: During On states alone, the ensembles do not differ between remembered locations
    significantly more than chance.
""")
r("""degree steps, which is followed. Reproduced""","""degree steps, which is followed. The inset of Extended Data Fig 9a that shows the locations was not
    available. Reproduced""")
r("""with the toolbox's default regularisation of zero. Reproduced when all three are within tolerance under one reading; partially reproduced
    when cue explains more than time and time more than the interaction, the order the finding rests
    on.
""","""with the toolbox's default regularisation of zero. Peer Review File Fig R4B prints the share of
    each session's first component (5.9 to 52.3%), which the readings are set beside. Reproduced when
    all three are within tolerance under one reading; partially reproduced when cue explains more than
    time and time more than the interaction, the order the finding rests on.
""")
r("""component second; partially reproduced when only the count holds.
""","""component second; partially reproduced when only the count holds. The four sessions are the
    first and sixth of monkey H and the second and seventh of monkey J in Peer Review File Fig R4B.
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header DECODER and new O11, all claims that use the decoder. The file gave the fitclinear defaults as ridge, lambda 1/n and a free bias, and left out the solver. MathWorks' documentation gives SGD with one pass and batches of 10 for logistic regression with more than 100 predictors, which need not converge. The default and the converged fit are now the two readings, the default as base.
  - Header STATES. Added from clusterMassOneSampZ.m that each shuffle treated as data is z-scored by the other 49 and the real series together.
  - Header CCG. The baseline lags are above 50 and below 100 ms (Methods, CCG analysis), exclusive at both ends.
  - Header O9, for edfig2b-state-predicts-accuracy and edfig2c-state-predicts-reaction-time. O3 ends the states at fixation offset at the latest, but these claims need the state after it. The series now runs to the sample used, and trials in neither state are left out.
  - Header, findings without a claim. Listed the paper's remarks that have no claim, with the reason, among them the hidden Markov model comparison.
  - fig1b-performance, quote and criterion. The quote did not cover "incorrect trials were rare"; the sentence from Data preprocessing was added. The 0.73 bound is now said to be the file's own.
  - edfig2a-confidence-reaction-time, criterion. The legend's shaded area points to a coefficient drawn over time, so the time course is also reported.
  - fig3-confidence-lapses, criterion. The two thresholds are now said to be the file's readings of "often" and "multiple times", not the paper's.
  - edfig4-microsaccades, criterion. The window of 100 ms either side was not cited; it is the axis of Peer Review File Fig R7.
  - edfig5-two-state-model, criterion. It accepted 17 sessions as the lower end of 19 with a tolerance of 1.9, but that end is 17.1, so 18 is the least count.
  - edfig5-gaussian-mixture, criterion. The count is now reported beside the 25 of 25 in the Peer Review File.
  - edfig6a-off-states-carry-no-code, criterion. The statement says only On to On is above chance (Peer Review File, page 18), but Off to On and On to Off did not enter the outcome; now they do.
  - edfig6b-no-lfp-phase-relation, criterion. The Methods test whether scores are greater than zero, so only clusters above zero count. The undescribed form of the cluster test is named, with the choice taken.
  - fig5f-manhattan-on, statement. "Significantly" added, as the paper says the distance was not significantly greater than chance.
  - edfig9a-pair-firing-rates, criterion. Noted that the inset showing the locations was not available.
  - edfig10a-dpca-variance and edfig10bc-dpca-first-component, criteria. Added from Peer Review File Fig R4B the range of first-component shares and which four sessions have the ramp.
  - Open. The plots of Figs 1 to 6 and Extended Data Figs 1, 2a, 3, 8 and 9 were not seen, as no PDF of the article is under paper/. The numbering of cue locations 1 to 8 (edfig9a-pair-firing-rates, edfig9b-matched-delay-and-off, edfig9b-matched-on) rests on taskCode.m.
  - Open. The fitclinear defaults were read in the current documentation, not that of the release the authors ran, which the paper does not name for the analysis.
  - Open. The 1.36% of pairs, 52,314 pairs per session and 12,740 CCGs agree only if the percentage is a mean over sessions (pooled, 12,740 is 0.97% of about 1,307,850 pairs); ccg-prevalence averages over sessions, and the paper does not say how cue conditions enter.
  - Open. fig5d-example-session cannot be settled unless the session is identified; the paper does not name it.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/panichello-2024.yaml paper/*.txt; git diff --stat; git status --short; grep -n "—\|rather" claims/panichello-2024.yaml; awk 'length>100&&/^#/' claims/panichello-2024.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/panichello-2024.yaml'));print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes'] if not isinstance(c,str)],d['checks'][0]['date'])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/panichello-2024.yaml';s=open(p).read()
a="""#   logistic regression with a ridge penalty, BFGS at 100 or fewer predictors and stochastic gradient
#   descent (SGD) above 100, and most sessions have more than 100 units. (a) these defaults: above 100
#   units, one pass"""
assert a in s
s=s.replace(a,"""#   logistic regression with a ridge penalty, BFGS at 100 or fewer predictors and stochastic
#   gradient descent (SGD) above 100; the mean is 329 units a session. (a) these defaults, so above
#   100 units one pass""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/panichello-2024.yaml paper/*.txt; git diff claims | head -90
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/panichello-2024.yaml: 44 claims, 43 quotes, 28 statistical values, 0 problems`, both before and after my edits.

**Ready:** yes, for an attempt. `ready: true` is recorded under `checks`. No claim id or expected value changed, and nothing was committed or pushed.

I checked the file against the full text, the Methods, the legends and the Peer Review File, including its figure pages 11, 14 to 19, 21 and 27. I also checked it against the paper's code at commit 06492ac and the MathWorks `fitclinear` documentation. The paper's main findings all have a claim, and every claim comes from this paper.

**Changes to the shared methods in the header**
- **Decoder, new open detail O11:** the file left out the solver. By default, `fitclinear` with logistic regression and more than 100 units makes a single pass of stochastic gradient descent, which may not converge. The default (base) and the converged fit are now both readings.
- **On and Off states:** added how the code builds the null for each shuffle.
- **CCG baseline:** lags are now strictly above 50 and below 100 ms.
- **O9:** the decoder series must run past fixation offset for `edfig2b` and `edfig2c`.
- **Findings without a claim:** the minor ones are now listed, including the hidden Markov model comparison.

**Changes by claim**
- **`edfig5-two-state-model`:** the minimum count is now 18 sessions. The file accepted 17, but 19 less 10% is 17.1.
- **`edfig6a`:** the outcome now depends on all four train and test pairings, as the statement does.
- **`edfig6b`:** the test is now for scores greater than zero, and the undescribed cluster test is named as open.
- **`fig5f-manhattan-on`:** "significantly" added to the statement.
- **`fig1b`:** the quote now covers "incorrect trials were rare".
- **`fig1b` and `fig3`:** thresholds the paper does not give are marked as the file's own.
- **`edfig2a`, `edfig4`, `edfig5-gaussian-mixture`, `edfig9a`, `edfig10a`, `edfig10bc`:** small additions to citations, context or what is reported.

**Still open**
- There is no PDF of the article, so the plots of Figs 1 to 6 and Extended Data Figs 1, 2a, 3, 8 and 9 were not seen. The numbering of cue locations 1 to 8 rests on `taskCode.m`.
- The `fitclinear` defaults come from the current documentation, because the paper does not name the release used for analysis.
- For `ccg-prevalence`, 1.36% of pairs and 12,740 CCGs do not agree if pooled (0.97%). The paper does not say how the eight cue conditions enter the percentage.
- `fig5d-example-session` cannot be settled unless the session is identified.

## End of run

27 turns, 3 minutes, $2.03 at API prices, result: success.
