# chinta-2023 · claims-check · run 51699846155

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; wc paper/* claims/chinta-2023.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/chinta-2023.yaml "$f"; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/chinta-2023.yaml",
 "allow_large": true
}
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Chinta & Pluta (2023, Nature Communications), "Neural mechanisms for the
2	# localization of unexpected external motion".
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-25, protocol as stated in docs/protocol.md.
5	#
6	# Text read. The version of record, full text from PubMed Central (PMC10542789, JATS), with the
7	# Supplementary Information (Supplementary Figs. 1 to 8, text and PDF), the peer review file
8	# (text), the descriptions of the movies, and the Reporting Summary (PDF, as its text was not
9	# extracted). The PDF of the main paper is not stored, so main Figs. 1 to 6 were not seen and are
10	# known from their legends and the Results. The Source Data file is not stored and was not read.
11	# The supplementary movies were not seen. Some p-values of the supplement (Supplementary Figs. 1c,
12	# 4e, 4f, 5b) are printed only inside the figures and were read from the PDF by eye.
13	#
14	# Code. The paper links no analysis code of its own ("available from the authors upon request").
15	# The Reporting Summary names the Neural Decoding Toolbox (http://www.readout.info/), Kilosort
16	# 2.0, phy 2.0 and DeepLabCut 2.1. The toolbox was read for its defaults, as the Methods give only
17	# some settings: https://github.com/emeyers/Neural_Decoding_Toolbox at commit
18	# bcc081caf017972b766c9cbe806166553919527a (directory ndt.1.0.5.9999; the paper does not say which
19	# version it used). Files read: libsvm_CL.m, standard_resample_CV.m, basic_DS.m and
20	# zscore_normalize_FP.m.
[... 837 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba23ac8d-4ecf-4aa7-9ff9-1705192a1457/tool-results/b5ch6uggw.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "reader" docs/protocol.md | head -40; awk '/^#+ .*Reader/{p=1} p' docs/protocol.md | head -c 24000
```

**Agent calls Bash**

```bash
head -c 62000 paper/*.txt | head -c 24000
```

```
13:- The **reader** reads the paper and writes the claims file: every finding,
14:  and how each is to be tested, taken from the paper. A second reader checks
15:  it against the paper. Readers never see the dataset's data.
19:  lacks it takes from the paper, citing the passage, and it asks a reader
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
32:`author`, `author-answers` when a reader answered a question on the claims
43:## Reader
85:     reader check the statement against the paper without opening it. For a
175:A second reader, in a separate run, checks the claims file against the paper:
188:A reader is asked only when the author or a verifier believes the claims file
192:takes it from the paper. The reader, who has not seen the data, checks each
194:Where it is, the reader amends the claim, and the question's `answer` says
196:the claim stands. The reader marks each question answered in
201:The workflow puts the paper under `paper/`, as for the reader. Read it to
323:   reader, step 2. Record each detail taken as a deviation that quotes or
329:     names (reader, step 3). The outcome is the one they all give.
341:   - In either case the question is for the paper's authors, not a reader,
353:     claim's notes that it is asked. A reader decides whether to amend the
354:     claims file (reader, step 6), and a later run, `author-answers`,
371:  `provenance: author_notes`, so that a reader can see that the authors'
[... 388 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 48000 paper/*.txt | tail -c 24000
```

**Agent calls Bash**

```bash
head -c 72000 paper/*.txt | tail -c 24000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 96000 paper/*.txt | tail -c 24000
```

**Agent calls Bash**

```bash
tail -c +96001 paper/*.txt | head -c 30500
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +98000 paper/*.txt | head -c 28500 | tr '\n' ' ' | cut -c 1-23000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; for i in 1 2 3 4; do f=10.1038-s41467-023-41755-z.supp$i.pdf; pdfinfo $f | grep Pages; pdftotext -l 2 $f - | head -5; done; pdftoppm -r 110 -png 10.1038-s41467-023-41755-z.supp1.pdf $TMPDIR/s; python -c "import fitz" ; ls $TMPDIR; echo $TMPDIR
```

```
/bin/bash: line 1: pdfinfo: command not found
/bin/bash: line 1: pdftotext: command not found
/bin/bash: line 1: pdfinfo: command not found
/bin/bash: line 1: pdftotext: command not found
/bin/bash: line 1: pdfinfo: command not found
/bin/bash: line 1: pdftotext: command not found
/bin/bash: line 1: pdfinfo: command not found
/bin/bash: line 1: pdftotext: command not found
/bin/bash: line 1: pdftoppm: command not found
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
plugin-tool-staging
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-023-41755-z.supp1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd ..; git status --short; tail -c 3500 paper/*.txt; head -c 1500 paper/*supp4.pdf | strings | head; pip list 2>/dev/null | grep -i -E "pdf|mupdf"; grep -n "^checks" -A14 claims/*.yaml | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-023-41755-z.supp4.pdf",
 "pages": "1-3"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/ndt; cd $TMPDIR/ndt; for f in $(curl -s -m 60 "https://api.github.com/repos/emeyers/Neural_Decoding_Toolbox/git/trees/bcc081caf017972b766c9cbe806166553919527a?recursive=1" | grep -o '"path": "[^"]*"' | cut -d'"' -f4 | grep -E "(libsvm_CL|standard_resample_CV|basic_DS|zscore_normalize_FP)\.m$"); do echo "## $f"; curl -s -m 60 "https://raw.githubusercontent.com/emeyers/Neural_Decoding_Toolbox/bcc081caf017972b766c9cbe806166553919527a/$f" | grep -v "^\s*$" | head -150 | cut -c1-260; done
```

Result: the fetched text is not kept.

**Agent**

The supplement figures match the p-values that the checker couldn't find in the text. Next I'm checking the Reporting Summary and the decoder toolbox defaults.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-023-41755-z.supp4.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba23ac8d-4ecf-4aa7-9ff9-1705192a1457/tool-results/b5k7yhvq4.txt; grep -n -i -E "^## |default|create_simultaneously|obj\.[a-z_]+ = |num_times_to_repeat|chance" $f | cut -c1-230 | head -90
```

```
1:## ndt.1.0.5.9999/classifiers/@libsvm_CL/libsvm_CL.m
33:%   default (although the decision values might be considered more crude).
36:%  Function options and default values: 
41:%  - svm.C: scalar  (default svm.C = 1). This is the 1/regularization constant that determines
45:%  - svm.kernel:  'linear',  'polynomial'/'poly', or 'gaussian'/'rbf' (default 'linear).  The type of kernel used
49:%           - svm.poly_degree: scalar (there is no default value so this must be set).  The degree of the of the polynomial.
50:%           - svm.poly_offset: scalar (default svm.poly_offset = 0);  a constant offset if a polynomntal kernel is used 
53:%           - svm.gaussian_gamma (there is no default value so this must be set).  This controls the fall off
56:%  - svm.additional_libsvm_options (default svm.additional_libsvm_options = '').  This allows one to add additional
60:%  - svm.multiclass_classificaion_scheme (default value is 'all_pairs').  This field can
105:        poly_offset = 1;  % a constant offset if a polynomntal kernel is used (default is to use an offset of 1)
137:            basicstring = ['-s 0 '];   % use C-SVC  (which is the default anyway)            
152:## ndt.1.0.5.9999/cross_validators/@standard_resample_CV/standard_resample_CV.m
179:%   num_resample_runs (default = 50), which is the minimum number of resample runs
182:%   test_only_at_training_times (default = 0).  If this is set to zero than the classifier
200:%      By default all these fields are set to empty meaning that no converge stoping criteria are set by default.
206:%      fewer than the default value of 50 resample runs to be executed while getting results that are almost as accurate - i.e., there would 
210:%      additional field .stop_criteria_is_absolute_result_value (default = 1), which specifies whether the value set should be taken as an 
214:%      mean that the results of leaving the ith resample run out, should not chance by more than 1% at that time point relative to the maxi
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p tools/claims_check.py; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/chinta-2023.yaml'))
ids=[c['id'] for c in d['claims']]
print(len(ids),[ (c['id'],x) for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids])
E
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

[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "0.230806\|dandi" paper/*.txt | cut -c1-300; grep -n -i "by hand\|rather" claims/chinta-2023.yaml
cat > $TMPDIR/ed.py <<'E'
import re
p='claims/chinta-2023.yaml'; s=open(p).read()
def r(a,b):
    global s
    pat=r'\s+'.join(re.escape(w) for w in a.split())
    m=re.findall(pat,s); assert len(m)==1,(len(m),a)
    s=re.sub(pat,lambda _:b,s)
# header
r("# No file, file list or file header was opened, and no criterion uses that summary.",
"""# No file, file list or file header was opened, and no criterion uses that summary.
# The version the paper cites is 0.230806.0034 (Data availability, printed there as the accession code).""")
r("and \"p = 526\", which cannot be a p-value. See the two fig2c claims.".replace("the","the"),
"""and "p = 526", which cannot be a p-value (it may be 5e-26 with the exponent lost, which the
#     paper does not confirm; the Results give p < 0.0001). See the two fig2c claims.""")
r("""GoW or LoW movement, which leaves 8. The paper does not say which mice make up the 10.""",
"""GoW or LoW movement, which leaves 8. The paper does not say which mice make up the 10.
#   - Mice with movements of no contact change: Supplementary Fig. 2b and 2f use 8 mice and 385
#     neurons, but Fig. 6d says 2 of the 8 mice with GoW/LoW had it in all movements, which leaves 6
#     with both kinds. The groups of Fig. 6d may count only the three decoded locations.
#   - Neurons of Supplementary Fig. 7a: the legend says "all recorded neurons", but 81, 262 and 149
#     make 492, neither the 873 recorded nor the 578 responsive. Each count is the sum of the
#     external selective (Fig. 6d) and self-responsive (Supplementary Fig. 7b) neurons.""")
# figs2b
r("the rate in the 500 ms after movement onset minus that in the 500 ms before, over their sum (Methods, Modulation indices). Reproduced when the percentage",
"""the rate in the 500 ms after movement
    onset minus that in the 500 ms before, over their sum (Methods, Modulation indices). Which 8 mice
    are meant is open (opening comment). Readings are (i) the mice with GoW, LoW and no-change
    movements and (ii) all mice with GoW and LoW movements. Reproduced when the percentage""")
# figs3
r("borrowed. Reproduced when neither mouse has p < 0.05 and the peak of the population average comes earlier at the faster velocity in both.",
"""borrowed. Reproduced when neither mouse has p < 0.05 and the population average response starts
    earlier at the faster velocity in both. The paper does not define response onset. Readings are
    (a) the first bin after movement onset at which the population average passes half of its peak
    above its pre-movement mean, a standard choice, and (b) the bin of the peak.""")
# figs4e
r("""the figure's axes do not say whether baseline is subtracted, so both are shown and the raw rate is the paper's label ("transient response").""",
"""the axis labels do not say whether baseline is subtracted. The outcome is that of the raw
    rate, as the plotted values are all zero or above, and the baseline-subtracted rate is shown as
    a variant.""")
# figs4f
r("the peer review file says the effect of adding whiskers was more notable for LoW.",
"""the peer
    review file says only that the response lasted longer in some neurons as whiskers were added, and
    that this was more notable for LoW.""")
# fig3e
r("Touch onsets were taken from video by hand; deposited touch times are used if",
"""Touch onsets were taken
    from high-speed video (Results), by a procedure the paper does not describe; deposited touch times are used if""")
# figs6c
r("with the drift exclusion of claim fig5e-transient-habituation. Reproduced when p < 0.05.",
"""with the drift exclusion of claim fig5e-transient-habituation.
    The paper does not say that the exclusion was applied here, where the example neurons have about 16
    repetitions, so that the first and last 10 overlap. Readings are with it and without it.
    Reproduced when p < 0.05.""")
r("and say so. depends_on: - figs6c-external-habituation",
"""and say so. The outcome is that with the drift
    exclusion (Methods, Stimulus repetition); without it is a variant.
  depends_on:
  - figs6c-external-habituation""")
# fig6a
r("In mice with a fourth location outside the whisker field, only the three locations the paper names are classes.",
"""In mice with a fourth location outside the
    whisker field, only the three locations the paper names are classes. The paper does not say how
    trials in which the surface stays at the center are aligned; use the time at which it would have
    moved, 1.4 s after whisker imaging began (Methods, Whisker-guided virtual navigation), and say so.
    The Methods say that spike data were "first z-scored", which can also mean over all trials before
    the folds are formed; show this as a variant.""")
# fig6b
r("show that the groups do not overlap and cover all responsive neurons, so external selective means transient and not sustained.",
"""show that the groups do not overlap and
    together make up the neurons decoded in Supplementary Fig. 7a, so external selective is read as
    transient and not sustained. The paper does not state this rule. The reading in which neurons
    that meet both definitions count as external selective, and self-responsive means sustained and
    not transient, fits the counts as well and is run too.""")
r("Supplementary Fig. 7a (all responsive neurons); both are readings.",
"""Supplementary Fig. 7a (all neurons of the two classes, by its counts; "all recorded
    neurons" in its legend); both are readings.""")
# new claims
new1='''- id: fig2-single-whisker-sufficient
  statement: Gaining or losing contact with a single whisker is enough to evoke a transient increase in
    firing rate.
  source: Results, The transient response emerges during externally generated gains in whisker contact,
    paragraph 1; Supplementary Figure 4A and 4C
  quote: The addition or subtraction of a single whisker from the surface was sufficient for this effect
  criterion: >-
    The paper reports no test. For movements that gain, and for movements that lose, contact with exactly
    one whisker (3 mice each, 94 and 33 neurons in Supplementary Fig. 4a and 4c), each neuron's mean rate
    in the transient window is compared with its rate in the 300 ms before movement (both windows from
    claim tactile-responsive-fraction), over neurons, with the two-sided paired t-test of Fig. 2c,
    borrowed. Reproduced when the transient rate is higher at p < 0.05 for both gains and losses;
    partially reproduced when for one. How the 94 and 33 neurons were selected is not stated; use the
    tactile responsive ones (Methods, Transient and sustained neuron classification). The number of
    whiskers engaged by each movement is needed and the paper lists it nowhere.
  depends_on:
  - tactile-responsive-fraction
'''
new2='''- id: fig3b-almost-all-prefer-external
  statement: Almost all neurons in the superior colliculus prefer externally generated over self-generated
    gains in whisker contact.
  source: Results, SC neurons prefer external over self-generated gains in whisker contact, paragraph 2;
    Figure 3B and 3E
  quote: Almost all SC neurons preferred external- over self-GoW stimulation
  criterion: >-
    The paper gives no number and no test for each neuron. The measure is the share of the neurons of
    claim fig3e-external-over-self-gow whose baseline-subtracted external-GoW response is larger than
    their self-GoW response, the two axes of Fig. 3e, under the readings of that claim. "Almost all" is
    read as at least 90%, the registry's usual tolerance of 10% from all; this bound is not the
    paper's. Reproduced when the share is at least 90%; partially reproduced when it is below 90% but
    above half. The share by raw rates (Supplementary Fig. 5e) is shown as a variant.
  depends_on:
  - fig3e-external-over-self-gow
'''
for a,n in (("- id: figs2b-gow-preferred\n",new1),("- id: figs5d-pretouch-rates-equal\n",new2)):
    assert s.count(a)==1; s=s.replace(a,n+a)
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, archive. Added the version the paper cites, 0.230806.0034 (Data availability), which an attempt needs to pin the dataset.
  - Header, inconsistencies. Added that the 8 mice of Supplementary Fig. 2b and 2f do not fit the 6 mice Fig. 6d leaves with both kinds of movement, that the counts of Supplementary Fig. 7a make 492 and not 873 or 578, and that "p = 526" may be 5e-26 with its exponent lost.
  - fig2-single-whisker-sufficient. Added. The Results (paragraph 1 of the section on gains in contact) state that one whisker is enough, and no claim covered it.
  - fig3b-almost-all-prefer-external. Added. The Results state that almost all neurons prefer external gains, and only the population test had a claim. The 90% bound is this file's reading, marked as such.
  - figs2b-gow-preferred, criterion. Named as open which 8 mice enter, for the inconsistency above.
  - figs3-velocity-no-effect, criterion. It judged the time of the peak, while the legend speaks of response onset, which the paper does not define. Onset is now judged, with two readings.
  - figs4e-gow-whisker-number, criterion. It took the axis label "transient response" as evidence for raw rates, which it is not. The raw rate stays the outcome because no plotted value is below zero.
  - figs4f-low-whisker-number, inferred. The peer review file says that the duration of the response grew in some neurons, more so for LoW, and not that the response was larger. Corrected.
  - fig3e-external-over-self-gow, criterion. It said touch onsets were marked by hand; the Results say only that high-speed video was analyzed.
  - figs6c-external-habituation and figs6c-self-stable, criterion. The drift exclusion was given as fixed; the paper does not say it was applied to this experiment. Named as open, with the outcome of the absence claim on the Methods' rule.
  - fig6a-decoding-accuracy, criterion. Named as open how trials that stay at the center are aligned, and added z-scoring over all trials, which "first z-scored" allows, as a variant.
  - fig6b-self-persistent-external-transient, criterion. It said the two groups cover all responsive neurons; they make 492 of 578, and 63 of 75 in the example mouse by the legend. The counts also do not say which group holds neurons that meet both definitions, so the second assignment is now a reading.
  - fig6d-accuracy-follows-contact-change, criterion. Supplementary Fig. 7a was described as all responsive neurons; its legend says all recorded neurons and its counts are the sum of the two classes. Corrected.
  - Confirmed by eye in the supplement PDF, no change. The four values the quote checker does not find (0.9 in Supplementary Fig. 1c, 0.13 in 4e, 3e-06 and 1.2e-06 in 4f) are printed in the figures. The toolbox defaults cited were read again at the commit given and are right.
  - Open. Which movements were GoW or LoW in each mouse, and how many whiskers each engaged, is listed nowhere in the paper; claims that need it rest on labels in the dataset or on whisker kinematics without a stated threshold.
  - Open. The labels of Fig. 2c (10.4 transient, 17.7 self-generated) contradict the Results, and the paper does not settle which is right.
  - Open. The Results also say that some neurons responded only to external gains and most to both (Fig. 3b, c), and that the firing rate of most neurons rose transiently as the surface moved (Fig. 1c, two example units). No count or test is given for either, and neither has a claim of its own.
  - Open. Main Figs. 1 to 6 and the Source Data file were not available, so what they alone show was not checked.
'''
open(p,'w').write(s)
E
python $TMPDIR/ed.py && python tools/claims_check.py claims/chinta-2023.yaml paper/*.txt; git diff claims/chinta-2023.yaml | grep '^[-+]' | cut -c1-170 | head -190; grep -n -i "rather\|—" claims/chinta-2023.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

Everything validates. A few edited lines are overlong, so I'll rewrap those and confirm the content doesn't change.

**Agent calls Bash**

```bash
cat > $TMPDIR/wrap.py <<'E'
import re,textwrap,yaml
p='claims/chinta-2023.yaml'; s=open(p).read(); a=yaml.safe_load(s)
def f(m):
    b=m.group(2)
    if max(map(len,b.split('\n')))<=103: return m.group(0)
    return m.group(1)+textwrap.fill(' '.join(b.split()),103,initial_indent='    ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)+'\n'
s=re.sub(r'(  criterion: >-\n)((?:    .*\n)+)',f,s)
s=s.replace('''(it may be 5e-26 with the exponent lost, which the
#     paper does not confirm; the Results give p < 0.0001). See the two fig2c claims.''','''(it may be 5e-26
#     with the exponent lost, which the paper does not confirm; the Results give p < 0.0001). See
#     the two fig2c claims.''')
assert yaml.safe_load(s)==a
open(p,'w').write(s)
E
python $TMPDIR/wrap.py; python tools/claims_check.py claims/chinta-2023.yaml paper/*.txt; awk '/^checks/{exit} length>104' claims/chinta-2023.yaml; grep -n -A12 "defined\? response onset" claims/chinta-2023.yaml | head; git status --short claims paper
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/chinta-2023.yaml` is ready for an attempt (`ready: true`). I corrected it, added two claims and a `checks` entry, and did not commit or push.

**Checker result:** `claims/chinta-2023.yaml: 40 claims, 39 quotes, 18 statistical values, 4 problems`

The file is valid and every quote is found. The four problems are p-values printed only inside supplement figures: 0.9 (Supplementary Fig. 1c), 0.13 (4e), and 3e-06 and 1.2e-06 (4f). I read all four in the PDF and they are right.

**Changes, by claim**
- **Header:**
  - Added the dataset version the paper cites, 0.230806.0034.
  - Added two inconsistencies: the 8 mice of Supplementary Fig. 2b and 2f do not fit Fig. 6d, and the Supplementary Fig. 7a counts sum to 492.
  - Noted that "p = 526" may be a garbled 5e-26.
- **`fig2-single-whisker-sufficient`:** new claim, for a finding stated in the Results that had none.
- **`fig3b-almost-all-prefer-external`:** new claim, for the same reason. Its 90% bound for "almost all" is my reading, and the file says so.
- **`figs2b-gow-preferred`:** which 8 mice enter is now named as open, with two readings.
- **`figs3-velocity-no-effect`:** it judged the time of the peak. It now judges response onset, as the legend says, with two readings because the paper does not define onset.
- **`figs4e-gow-whisker-number`:** corrected the reason for using raw firing rates.
- **`figs4f-low-whisker-number`:** the peer review file says responses lasted longer, not that they were larger. Corrected.
- **`fig3e-external-over-self-gow`:** removed the unsupported statement that touch onsets were marked by hand.
- **`figs6c-external-habituation`, `figs6c-self-stable`:** the paper does not say the drift exclusion was applied to this experiment, so it is now open.
- **`fig6a-decoding-accuracy`:** the alignment of trials that stay at the center is now open, and z-scoring over all trials is a variant.
- **`fig6b-self-persistent-external-transient`:** removed the wrong statement that the two groups cover all responsive neurons, and added a second way to assign neurons that meet both definitions.
- **`fig6d-accuracy-follows-contact-change`:** corrected the description of the neurons in Supplementary Fig. 7a.

**Still open**
- The paper does not list which movements gained or lost contact in each mouse, or how many whiskers were involved. Many claims need dataset labels, or whisker kinematics for which the paper gives no threshold.
- The Fig. 2c legend means contradict the Results, and the paper does not settle which is right.
- Two statements have no count or test and no claim of their own: some neurons responded only to external gains while most responded to both, and most neurons rose transiently as the surface moved.
- Main Figs. 1 to 6 and the Source Data file were not available, so anything shown only there is unchecked.

## End of run

21 turns, 2 minutes, $1.66 at API prices, result: success.
