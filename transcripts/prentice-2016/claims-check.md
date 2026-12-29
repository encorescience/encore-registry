# prentice-2016 · claims-check · run 52224541913

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt claims/prentice-2016.yaml; python tools/claims_check.py claims/prentice-2016.yaml paper/*.txt; grep -n "Reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/prentice-2016.yaml"
}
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

```
1	# Claims for Prentice, Marre, Ioffe, Loback, Tkacik & Berry (2016), PLoS Comput Biol 12(11)
2	# e1005148, on Dryad dataset doi:10.5061/dryad.1f1rc.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, from PubMed Central (PMC5113862, JATS XML flattened), main text
7	# and Methods, and the supplement (S1 Text, pcbi.1005148.s001.pdf, 18 pages, with Figures S1 to S4
8	# and Table 1), read from text extracted from its PDF and, for Figures S2 and S4, the page images.
9	# The main figures themselves were not available, only their legends, so nothing here is read off a
10	# main figure. A publisher correction exists (10.1371/journal.pcbi.1005855); a search summary says it
11	# concerns the size of four figures, and its text was not read.
12	#
13	# Code: the paper links none (Data Availability names only the Dryad deposit), the Dryad page lists
14	# none, and a web search found none. Every method below is from the Methods, legends or supplement.
15	#
16	# Data the paper used. Spike trains of larval tiger salamander retinal ganglion cells on a
17	# 252-electrode array, spike-sorted. Four recordings are described:
18	#   (1) natural movie, non-repeated, 152 cells (Figures 1 to 8, S1; 70 modes);
19	#   (2) natural movie, 60 s of non-repeated movie alternating with an identical 60 s clip, 170
20	#       cells, 73 repeats (Figure 11; 100 modes);
[... 962 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005148.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pdftotext -layout paper/*.pdf $TMPDIR/s.txt && wc $TMPDIR/s.txt && cat $TMPDIR/s.txt || python3 -c "
import importlib
for m in ('pypdf','fitz','pdfplumber'):
  try: importlib.import_module(m); print(m)
  except Exception as e: print(e)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005148.supp-pcbi.1005148.s001.pdf",
 "pages": "1-18"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which mutool pdftoppm gs qpdf; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install pypdf 2>&1 | tail -2; $TMPDIR/v/bin/python -I -c "
import pypdf,sys
r=pypdf.PdfReader('paper/10.1371-journal.pcbi.1005148.supp-pcbi.1005148.s001.pdf')
for i,p in enumerate(r.pages): print('=== PAGE',i+1); print(p.extract_text())"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3ee57e95-4b1b-4a1e-8b61-d56744ad1445/tool-results/bnsqy4mbf.txt",
 "allow_large": true
}
```

```
1	[notice] A new release of pip is available: 26.2.2 -> 26.3.1
2	[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
3	=== PAGE 1
4	ERROR-ROBUST MODES OF THE RETINAL POPULATION CODE:
5	SUPPLEMENTAL INFORMATION
6	JASON S. PRENTICE, OLIVIER MARRE, MARK L. IOFFE, ADRIANNA R. LOBACK,
7	GAˇSPER TKAˇCIK, MICHAEL J. BERRY II
8	Contents
9	§1. Supplemental Figures 2
10	§1.a. Supplementary Figure 1. Zipf plot 2
11	§1.b. Supplementary Figure 2. Relation between number of modes and cells. 3
12	§2. Supplemental Experimental Procedures 4
13	§2.a. Fitting a simpliﬁed model 4
14	§2.b. Maximum likelihood estimation of model parameters 5
15	§2.c. Alternative parameterization of the tree distribution 8
16	§2.d. L1 regularization 9
17	§2.e. Computation of the correlation matrix in the tree model 10
18	§2.f. Maximizing the posterior over mode sequences 11
19	§3. Characterizing Mode Spatial Receptive Fields 12
20	§3.a. Noise & oriented dipole analysis 12
[... 691 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/pip -q install pymupdf 2>&1 | grep -v notice; $TMPDIR/v/bin/python -I -c "
import fitz,sys,os
d=fitz.open('paper/10.1371-journal.pcbi.1005148.supp-pcbi.1005148.s001.pdf')
for i in (2,12,13,14,15): d[i].get_pixmap(dpi=110).save(os.environ['TMPDIR']+f'/p{i+1}.png')
"; ls $TMPDIR/*.png; echo $TMPDIR
```

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150; grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f; grep -rn "checks" schema* -r --include=*.json | head; git status --short
```

Result: not kept, because it reads the paper's text.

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

[... 131 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 1,240p schemas/claims.schema.json; $TMPDIR/v/bin/python -I -W ignore -c "
import pymupdf,os
d=pymupdf.open('paper/10.1371-journal.pcbi.1005148.supp-pcbi.1005148.s001.pdf')
d[17].get_pixmap(dpi=170).save(os.environ['TMPDIR']+'/p18.png')
d[2].get_pixmap(dpi=200,clip=pymupdf.Rect(80,80,540,430)).save(os.environ['TMPDIR']+'/p3b.png')"; python - <<'E'
import re
s=open('claims/prentice-2016.yaml').read()
print(s.count('—'),'rather' in s)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p18.png"
}
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

Result: no output.

Result: no output.

**Agent calls WebFetch**

```json
{
 "url": "https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005855",
 "prompt": "Quote the full text of this correction notice word for word, including which figures are corrected and why."
}
```

Result: the fetched text is not kept.

**Agent**

The correction only fixes figure dimensions (Figs 2, 3, 7 and 9), so it doesn't affect any claim. Applying the corrections now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re,textwrap,yaml
P='claims/prentice-2016.yaml'; s=open(P).read()
def sub(cid,old,new):
    """replace old by new in the claim's block, whitespace-insensitive, then rewrap that scalar"""
    global s
    a=s.index(f'- id: {cid}\n'); b=s.find('\n- id: ',a+5); b=len(s) if b<0 else b+1
    blk=s[a:b]
    pat=r'\s+'.join(re.escape(w) for w in old.split())
    assert len(re.findall(pat,blk))==1,(cid,old,len(re.findall(pat,blk)))
    blk=re.sub(pat,lambda m:new,blk)
    m=re.search(r'^  criterion: .*?(?=^  \w|\Z)',blk,re.M|re.S)
    body=' '.join(m[0].split())
    w=textwrap.fill(body,100,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)+'\n'
    blk=blk[:m.start()]+w+blk[m.end():]
    s=s[:a]+blk+s[b:]
def raw(old,new):
    global s
    assert s.count(old)==1,(old,s.count(old)); s=s.replace(old,new)

raw('''A publisher correction exists (10.1371/journal.pcbi.1005855); a search summary says it
# concerns the size of four figures, and its text was not read.''','''A publisher correction exists (10.1371/journal.pcbi.1005855); it says the
# article was republished to correct the dimensions of Figures 2, 3, 7 and 9, a typesetting error.''')
raw('''#   (1) natural movie, non-repeated, 152 cells (Figures 1 to 8, S1; 70 modes);
''','''#   (1) natural movie, non-repeated, 152 cells (Figures 1 to 8, S1; 70 modes). A 7 minute movie was
#       looped with a different pixel centered on the recording area each time, so that the retinal
#       input was effectively non-repeated (Methods, Visual stimulation);
''')
sub('fig1c-sharp-modes-at-high-count','is above 0.9 and','is above 0.9 (a cutoff that is not the paper\'s) and')
sub('fig2d-number-of-modes','which is the reason for the tolerance, and below the number of cells.',
 'and below the number of cells. The range is not symmetric about 70, so the tolerance of 40 is its wider, lower side; above 70 the limit is 100 and not 110.')
sub('fig3b-active-modes-less-dense','that approximately preserves Euclidean distance (Results, same paragraph)',
 'that preserves the location of the zero point and approximately preserves Euclidean distance (Results, same paragraph)')
sub('fig4c-transition-entropy',"the off-diagonal probabilities are divided so that each starting mode's sum to 1).",
 "the off-diagonal probabilities are divided so that each starting mode's sum to 1, which is what \"renormalized\" in the Results means; the Methods formula prints the divisor as 1 - p(a|a), with the index of the arriving mode, where this needs that of the starting mode, and is taken as a misprint).")
sub('fig4c-no-strong-sequences','The range and the correlation with average spike count are reported.',
 'Reproduced when no mode is low under either reading for both entropies; partially when that holds for the renormalized off-diagonal entropy only. "Roughly constant" has no measure in the paper; the range, the interquartile range and the correlation with average spike count are reported for it.')
sub('fig6b-hmm-matches-reliable-interactions','or is above its median.',"or is above its median (a rule that is not the paper's).")
raw('''    value: -0.99
    tolerance: 0.099
''','''    value: -0.99
    tolerance: 0.01
''')
sub('figs1-zipf','Reproduced when the exponent is within tolerance under one reading. The tolerance is 10% and not the paper\'s interval of 0.01, which is the error of the fitted line on one set of points and not of the exponent; whether the value also falls in that interval is reported.',
 "The tolerance is the paper's own 95% confidence interval, -1.0 to -0.98. Reproduced when the exponent, to two decimals, is within it under one reading; partially when it is within 10% of -0.99 (-1.089 to -0.891) but outside the interval.")
sub('fig10-mode-types','Noise modes have an extremum below 4.5 times','Noise modes have a largest extremum of the observed smoothed field below 4.5 times')
sub('fig10-mode-types','8 makes the total 50.','8 makes the total 50, and the p of 0.0039 given for this class is the smallest a one-sided signed-rank test can give with 8 pairs (1/256), which 7 pairs cannot reach.')
R="(a) for each occurrence, the fraction of the 73 repeats with the same word or mode within 80 ms, itself included; (b) the same over the other 72 repeats."
N=R[:-1]+"; (c) the text's, for each time bin in which the word or mode occurs and also occurs within 80 ms on a different repeat, the fraction of the 73 repeats on which it is active in that same bin."
for c in ('fig11c-words-unreliable','fig11c-modes-reliable'): sub(c,R,N)
sub('fig11c-words-unreliable','1/73 under (a) and 0 under (b).','1/73 under (a) and (c) and 0 under (b). Under (c) words that never recur within 80 ms on another repeat have no value; their share at each k is reported.')
for c in ('fig11e-shuffled-means','fig11e-random-partition'):
    sub(c,'a two-sided Mann-Whitney U test against the true modes','a Mann-Whitney U test against the true modes (two-sided, a standard choice, as the paper does not give the side)')
sub('fig11e-random-partition','Model fitted to the non-repeated part and applied to the repeated part by the Viterbi path (Results, Collective modes are robust to noise, paragraph 2).',
 'The partition is a fixed mapping from words to modes, so a random mode is active in a bin when the word there is mapped to it, with no Viterbi path. The true modes come from the model fitted to the non-repeated part and applied to the repeated part by the Viterbi path (Results, Collective modes are robust to noise, paragraph 2).')
sub('fig11e-random-partition','Open is whether the path is found','Open is whether the path of the true modes is found')
sub('figs2-modes-against-cells','where the main text has 70 modes for 152 cells.','where the main text has 70 modes for 152 cells and says the optimal number of modes was less than the number of neurons.')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-28
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
'''
L='''Header. The correction notice (10.1371/journal.pcbi.1005855) was looked up through a web page summary. It concerns only the dimensions of Figures 2, 3, 7 and 9, so no claim changes; the comment now says so.
Header, recording (1). Added how the movie was made non-repeated (a 7 minute movie looped with a different center pixel, Methods, Visual stimulation), which helps to identify the recording.
fig1c-sharp-modes-at-high-count, fig6b-hmm-matches-reliable-interactions. The 0.9 cutoff and the rule for "as good as" are not in the paper and were not marked so; now marked.
fig2d-number-of-modes. The tolerance of 40 allowed 110 modes while the Figure 2 legend's range ends at 100; the criterion now says the upper limit is 100.
fig3b-active-modes-less-dense. Added that the scaling preserves the location of the zero point (Results, Qualitative structure of the model, paragraph 2), a stated part of the method that was missing.
fig4c-transition-entropy. The printed Methods formula divides by 1 - p(a|a), the arriving mode's self-transition, which does not normalize; the criterion departed from it without saying so, and now does.
fig4c-no-strong-sequences. The criterion listed readings but no rule for the outcome; added one, and named "roughly constant" as having no measure.
figs1-zipf. The tolerance was 10%, on the ground that the paper's interval is not the error of the exponent; the Figure S1 legend gives it as the 95% CI of the exponent, and the protocol takes the paper's interval first. Tolerance now 0.01, with 10% as partial.
fig10-mode-types. The noise rule uses the extremum of the observed field, not of the fit (Supplement 3.a.1); now said. Added that p = 0.0039 fits 8 union modes and not 7.
fig11c-words-unreliable, fig11c-modes-reliable. The criterion quoted the definition in the text (active at a particular time bin, Results, Collective modes are robust to noise, paragraph 5) but both readings followed the legend; added reading (c) for the text's.
fig11e-random-partition. The criterion applied the Viterbi path to the random modes, but Methods, Random partition, makes them a deterministic mapping from words; corrected.
fig11e-shuffled-means, fig11e-random-partition. The paper does not say whether the Mann-Whitney U test is two-sided; now marked as a standard choice.
figs2-modes-against-cells. Added that the figure also conflicts with the main text's statement that modes were fewer than neurons.
Confirmed by reading. The three values the quote checker does not find (-0.98, 5.96e-08, 0.0039) are printed in the supplement PDF (Figure S1 legend; Supplement 3.c, Table 1 and Figure S4C), which the text file does not hold.
Open. Figure S2 cannot be squared with its legend or the main text (sizes 34 to 115 and not 30 to 150, more modes than cells), so which recording and settings gave the slope of 0.63 is unknown.
Open. The paper does not give the number of Baum-Welch iterations, the block length of the splits, the grid of mode numbers, or the length of the stimulus filter; the header and criteria name them as open.
Open. The bar repeat is 60 s in Methods and 10 s in the Figure 11A legend.
Open. The main figures were not available to this check either, only their legends, so nothing drawn only in a main figure was checked.
Not given a claim, as minor. Nearest-neighbor modes typically use non-overlapping cells (Results, Modes correspond to discriminable clusters, paragraph 2), and the only random modes as informative as true ones hold the silent and very low count words (Results, Collective modes are robust to noise, paragraph 8).'''.split('\n')
for l in L:
    assert ': ' not in l and ' #' not in l,l
    s+=textwrap.fill(l,100,initial_indent='  - ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)+'\n'
open(P,'w').write(s)
d=yaml.safe_load(s); assert [x for x in d['checks'][0]['changes']]==L
assert '—' not in s and 'rather' not in s.lower()
E
python -I $TMPDIR/e.py && $TMPDIR/v/bin/python -I - > $TMPDIR/supp.txt <<'E'
import pypdf
print('\n'.join(p.extract_text() for p in pypdf.PdfReader('paper/10.1371-journal.pcbi.1005148.supp-pcbi.1005148.s001.pdf').pages))
E
python tools/claims_check.py claims/prentice-2016.yaml paper/*.txt; python tools/claims_check.py claims/prentice-2016.yaml paper/*.txt $TMPDIR/supp.txt; git diff --stat; git diff --no-index /dev/null claims/prentice-2016.yaml >/dev/null; git diff claims/prentice-2016.yaml; git status --short claims paper
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/prentice-2016.yaml: 47 claims, 46 quotes, 7 statistical values, 3 problems`

The three problems are values the checker could not find: -0.98, 5.96e-08 and 0.0039. They are printed only in the supplement PDF, which the `.txt` leaves out. I confirmed them by reading it, and with the supplement's extracted text added the checker reports 0 problems.

**Changes, by claim**
- **`figs1-zipf`**: the tolerance is now the paper's own 95% CI (±0.01) instead of 10%. The reason given for 10% misread the Figure S1 legend. Within 10% now counts as partial.
- **`fig4c-no-strong-sequences`**: the criterion had no rule for deciding the outcome, so I added one.
- **`fig11c-words-unreliable`, `fig11c-modes-reliable`**: both readings followed the figure legend. I added the main text's definition as reading (c).
- **`fig11e-random-partition`**: the criterion applied the Viterbi path to the random modes. The Methods map words to those modes directly, so I corrected it.
- **`fig11e-random-partition`, `fig11e-shuffled-means`**: a two-sided test is now marked as a standard choice, because the paper does not give the side.
- **`fig4c-transition-entropy`**: the criterion now says that it departs from the printed Methods formula, which has an index misprint.
- **`fig10-mode-types`**: the noise rule now uses the observed field's extremum. I also noted that p = 0.0039 fits 8 union modes, not the 7 in the supplement's text.
- **`fig2d-number-of-modes`**: the upper limit is now stated as 100 modes, where the tolerance alone allowed 110.
- **`fig3b-active-modes-less-dense`**: added that the scaling preserves the zero point.
- **`fig1c-sharp-modes-at-high-count`, `fig6b-hmm-matches-reliable-interactions`**: decision rules that are not the paper's are now marked as such.
- **`figs2-modes-against-cells`**: noted a further conflict between Figure S2 and the main text.
- **Header**: added how the non-repeated movie was made. A web summary of the publisher's correction says it only fixes figure dimensions, so no claim changes.

**What remains open**
- Figure S2 conflicts with its own legend and with the main text, so the source of the 0.63 slope is unknown.
- The paper does not give the number of fitting iterations, the split block length, the grid of mode numbers or the stimulus filter length. The file names each as open.
- The bar repeat is 60 s in the Methods but 10 s in the Figure 11A legend.
- The main figures were not available, so anything shown only in them is unchecked.
- Two minor findings have no claim; the `checks` entry lists them.

The main findings all have claims, and every claim comes from this paper.

**Ready: yes** (`ready: true`). Nothing was committed or pushed.

## End of run

17 turns, 3 minutes, $1.58 at API prices, result: success.
