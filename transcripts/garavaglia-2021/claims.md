# garavaglia-2021 · claims · run 52326306948

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Grep**

```json
{
 "pattern": "^#",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; wc claims/fouke-2025.yaml docs/protocol.md; ls claims | head -50
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 375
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
[... 355 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0255894.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150; grep -rl PHYSIONET claims | head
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

[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/garavaglia-2021.yaml; grep -rn -A25 "garavaglia-2021" papers/keys.yaml | head -30; grep -rl -i "rr-interval-healthy" --include=* . 2>/dev/null | grep -v '^./.git/' | head; head -60 claims/capurro-2026.yaml; cat schemas/claims.schema.json | head -150
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0255894
title: The effect of age on the heart rate variability of healthy subjects
datasets:
- archive: physionet
  id: rr-interval-healthy-subjects
  relation: primary
534:  10.1371/journal.pone.0255894: garavaglia-2021
535-  10.1371/journal.pone.0258000: dent-2021
536-  10.1371/journal.pone.0270981: perrenoud-2022
537-  10.1371/journal.pone.0273981: mongin-2022
538-  10.1371/journal.pone.0274994: blasing-2022
539-  10.1371/journal.pone.0275530: alvarez-estevez-2022
540-  10.1371/journal.pone.0282732: elfers-2023
541-  10.1371/journal.pone.0290146: gonzalez-2023
542-  10.1371/journal.pone.0295297: zeydabadinezhad-2023
543-  10.1371/journal.pone.0307906: connolly-2024-seizure
544-  10.1371/journal.pone.0329711: chin-2025
545-  10.1523/eneuro.0007-21.2021: peterson-2021
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in "https://physionet.org/content/rr-interval-healthy-subjects/" "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0255894" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8500436/fullTextXML"; do n=$(echo $u | md5sum | cut -c1-6); curl -sL -m 60 -o $n.html -w "%{http_code} %{size_download} $n $u\n" "$u"; done
```

```
200 102893 3bfdfc https://physionet.org/content/rr-interval-healthy-subjects/
200 272154 979ce8 https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0255894
200 177755 9a1550 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8500436/fullTextXML
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > x.py <<'E'
import re,html,sys
t=open(sys.argv[1],encoding='utf8').read()
t=re.sub(r'(?s)<(script|style).*?</\1>','',t)
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s*\n\s*','\n',t); t=re.sub(r'[ \t]+',' ',t)
print(t)
E
python3 -I x.py 3bfdfc.html > phys.txt; python3 -I x.py 979ce8.html > plos.txt; python3 -I x.py 9a1550.html > epmc.txt
awk '/Abstract/{f=1} /Files/&&f&&NR>60{exit} f' phys.txt | cut -c1-3000
echo =======; grep -n -i -A3 "data availab\|supporting information\|physionet" plos.txt | cut -c1-900 | head -80
echo; grep -n -A6 -E "^ ?(2|33|34|35|47|48|54|55|56)\. ?$" plos.txt | cut -c1-500; wc plos.txt epmc.txt
```

```
Abstract
Heart rate variability (HRV) is mainly controlled by the autonomic nervous system (ANS) interacting with receptors on the sinoatrial node (SAN). HRV is influenced by many several factors such as chemical, hormonal and neural modulations, circadian changes, exercise, emotions, posture, and preload. The heart rate adaptation to changing factors is carried out by the activity of a variety of regulatory subsystems and results in a complex linear and non-linear time behaviour, which changes with age, gender and pathological conditions. Many studies explore an age range of 1-99 years. This study focused on the development of a database of long-term time series of healthy volunteers aged between 1 month and 55 years.
Background
Heart rate variability (HRV) is mainly controlled by the autonomic nervous system (ANS) interacting with receptors on the sinoatrial node (SAN). HRV is influenced by many several factors such as chemical, hormonal and neural modulations, circadian changes, exercise, emotions, posture, and preload. The heart rate adaptation to changing factors is carried out by the activity of a variety of regulatory subsystems and results in a complex linear and non-linear time behaviour, which changes with age, gender and pathological conditions.
The time series contained in this database were used to perform studies on the non-linear characteristics of the heart rate variability at the University of La Plata, Argentina [1-7]. Here we share the resulting database to contribute to the study of long-term characteristics of heart rate variability.
Methods
We analysed Holter recordings from healthy subjects who were recruited as volunteers after an exhaustive interview and clinical examination. Approval for this study was granted by the Ethics Committee of the National University of La Plata (UNLP) for data protection and privacy. In accordance with the Declaration of Helsinki, prior to participation in the study, all subjects were informed about the study and
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,140p claims/capurro-2026.yaml; sed -n 150,300p schemas/claims.schema.json
```

```
# T1 Beta regression with random intercepts (glmmTMB 1.1.10) for two-part proportions.
# T2 Dirichlet regression (DirichletReg 0.7.1) for train lengths. The tables give one coefficient for each
#    length, length 2 included, which is the package's "common" parameterization. Its coefficients are on
#    the log of each alpha and need not have the sign of the difference in mean proportion (Table S1, length
#    2, is 1.069 with the young mean lower), so direction is judged on the means and significance on T2.
# T3 Ordinary linear regression of the consecutive proportion on mean-centred SO density, group (young
#    against elderly) and their product, one row per subject. The centre is the mean over all subjects
#    in the test (the paper's 2.51 is the pooled mean of Table S11's 3.3 and 1.6).
# T4 Wilcoxon rank-sum test (SciPy) between groups. The printed "W" are signed and small, as the z value of
#    scipy.stats.ranksums is.
#
# Open details. Neither the paper nor YASA fixes these; the readings are run as docs/protocol.md says.
# O1 Night, dataset 3. "Only the experimental night was analyzed", but the Sleep Cassette study has two
#    nights per subject and no such label, and Table S15 leaves out the night digit. Readings (a) the second
#    night, (b) the first. (a) is best supported. Dataset 1 calls the first night adaptation, and the
#    archive's description says the first night of subject 52 (used) and the second of subject 13 (the only
#    one of 00 to 19 not used) were lost. Under (b), SC452 has only its second night.
# O2 End of the night, dataset 3. Not defined. Readings (a) the last sleep epoch of the main sleep period
#    after lights off, later naps left out, (b) the end of the recording's scoring. The Methods' reason (to
#    exclude naps) supports (a).
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 1 2 3 4; do curl -sL -m 90 -o f$i.png -w "%{http_code} %{size_download}\n" "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0255894.g00$i"; done; file f?.png
curl -sL -m 60 -o a.pdf -w "%{http_code} %{size_download} %{url_effective}\n" https://arxiv.org/pdf/1810.04269
python3 -c "import fitz" 2>&1; which pdftotext
for u in https://physionet.org/content/nsr2db/1.0.0/ https://physionet.org/content/nsrdb/1.0.0/; do curl -sL -m 60 $u -o n.html; python3 -I x.py n.html | grep -i -E "subjects|aged|sampl" | head -8|cut -c1-700; done
grep -n -i "supplementary-material\|github\|osf.io\|zenodo\|figshare" 9a1550.html | cut -c1-300; grep -o -i 'journal.pone.0255894.s0[0-9]*' 979ce8.html | sort -u
```

Result: the fetched text is not kept.

**Agent**

The text is complete and the paper has no supplement or linked code. Next I'm reading its four figures, plus the authors' arXiv preprint for method details the paper leaves out.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/f1.png"
}
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Bash**

```bash
cd $TMPDIR; pwd; pip install -q --target pk pymupdf 2>&1 | tail -2; PYTHONPATH=$TMPDIR/pk python3 -c "
import fitz
d=fitz.open('a.pdf');print(len(d));print(chr(12).join(p.get_text(sort=True) for p in d))" > a.txt; wc a.txt; cat a.txt | cut -c1-400 | head -420
```

```
/tmp/claude-1001
/tmp/claude-1001/pk/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
  419  3723 29318 a.txt
15
    Scaling behavior in the heart rate variability characteristics with age

  Isabel M. Irurzun,1), Magdalena M. Defeo,2),L. Garavaglia1),J. Thomas Mailland1), E. E. Mola3)

  (1) CCT La Plata- CONICET. Instituto de Investigaciones Fisicoqu´ımicas Te´oricas y Aplicadas
               (INIFTA), Facultad de Ciencias Exactas, Universidad Nacional de La Plata.
                                            La Plata, Repu´blica Argentina.
                    (2) Hospital Interzonal General de Agudos ”Prof. Dr. RodolfoRossi”
                                            La Plata, Repu´blica Argentina.
                    (*) Corresponding author: i [removed: an e-mail address] (3) In memory

                                                           Abstract
          In this work we study the characteristics of the heart rate variability (HRV) as a function of age and
      gender. The analyzed data include previous results reported in the literature. The data obtained in this
      work expand the range of age studied until now revealing new behaviors not reported before. We analyze
[... 417 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd /tmp/claude-1001; PYTHONPATH=pk python3 -W ignore -c "
import fitz
d=fitz.open('a.pdf')
for n in (7,): d[n].get_pixmap(dpi=110).save(f'p{n}.png')"
```

```
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p7.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  cat > claims/garavaglia-2021.yaml <<'E'
# Claims for Garavaglia, Gulich, Defeo, Thomas Mailland & Irurzun (2021), PLOS ONE 16(10),
# doi:10.1371/journal.pone.0255894, on PHYSIONET:rr-interval-healthy-subjects.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by PubMed Central (PMC8500436, JATS), full text with
# Introduction, Procedure (the Methods), Results, legends, Tables 1 to 9 and Discussion. The paper has no
# supplement. The stored text has an empty reference list and no Data Availability statement; both were
# read from the article page at journals.plos.org, and Figures 1 to 4 were read there as images. The
# authors' earlier preprint (arXiv:1810.04269v1, 2018) was read for method details only; no quote or
# expected value comes from it.
#
# Code. The paper links no analysis code. For beta it refers to reference 47 (Andres et al. 2006, Appl Phys
# Lett 89:144111) and for its quality criteria to references 47 and 48 (a book). Neither was read.
#
# Data the paper used.
# - Volunteers. 154 healthy people aged 1 month to 55 years, 24-h Holter recordings, RR intervals with an
#   error of about 8 ms. By age (Table 2) 16 up to 0.17 y, 28 to 0.42, 17 to 0.67, 12 to 1, 14 to 2, 14 to 4,
#   13 to 7, 17 to 12, 15 to 30 and 8 to 55. So 131 are aged 12 or less and 23 are older. These are the data
#   the archive's description says it holds. It gives 147 people (72 male, 67 female, 8 of unknown sex; these
#   add up to 147), RR intervals in ms, artifacts cut out and the remaining segments joined, the few nonsinus
#   beats kept, no series with more than 8% artifacts or an artifact longer than 20 s.
# - 41 series from two PhysioNet databases (Procedure; Table 3, ages 20 to 74, 14 up to 40 y, 5 to 60, 22
#   to 74). The paper says 13 from reference 55 (Normal Sinus Rhythm RR Interval Database, nsr2db,
#   10.13026/C2S881) and 28 from reference 56 (MIT-BIH Normal Sinus Rhythm Database, nsrdb,
#   10.13026/C2NK5R). With the volunteers these are the 195 series newly analysed, the filled symbols of
#   Figures 1 to 4. Every one of the 195 aged under 20 is a volunteer.
# - Values extracted from other studies. Reference 2 (Bobkowski 2017, 100 children and adolescents),
#   reference 33 (Umetani 1998, 260 people aged 10 to 99), reference 34 (Pikkujamsa 1999, thesis) and
#   reference 35 (Shiogai 2010). The paper does not say how the values were extracted and does not list
#   them, nor does it say that they are deposited anywhere.
#
# What `data` means here. A fit that pools the literature values is with_inputs. A finding about the newly
# analysed series is on the dataset when the volunteers cover the ages it concerns; adding the 41
# PhysioNet series is then a variant. Fits of rMSSD and pNN50 below 12 years are on the dataset, because
# Figure 1C and 1D show no literature value below about 10 years, and only a few (reference 33) from 10 to 12.
# For every with_inputs claim the same analysis on the volunteers alone is shown as a variant. It does not
# decide the claim.
#
# Methods, cited in the criteria.
# M1 Time-domain indices (Procedure, linear indices paragraph). <RR> is the mean RR interval; SDRR the
#    standard deviation of the RR intervals; rMSSD the square root of the mean squared difference of
#    successive intervals; pNN50 the share of intervals that differ by more than 50 ms from the previous one.
#    Complete series, no detrending. In ms, and pNN50 as a fraction (axis of Figure 1D, prefactor of Eq 6).
# M2 Power laws (Procedure, "In Results the relationships ..."). Least-squares line through log10(index)
#    against log10(age in years), age continuous; R is the correlation coefficient and p that of Student's t
#    (Table 7 note). Base 10 is inferred from Tables 7 and 8 (sd 0.1 and MSE 0.01 for SDRR).
#    The base changes only sd and the sums of squares. Separate, unconnected lines below and above 12 years.
# M3 Gender (Procedure, same paragraph; Results, Time-domain indices). ANCOVA, with the p-value of the
#    covariate (gender). People of unknown sex are left out.
# M4 DFA (Procedure, steps 1 to 5). Profile of the mean-subtracted series; floor(N/s) non-overlapping
#    windows from the start; polynomial of degree m in each window; F(s) is the root of the mean of the
#    window variances; alpha is the slope of log F against log s. alpha0 for s from 5 to 10, alpha1 from 10 to
#    50, alpha2 from 50 to 200 beats. m = 1 (Results, Scale factors, paragraph 2).
# M5 Beta (Procedure, Eq 1 paragraph). Zero-mean series, successive segments of 4096 points, FFT power
#    spectrum of each, spectra averaged, no detrending; beta is minus the slope of log S(f) against log f
#    over the range in O5.
#
# Open details. The paper does not fix these; the readings are run as docs/protocol.md says.
# O1 Age exactly 12. The equations give x < 12 and x > 12. Readings (a) 12 belongs to the lower group (Table 2
#    has the bin 7 < x <= 12), (b) people aged exactly 12 are left out, as the equations are written.
# O2 Sample of each fit. Table 7 has N = 177 for SDRR, 116 for rMSSD and 129 for pNN50 below 12 years, though
#    the volunteers alone are 131, and no exclusion is described. The reading is every series available. A
#    pNN50 of 0 has no logarithm and is left out of the pNN50 fits.
# O3 Significance level. None is stated (the reported p are below 1e-3 or 1e-4). 0.05, two-sided, is the
#    standard choice.
# O4 ANCOVA model. Not written out. Readings (a) log10(index) on log10(age) and gender with a common slope,
#    gender effect; (b) the same with the age by gender product, gender effect tested jointly with the product, since
#    Table 9 gives each gender its own slope. A claim of absence is judged on (a), the usual ANCOVA, and (b) is
#    shown as a variant.
# O5 Frequency range for beta. "The optimal range for each participant (roughly in the range 2 x 10-4 - 5 x
#    10-2 Hz)", with no rule for the optimum. Eq 1's text gives frequency in 1/beat, the range is in Hz.
#    Readings (a) 2e-4 to 5e-2 per beat for all (the lowest frequency of a 4096-beat segment is 2.4e-4 per
#    beat, which fits this unit), (b) 2e-4 to 5e-2 Hz, turned into 1/beat with the participant's mean RR,
#    (c) the upper limit chosen per participant, from 1e-2 to 1e-1 per beat, as the one with the
#    highest R of the log-log line. (c) is this file's rendering of "optimal", after the way the paper chose its
#    12-year threshold (best linear fits); the limits of the search are this file's. (a) is best supported.
# O6 Spectrum details. No taper is mentioned, so none is used; a last incomplete segment is dropped; the line is
#    fitted to all FFT bins in the range with equal weight. The logarithmic binning the Procedure describes is
#    that of reference 34 and is shown as a variant.
# O7 DFA scales. The values of s in each range are not listed. Every integer s is the standard choice; about
#    20 log-spaced values for alpha1 and alpha2 are a variant.
# O8 Locating a minimum. The paper proposes no function for alpha or beta against age and names no test. Two
#    readings. (a) Two joined lines in log10(age) with a free vertex, after its own approximation of these curves
#    by line segments (Procedure, last paragraph; Figures 2 and 3C). (b) A quadratic in log10(age), the other
#    form the paper fitted (Table 8). "Around one year" is taken as 0.5 to 2 years, a factor of two
#    either side; the drawn segments turn at about 0.6 y (Figure 2) and 0.8 y (Figure 3C). This range is a rule of
#    this file.
# O9 Which PhysioNet series. The 41 recordings are not listed, only that they passed the quality criteria of
#    references 47 and 48. Readings (a) the recordings of both databases that pass the archive's statement of
#    those criteria (at most 8% artifacts, none longer than 20 s), (b) all recordings of both. (a) is best supported.
#
# Tolerances. The paper gives an error for each fitted parameter. The tolerance is that error or 10% of the
# value, whichever is larger. The errors are standard errors of fits to a pool whose members are not
# listed, and some prefactor errors are smaller than sd and N of Table 7 allow (rMSSD below 12, 0.17/sqrt(116) in
# log10 is about 4%, against the printed 0.2 of 18.6, or 1%), so they are too narrow to judge a repeat by.
# Partial grades are rules of this file.
#
# Inconsistencies in the paper, for the author's findings.
# - 28 series are said to come from reference 56, which has 18 recordings (its PhysioNet page). The two
#   counts may be swapped (reference 55 has 54). The preprint has the same counts.
# - Table 9's note and the text after it name references 33 and 35 as the added data for the fits above 12 years; Figure 1 and
#   Table 7 name references 2, 33 and 34. Table 9's N (271 for SDRR) is well below Table 7's (435).
# - Figure 1C and 1D show no value from references 2 or 34, though Table 7's note says the fits include them.
# - Table 7 gives the same residual sd for SDRR below and above 12 (0.1), while the Discussion says that
#   individual variation increases above 12, citing the lower R.
# - Table 8, pNN50 on linear scales, has a mean square of the model (56) above the total sum of squares (46).
# - Table 5 describes people aged about 50, yet Figures 1 to 3 show values from reference 34 from about 1 year.
schema_version: 2
paper: doi:10.1371/journal.pone.0255894
claims:
- id: fig1a-rr-monotonic
  statement: In the newly analysed series, which start at 1 month of age, the mean RR interval rises
    monotonically with age.
  source: Results, Time-domain indices, paragraph 2; Figure 1A, filled circles
  quote: Our data cover a wider age range, revealing novel tendencies. While < RR > exhibits a monotonic
    behaviour
  data: dataset
  criterion: Volunteers only. <RR> as in M1 and lines as in M2, fitted below and above 12 years (O1). The
    paper names no test of monotonicity. Reproduced when the slope is positive on both sides of 12 years
    and significant (p < 0.05, O3) below 12. Partially reproduced when it is positive and significant below 12
    but not positive above. Not reproduced otherwise. The slope above 12 rests on about 23 people, so its p
    is reported and does not decide. The single line over all volunteers is reported beside Eq 3.
- id: fig1bcd-change-at-12
  statement: In the newly analysed series SDRR, rMSSD and pNN50 change abruptly at about 12 years of age,
    from rising with age to falling with age.
  source: Results, Time-domain indices, paragraph 2; Figure 1B to 1D, filled circles; Eqs 4 to 6
  quote: Our data cover a wider age range, revealing novel tendencies. While < RR > exhibits a monotonic
    behaviour, SD RR , rMSSD RR , and pNN 50 show an abrupt change at about the age of 12 years
  data: dataset
  criterion: Volunteers only. Indices as in M1, lines as in M2 below and above 12 years (O1). An index shows
    the change when its slope is positive below 12 and negative above 12, both with p < 0.05 (O3).
    Reproduced when all three do. Partially reproduced when all three have the two signs but a slope is
    not significant, or when one or two of the three show the change. Not reproduced otherwise. The volunteers above
    12 are about 23 and none is older than 55, which is reported with the result. The fits with the 41
    PhysioNet series added (O9) are a variant.
- id: eq3-rr-power-law
  statement: The mean RR interval follows one power law of age from 1 month to 99 years, <RR> = 505 x^0.122
    (ms, x in years), an exponent of about 1/8.
  source: Results, Time-domain indices, Eq 3; Table 7; Figure 1A
  quote: "< R R > = ( 505 ± 5 ) x ( 0 . 122 ± 0 . 004 )"
  statistics:
  - test: linear regression of log-transformed values, Student's t
    statistic: R = 0.92
    p: 0.0001
    p_relation: "<"
    n: 560 values, literature values included
  data: with_inputs
  expected:
  - quantity: prefactor of <RR>
    value: 505
    tolerance: 50.5
    unit: ms
  - quantity: exponent of <RR>
    value: 0.122
    tolerance: 0.0122
  criterion: The 195 newly analysed series (O9) pooled with the values from references 2, 33 and 34 (Table 7
    note), index as in M1, one line over all ages as in M2. Reproduced when the slope has p < 1e-4, as in
    Table 7, and both values are within tolerance. Partially reproduced when the slope is positive with
    p < 0.05 and a value is outside.
- id: rr-law-unchanged-through-life
  statement: The scaling of the mean RR interval with age does not change through life, while those of SDRR, rMSSD and
    pNN50 change at 12 years.
  source: Discussion and conclusions, (i) second paragraph and (ii) second paragraph
  quote: We note that the scale law of < RR > does not change, while those of the other measures do
  data: with_inputs
  criterion: Pool of eq3-rr-power-law for <RR>, and that of Eqs 4 to 6 for the others. The paper reports no
    test of a change, so the method is open. The reading is, for each index, an F test at p < 0.05 (O3) of
    separate lines below and above 12 years (M2, O1) against one line. Reproduced when the
    slope of <RR> is positive on both sides and separate lines do not fit <RR> better, and they do fit each
    of the other three better. Partially reproduced when they also fit <RR> better but its slope stays
    positive on both sides while the others change sign. The size of the change in the exponent of <RR> is reported.
- id: rr-gender-independent
  statement: The dependence of the mean RR interval on age is the same in males and females.
  source: Discussion and conclusions, (i) first paragraph
  quote: (i)< RR > follows a scaling relationship with age, which is independent of gender.
  data: with_inputs
  criterion: A claim of absence. The Procedure names ANCOVA for the influence of gender (M3), but no result is
    given for <RR>, nor the data used; the Procedure says the analyses of the linear indices included
    data from other studies, so the pool of eq3-rr-power-law is used, for people of known gender, over all ages.
    Reproduced when the gender effect of the common-slope ANCOVA (O4 a) has p >= 0.05 (O3), not
    reproduced when p < 0.05. The size of the effect, as a percentage of <RR>, is reported.
- id: eq4-sdrr-below-12
  statement: Below 12 years SDRR rises with age as a power law, 80 x^0.26 (ms, x in years).
  source: Results, Time-domain indices, Eq 4; Table 7; Figure 1B
  quote: "S D R R = { ( 80 ± 1 ) x ( 0 . 26 ± 0 . 01 ) x < 12"
  statistics:
  - test: linear regression of log-transformed values, Student's t
    statistic: R = 0.86
    p: 0.0001
    p_relation: "<"
    n: 177 values, literature values included
  data: with_inputs
  expected:
  - quantity: prefactor of SDRR below 12 years
    value: 80
    tolerance: 8
    unit: ms
  - quantity: exponent of SDRR below 12 years
    value: 0.26
    tolerance: 0.026
  criterion: Newly analysed series under 12 years (volunteers only) pooled with the values from references 2 and
    34 (Figure 1B; reference 33 starts at 10 years). M1, M2, O1, O2. Reproduced when the slope has p < 1e-4
    and both values are within tolerance. Partially reproduced when the slope is positive with p < 0.05
    and a value is outside.
- id: eq4-sdrr-above-12
  statement: Above 12 years SDRR falls with age as a power law, 290 x^-0.20 (ms, x in years).
  source: Results, Time-domain indices, Eq 4; Table 7; Figure 1B
  quote: "S D R R = { ... ( 290 ± 20 ) x ( - 0 . 20 ± 0 . 02 ) x > 12"
  statistics:
  - test: linear regression of log-transformed values, Student's t
    statistic: R = -0.40
    p: 0.0001
    p_relation: "<"
    n: 435 values, literature values included
  data: with_inputs
  expected:
  - quantity: prefactor of SDRR above 12 years
    value: 290
    tolerance: 29
    unit: ms
  - quantity: exponent of SDRR above 12 years
    value: -0.20
    tolerance: 0.02
  criterion: Newly analysed series over 12 years (O9) pooled with the values from references 2, 33 and 34
    (Table 7 note). M1, M2, O1. Reproduced when the slope has p < 1e-4 and both values are within tolerance.
    Partially reproduced when the slope is negative with p < 0.05 and a value is outside.
- id: eq5-rmssd-below-12
  statement: Below 12 years rMSSD rises with age as a power law, 18.6 x^0.34 (ms, x in years).
  source: Results, Time-domain indices, Eq 5; Table 7; Figure 1C
  quote: "r M S S D R R = { ( 18 , 6 ± 0 . 2 ) x ( 0 . 34 ± 0 . 02 ) x < 12"
  statistics:
  - test: linear regression of log-transformed values, Student's t
    statistic: R = 0.81
    p: 0.0001
    p_relation: "<"
    n: 116 values
  data: dataset
  expected:
  - quantity: prefactor of rMSSD below 12 years
    value: 18.6
    tolerance: 1.86
    unit: ms
  - quantity: exponent of rMSSD below 12 years
    value: 0.34
    tolerance: 0.034
  criterion: Volunteers under 12 years. Figure 1C shows no literature value below about 10 years; the few of
    reference 33 from 10 to 12 are left out. M1, M2, O1, O2. Reproduced when the slope has p < 1e-4 and
    both values are within tolerance. Partially reproduced when the slope is positive with p < 0.05 and a value is outside.
- id: eq5-rmssd-above-12
  statement: Above 12 years rMSSD falls with age as a power law, 166 x^-0.46 (ms, x in years).
  source: Results, Time-domain indices, Eq 5; Table 7; Figure 1C
  quote: "r M S S D R R = { ... ( 166 ± 11 ) x ( - 0 . 46 ± 0 . 04 ) x > 12"
  statistics:
  - test: linear regression of log-transformed values, Student's t
    statistic: R = -0.54
    p: 0.0001
    p_relation: "<"
    n: 268 values, literature values included
  data: with_inputs
  expected:
  - quantity: prefactor of rMSSD above 12 years
    value: 166
    tolerance: 16.6
    unit: ms
  - quantity: exponent of rMSSD above 12 years
    value: -0.46
    tolerance: 0.046
  criterion: Newly analysed series over 12 years (O9) pooled with the literature values. Table 7's note names
    references 2, 33 and 34; Figure 1C shows only reference 33, which is the reading used, with the others
    added as a variant if they report the index. M1, M2, O1. Reproduced when the slope has p < 1e-4 and both
    values are within tolerance. Partially reproduced when the slope is negative with p < 0.05 and a value is outside.
- id: eq6-pnn50-below-12
  statement: Below 12 years pNN50 rises with age as a power law, 0.037 x^0.78 (as a fraction, x in years).
  source: Results, Time-domain indices, Eq 6; Table 7; Figure 1D
  quote: "p N N 50 = { ( 0 . 037 ± 0 . 001 ) x ( 0 . 78 ± 0 . 07 ) x < 12"
  statistics:
  - test: linear regression of log-transformed values, Student's t
    statistic: R = 0.82
    p: 0.0001
    p_relation: "<"
    n: 129 values
  data: dataset
  expected:
  - quantity: prefactor of pNN50 below 12 years, as a fraction
    value: 0.037
    tolerance: 0.0037
  - quantity: exponent of pNN50 below 12 years
    value: 0.78
    tolerance: 0.078
  criterion: Volunteers under 12 years. Figure 1D shows no literature value below about 10 years; the few of
    reference 33 from 10 to 12 are left out. M1, M2, O1, O2. Reproduced when the slope has p < 1e-4 and
    both values are within tolerance. Partially reproduced when the slope is positive with p < 0.05 and a value is outside.
- id: eq6-pnn50-above-12
  statement: Above 12 years pNN50 falls with age as a power law, 5 x^-1.1 (as a fraction, x in years).
  source: Results, Time-domain indices, Eq 6; Table 7; Figure 1D
  quote: "p N N 50 = { ... ( 5 ± 1 ) x ( - 1 . 1 ± 0 . 1 ) x > 12"
  statistics:
  - test: linear regression of log-transformed values, Student's t
    statistic: R = -0.56
    p: 0.0001
    p_relation: "<"
    n: 257 values, literature values included
  data: with_inputs
  expected:
  - quantity: prefactor of pNN50 above 12 years, as a fraction
    value: 5
    tolerance: 1
  - quantity: exponent of pNN50 above 12 years
    value: -1.1
    tolerance: 0.11
  criterion: Newly analysed series over 12 years (O9) pooled with the literature values. Table 7's note names
    references 2, 33 and 34; Figure 1D shows only reference 33, which is the reading used, with the others
    added as a variant if they report the index. M1, M2, O1, O2. Reproduced when the slope has p < 1e-4 and both
    values are within tolerance. Partially reproduced when the slope is negative with p < 0.05 and a value is outside.
- id: sdrr-threshold-12
  statement: Of the ages tried as the cut between two linear fits of SDRR (log-log), 12 years gives the best fits
    on both sides.
  source: Results, Time-domain indices, paragraph after Table 7
  quote: The threshold x = 12 was determined for SD RR ... We made linear fits by changing the cut-off value,
    and x = 12 was chosen because the linear fits on both sides were the best.
  data: with_inputs
  expected:
    quantity: cut-off age for SDRR
    value: 12
    tolerance: 1.2
    unit: years
  criterion: Pool of the two Eq 4 claims, M1 and M2, with the cut moved in steps of 1 year from 5 to 30
    years. The paper gives neither the cut-offs tried nor the measure of the best fit. Readings (a) the
    smallest summed squared error of the two lines, (b) the largest mean of the two absolute R values
    (Table 7 reports R). Reproduced when the best cut is within tolerance of 12. The range and step are choices of this file.
- id: table8-two-laws-beat-quadratic
  statement: For SDRR, rMSSD and pNN50, two power laws meeting at 12 years describe the data better than a
    quadratic fit over all ages.
  source: Results, Time-domain indices, paragraph before Table 8; Table 8
  quote: Quadratic fits over the complete data set have been tested, but they were statistically less reliable
    than those presented in this work.
  data: with_inputs
  criterion: Pools and lines of the Eq 4 to 6 claims (M1, M2, O1), against one quadratic in log10(age) of
    log10(index) over the same values. The paper does not name the figure of merit; Table 8 gives SSE and MSE
    (log-log, two laws against quadratic, summed SSE 7.6 against 8.5 for SDRR, 9.8 against 11.7 for rMSSD,
    60.0 against 63.4 for pNN50). Readings (a) the summed SSE of the two lines against that of the quadratic,
    (b) the pooled MSE, SSE over residual degrees of freedom, which allows for the extra
    parameter. Reproduced when the two laws have the lower value for all three indices, partially reproduced for one
    or two. The quadratic on linear scales has other units and is only reported.
- id: weaker-fits-above-12
  statement: Individual variation in SDRR, rMSSD and pNN50 is larger above 12 years than below, seen as lower
    correlation with age, and this holds within each of the studies pooled.
  source: Discussion and conclusions, (ii) third paragraph; Table 7
  quote: An increase in individual variation is also observed above 12 years of age ... this large individual
    variation, which is manifested in low R values, cannot be attributed to the differences between the studies
    used in this work because they were also observed in each of these studies
  data: with_inputs
  criterion: The paper's measure is R (Table 7, 0.86 below against -0.40 above for SDRR, 0.81 against -0.54 for
    rMSSD, 0.82 against -0.56 for pNN50). Fits of the Eq 4 to 6 claims. Reproduced when the absolute R is lower above 12
    than below for all three indices in the pool, and in the newly analysed series taken alone. Partially reproduced when it holds in the pool only, or for one or two
    indices. The residual sd on each side is reported, since Table 7 gives no increase in it for SDRR and small
    changes for the others.
- id: gender-independent-below-12
  statement: Below 12 years the time-domain indices SDRR, rMSSD and pNN50 do not depend on gender.
  source: Discussion and conclusions, (ii) fourth paragraph; Results, Time-domain indices, paragraph before Table 9
  quote: Below the age of 12, results are gender-independent
  data: dataset
  criterion: A claim of absence. The paper names ANCOVA (M3) and gives no p below 12 years. Volunteers under 12 of
    known sex; Figure 1C and 1D show almost no other data at these ages, and for SDRR the pool with
    references 2 and 34 is a variant. For each index, the gender effect of the common-slope ANCOVA (O4 a).
    Reproduced when none of the three has p < 0.05 (O3), without correction as the paper mentions none.
    Partially reproduced when one does. Not reproduced when two or three do. The size of each effect
    is reported.
- id: table9-gender-sdrr-above-12
  statement: Above 12 years the power law of SDRR differs between males, 398 x^-0.28, and females, 229 x^-0.17.
  source: Table 9; Results, Time-domain indices, paragraph before Table 9
  quote: We find slight differences by gender only for ages over 12. Table 9 summarizes the power-law parameters
    for each case.
  statistics:
  - about: gender as covariate
    test: ANCOVA
    p: 0.001
    p_relation: "<"
  - about: fit for males
    test: linear regression of log-transformed values, Student's t
    statistic: R = -0.55
    p: 0.0001
    p_relation: "<"
    n: 123 males
  - about: fit for females
    test: linear regression of log-transformed values, Student's t
    statistic: R = -0.36
    p: 0.0001
    p_relation: "<"
    n: 148 females
  data: with_inputs
  expected:
  - quantity: prefactor, males
    value: 398
    tolerance: 39.8
    unit: ms
  - quantity: exponent, males
    value: -0.28
    tolerance: 0.04
  - quantity: prefactor, females
    value: 229
    tolerance: 22.9
    unit: ms
  - quantity: exponent, females
    value: -0.17
    tolerance: 0.04
  criterion: &gender
    Newly analysed series over 12 years of known gender (O9) pooled with the literature values. Table 9's
    note names references 33 and 35, Figure 1 names 2, 33 and 34. Readings (a) 33 and 35, (b) 33 alone, the only source
    the paper says holds both genders over the whole age range. Lines per gender as in M2, ANCOVA as in M3, both models of O4.
    Reproduced when the gender effect has p < 0.05 (O3) and the four values are within tolerance. Partially
    reproduced when the gender effect holds and a value is outside. Not reproduced when it does not hold.
- id: table9-gender-rmssd-above-12
  statement: Above 12 years the power law of rMSSD differs between males, 200 x^-0.54, and females, 160 x^-0.45.
  source: Table 9; Results, Time-domain indices, paragraph before Table 9
  quote: We find slight differences by gender only for ages over 12. Table 9 summarizes the power-law parameters
    for each case.
  statistics:
  - about: gender as covariate
    test: ANCOVA
    p: 0.001
    p_relation: "<"
  - about: fit for males
    test: linear regression of log-transformed values, Student's t
    statistic: R = -0.57
    p: 0.0001
    p_relation: "<"
    n: 125 males
  - about: fit for females
    test: linear regression of log-transformed values, Student's t
    statistic: R = -0.51
    p: 0.0001
    p_relation: "<"
    n: 143 females
  data: with_inputs
  expected:
  - quantity: prefactor, males
    value: 200
    tolerance: 20
    unit: ms
  - quantity: exponent, males
    value: -0.54
    tolerance: 0.07
  - quantity: prefactor, females
    value: 160
    tolerance: 20
    unit: ms
  - quantity: exponent, females
    value: -0.45
    tolerance: 0.06
  criterion: *gender
- id: table9-gender-pnn50-above-12
  statement: Above 12 years the power law of pNN50 differs between males, 12 x^-1.4, and females, 1.7 x^-0.8 (as
    fractions).
  source: Table 9; Results, Time-domain indices, paragraph before Table 9
  quote: We find slight differences by gender only for ages over 12. Table 9 summarizes the power-law parameters
    for each case.
  statistics:
  - about: gender as covariate
    test: ANCOVA
    p: 0.0001
    p_relation: "<"
  - about: fit for males
    test: linear regression of log-transformed values, Student's t
    statistic: R = -0.63
    p: 0.0001
    p_relation: "<"
    n: 124 males
  - about: fit for females
    test: linear regression of log-transformed values, Student's t
    statistic: R = -0.43
    p: 0.0001
    p_relation: "<"
    n: 133 females
  data: with_inputs
  expected:
  - quantity: prefactor, males, as a fraction
    value: 12
    tolerance: 2
  - quantity: exponent, males
    value: -1.4
    tolerance: 0.2
  - quantity: prefactor, females, as a fraction
    value: 1.7
    tolerance: 0.17
  - quantity: exponent, females
    value: -0.8
    tolerance: 0.1
  criterion: *gender
- id: fig1-agreement-with-literature
  statement: The time-domain indices of the newly analysed series agree well with those of the earlier studies.
  source: Results, Time-domain indices, paragraph 2; Figure 1
  quote: Data show good agreement among these indices, validating the general treatment of the measurements.
  data: with_inputs
  criterion: The paper shows this by overlaying the points and names no measure. The reading uses the 95%
    prediction intervals it draws in Figure 1, around the pooled fits of Eqs 3 to 6. Reproduced when, for each index, at least 90% of the newly
    analysed series and at least 90% of the values of each earlier study lie inside. Partially reproduced when this holds for some
    indices only. The 90% is a rule of this file.
- id: fig2-beta-minimum-near-one-year
  statement: The spectral exponent beta depends non-monotonically on age, falling from 1 month to a minimum at around one
    year and rising afterwards.
  source: Discussion and conclusions, (iii); Results, Scale factors, paragraph 1; Figure 2, filled circles
  quote: The scale factors α and β exhibit a non-monotonic relationship with age, increasing in the extremes of
    life and reaching a minimum at around one year of age.
  data: dataset
  criterion: &minimum
    Volunteers only, who cover 1 month to 55 years; adding the 41 PhysioNet series (O9) is a variant. The exponent
    as in M4 (alpha, O7) or M5 (beta, O5 and O6), against log10(age), with both readings of O8. Under O8 (a), reproduced when
    the vertex lies between 0.5 and 2 years and the slope is negative before it and positive after it, each
    with p < 0.05 (O3). Under O8 (b), reproduced when the squared term is positive with p < 0.05 and the
    vertex lies between 0.5 and 2 years. Partially reproduced when the curve has a minimum (signs as above) and only the
    significance of one side or the position of the vertex fails. Not reproduced otherwise. The medians in the age groups of Table 2 are reported.
- id: fig3b-alpha1-minimum-near-one-year
  statement: The DFA exponent alpha1 (10 to 50 beats) depends non-monotonically on age, with a minimum at around one
    year.
  source: Results, Scale factors, paragraph 3; Figure 3B, filled circles
  quote: the exponents exhibit a non-monotonous behaviour. The values of α 0 are widely dispersed, and their
    calculation is discussed below; α 1 and α 2 have a minimum value at around one year of age.
  data: dataset
  criterion: *minimum
- id: fig3c-alpha2-minimum-near-one-year
  statement: The DFA exponent alpha2 (50 to 200 beats) depends non-monotonically on age, with a minimum at around one
    year.
  source: Results, Scale factors, paragraph 3; Figure 3C, filled symbols
  quote: the exponents exhibit a non-monotonous behaviour. The values of α 0 are widely dispersed, and their
    calculation is discussed below; α 1 and α 2 have a minimum value at around one year of age.
  data: dataset
  criterion: *minimum
- id: fig23-rise-in-old-age
  statement: Beta, alpha1 and alpha2 increase towards the oldest ages.
  source: Results, Scale factors, paragraph 1; Discussion and conclusions, (iii); Figures 2, 3B and 3C
  quote: A novel non-monotonic behaviour is observed with an increase of β values in the extremes of life.
  data: with_inputs
  criterion: The volunteers end at 55 years, so this needs the PhysioNet series (O9). Newly analysed series aged 30 years or
    more, exponents as in M4 and M5 (O5 to O7), line against log10(age). The paper names no test and no starting age; 30 years
    is where its drawn segments begin to rise (Figures 2 and 3C, about 30 to 40 years) and 40 is a second
    reading. Reproduced when the slope is positive with p < 0.05 (O3) for all three exponents, partially
    reproduced for one or two. The fit with the values of reference 34 added is a variant.
- id: fig3a-alpha0-dispersed
  statement: The DFA exponent alpha0 (5 to 10 beats) is much more dispersed between people than alpha1 and alpha2.
  source: Results, Scale factors, paragraph 3; Discussion and conclusions, (iii); Figure 3A
  quote: The values of α 0 are widely dispersed
  data: dataset
  criterion: The paper names no measure of dispersion and compares by eye across the panels of Figure 3. Volunteers, exponents as in M4 (O7).
    Readings (a) the standard deviation over people, (b) the standard deviation of the residuals from a
    quadratic in log10(age), which removes the change with age. Reproduced when the value for alpha0 is larger than those
    for alpha1 and alpha2, partially reproduced when it is larger than one of them. The ratios are reported.
- id: alpha-beta-gender-independent
  statement: The low-frequency scale factors, beta and alpha2, do not depend on gender.
  source: Discussion and conclusions, (iii), and (ii) fourth paragraph
  quote: As they are calculated at low frequencies (long-range scale), hormonal effects are negligible, and results
    are gender-independent.
  data: dataset
  criterion: A claim of absence. No test is reported for these factors; the Procedure names ANCOVA for the influence of
    gender (M3). Volunteers of known sex, all ages, beta as in M5 (O5, O6) and alpha2 as in M4 (O7), not
    log-transformed (Figures 2 and 3 are linear-log), on log10(age) and gender with a common slope (O4 a). Reproduced when neither
    gender effect has p < 0.05 (O3), partially reproduced when one does, not reproduced when both do. For beta the outcome is taken under O5 (a), and (b) and (c)
    are shown. Variants are a quadratic age term, as the dependence is not monotonic, and the 41 PhysioNet series
    added (O9). The size of each effect is reported.
- id: fig23-agreement-with-pikkujamsa
  statement: The values of beta and of the alpha exponents agree reasonably with those of reference 34.
  source: Results, Scale factors, paragraphs 1 and 3; Figures 2 and 3
  quote: The agreement between the two data sets is reasonable, but our data cover a wider age range than that
    reported so far. ... Again the agreement between the two data sets is reasonable.
  data: with_inputs
  criterion: The paper shows this by overlaying the points and names no measure. The reading compares, for beta, alpha0 and alpha1, the
    newly analysed series (O9) and the values of reference 34 over the ages both cover, by the median in the
    age groups 1 to 12, 12 to 30, 30 to 55 and over 55 years. Reproduced when the two medians
    differ by no more than 20% in every group with at least 5 values from each, partially reproduced
    when they do in most groups. The groups and the 20% are rules of this file.
    Reference 34 used other frequency and scale ranges (Procedure, Eq 1 paragraph; Figure 3 legend).
- id: shiogai-more-dispersed-and-steeper
  statement: The exponents of reference 35 change with age in a similar way to alpha0 and alpha1 but are more
    dispersed and fall more rapidly with age, to values close to 0.5 in young adults.
  source: Results, Scale factors, paragraph 4
  quote: Though the general behaviour with age is similar, these data show more dispersion and decrease more rapidly
    with age, reaching values close to 0.5 for young adults.
  data: with_inputs
  criterion: No measure and no figure is given, and the values of reference 35 are not shown. The reading compares, over the
    ages that reference 35 covers, the newly analysed series (O9, exponents as in M4 and O7) with its values
    for the matching scale range, by the standard deviation of residuals and the slope of a line against log10(age), and takes the median
    of reference 35 at 18 to 30 years. Reproduced when reference 35 has the larger standard
    deviation and the more negative slope, and that median is within 10% of 0.5. Partially reproduced when one or two of the
    three hold.
- id: high-frequency-alpha-sensitive-to-m
  statement: The high-frequency exponents alpha0 and alpha1 are very sensitive to the degree m of the DFA detrending
    polynomial, and fall and spread more as m increases.
  source: Results, Scale factors, paragraph 4
  quote: This type of deviation was observed in our data with the increase of m . High frequency scale factors are
    very sensitive to the increase of m .
  data: dataset
  criterion: Volunteers, exponents as in M4 (O7), with m = 1 and m = 2; the Procedure limits m to these two because of
    artifacts at 3 and 4. The paper names no measure. The reading is, per person, the change of each exponent from m = 1 to m = 2.
    Reproduced when the median absolute change of alpha0 and that of alpha1 are both larger than that of alpha2.
    Partially reproduced when only one of them is. The direction of the change and the standard deviation over people
    at each m are reported against the deviation the paper describes (lower values, more dispersion).
- id: alpha2-correlates-best-with-beta
  statement: Of the three DFA exponents, alpha2 is the one that correlates best with beta.
  source: Results, Scale factors, paragraph 5; Discussion and conclusions, (iii)
  quote: Of the three scale factors, the one that correlates best with beta is α 2 .
  data: dataset
  criterion: Volunteers, exponents as in M4 (O7) and beta as in M5 (O5, O6). The measure is the correlation coefficient R over
    people, the one the paper reports elsewhere (Table 7 note); no values are given for this comparison.
    Reproduced when R with beta is positive and highest for alpha2, not reproduced otherwise. Adding the
    41 PhysioNet series (O9) is a variant.
- id: fig4-q-deviates-at-young-ages
  statement: The quotient q = beta/(2 alpha2 - 1) is close to 1, as the scaling relation requires, in people older than about 5 years, and
    deviates systematically from 1 at younger ages.
  source: Results, Scale factors, last paragraph; Discussion and conclusions, (iii); Figure 4
  quote: Although the relationship between α and β can be then verified reasonably well, at least for people older
    than 5, there is a systematic deviation at an earlier age because the scale ranges are age-dependent.
  data: dataset
  criterion: Volunteers, q from Eq 7 with alpha2 as in M4 (O7) and beta as in M5 (O5, O6), split at 5 years. The
    paper gives no test. The reading has two parts. (i) Older than 5, at least 90% of the values of q lie from 0.8 to 1.2, the band
    drawn in Figure 4 (which leaves only two people over 60 outside at these ages). (ii) Up to 5 years, the mean
    of q differs from 1 (one-sample t test, p < 0.05, O3), above 1 as in Figure 4, and the median absolute deviation of q from 1 is
    larger than in people older than 5. Reproduced when both parts hold, partially reproduced when one does. The 90% is a
    rule of this file. Adding the 41 PhysioNet series (O9) is a variant.
E
python tools/claims_check.py claims/garavaglia-2021.yaml paper/10.1371-journal.pone.0255894.txt
grep -n -i -w "rather" claims/garavaglia-2021.yaml; grep -n "—" claims/garavaglia-2021.yaml; grep -c "&\|\*" claims/garavaglia-2021.yaml
python - <<'E'
import yaml,collections
d=yaml.safe_load(open('claims/garavaglia-2021.yaml'))['claims']
print(len(d),sum('quote' in c for c in d),sum('statistics' in c for c in d),sum('criterion' in c for c in d),sum('expected' in c for c in d),collections.Counter(c['data'] for c in d))
E
grep -ln "criterion: \*\|criterion: &" claims/*.yaml | head; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/two power laws meeting at 12 years describe/two power laws split at 12 years describe/' claims/garavaglia-2021.yaml && python tools/claims_check.py claims/garavaglia-2021.yaml paper/10.1371-journal.pone.0255894.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/garavaglia-2021.yaml`, and it passes the quote checker with 0 problems. Nothing is committed.

## Text read
- **Paper:** the version of record (PMC8500436), including Methods, legends and Tables 1 to 9. It has no supplement and links no code.
- **From the PLOS page:** the stored text lacks the reference list and the Data Availability statement, so I read those there. I also read Figures 1 to 4 there as images.
- **Preprint:** I read the authors' arXiv:1810.04269 for method details only. No quote or expected value comes from it.
- **Dataset:** only its PhysioNet description. It has 147 people, against the 154 volunteers in the paper.

## Claims

| | Count |
|---|---|
| Claims | 30 |
| With quotes | 30 |
| With criteria | 30 |
| With statistics | 10 |
| With expected values | 11 |
| `dataset` | 13 |
| `with_inputs` | 17 |

- **`dataset` claims:** the trends in the volunteers' own series, the rMSSD and pNN50 fits below 12 years, and most of the α and β findings.
- **`with_inputs` claims:** these need values from other studies, two PhysioNet databases, or both. Volunteers-only results are shown as a variant and do not decide them.

## Open details and the readings named
- **Age exactly 12:** put in the lower group, or left out.
- **Gender ANCOVA:** common slope, or with an age by gender product. Claims of no difference use the common slope.
- **Frequency range for β:** "optimal for each participant", with no rule given. The readings are a fixed range per beat, the same range in Hz, or an upper limit chosen per person.
- **Locating the minimum near one year:** two joined lines, or a quadratic in log age.
- **The 41 PhysioNet series:** not listed. Either those passing the artifact criteria, or all recordings.
- **Cut at 12 years and two laws against a quadratic:** two measures of fit each.
- **Source of the gender data above 12:** references 33 and 35, or 33 alone.
- **Rise in old age:** starting at 30 or at 40 years.
- **Spread of α0:** raw, or after removing the age trend.
- **Standard choices:** significance at 0.05, no spectral taper, and every integer DFA scale.

Where the paper gives no measure or test, some thresholds are my own and are mostly labelled as rules of the file. Examples are 0.5 to 2 years for "around one year", and 90% of points inside a band. The second reader should look at these first.

Tolerances are the paper's error or 10%, whichever is larger. Some printed errors are too small for the reported spread and N.

## Missing from the paper
- The values taken from references 2, 33, 34 and 35, and how they were extracted. This may block many of the `with_inputs` claims.
- Which PhysioNet recordings were used, and why N differs between the fits.
- The β procedure and quality criteria, which are in references 47 and 48. I did not read either.
- Any test for the α and β findings, or for gender below 12 years.

## Inconsistencies in the paper
The file's opening comment lists six. The main ones:
- The paper takes 28 series from a database that holds 18 recordings, so the two counts may be swapped.
- Table 9 and Table 7 name different source studies.
- One Table 8 entry for pNN50 is impossible: the model mean square is larger than the total sum of squares.

## End of run

22 turns, 5 minutes, $1.72 at API prices, result: success.
