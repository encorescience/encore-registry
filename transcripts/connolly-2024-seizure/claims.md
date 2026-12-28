# connolly-2024-seizure · claims · run 52253763807

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py; git log --stat -3 | head -40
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

[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; ls -la paper; wc paper/*; ls claims | grep -i connolly; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0307906.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for f in paper/*.docx; do echo "=== $f"; python3 -I - "$f" <<'E'
import sys,zipfile,re
x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:tr>','\n',x);x=re.sub(r'</w:p>',' ',x)
print(re.sub(r'<[^>]+>','',x))
E
done; ls papers/datasets/connolly* papers/connolly* 2>/dev/null; cat papers/datasets/connolly-2024-seizure.yaml; grep -rl 001069 --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A12 -B3 001069 papers/match/001069.yaml targets/description_papers.yaml | head -80; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def f(o):
    if isinstance(o,dict):
        if '001069' in map(str,o.values()): print(json.dumps(o)[:4000])
        if '001069' in o: print(json.dumps(o['001069'])[:4000])
        [f(v) for v in o.values()]
    elif isinstance(o,list): [f(v) for v in o]
f(d)
E
curl -sSL -m 40 "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0307906&type=manuscript" -o $TMPDIR/p.xml; ls -l $TMPDIR/p.xml; grep -oiE '.{0,300}(github|data.availab|dandi|zenodo).{0,300}' $TMPDIR/p.xml | head; curl -sSL -m 40 https://api.dandiarchive.org/api/dandisets/001069/versions/draft/ | python3 -I -c "
import json,sys
d=json.load(sys.stdin);print({k:d.get(k) for k in('name','description','relatedResource')})"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - <<'E'
import re,os
x=open(os.environ['TMPDIR']+'/p.xml').read()
i=x.find('<sub-article')
t=re.sub(r'<[^>]+>',' ',x[i:]);t=re.sub(r'[ \t]+',' ',t);t=re.sub(r'\n\s*\n+','\n',t)
print(len(t));print(t[:45000])
E
for n in 2 3 4 5 6; do curl -sSL -m 60 "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0307906.g00$n" -o g$n.png; done; ls -l g*; file g*
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5d542586-0192-4afb-acbf-e5e2474d1b5a/tool-results/b7y4d1j7v.txt; tail -12 $F | cut -c1-300; tail -c 27000 $F | head -c 24000; ls -l $TMPDIR
```

```
PLOS ONE 
 
-rw-r--r-- 1 runner runner 1319999 Dec 28 08:28 g2.png
-rw-r--r-- 1 runner runner 1272027 Dec 28 08:28 g3.png
-rw-r--r-- 1 runner runner 1056966 Dec 28 08:28 g4.png
-rw-r--r-- 1 runner runner 1892149 Dec 28 08:28 g5.png
-rw-r--r-- 1 runner runner 1715736 Dec 28 08:28 g6.png
g2.png: PNG image data, 2198 x 1732, 8-bit/color RGB, non-interlaced
g3.png: PNG image data, 2100 x 1568, 8-bit/color RGB, non-interlaced
g4.png: PNG image data, 2242 x 1176, 8-bit/color RGB, non-interlaced
g5.png: PNG image data, 2248 x 1931, 8-bit/color RGB, non-interlaced
g6.png: PNG image data, 2155 x 1677, 8-bit/color RGB, non-interlaced
eedback. 
 [Note: HTML markup is below. Please do not edit.] 
 Reviewers' comments: 
 Reviewer's Responses to Questions 
 --> Comments to the Author 
 1. Is the manuscript technically sound, and do the data support the conclusions? 
 The manuscript must describe a technically sound piece of scientific research with data that supports the conclusions. Experiments must have been conducted rigorously, with appropriate controls, replication, and sample sizes. The conclusions must be drawn appropriately based on the data presented. --> 
 Reviewer #1: Yes 
[... 178 more lines not kept]
```

**Agent**

The review adds no method details. Next, the figures.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g2.png"
}
```

Result: no output.

## Prompt

[Image: original 2198x1732, displayed at 2000x1576. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g3.png"
}
```

Result: no output.

**Message**

[Image: original 2100x1568, displayed at 2000x1493. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g4.png"
}
```

Result: no output.

**Message**

[Image: original 2242x1176, displayed at 2000x1049. Multiply coordinates by 1.12 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g5.png"
}
```

Result: no output.

**Message**

[Image: original 2248x1931, displayed at 2000x1718. Multiply coordinates by 1.12 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g6.png"
}
```

Result: no output.

**Message**

[Image: original 2155x1677, displayed at 2000x1556. Multiply coordinates by 1.08 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL -m 60 "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0307906.g001" -o g1.png; file g1.png
curl -sSL -m 30 "https://api.github.com/search/repositories?q=chronux" | python3 -I -c "import json,sys;[print(r['full_name']) for r in json.load(sys.stdin).get('items',[])[:8]]"
for r in jsiegle/chronux chronux/chronux; do for b in master main; do for p in chronux_2_11/spectral_analysis/helper/getparams.m spectral_analysis/helper/getparams.m chronux/spectral_analysis/helper/getparams.m; do u=https://raw.githubusercontent.com/$r/$b/$p; curl -sfL -m 20 $u -o gp.m && echo $u && grep -n -i taper gp.m; done; done; done
python3 - <<'E'
try:
  from scipy.stats import chi2_contingency as c
  for t in ([[8,3,3],[36,15,8]],[[8,3],[36,15]],[[1,12,0],[35,9,12]],[[1,12,0,1],[35,9,12,3]]):
    for y in (True,False): r=c(t,correction=y);print(t,y,r[0],r[1])
except ImportError as e: print(e)
E
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g1.png"
}
```

Result: no output.

**Message**

[Image: original 2250x582, displayed at 2000x517. Multiply coordinates by 1.13 to map to original image.]

**Agent calls Bash**

```bash
python3 - <<'E'
import math
def chi(t,y=0):
  R=[sum(r) for r in t];C=[sum(c) for c in zip(*t)];N=sum(R)
  x=sum((max(abs(t[i][j]-R[i]*C[j]/N)-y,0))**2/(R[i]*C[j]/N) for i in range(len(R)) for j in range(len(C)))
  d=len(C)-1
  p=math.erfc(math.sqrt(x/2)) if d==1 else math.exp(-x/2) if d==2 else math.erfc(math.sqrt(x/2))+math.sqrt(2*x/math.pi)*math.exp(-x/2)
  return round(x,3),d,p
print(chi([[8,3,3],[36,15,8]]),chi([[8,3],[36,15]]),chi([[8,3],[36,15]],.5),chi([[57,21],[61,25]]),chi([[57,22,21],[61,25,14]]))
print(chi([[1,12,0],[35,9,12]]),chi([[1,12,0,1],[35,9,12,3]]))
E
head -25 papers/datasets/connolly-2024.yaml; ls -t claims | head -4; grep -L '^dataset:' claims/*.yaml | head -3
```

```
(0.566, 2, 0.7533612386349745) (0.02, 1, 0.8872749006755714) (0.0, 1, 1.0) (0.093, 1, 0.7599013866088298) (1.727, 2, 0.42166619248930315)
(29.008, 2, 5.022366237555462e-07) (28.709, 3, 2.5774135581878176e-06)
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.heliyon.2024.e34257
title: Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal lobe
  seizures
datasets:
- archive: dandi
  id: '001054'
  relation: primary
srinivasan-2023.yaml
koloski-2024.yaml
lee-2026.yaml
lakhani-2024.yaml
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
```

**Agent**

I have what I need, so I'm writing the claims file.

**Agent calls Bash**

```bash
cat > claims/connolly-2024-seizure.yaml <<'E'
# Claims for Connolly et al. (2024), PLOS ONE, doi:10.1371/journal.pone.0307906.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PubMed Central PMC11356443, JATS XML flattened), full text with
# Methods, and the whole supplement (S1 File and S1 to S6 Tables, DOCX). Figures 1 to 6 were read as
# images from the PLOS ONE site, because the stored text has none and S6 Table prints no
# significance marks. The peer review published with the paper was also read; it adds no method.
# The paper links no analysis code, so no code was read. The dataset's title and description on
# the archive were read; its files and data were not.
#
# Data the paper used, as it reports them:
# - Two rhesus macaques, one male and one female, NHP 1 and NHP 2. Focal temporal lobe seizures were
#   induced by penicillin injected in the right hippocampus (HPC), 6,000 to 10,000 I.U. per session,
#   giving multiple seizures over 4 to 6 hours. Injections were at least 2 weeks apart. The number of
#   sessions is not given.
# - 73 seizures, 14 in NHP 1 and 59 in NHP 2, marked by hand in Spike 2.
# - Local field potential (LFP) from the HPC and the substantia nigra (SN) at the same time, each with
#   a 12-contact electrode (4 rings of 3 segments), sampled at 2 kHz with a Blackrock Cerebus. NHP 2
#   also had a chronic HPC lead (DIXI D08-15AM) and 2 ECoG electrodes over the ipsilateral
#   somatosensory cortex (SI), recorded in a bipolar montage.
# - Each seizure has a hand-assigned onset pattern, low amplitude fast (LAF), high amplitude slow
#   (HAS) or undetermined, and offset pattern, arrhythmic (ARR), rhythmic (RHY), burst suppression
#   (BS) or undetermined.
# - Four 3 s periods per seizure, pre-ictal, onset, offset and post-ictal.
#
# The measures and the details the paper leaves open are set out once, in the criterion of
# fig2e-hpc-power-onset (items M1 to M7), and the other criteria refer to them.
#
# Where the paper disagrees with itself (each is repeated in the claim it touches):
# - Post hoc test after Friedman is Dunnett's in the Methods and S1 and S2 Tables, Tukey's in the
#   legends of Figures 2 and 3.
# - Comparison of the three offset patterns is a Mann-Whitney test in the Methods, "an ANOVA and Dunn's"
#   in the Figure 5 legend and "an ANOVA on rank and Dunn's" in the Figure 6 legend.
# - S5 and S6 Table captions name Friedman and Dunnett's; the Methods and the Figure 6 legend name the
#   Wilcoxon signed rank test for the same comparisons. S6 Table's caption repeats that of S5 Table.
# - HPC/SN coherence at 13-25 Hz differs between S2 Table and Figure 3B (NHP 1 onset 0.55 against about
#   0.58, NHP 1 post-ictal 0.60 against about 0.53, NHP 2 pre-ictal 0.53 against about 0.57).
# - S4 Table heads RHY with n=44; the Results give 21. Its BS coherence at 8-12 Hz, 0.050 and 0.048, is
#   about 0.50 and 0.48 in Figure 5F.
# - SI power at 8-12 Hz is ten times higher in S5 and S6 Tables than on the axes of Figure 6B and 6D.
# - SN power on the axes of Figure 4D is ten times higher than in S3 Table.
schema_version: 2
paper: doi:10.1371/journal.pone.0307906
claims:
- id: seizure-counts
  statement: Penicillin injection in the hippocampus gave 14 recorded seizures in NHP 1 and 59 in NHP 2.
  source: Materials and methods, 2.5.1 Pre-processing
  quote: We recorded 14 and 59 seizures respectively in NHP 1 and NHP 2.
  expected:
  - quantity: seizures in NHP 1
    value: 14
    tolerance: 0
    unit: seizures
  - quantity: seizures in NHP 2
    value: 59
    tolerance: 0
    unit: seizures
  criterion: The number of seizures marked in each animal. The tolerance is zero because these are
    counts of hand-marked events (Methods 2.5.1), with no measurement error. The paper gives no
    quantitative rule for detecting a seizure, so the count rests on the authors' own marks and
    not on a new detection.
- id: fig4c-onset-patterns
  statement: Of the 73 seizures, 44 had a low amplitude fast (LAF) onset, 18 a high amplitude slow
    (HAS) onset and 11 neither, and the proportions of onset patterns did not differ between the
    two animals.
  source: Results, 3.3, paragraph 1; Figure 4C
  quote: We identified a total of 18 seizures with an HAS onset pattern ... and 44 seizures with a LAF
    onset pattern ... Eleven seizure onsets did not fall under either the HAS or LAS pattern ... No
    difference was found in the proportion of seizure onset patterns between animals
  statistics:
  - about: onset patterns, NHP 1 against NHP 2 (printed as "Chi-square 0.22", read here as a p-value
      by analogy with "Chi-square <0.001" for the offset patterns)
    test: Chi-square test
    p: 0.22
    n: 14 seizures in NHP 1 and 59 in NHP 2
  expected:
  - quantity: LAF onset seizures, both animals
    value: 44
    tolerance: 0
    unit: seizures
  - quantity: HAS onset seizures, both animals
    value: 18
    tolerance: 0
    unit: seizures
  - quantity: undetermined onset seizures, both animals
    value: 11
    tolerance: 0
    unit: seizures
  criterion: Counts of the authors' own labels, given by a trained experimenter from the first three
    seconds of each seizure (Methods 2.5.2). The tolerance is zero because they are counts. The
    paper gives no numerical rule, so labels cannot be remade from the signal. Figure 4C gives
    8 LAF, 3 HAS and 3 undetermined in NHP 1, and 36, 15 and 8 in NHP 2. The absence of a
    difference is judged on the Chi-square test of pattern by animal (Methods 2.5.2) at the
    0.05 level the legends use, and holds when p is 0.05 or more. Whether undetermined seizures
    enter the test is open; the readings are (a) all three categories and (b) LAF and HAS only.
    Reproduced when the counts match and neither reading is significant; partially reproduced
    when only one of these two parts holds. The printed 0.22 is not a target, since the counts
    in Figure 4C give p of 0.75 under (a) and 0.89 under (b, without continuity correction),
    with statistics of 0.57 and 0.02.
- id: fig5d-offset-patterns
  statement: Of the 73 seizures, 36 had an arrhythmic (ARR) offset, 21 a rhythmic (RHY) offset, 12 a
    burst suppression (BS) offset and 4 none of these, and the proportions differed between the two
    animals.
  source: Results, 3.4, paragraph 1; Figure 5D
  quote: We identified a total of 36 seizures with an ARR offset pattern, 21 with a RHY and 12 with a
    BS offset pattern. Four seizure offsets did not fall under either the ARR, RHY or BS pattern ...
    A significant difference was found in the proportion of seizure offset patterns between animals
  statistics:
  - about: offset patterns, NHP 1 against NHP 2
    test: Chi-square test
    p: 0.001
    p_relation: "<"
    n: 14 seizures in NHP 1 and 59 in NHP 2
  expected:
  - quantity: ARR offset seizures, both animals
    value: 36
    tolerance: 0
    unit: seizures
  - quantity: RHY offset seizures, both animals
    value: 21
    tolerance: 0
    unit: seizures
  - quantity: BS offset seizures, both animals
    value: 12
    tolerance: 0
    unit: seizures
  - quantity: undetermined offset seizures, both animals
    value: 4
    tolerance: 0
    unit: seizures
  criterion: Counts of the authors' own labels, given from the last three seconds of each seizure
    (Methods 2.5.2), with zero tolerance because they are counts. The difference is judged on the
    Chi-square test of pattern by animal (Methods 2.5.2). Whether undetermined seizures enter the
    test is open; the readings are (a) all four categories and (b) ARR, RHY and BS only.
    Reproduced when the counts match and p < 0.05 under both readings; partially reproduced when
    only one of these two parts holds. The NHP 2 counts in Results 3.5 (35 ARR, 9 RHY, 12 BS)
    are compared as well; the NHP 2 pie of Figure 5D appears to show other proportions (about
    half ARR and more BS than RHY by a wide margin).
- id: fig2e-hpc-power-onset
  statement: At seizure onset, hippocampal power rises above the pre-ictal level in the 1-7 Hz, 8-12 Hz
    and 13-25 Hz bands in both animals.
  source: Results, 3.1; Figure 2E; S1 Table
  quote: for both animals, HPC activity was characterized by an increase in the 1–7 Hz, 8–12 Hz and
    13–25 Hz frequency bands at seizure onset
  statistics:
  - about: NHP 1, 1-7 Hz, onset against pre-ictal
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.01
    p_relation: "<"
    n: 14 seizures recorded in NHP 1
  - about: NHP 1, 8-12 Hz and 13-25 Hz, onset against pre-ictal
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.001
    p_relation: "<"
    n: 14 seizures recorded in NHP 1
  - about: NHP 2, each of the three bands, onset against pre-ictal (S1 Table; Figure 2E marks 8-12 Hz
      with p < 0.01)
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.001
    p_relation: "<"
    n: 59 seizures recorded in NHP 2
  criterion: "MEASURES, used by every power and coherence claim in this file.
    (M1) Signal. Each contact is normalized, the 3 segments of a ring are averaged, and the ventral
    ring is subtracted from the dorsal ring (Methods 2.5.1); Figure 1A marks the uppermost and
    lowermost rings in red as the pair used. SI is the bipolar pair of ECoG contacts (Methods 2.4,
    Figure 1A). How contacts were normalized is open; the readings are a z-score of each contact (a)
    over the whole recording or (b) over the seizure's own extract, pre-ictal to post-ictal. For
    NHP 2 the HPC electrode is open, (a) the 12-contact electrode, which Methods 2.4 says was placed
    on each recording day, or (b) the chronic lead of Methods 2.2, which has no segments to average.
    (M2) Periods. Pre-ictal is the 3 s before the marked start, onset the first 3 s, offset the last
    3 s (Methods 2.5.3), and post-ictal the 3 s after the marked end (abstract, 3-second segments;
    Figures 2D and 3A).
    (M3) Spectra. Chronux multi-taper spectrogram and coherogram, 1 s moving window, 0.25 s shift
    (Methods 2.5.3). The tapers are open; the readings are (a) the Chronux default,
    time-bandwidth 3 with 5 tapers (getparams.m, read in the GitHub copy jsiegle/chronux, master),
    and (b) time-bandwidth 2 with 3 tapers, a common choice that the paper's text neither names nor
    excludes. Padding is not given; the Chronux default is used as a standard choice.
    (M4) Windows in a period. Open; the readings are (a) windows lying wholly inside the 3 s, nine per
    period, which matches the nine columns per period in Figure 3A, and (b) windows whose centre lies
    in the period.
    (M5) Bands. 1-7, 8-12 and 13-25 Hz (Methods 2.5.3), the mean over the band's frequencies and the
    period's windows giving one value per seizure (Figure 2E, averaged power). Power is linear, as on
    the axes of Figure 2; coherence is the Chronux magnitude, not squared.
    (M6) Friedman comparisons. Within an animal, over seizures, the four periods are compared with a
    Friedman test, then each period with pre-ictal by Dunnett's test (Methods 2.5.3; S1 and S2
    Tables). The legends of Figures 2 and 3 name Tukey's test, which is run as a variant. How
    Dunnett's test was applied after a rank test is open; the readings are (a) on the within-seizure
    ranks and (b) on the values.
    (M7) Bonferroni. The correction is stated (Methods 2.5.3) but not the family. The readings are (a)
    the three bands of one signal and one comparison and (b) all tests of the same kind on one signal
    in the figure (patterns or periods times bands). For M6 the readings are Dunnett's own
    adjustment alone, or that times three bands. The level is 0.05 (figure legends).
    Each open detail is run under each reading.
    THIS CLAIM. Reproduced when, in both animals and all three bands, onset power is above pre-ictal
    power and the post hoc test gives p < 0.05. Partially reproduced when this holds for at least
    four of the six animal and band pairs, a cut set here and not by the paper. The S1 Table means
    are shown beside the results and are not decisive, because their arbitrary units depend on the
    normalization the paper does not state (NHP 1, 0.049 to 0.127, 0.010 to 0.060 and 0.003 to
    0.030; NHP 2, 0.082 to 0.116, 0.008 to 0.020 and 0.002 to 0.008)."
- id: fig2e-hpc-power-offset
  statement: In the offset period, hippocampal power is still above the pre-ictal level at 13-25 Hz in
    both animals and at 8-12 Hz in NHP 1, while 1-7 Hz power has returned to the pre-ictal level.
  source: Results, 3.1; Figure 2E; S1 Table
  quote: In the offset period, these oscillatory activities were still significantly higher in the
    13–25 Hz range for both animals and in the 8–12 Hz for NHP 1 ... while the power of the HPC in the
    low frequency band 1–7 Hz was increased at the beginning of the seizure, it returned to pre-ictal
    levels by the offset period
  statistics:
  - about: NHP 1, 13-25 Hz, offset against pre-ictal (S1 Table; Figure 2E marks p < 0.001)
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.01
    p_relation: "<"
    n: 14 seizures recorded in NHP 1
  - about: NHP 2, 13-25 Hz, offset against pre-ictal
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.001
    p_relation: "<"
    n: 59 seizures recorded in NHP 2
  - about: NHP 1, 8-12 Hz, offset against pre-ictal
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.001
    p_relation: "<"
    n: 14 seizures recorded in NHP 1
  criterion: Measures, tests and open readings as M1 to M7 in fig2e-hpc-power-onset, offset against
    pre-ictal. Reproduced when power is higher at offset with p < 0.05 at 13-25 Hz in both animals
    and at 8-12 Hz in NHP 1, and the same test finds no difference at 1-7 Hz in either animal.
    Partially reproduced when the three increases hold and 1-7 Hz differs in an animal. The
    sentence names NHP 1 alone for 8-12 Hz, but S1 Table and Figure 2E also mark NHP 2 as
    significant there, so the NHP 2 result at 8-12 Hz is reported and does not count against
    the claim either way.
- id: fig2e-sn-power-onset
  statement: At seizure onset, power in the substantia nigra rises in the 8-12 Hz and 13-25 Hz bands in
    both animals, with no change at 1-7 Hz.
  source: Results, 3.1; Figure 2E; S1 Table
  quote: No change was observed in the low frequency activity of the SN but for both animals the power
    in the 8–12 Hz and 13–25 Hz frequency range was increased at the seizure onset
  statistics:
  - about: NHP 1, 8-12 Hz and 13-25 Hz, onset against pre-ictal (S1 Table; Figure 2E marks 8-12 Hz
      with p < 0.01)
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.05
    p_relation: "<"
    n: 14 seizures recorded in NHP 1
  - about: NHP 2, 8-12 Hz and 13-25 Hz, onset against pre-ictal (S1 Table; Figure 2E marks 8-12 Hz
      with p < 0.01)
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.001
    p_relation: "<"
    n: 59 seizures recorded in NHP 2
  criterion: Measures, tests and open readings as M1 to M7 in fig2e-hpc-power-onset, on the SN signal.
    Reproduced when onset power is above pre-ictal with p < 0.05 at 8-12 Hz and 13-25 Hz in both
    animals and the same test finds no difference at 1-7 Hz, in any period, in either animal.
    Partially reproduced when the increases hold in both bands in one animal only, or hold in both
    animals with a change at 1-7 Hz. The S1 Table means are shown and are not decisive (arbitrary
    units, most printed to one digit).
- id: fig2e-sn-power-offset
  statement: The rise in SN power at 8-12 Hz and 13-25 Hz persists into the offset period in NHP 2 but
    is no longer significant in NHP 1.
  source: Results, 3.1; Figure 2E; S1 Table
  quote: These initial increases of oscillatory activity in the SN remained significantly higher during
    the rest of the seizure for NHP 2 but were no longer significant during the offset period for NHP 1.
  statistics:
  - about: NHP 2, 8-12 Hz and 13-25 Hz, offset against pre-ictal (S1 Table; Figure 2E marks p < 0.01)
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.001
    p_relation: "<"
    n: 59 seizures recorded in NHP 2
  criterion: Measures, tests and open readings as M1 to M7 in fig2e-hpc-power-onset, on the SN signal,
    offset against pre-ictal. "The rest of the seizure" is judged on the offset period, the only
    later part of the seizure the paper measures. Reproduced when NHP 2 is higher with p < 0.05 in
    both bands and NHP 1 is not significant in either. Partially reproduced when only one animal's
    part holds.
- id: fig3b-hpc-sn-coherence-onset
  statement: With all seizures combined, HPC/SN coherence rises at seizure onset only in the 13-25 Hz
    band, in both animals; in the other bands it falls or does not change.
  source: Results, 3.2; Figure 3B; S2 Table
  quote: For both animals and all seizures combined, the increase in coherence between the HPC and SN
    was limited to the 13–25 Hz frequency band at the seizure onset ... The coherence in the other
    frequency ranges examined was either decreased or unchanged
  statistics:
  - about: NHP 1, 13-25 Hz, onset against pre-ictal
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.05
    p_relation: "<"
    n: 14 seizures recorded in NHP 1
  - about: NHP 2, 13-25 Hz, onset against pre-ictal (S2 Table; Figure 3B marks p < 0.01)
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.001
    p_relation: "<"
    n: 59 seizures recorded in NHP 2
  - about: NHP 2, 1-7 Hz, onset against pre-ictal, a decrease
    test: Friedman repeated measures test, Dunnett's post hoc
    p: 0.05
    p_relation: "<"
    n: 59 seizures recorded in NHP 2
  expected:
  - quantity: NHP 1 HPC/SN coherence at 13-25 Hz, pre-ictal
    value: 0.50
    tolerance: 0.05
  - quantity: NHP 1 HPC/SN coherence at 13-25 Hz, onset
    value: 0.55
    tolerance: 0.055
  - quantity: NHP 2 HPC/SN coherence at 13-25 Hz, pre-ictal
    value: 0.53
    tolerance: 0.053
  - quantity: NHP 2 HPC/SN coherence at 13-25 Hz, onset
    value: 0.62
    tolerance: 0.062
  criterion: Measures, tests and open readings as M1 to M7 in fig2e-hpc-power-onset, on the HPC/SN
    coherence, onset against pre-ictal. Reproduced when coherence at 13-25 Hz is higher at onset
    with p < 0.05 in both animals, no significant increase is found at 1-7 Hz or 8-12 Hz in either,
    and the four means are within tolerance. Partially reproduced when the tests hold and the means
    do not, or when the 13-25 Hz increase holds in one animal only. The expected values are
    those of S2 Table; Figure 3B shows about 0.58 for the NHP 1 onset and 0.57 for the NHP 2
    pre-ictal value, both inside the tolerances.
- id: fig4d-sn-power-laf-has
  statement: SN power rises at seizure onset in the 8-12 Hz and 13-25 Hz bands for both LAF and HAS
    seizures.
  source: Results, 3.3, paragraph 2; Figure 4D; S3 Table
  quote: For both HAS and LAF onset seizures, the oscillatory power in the SN was increased in the
    8–12 Hz and in the 13–25 Hz range
  statistics:
  - about: LAF, 8-12 Hz and 13-25 Hz, onset against pre-ictal
    test: Wilcoxon signed rank test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 44 LAF seizures
  - about: HAS, 8-12 Hz, onset against pre-ictal
    test: Wilcoxon signed rank test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 18 HAS seizures
  - about: HAS, 13-25 Hz, onset against pre-ictal
    test: Wilcoxon signed rank test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 18 HAS seizures
  depends_on:
  - fig4c-onset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset. Seizures of both
    animals are pooled by onset label (S3 Table, n=44 and n=18), and onset is compared with
    pre-ictal by a Wilcoxon signed rank test with Bonferroni correction (Methods 2.5.3, Figure 4
    legend). Reproduced when power is higher at onset with corrected p < 0.05 in both bands for
    both patterns. Partially reproduced when this holds in both bands for one pattern only. The
    S3 Table means are shown and are not decisive (arbitrary units).
- id: fig4e-coherence-laf-specific
  statement: The rise in HPC/SN coherence at 13-25 Hz in the first 3 seconds of the seizure is specific
    to the LAF onset pattern; HAS seizures show no significant increase in any band.
  source: Results, 3.3, paragraph 2; Figure 4E; S3 Table
  quote: The increase in HPC/SN coherence in the 13–25 Hz frequency range during the first 3 seconds of
    the seizure was specific to the LAF onset pattern ... No significant increase in HPC/SN coherence
    was found for the HAS onset pattern.
  statistics:
  - about: LAF, 13-25 Hz, onset against pre-ictal
    test: Wilcoxon signed rank test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 44 LAF seizures
  expected:
  - quantity: LAF HPC/SN coherence at 13-25 Hz, pre-ictal
    value: 0.55
    tolerance: 0.055
  - quantity: LAF HPC/SN coherence at 13-25 Hz, onset
    value: 0.59
    tolerance: 0.059
  - quantity: HAS HPC/SN coherence at 13-25 Hz, pre-ictal
    value: 0.63
    tolerance: 0.063
  - quantity: HAS HPC/SN coherence at 13-25 Hz, onset
    value: 0.63
    tolerance: 0.063
  depends_on:
  - fig4c-onset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the HPC/SN
    coherence, pooled over animals by onset label, with a Wilcoxon signed rank test of onset
    against pre-ictal and Bonferroni correction (Methods 2.5.3, Figure 4 legend). Reproduced when
    LAF coherence at 13-25 Hz is higher at onset with corrected p < 0.05, HAS shows no
    significant increase in any of the three bands, and the four means are within tolerance.
    Partially reproduced when the tests hold and the means do not. Not reproduced when LAF
    shows no increase or HAS shows one. "Specific" is judged on these separate tests, as in the
    paper, which reports no test of the difference between the two changes. S3 Table also marks a
    decrease for HAS at 1-7 Hz (p < 0.01), which is reported.
- id: fig4e-preictal-coherence-has-higher
  statement: Before the seizure, HPC/SN coherence is higher for HAS than for LAF seizures in the 1-7 Hz
    and 13-25 Hz bands.
  source: Results, 3.3, paragraph 2; Figure 4E; S3 Table
  quote: the pre-ictal HPC/SN coherence was greater for the HAS seizures compared to the LAF seizures in
    the 1–7 Hz and 13–25 Hz range
  statistics:
  - about: pre-ictal coherence at 1-7 Hz and at 13-25 Hz, HAS against LAF
    test: Mann-Whitney Rank Sum test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 44 LAF and 18 HAS seizures
  expected:
  - quantity: LAF pre-ictal HPC/SN coherence at 1-7 Hz
    value: 0.56
    tolerance: 0.056
  - quantity: HAS pre-ictal HPC/SN coherence at 1-7 Hz
    value: 0.68
    tolerance: 0.068
  - quantity: LAF pre-ictal HPC/SN coherence at 13-25 Hz
    value: 0.55
    tolerance: 0.055
  - quantity: HAS pre-ictal HPC/SN coherence at 13-25 Hz
    value: 0.63
    tolerance: 0.063
  depends_on:
  - fig4c-onset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the pre-ictal
    HPC/SN coherence, pooled over animals, HAS against LAF by a Mann-Whitney Rank Sum test with
    Bonferroni correction (Methods 2.5.3, Figure 4 legend). Reproduced when HAS is higher with
    corrected p < 0.05 in both bands and the four means are within tolerance. Partially
    reproduced when the tests hold and the means do not, or when one band holds.
- id: fig5e-sn-power-postictal
  statement: For all three offset patterns and all three bands, SN power is lower in the post-ictal
    period than in the offset period.
  source: Results, 3.4, paragraph 2; Figure 5E; S4 Table
  quote: For all the offset patterns and all the frequency band analyzed, the oscillatory power in the
    SN was significantly decreased in the post-ictal period compared to the offset period
  statistics:
  - about: ARR, each of the three bands, post-ictal against offset
    test: Wilcoxon signed rank test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 36 ARR seizures
  - about: RHY and BS, 1-7 Hz, post-ictal against offset
    test: Wilcoxon signed rank test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 21 RHY and 12 BS seizures
  - about: RHY and BS, 8-12 Hz and 13-25 Hz, post-ictal against offset (S4 Table; Figure 5E marks BS
      at 8-12 Hz with p < 0.01)
    test: Wilcoxon signed rank test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 21 RHY and 12 BS seizures
  depends_on:
  - fig5d-offset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset. Seizures of both
    animals are pooled by offset label (counts in Results 3.4), and post-ictal is compared with
    offset by a Wilcoxon signed rank test with Bonferroni correction (Methods 2.5.3, Figure 5
    legend). Reproduced when power is lower post-ictally with corrected p < 0.05 in all nine
    pattern and band pairs. Partially reproduced for five to eight pairs, a cut set here and not
    by the paper. The S4 Table means are shown and are not decisive (arbitrary units). S4 Table
    heads RHY with n=44, taken as a misprint for the 21 of the Results.
- id: fig5f-coherence-postictal-increase
  statement: From the offset to the post-ictal period, HPC/SN coherence rises at 8-12 Hz for ARR
    seizures and at 1-7 Hz and 13-25 Hz for BS seizures.
  source: Results, 3.4, paragraph 2; Figure 5F; S4 Table
  quote: For the ARR seizure offset pattern, we found an increase in HPC/SN coherence in the post-ictal
    period in the 8–12 Hz frequency range. We also found an increase of coherence in the post-ictal
    period for the BS offset in the 1–7 Hz and 13–25 Hz range
  statistics:
  - about: ARR, 8-12 Hz, post-ictal against offset
    test: Wilcoxon signed rank test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni
    n: 36 ARR seizures
  - about: BS, 1-7 Hz and 13-25 Hz, post-ictal against offset (S4 Table; Figure 5F marks 13-25 Hz with
      p < 0.01)
    test: Wilcoxon signed rank test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 12 BS seizures
  expected:
  - quantity: ARR HPC/SN coherence at 8-12 Hz, offset
    value: 0.47
    tolerance: 0.047
  - quantity: ARR HPC/SN coherence at 8-12 Hz, post-ictal
    value: 0.52
    tolerance: 0.052
  - quantity: BS HPC/SN coherence at 1-7 Hz, offset
    value: 0.46
    tolerance: 0.046
  - quantity: BS HPC/SN coherence at 1-7 Hz, post-ictal
    value: 0.56
    tolerance: 0.056
  - quantity: BS HPC/SN coherence at 13-25 Hz, offset
    value: 0.46
    tolerance: 0.046
  - quantity: BS HPC/SN coherence at 13-25 Hz, post-ictal
    value: 0.53
    tolerance: 0.053
  depends_on:
  - fig5d-offset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the HPC/SN
    coherence, pooled over animals by offset label, with a Wilcoxon signed rank test and Bonferroni
    correction (Methods 2.5.3, Figure 5 legend). Reproduced when all three increases have corrected
    p < 0.05 and the six means are within tolerance. Partially reproduced when the tests hold and
    the means do not, or when one or two of the increases hold. The other pattern and band pairs,
    which the paper leaves unmarked, are reported.
- id: fig5f-bs-lower-offset-coherence
  statement: During the offset period, HPC/SN coherence is lower in BS seizures than in ARR and RHY
    seizures (marked at 1-7 Hz and 13-25 Hz in the figure).
  source: Results, 3.4, paragraph 2; Figure 5F; S4 Table
  quote: during the offset periods the HPC/SN coherence in the BS seizure was lower compared to the ARR
    and RHY
  statistics:
  - about: offset coherence at 1-7 Hz and at 13-25 Hz, BS against ARR and BS against RHY
    test: ANOVA and Dunn's post hoc test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 36 ARR, 21 RHY and 12 BS seizures
  expected:
  - quantity: ARR offset HPC/SN coherence at 1-7 Hz
    value: 0.53
    tolerance: 0.053
  - quantity: RHY offset HPC/SN coherence at 1-7 Hz
    value: 0.53
    tolerance: 0.053
  - quantity: BS offset HPC/SN coherence at 1-7 Hz
    value: 0.46
    tolerance: 0.046
  - quantity: ARR offset HPC/SN coherence at 13-25 Hz
    value: 0.51
    tolerance: 0.051
  - quantity: RHY offset HPC/SN coherence at 13-25 Hz
    value: 0.54
    tolerance: 0.054
  - quantity: BS offset HPC/SN coherence at 13-25 Hz
    value: 0.46
    tolerance: 0.046
  depends_on:
  - fig5d-offset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the offset
    HPC/SN coherence, pooled over animals. The test between patterns is open; the readings are (a)
    pairwise Mann-Whitney Rank Sum tests with Bonferroni correction (Methods 2.5.3) and (b) an
    ANOVA on ranks (Kruskal-Wallis) followed by Dunn's test (Figure 5 legend, with the "on rank" of
    the Figure 6 legend). The sentence names no band; the bands are the two that Figure 5F marks.
    Reproduced when BS is lower than ARR and than RHY with p < 0.05 in both bands and the six means
    are within tolerance. Partially reproduced when the tests hold and the means do not, or when
    the two differences hold in one band only. The 8-12 Hz band is reported; S4 Table prints 0.050
    for BS there, against about 0.50 in Figure 5F.
- id: fig5f-postictal-coherence-no-difference
  statement: After the seizure, HPC/SN coherence does not differ between the ARR, RHY and BS offset
    patterns.
  source: Abstract; Discussion, paragraph 1; Figure 5F; S4 Table
  quote: this coherence was normalized in the post-ictal period with no difference in post-ictal phase
    between the 3 types of seizure offset
  depends_on:
  - fig5d-offset-patterns
  criterion: A claim of absence. Measures and open readings as M1 to M5 and M7 in
    fig2e-hpc-power-onset, on the post-ictal HPC/SN coherence in each of the three bands, pooled
    over animals. The paper's test is the one its Figure 5 legend names for this figure, an ANOVA
    with Dunn's post hoc test, run on ranks as the Figure 6 legend says, at 0.05. Reproduced when no
    pair of patterns differs in any band; not reproduced when one does. The pairwise
    Mann-Whitney tests of Methods 2.5.3 are shown as a variant, and the sizes of the differences are
    given either way. "Normalized" is not tested, as the paper reports no comparison of
    post-ictal with pre-ictal coherence by offset pattern.
- id: fig6b-si-power-laf-onset
  statement: In NHP 2, power in the somatosensory cortex rises at onset only in LAF seizures, in the
    1-7 Hz and 13-25 Hz bands.
  source: Results, 3.5, paragraph 1; Figure 6B; S5 Table
  quote: We only found an increase of cortical oscillatory power at the beginning of the LAF seizures in
    the 1–7 Hz and 13–25 Hz ranges
  statistics:
  - about: LAF, 1-7 Hz, onset against pre-ictal
    test: Wilcoxon signed rank test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni
    n: 36 LAF seizures in NHP 2
  - about: LAF, 13-25 Hz, onset against pre-ictal
    test: Wilcoxon signed rank test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 36 LAF seizures in NHP 2
  depends_on:
  - fig4c-onset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the SI signal of
    NHP 2, onset against pre-ictal by a Wilcoxon signed rank test with Bonferroni correction (Methods
    2.5.3, Figure 6 legend). The S5 Table caption names Friedman and Dunnett's tests, shown as a
    variant. Reproduced when LAF power is higher at onset with corrected p < 0.05 at 1-7 Hz and
    13-25 Hz, and there is no significant increase for LAF at 8-12 Hz or for HAS in any band.
    Partially reproduced when the two LAF increases hold and another also appears, or when one LAF
    increase holds and HAS shows none. The S5 Table means are shown and are not decisive (arbitrary
    units; the 8-12 Hz values are ten times those on the axis of Figure 6B).
- id: fig6b-si-power-laf-above-has
  statement: In NHP 2, SI power is higher for LAF than for HAS seizures in all three bands, both before
    the seizure and at onset.
  source: Results, 3.5, paragraph 1; Figure 6B; S5 Table
  quote: for all the frequency band analyzed, the cortical activity in the pre-ictal and onset period
    was significantly higher during LAF compared to HAS seizures
  statistics:
  - about: 1-7 Hz pre-ictal, LAF against HAS (S5 Table marks ###, whose level the paper does not
      define; Figure 6B marks p < 0.05)
    test: Mann-Whitney Rank Sum test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 36 LAF and 15 HAS seizures in NHP 2
  - about: 1-7 Hz onset, LAF against HAS (S5 Table; Figure 6B marks p < 0.05)
    test: Mann-Whitney Rank Sum test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni
    n: 36 LAF and 15 HAS seizures in NHP 2
  - about: 8-12 Hz pre-ictal, LAF against HAS
    test: Mann-Whitney Rank Sum test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 36 LAF and 15 HAS seizures in NHP 2
  - about: 8-12 Hz onset, and 13-25 Hz pre-ictal and onset, LAF against HAS
    test: Mann-Whitney Rank Sum test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni
    n: 36 LAF and 15 HAS seizures in NHP 2
  depends_on:
  - fig4c-onset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the SI signal of
    NHP 2, LAF against HAS by a Mann-Whitney Rank Sum test with Bonferroni correction (Methods 2.5.3,
    Figure 6 legend). Reproduced when LAF is higher with corrected p < 0.05 in all six period and
    band pairs. Partially reproduced for three to five pairs, a cut set here and not by the paper.
    The S5 Table means are shown and are not decisive (arbitrary units).
- id: fig6c-hpc-si-coherence-onset
  statement: In NHP 2, HPC/SI coherence rises at seizure onset at 1-7 Hz for both LAF and HAS seizures,
    with no difference between the two patterns and no change in the other bands.
  source: Results, 3.5, paragraph 1; Figure 6C; S5 Table
  quote: The coherence between the HPC and SI was increased at the seizure onset in the 1–7 Hz range for
    both type of seizure and no difference in coherence was found between the LAF and HAS seizure onset.
    The coherence in the other frequency band were not significantly changed at the seizure onset
  statistics:
  - about: LAF, 1-7 Hz, onset against pre-ictal (S5 Table; Figure 6C marks p < 0.05)
    test: Wilcoxon signed rank test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 36 LAF seizures in NHP 2
  - about: HAS, 1-7 Hz, onset against pre-ictal
    test: Wilcoxon signed rank test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 15 HAS seizures in NHP 2
  expected:
  - quantity: LAF HPC/SI coherence at 1-7 Hz, pre-ictal
    value: 0.46
    tolerance: 0.046
  - quantity: LAF HPC/SI coherence at 1-7 Hz, onset
    value: 0.53
    tolerance: 0.053
  - quantity: HAS HPC/SI coherence at 1-7 Hz, pre-ictal
    value: 0.46
    tolerance: 0.046
  - quantity: HAS HPC/SI coherence at 1-7 Hz, onset
    value: 0.52
    tolerance: 0.052
  depends_on:
  - fig4c-onset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the HPC/SI
    coherence of NHP 2. Onset is compared with pre-ictal by a Wilcoxon signed rank test, and LAF
    with HAS at onset by a Mann-Whitney Rank Sum test, both with Bonferroni correction (Methods
    2.5.3, Figure 6 legend). The Friedman and Dunnett's tests of the S5 Table caption are a variant.
    Reproduced when both patterns rise at 1-7 Hz with corrected p < 0.05, LAF and HAS do not
    differ at onset, neither pattern changes at 8-12 Hz or 13-25 Hz, and the four means are
    within tolerance. Partially reproduced when both increases hold and another part does not. Not
    reproduced when either increase fails.
- id: fig6d-si-power-postictal
  statement: In NHP 2, SI power falls from the offset to the post-ictal period at 8-12 Hz and 13-25 Hz
    for ARR and RHY seizures.
  source: Results, 3.5, paragraph 2; Figure 6D; S6 Table
  quote: We found a decrease of cortical activity in the post-ictal period for the ARR and RHY pattern
    in the 8–12 and 13–25 Hz range
  statistics:
  - about: ARR and RHY, 8-12 Hz, post-ictal against offset (marks in Figure 6D; S6 Table prints none)
    test: Wilcoxon signed rank test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 35 ARR and 9 RHY seizures in NHP 2
  - about: ARR and RHY, 13-25 Hz, post-ictal against offset (marks in Figure 6D; S6 Table prints none)
    test: Wilcoxon signed rank test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 35 ARR and 9 RHY seizures in NHP 2
  depends_on:
  - fig5d-offset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the SI signal of
    NHP 2, post-ictal against offset by a Wilcoxon signed rank test with Bonferroni correction
    (Methods 2.5.3, Figure 6 legend). Reproduced when power is lower post-ictally with corrected
    p < 0.05 in both bands for both patterns. Partially reproduced when two or three of the four pairs
    hold, a cut set here and not by the paper. The BS seizures and the 1-7 Hz band, which Figure 6D
    leaves unmarked, are reported. With 9 RHY seizures the smallest exact two-sided p is 0.0039, so
    the printed p < 0.001 for RHY cannot come from an exact test; the exact and the normal
    approximation are both shown. The S6 Table means are not decisive (arbitrary units).
- id: fig6d-si-power-arr-lower
  statement: In NHP 2, SI power is lower during ARR offsets than during RHY and BS offsets in all three
    bands.
  source: Results, 3.5, paragraph 2; Figure 6D; S6 Table
  quote: In all the frequency range analyzed, cortical activity was lower during ARR seizure offset
    pattern compared to RHY and BS.
  statistics:
  - about: offset power, RHY against ARR, each of the three bands (marks in Figure 6D)
    test: ANOVA on rank and Dunn's post hoc test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni
    n: 35 ARR and 9 RHY seizures in NHP 2
  - about: offset power, BS against ARR, 1-7 Hz and 8-12 Hz (marks in Figure 6D)
    test: ANOVA on rank and Dunn's post hoc test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 35 ARR and 12 BS seizures in NHP 2
  - about: offset power, BS against ARR, 13-25 Hz (marks in Figure 6D)
    test: ANOVA on rank and Dunn's post hoc test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni
    n: 35 ARR and 12 BS seizures in NHP 2
  depends_on:
  - fig5d-offset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the SI signal of
    NHP 2 in the offset period. The test between patterns is open; the readings are (a) pairwise
    Mann-Whitney Rank Sum tests with Bonferroni correction (Methods 2.5.3) and (b) an ANOVA on
    ranks (Kruskal-Wallis) followed by Dunn's test (Figure 6 legend). The figure's marks carry no
    brackets and are read as comparisons with ARR, as the sentence says. Reproduced when ARR is
    lower than RHY and than BS with p < 0.05 in all three bands. Partially reproduced for three to
    five of the six pairs, a cut set here and not by the paper. The post-ictal comparisons are
    reported. The S6 Table means are not decisive (arbitrary units).
- id: fig6e-hpc-si-coherence-arr-postictal
  statement: In NHP 2, HPC/SI coherence at 1-7 Hz rises from the offset to the post-ictal period in ARR
    seizures.
  source: Results, 3.5, paragraph 2; Figure 6E; S6 Table
  quote: The coherence in the 1–7 Hz range was increased in the post-ictal period of the ARR type
  statistics:
  - about: ARR, 1-7 Hz, post-ictal against offset (mark in Figure 6E; S6 Table prints none)
    test: Wilcoxon signed rank test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 35 ARR seizures in NHP 2
  expected:
  - quantity: ARR HPC/SI coherence at 1-7 Hz, offset
    value: 0.44
    tolerance: 0.044
  - quantity: ARR HPC/SI coherence at 1-7 Hz, post-ictal
    value: 0.46
    tolerance: 0.046
  depends_on:
  - fig5d-offset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the HPC/SI
    coherence of NHP 2, post-ictal against offset by a Wilcoxon signed rank test with Bonferroni
    correction (Methods 2.5.3, Figure 6 legend). Reproduced when ARR coherence at 1-7 Hz is higher
    post-ictally with corrected p < 0.05 and both means are within tolerance. Partially reproduced
    when the test holds and the means do not. RHY and BS, unmarked in Figure 6E, are reported.
- id: fig6e-hpc-si-coherence-rhy-higher
  statement: In NHP 2, HPC/SI coherence is higher overall for RHY offsets than for the other offset
    patterns (marked at 1-7 Hz, in both the offset and post-ictal periods).
  source: Results, 3.5, paragraph 2; Figure 6E; S6 Table
  quote: the HPC/SI coherence was overall higher during the RHY offset pattern
  statistics:
  - about: 1-7 Hz, offset period, RHY (mark in Figure 6E, no bracket shows the comparison)
    test: ANOVA on rank and Dunn's post hoc test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni
    n: 35 ARR, 9 RHY and 12 BS seizures in NHP 2
  - about: 1-7 Hz, post-ictal period, RHY (mark in Figure 6E, no bracket shows the comparison)
    test: ANOVA on rank and Dunn's post hoc test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 35 ARR, 9 RHY and 12 BS seizures in NHP 2
  expected:
  - quantity: RHY HPC/SI coherence at 1-7 Hz, offset
    value: 0.56
    tolerance: 0.056
  - quantity: RHY HPC/SI coherence at 1-7 Hz, post-ictal
    value: 0.53
    tolerance: 0.053
  - quantity: ARR HPC/SI coherence at 1-7 Hz, offset
    value: 0.44
    tolerance: 0.044
  - quantity: ARR HPC/SI coherence at 1-7 Hz, post-ictal
    value: 0.46
    tolerance: 0.046
  - quantity: BS HPC/SI coherence at 1-7 Hz, offset
    value: 0.48
    tolerance: 0.048
  - quantity: BS HPC/SI coherence at 1-7 Hz, post-ictal
    value: 0.47
    tolerance: 0.047
  depends_on:
  - fig5d-offset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the HPC/SI
    coherence of NHP 2 at 1-7 Hz, the band Figure 6E shows. The test between patterns is open, with
    the readings (a) pairwise Mann-Whitney Rank Sum tests with Bonferroni correction (Methods 2.5.3)
    and (b) an ANOVA on ranks followed by Dunn's test (Figure 6 legend). What RHY is compared with is
    also open; the readings are (c) ARR alone, as the marks of Figure 6D are read, and (d) both ARR
    and BS. Reproduced when RHY has the highest mean of the three patterns in both periods, is
    significantly higher with p < 0.05 in both periods, and the six means are within tolerance.
    Partially reproduced when the order and tests hold and the means do not, or when the tests hold
    in one period only. The 8-12 Hz and 13-25 Hz bands are reported.
E
python tools/claims_check.py claims/connolly-2024-seizure.yaml paper/10.1371-journal.pone.0307906.txt
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/connolly-2024-seizure.yaml'))['claims']
print(len(d),[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])
print(d[3]['criterion'][:300])
E
grep -nciE '—|\brather\b' claims/connolly-2024-seizure.yaml; git status --short; ls tests 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The `###` is being read as a YAML comment, so I'll reword that line.

**Agent calls Bash**

```bash
sed -i '599,600d' claims/connolly-2024-seizure.yaml && sed -i '598a\  - about: 1-7 Hz pre-ictal, LAF against HAS (S5 Table marks three hash signs, a level the paper\n      does not define; Figure 6B marks p < 0.05)' claims/connolly-2024-seizure.yaml
sed -n 594,606p claims/connolly-2024-seizure.yaml
python tools/claims_check.py claims/connolly-2024-seizure.yaml paper/10.1371-journal.pone.0307906.txt
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/connolly-2024-seizure.yaml'))['claims']
print(len(d),[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])
ids={c['id'] for c in d};print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
print(d[3]['criterion'][-500:])
E
rm -f $TMPDIR/g?.png $TMPDIR/p.xml $TMPDIR/gp.m; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/connolly-2024-seizure.yaml` with 22 claims. The checker finds every quote and reports 0 problems. Nothing was committed.

**Text read**
- I read the version of record (PMC11356443) in full, with its Methods, S1 File and S1 to S6 Tables.
- The stored paper has no figures, so I read Figures 1 to 6 as images from the PLOS site.
- I also read the published peer review, which adds no method details.
- The paper links no analysis code. I took the Chronux default settings from a GitHub copy, `jsiegle/chronux`.
- I read only the dataset's title and description, not its files or data. An earlier transcript in the repository, `transcripts/connolly-2024-seizure/claims.md`, came up in a search, and I did not open it.

**Counts**

| Field | Claims |
|---|---|
| Quote | 22 |
| Statistics | 20 (41 p-values) |
| Criterion | 22 |
| Expected values | 11 (3 on counts, 8 on coherence) |

Power means are quoted from the tables but not used as targets, because their arbitrary units depend on a normalization the paper does not describe.

**Details left open, with the readings named**

The first six are set out once, in the criterion of `fig2e-hpc-power-onset`, and the other claims refer to them.
- **Contact normalization:** z-score over the whole recording, or over each seizure's extract.
- **Hippocampal electrode in NHP 2:** the 12-contact electrode, or the chronic lead.
- **Tapers:** the Chronux default (3, 5), or (2, 3). The second is a common choice of mine that the paper does not mention.
- **Windows in each 3 s period:** wholly inside it (as Figure 3A suggests), or centred in it.
- **Dunnett's test after Friedman:** on ranks, or on values. Tukey's, named in the figure legends, is a variant.
- **Bonferroni family:** the three bands, or all tests of that kind on the signal. After Friedman, the readings are Dunnett's own adjustment, or that times three.
- **Comparison of offset patterns:** Mann-Whitney (Methods), or ANOVA on ranks with Dunn's test (legends). For the claim of no post-ictal difference, the legend's test decides.
- **Undetermined seizures in the chi-square tests:** included, or excluded.
- **What RHY is compared with in Figure 6E:** ARR alone, or both ARR and BS.

Some cut-offs for "partially reproduced" are mine; five criteria say so explicitly.

**Missing or inconsistent in the paper**
- **Seizure times and pattern labels:** these were assigned by hand with no numerical rule. If the dataset lacks them, the claims that need them cannot be rebuilt from the signal.
- **Onset chi-square of 0.22:** the counts in Figure 4C give p of about 0.75 or 0.89, so 0.22 is recorded but is not a target.
- **S6 Table:** it prints no significance marks, so those p-values come from Figure 6.
- **Text, tables and figures that disagree:**
  - S2 Table and Figure 3B give different coherence values.
  - S4 Table gives 44 RHY seizures where the text gives 21, and prints a BS coherence of 0.050 where Figure 5F shows about 0.50.
  - Some SI and SN power scales differ tenfold between tables and figures.
  - The text names only NHP 1 for the 8-12 Hz hippocampal increase at offset, while S1 Table and Figure 2E mark both animals.

## End of run

26 turns, 4 minutes, $1.70 at API prices, result: success.
