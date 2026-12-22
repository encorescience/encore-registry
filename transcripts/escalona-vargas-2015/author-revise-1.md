# escalona-vargas-2015 · author-revise-1 · run 47031747134

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/escalona-vargas-2015/verifier-1-report.md; ls entries/escalona-vargas-2015 questions; wc -l docs/protocol.md
```

```
Thu Dec  3 04:01:54 UTC 2026
**A. Outcomes** (11 claims in the claims file; the notebook tests all 11 and treats none as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| cohort | reproduced | Cells 5 and 23 match the 25 subject IDs to Table 1, and gestational age runs from 37w0d to 40w3d. Reading (b), fewer than 3 days, gives 15, the claimed value; reading (a) gives 16. The 36 recordings and 11 exclusions are not deposited and so are untestable, which the criterion accepts. |
| example-subject-202 | reproduced | The primary combination passes in cell 25: delays 1.09 to 15.0 s, distances 11.2 to 23.8 cm, Q1/Q3/Q4 share 0.52, crossed (a) and (b) both hold. 8 of 220 combinations match. The result is fragile: the share of 0.52 is barely over half; the primary passes only under the claim's own seed (cell 49), because under other seeds the shortest delay is 0.81 to 0.94 s; and it fails with the artefact channels kept (cell 25 variant, shortest distance 8.9 cm). Crossed (a) holds in all 220 combinations, so it follows from the geometry and does not discriminate. |
| fig4a-speed-range | reproduced | 8 of 220 combinations meet the criterion in cell 28, for example env/range/strength-abs/within15, which gives 1.28 to 8.64 cm/s. These are 4 distinct pipelines, all using envelope detection without the bootstrap. The primary gives 2.73 to 6.95 cm/s. Over all combinations the smallest subject average spans 0.70 to 3.85 and the largest 3.10 to 20.10, so one match out of many is weak evidence. |
| fig4b-median-speeds | partially_reproduced | At best 5 of 6 medians are within tolerance (hw/range/strength-sq/within20, no bootstrap, left-right (b); cell 31), and no combination gets all 6. The primary gets 3 of 6, with Q2-Q4 at 6.74 against 4.06. |
| fig4b-no-difference-within-orientation | reproduced | Under the primary combination with Tukey-Kramer, none of the three within-orientation comparisons is significant: largest \|z\| 1.65 against a critical 3.36 (cell 34). 212 of 220 
[... 260 more lines not kept]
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
ls attempts* records* 2>/dev/null | head; git show --stat HEAD | head -30; ls questions/escalona* 2>/dev/null
```

```
Exit code 2
attempts:
allen-2026-01.yaml
alonso-2020-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
armstrong-2026-01.yaml
asari-2009-01.yaml
asari-2009-02.yaml
commit 78d32c5211600c1b93a3b3a1038730870e904dbb
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Thu Dec 3 03:57:59 2026 +0000

    Agent run on escalona-vargas-2015: verifier-1 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/47028007426
    
    Account: verified
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/escalona-vargas-2015-01.yaml; ls executed/escalona-vargas-2015 2>/dev/null; ls transcripts/escalona-vargas-2015; cat entries/escalona-vargas-2015/entry.yaml
```

```
schema_version: 3
id: escalona-vargas-2015-01
datasets:
  - archive: physionet
    id: mmgdb
    version: 1.0.0
    doi: 10.13026/c2zw95
    relation: primary
paper: doi:10.1371/journal.pone.0140894
date: '2026-12-03'
entry: escalona-vargas-2015
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/escalona-vargas-2015/author-report.md; wc -l entries/escalona-vargas-2015/mmg.py; python -c "
import json;nb=json.load(open('entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'))
for i,c in enumerate(nb['cells']): print(i,c['cell_type'],c['metadata'].get('tags'),len(''.join(c['source'])), ''.join(c['source'])[:100].replace('\n',' | '))
"
```

```
I've done steps 1 to 6 of the Author section. The entry passes `entry.py all` (one run of 33 min, 0 errors), the attempt record validates, and the verifier's package is in `executed/escalona-vargas-2015/handover/`. I didn't verify my own work and didn't commit.

## 1. Outcomes

| Claim | Outcome | How many readings match |
|---|---|---|
| cohort | reproduced | 15 delivering within 3 days under reading (b); reading (a) gives 16 |
| example-subject-202 | reproduced, assumed | 8 of 220; the primary reading matches only if the artefact channels are left out, and only under the claim's own seed |
| fig4a-speed-range | reproduced, assumed | 8 of 220, all with the envelope detector |
| fig4b-median-speeds | partially reproduced | at best 5 of 6 medians within tolerance; 3 under the primary reading |
| fig4b-no-difference-within-orientation | reproduced, assumed | judged on the primary reading; 212 of 220 readings find no difference |
| fig4b-crossed-differ | reproduced, assumed | 56 of 220, 46 of them under left-right reading (b) |
| fig5-more-active-q3q4 | reproduced | 8 of 8 |
| fig6a-more-delay-q3q4 | reproduced, assumed | 46 of 110, envelope detector only |
| fig6b-delay-count-test | reproduced, assumed | 2 of 110, uncorrected LSD only |
| multidirectional-propagation | reproduced | 110 of 110 |
| high-speed-outliers | not reproduced | 0 |

The claims file's criteria count a claim as reproduced when one combination of readings matches. With 48 pipelines times the bootstrap, left-right and distance readings, several "reproduced" outcomes rest on a few combinations; each claim's notes give the count. No outcome changed across the five bootstrap seeds.

[... 102 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/escalona-vargas-2015/mmg.py"
}
```

```
1	"""Loading and measures for the uterine MMG recordings of PhysioNet mmgdb, version 1.0.0.
2	
3	Escalona-Vargas, Govindan, Furdea, Murphy, Lowery & Eswaran (2015), PLoS ONE 10(10):e0140894,
4	doi:10.1371/journal.pone.0140894.
5	
6	The project holds 25 WFDB records (`<id>_<GA>`), each 147 or 148 SARA channels at 32 Hz in pT,
7	already downsampled, band-pass and notch filtered, with movement segments cut out (the project's
8	Data Description), and a record `sensorpositions` with the x, y, z (cm) of 149 channels. Files
9	are streamed from https://physionet.org/files/mmgdb/1.0.0/ and checked against SHA256SUMS.txt;
10	nothing is written to disk.
11	
12	Where the parameters come from. "Paper" is the Methods, Recordings, paragraphs 1 to 3; ref 24 is
13	Furdea et al. 2011 (Conf Proc IEEE EMBC 6025-6028, PMC3428146); ref 26 is Furdea et al. 2009
14	(Physiol Meas 30:1051, PMC2965828); ref 27 is Govindan et al. 2008 (NeuroImage 43:521,
15	PMC2597186). The paper gives these three only by citation, and says it follows them.
16	
17	- 30 s non-overlapping windows; a window is active in a quadrant when more than 20% of its
18	  sensors show a contractile pattern; pair windows need this in both quadrants: paper, and the
19	  claims file's opening comment. A remainder shorter than 30 s at the end is dropped (ref 26,
20	  section 2).
[... 513 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/escalona-vargas-2015.yaml; ls paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "quadrant|lower|upper|fundus|symphysis|front view|Fig 1|leaning|sensor" 10.1371-journal.pone.0140894.txt | head -60
```

```
7:Characterizing the Propagation of Uterine Electrophysiological Signals Recorded with a Multi-Sensor Abdominal Array in Term Pregnancies
11:The objective of this study was to quantify the number of segments that have contractile activity and determine the propagation speed from uterine electrophysiological signals recorded over the abdomen. The uterine magnetomyographic (MMG) signals were recorded with a 151 channel SARA (SQUID Array for Reproductive Assessment) system from 36 pregnant women between 37 and 40 weeks of gestational age. The MMG signals were scored and segments were classified based on presence of uterine contractile burst activity. The sensor space was then split into four quadrants and in each quadrant signal strength at each sample was calculated using center-of-gravity (COG). To this end, the cross-correlation analysis of the COG was performed to calculate the delay between pairwise combinations of quadrants. The relationship in propagation across the quadrants was quantified and propagation speeds were calculated from the delays. MMG recordings were successfully processed from 25 subjects and the average values of propagation speeds ranged from 1.3–9.5 cm/s, which was within the physiological range. The propagation was observed between both vertical and horizontal quadrants confirming multidirectional propagation. After the multiple pairwise test (99% CI), significant differences in speeds can be observed between certain vertical or horizontal combinations and the crossed pair combinations. The number of segments containing contractile activity in any given quadrant pair with a detectable delay was significantly higher in the lower abdominal pairwise combination as compared to all others. The quadrant-based approach using MMG signals provided us with high spatial-temporal information of the uterine contractile activity and will help us in the future to optimize abdominal electromyographic (EMG) recordings that are practical in a clinical setting.
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && for f in figure1.png figure2.png; do curl -sS -o $f https://physionet.org/files/mmgdb/1.0.0/$f; done; ls -la $TMPDIR/*.png; curl -sS https://physionet.org/content/mmgdb/1.0.0/ | sed 's/<[^>]*>//g' | grep -v '^\s*$' | sed -n '1,200p' | grep -i -E -A3 "sensor|figure|orient|array|sara" | head -80
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figure1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figure2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sS -m 60 -o ref26.xml "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2965828/fullTextXML"; ls -la ref26.xml; head -c 300 ref26.xml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sS -m 60 -L -o ref26.html "https://pmc.ncbi.nlm.nih.gov/articles/PMC2965828/" -A "Mozilla/5.0"; ls -la ref26.html; python3 -c "
import re,html
t=open('ref26.html',errors='ignore').read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
open('ref26.txt','w').write(t)
for k in ['SNR','threshold','summ','sum of','all sensors','clusters above']:
  for m in re.finditer(k,t): print('...',t[max(0,m.start()-300):m.start()+300]); print()
" | head -120
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && head -c 1500 ref26.txt; echo; grep -rl "SNR" ~/.. 2>/dev/null | head -0; ls transcripts/ 2>/dev/null; grep -n -i "PMC2965828\|europepmc\|ncbi" transcripts/escalona-vargas-2015/author.md | head
```

```
Checking your browser - reCAPTCHA Checking your browser before accessing pmc.ncbi.nlm.nih.gov ... Click here if you are not automatically redirected after 5 seconds. 
465:cd $TMPDIR; curl -s -m 30 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4624716/fullTextXML" -o pmc.xml; ls -la pmc.xml; python - <<'E'
479:cd $TMPDIR; for d in 10.1088/0967-3334/30/10/006 10.1109/IEMBS.2011.6091489 10.1016/j.neuroimage.2008.07.054 10.1007/s10439-010-0231-z; do curl -s -m 30 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%22$d%22&format=json&resultType=lite" | python -c "import sys,json;r=json.load(sys.stdin)['resultList']['result'];print([(x.get('pmid'),x.get('pmcid'),x.get('title')[:60],x.get('isOpenAccess'),x.get('inEPMC')) for x in r])"; done
491:cd $TMPDIR; for p in PMC2965828 PMC3428146 PMC2597186; do curl -s -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/$p/fullTextXML" -o $p.xml; python - $p <<'E'
509:cd $TMPDIR; cat PMC2965828.txt; for p in PMC2965828 PMC3428146 PMC2597186; do curl -s -m 60 -L "https://pmc.ncbi.nlm.nih.gov/articles/$p/" -A "Mozilla/5.0" -o $p.html; ls -la $p.html; done
517:cd $TMPDIR; head -c 1500 PMC2965828.html | tail -c 800; echo; curl -s -m 60 "https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC2965828/unicode" | head -c 500; echo; curl -s -m 60 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2965828" | head -c 1000
525:cd $TMPDIR; for p in 2965828 3428146 2597186; do curl -s -m 60 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=$p" -o P$p.xml; python - P$p <<'E'
660: "content": "\"\"\"Loading and measures for the uterine MMG recordings of PhysioNet mmgdb, version 1.0.0.\n\nEscalona-Vargas, Govindan, Furdea, Murphy, Lowery & Eswaran (2015), PLoS ONE 10(10):e0140894,\ndoi:10.1371/journal.pone.0140894.\n\nThe project holds 25 WFDB records (`<id>_<GA>`), each 147 or 148 SARA channels at 32 Hz in pT,\nalready downsampled, band-pass and notch filtered, wit
[... 3 more lines not kept]
```

**Agent**

Fetching ref 26 through eutils, as the original author run did.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sS -m 60 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2965828" -o P26.xml; python3 - <<'E'
import re,html
t=open('P26.xml',errors='ignore').read()
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
open('ref26.txt','w').write(t); print(len(t))
i=t.find('Hilbert'); 
for k in ['SNR','summ','all sensors','clusters above','threshold']:
  for m in list(re.finditer(k,t))[:6]: print('['+k+']',t[max(0,m.start()-250):m.start()+250]); print()
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "
t=open('ref26.txt').read()
i=t.find('2. Methods'); i=t.find('Hilbert amplitude of the reconstructed',0)
j=t.find('2.1. Threshold fitting'); print(t[j-2500:j+4500])
k=t.find('3.1'); print('=====');print(t[k-200:k+2500])
"
```

```
of the trends (first, second, etc) up to which it can remain orthogonal. Because the MMG data are trend free, the inclusion of higher order terms is not necessary and the db2 approach is sufficient ( Hussain et al 2009 ). Usually, the variance of the wavelet coefficients is computed as an equivalent to the spectral power and is used to characterize the underlying dynamics. However, as higher decomposition levels are reached, fewer coefficients will be available and as a consequence the spectral power cannot be reliably computed. To overcome this impediment, we reconstruct the signal using the wavelet coefficient (at each level of decomposition) and compute the Hilbert transform of the reconstructed signals in each band. The reconstructed signal x(t) and its Hilbert transform h(t) can be represented as a complex analytic signal, x(t) + i · y(t) , where i = − 1 . In chosen 30 s inspection window, we compute the mean value of the amplitude of the analytic signal as an equivalent to the power of the signal. Let y j,s (k) represent the power of the signal from the sensor s at the j th level of decomposition, where k is the average of the inspection time window. In order to improve the signal level, in the next step we sum y j,s (k) from all the sensors and from all the frequency bands and obtain y(k) . To discriminate between the contraction and non-contraction periods, we partition y(k) using the AP algorithm. The inputs are the similarities s(i, q) = −∥ y i − y q ∥ 2 between data points y i and y q , set to negative squared error (Euclidean distance). Real-valued messages are exchanged between data points of y(k) until the optimal number of exemplars (equivalent to the cluster centroid in the K-means algorithm) and corresponding clusters emerge. One of the main advantages of the AP clustering algorithm is that the a priori specification of the number of clusters to be detected is not required ( Frey and Dueck 2007 ). In order to separate the clusters representing the c
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/escalona-vargas-2015 && python3 -c "
import json;nb=json.load(open('reproduce_escalona_vargas_2015.ipynb'))
for i in [1,19,20,21,60,63]:
  c=nb['cells'][i]; print('=== cell',i); print(''.join(c['source']))
  for o in c.get('outputs',[]):
    print('--- out:', ''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))[:3000])
"
```

```
=== cell 1
import time
import warnings
import zlib
import resource

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import wfdb

import mmg

warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)
from sklearn.exceptions import ConvergenceWarning
warnings.filterwarnings("ignore", category=ConvergenceWarning)
pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 400)
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python3 -c "
import json;nb=json.load(open('entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'))
for i in range(22,62):
  c=nb['cells'][i]; print('=== cell',i, c['cell_type']); print(''.join(c['source']))
"
```

```
=== cell 22 markdown
## cohort

> Of 36 recordings, 25 were processed (5 excluded for no detectable uterine burst activity, 6 for technical
> reasons); the 25 subjects were at 37 to 40 weeks of gestation, 15 of them delivering 3 days or fewer (as
> printed, "≤ 3 days") after the recording.
=== cell 23 code
ga_weeks = info.GA.str.extract(r"(\d+)w(\d)d").astype(int)
print("subjects in the dataset:", info.subject.nunique(), "; all in Table 1:", set(info.subject) == set(table1))
days = ga_weeks[0] * 7 + ga_weeks[1]
print("gestational age: %s to %s" % (info.GA[days.idxmin()], info.GA[days.idxmax()]))
d = info.days_to_delivery
print("delivering at most 3 days after (reading a):", int((d <= 3).sum()))
print("delivering fewer than 3 days after (reading b):", int((d < 3).sum()))
print("days to delivery:", sorted(d.tolist()))
=== cell 24 markdown
**Result: reproduced.** The dataset holds the 25 processed subjects of Table 1 (37w0d to 40w3d). From the
headers, 16 delivered at most 3 days after the recording (reading a) and 15 fewer than 3 days after (reading
b); reading (b) gives the paper's 15. The 11 excluded recordings are not deposited, as the claims file
expects.
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/escalona-vargas-2015 && python3 - <<'E'
import re
s=open('mmg.py').read()
old_start=s.index('def _corr_valid(')
old_end=s.index('def block_shuffle(')
new='''def _corr_valid(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """C between a (m, d) and every segment b[s:s+m] (s = 0..len(b)-m), both centred.

    The numerator is the trace of the product (ref 24, eq. 3) summed over the d coordinates; the
    segment means and norms of b come from cumulative sums, so C equals the centred
    tr(X'Y) / sqrt(tr(X'X) tr(Y'Y)) of each segment pair.
    """
    m = len(a)
    ac = a - a.mean(axis=0)
    num = sum(np.correlate(b[:, d], ac[:, d], mode="valid") for d in range(a.shape[1]))
    c1 = np.vstack([np.zeros((1, b.shape[1])), np.cumsum(b, axis=0)])
    c2 = np.vstack([np.zeros((1, b.shape[1])), np.cumsum(b * b, axis=0)])
    s1, s2 = c1[m:] - c1[:-m], c2[m:] - c2[:-m]
    var_b = np.clip((s2 - s1 ** 2 / m).sum(axis=1), 0, None)
    den = np.sqrt((ac ** 2).sum() * var_b)
    return np.divide(num, den, out=np.full(len(num), np.nan), where=den > 0)


def _corr_valid_batch(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """`_corr_valid` for a batch of surrogates: a (m, d) or (S, m, d), b (L, d) or (S, L, d);
    returns (S, L - m + 1). The numerator is computed by FFT (zero-padded to at least L samples,
    so that no product wraps around), which equals np.correlate to rounding error."""
    a = a[None] if a.ndim == 2 else a
    b = b[None] if b.ndim == 2 else b
    m, L = a.shape[1], b.shape[1]
    ac = a - a.mean(axis=1, keepdims=True)
    n = sp_fft.next_fast_len(L)
    spec = (sp_fft.rfft(b, n, axis=1) * np.conj(sp_fft.rfft(ac, n, axis=1))).sum(axis=2)
    num = sp_fft.irfft(spec, n, axis=1)[:, :L - m + 1]
    zero = np.zeros((b.shape[0], 1, b.shape[2]))
    c1 = np.concatenate([zero, np.cumsum(b, axis=1)], axis=1)
    c2 = np.concatenate([zero, np.cumsum(b * b, axis=1)], axis=1)
    s1, s2 = c1[:, m:] - c1[:, :-m], c2[:, m:] - c2[:, :-m]
    var_b = np.clip((s2 - s1 ** 2 / m).sum(axis=2), 0, None)
    den = np.sqrt((ac ** 2).sum(axis=(1, 2))[:, None] * var_b)
    return np.divide(num, den, out=np.full(num.shape, np.nan), where=den > 0)


def hdcc_within(a: np.ndarray, b: np.ndarray, lag: int) -> np.ndarray:
    """C(tau), tau = -lag..lag, inside one window (ref 24): segments of len(a) - lag samples,
    a[0:m] against b[tau:tau+m] for tau >= 0 and b[0:m] against a[-tau:-tau+m] for tau < 0.
    With b a batch of surrogates (S, n, d), returns (S, 2 lag + 1)."""
    if b.ndim == 3:
        m = len(a) - lag
        pos = _corr_valid_batch(a[:m], b)
        neg = _corr_valid_batch(b[:, :m], a)
        return np.concatenate([neg[:, :0:-1], pos], axis=1)
    m = len(a) - lag
    pos = _corr_valid(a[:m], b)
    neg = _corr_valid(b[:m], a)
    return np.concatenate([neg[:0:-1], pos])


def hdcc_extended(a_win: np.ndarray, b_ext: np.ndarray, offset: int, lag_lo: int, lag_hi: int):
    """C(tau) for the whole window of a against b shifted by tau, b_ext holding the samples
    around the window (b_ext[offset] is the window's first sample); tau = lag_lo..lag_hi.
    With b_ext a batch of surrogates (S, samples, d), returns (S, lag_hi - lag_lo + 1)."""
    if b_ext.ndim == 3:
        return _corr_valid_batch(a_win, b_ext[:, offset + lag_lo: offset + lag_hi + len(a_win)])
    return _corr_valid(a_win, b_ext[offset + lag_lo: offset + lag_hi + len(a_win)])


'''
s=s[:old_start]+new+s[old_end:]
s=s.replace("from scipy.signal import hilbert\n","from scipy import fft as sp_fft\nfrom scipy.signal import hilbert\n")
old='''                if rng is not None:
                    limit = -np.inf
                    for _ in range(N_SURROGATES):
                        if mode == "within":
                            cs = hdcc_within(a, block_shuffle(b, rng), lag)
                        else:
                            cs = hdcc_extended(a, block_shuffle(b_ext, rng), -lo, lo, hi)
                        limit = max(limit, np.nanmax(cs))
                    row.update(c_limit=limit, significant=bool(c[j] > limit))'''
new2='''                if rng is not None:
                    # The 50 surrogates are drawn in turn from rng and correlated as one batch.
                    if mode == "within":
                        cs = hdcc_within(a, np.stack([block_shuffle(b, rng) for _ in range(N_SURROGATES)]), lag)
                    else:
                        cs = hdcc_extended(a, np.stack([block_shuffle(b_ext, rng) for _ in range(N_SURROGATES)]),
                                           -lo, lo, hi)
                    limit = float(np.nanmax(cs))
                    row.update(c_limit=limit, significant=bool(c[j] > limit))'''
assert old in s
s=s.replace(old,new2)
open('mmg.py','w').write(s)
E
python -c "import sys" ; which python; python -c "import scipy, sklearn, pywt, wfdb; print('ok')"
```

```
Exit code 1
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import scipy, sklearn, pywt, wfdb; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
ls -a; ls .venv* executed 2>/dev/null | head; grep -n "venv\|env" tools/entry.py | head -30
```

```
.
..
.bash_profile
.bashrc
.claude
.env
.env.development
.env.development.local
.env.local
.env.production
.env.production.local
.env.test
.env.test.local
.git
.gitconfig
.github
.gitignore
.gitmodules
.idea
.mcp.json
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
ls -a executed/escalona-vargas-2015; cd $TMPDIR && uv venv -q --python 3.13 dev && uv pip install -q --python dev/bin/python -r entries/escalona-vargas-2015/requirements.lock.txt 2>&1 | tail -3; dev/bin/python -c "import scipy, sklearn, pywt, wfdb; print('ok')"
```

```
.
..
.claude
.clean-run.json
.venv
reproduce_escalona_vargas_2015.ipynb
result.json
ok
Shell cwd was reset to
```

**Agent**

Now a quick equivalence and timing test on two records.

**Agent calls Bash**

```bash
cd entries/escalona-vargas-2015 && cat > $TMPDIR/t1.py <<'E'
import time, numpy as np, mmg, pickle, os
sums = mmg.sha256sums(); names = mmg.record_names(); pos = mmg.load_positions(sums)
recs = mmg.load_all(names[:2], sums)
pickle.dump((sums,names,pos,recs), open(os.environ['TMPDIR']+'/two.pkl','wb'))
# equivalence
rng=np.random.default_rng(0)
a=rng.normal(size=(960,3)); b=rng.normal(size=(960,3))
bs=np.stack([mmg.block_shuffle(b, np.random.default_rng(i)) for i in range(5)])
c1=np.stack([mmg.hdcc_within(a, x, 480) for x in bs]); c2=mmg.hdcc_within(a, bs, 480)
print('within maxerr', np.nanmax(abs(c1-c2)))
be=rng.normal(size=(2880,1)); ae=be[960:1920]+0.1*rng.normal(size=(960,1))
bes=np.stack([mmg.block_shuffle(be, np.random.default_rng(i)) for i in range(5)])
c1=np.stack([mmg.hdcc_extended(ae, x, 960, -960, 960) for x in bes]); c2=mmg.hdcc_extended(ae, bes, 960, -960, 960)
print('ext maxerr', np.nanmax(abs(c1-c2)))
preps=[mmg.prepare(r,pos) for r in recs]
t=time.time()
cfgs=mmg.one_factor_configs()[:3]
tb,_=mmg.run(recs,pos,preps,cfgs,{mmg.config_name(c):1 for c in cfgs},workers=2)
print('boot 3 cfgs 2 recs', time.time()-t, 'sig', tb.significant.sum())
E
$TMPDIR/dev/bin/python $TMPDIR/t1.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 1, in <module>
    import time, numpy as np, mmg, pickle, os
ModuleNotFoundError: No module named 'mmg'
```

**Agent calls Bash**

```bash
cd entries/escalona-vargas-2015 && PYTHONPATH=. $TMPDIR/dev/bin/python $TMPDIR/t1.py
```

```
entries/escalona-vargas-2015/mmg.py:156: FutureWarning: pn_dir is deprecated; use 'physionet://mmgdb/1.0.0/sensorpositions' as the path instead
  rec = wfdb.rdrecord("sensorpositions", pn_dir=PN_DIR)
entries/escalona-vargas-2015/mmg.py:134: FutureWarning: pn_dir is deprecated; use 'physionet://mmgdb/1.0.0/202_38w0d' as the path instead
  head = wfdb.rdheader(name, pn_dir=PN_DIR)
entries/escalona-vargas-2015/mmg.py:134: FutureWarning: pn_dir is deprecated; use 'physionet://mmgdb/1.0.0/203_37w3d' as the path instead
  head = wfdb.rdheader(name, pn_dir=PN_DIR)
within maxerr 5.551115123125783e-17
ext maxerr 8.326672684688674e-17
boot 3 cfgs 2 recs 5.083244562149048 sig 293
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/old && git show HEAD:entries/escalona-vargas-2015/mmg.py > $TMPDIR/old/mmg.py && cat > $TMPDIR/t2.py <<'E'
import time, numpy as np, pickle, os, sys
import mmg
sums,names,pos,recs=pickle.load(open(os.environ['TMPDIR']+'/two.pkl','rb'))
preps=[mmg.prepare(r,pos) for r in recs]
t=time.time()
cfgs=mmg.one_factor_configs()[:3]
tb,_=mmg.run(recs,pos,preps,cfgs,{mmg.config_name(c):1 for c in cfgs},workers=2)
print(mmg.__file__,'boot 3 cfgs 2 recs', time.time()-t, 'sig', tb.significant.sum())
tb.to_pickle(os.environ['TMPDIR']+'/tb_'+sys.argv[1]+'.pkl')
E
PYTHONPATH=$TMPDIR/old $TMPDIR/dev/bin/python $TMPDIR/t2.py old 2>/dev/null; PYTHONPATH=. $TMPDIR/dev/bin/python $TMPDIR/t2.py new 2>/dev/null; $TMPDIR/dev/bin/python -c "
import pandas as pd,os;d=os.environ['TMPDIR'];a=pd.read_pickle(d+'/tb_old.pkl');b=pd.read_pickle(d+'/tb_new.pkl')
print((a.significant.fillna(-1)!=b.significant.fillna(-1)).sum(), (a.c_limit-b.c_limit).abs().max())"
```

```
/tmp/claude-1001/old/mmg.py boot 3 cfgs 2 recs 14.389487504959106 sig 293
entries/escalona-vargas-2015/mmg.py boot 3 cfgs 2 recs 4.927105188369751 sig 293
0 4.440892098500626e-16
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t3.py <<'E'
import cProfile, pstats, pickle, os, numpy as np
import mmg
sums,names,pos,recs=pickle.load(open(os.environ['TMPDIR']+'/two.pkl','rb'))
p=mmg.prepare(recs[0],pos)
c=mmg.PRIMARY
cProfile.run("mmg.analyse_record(recs[0],pos,p['hw'],c['split'],c['series'],c['weight'],c['mode'],c['max_lag_s'],np.random.default_rng(1),amp=p['amp'],drop=p['bad'])", os.environ['TMPDIR']+'/prof')
pstats.Stats(os.environ['TMPDIR']+'/prof').sort_stats('tottime').print_stats(12)
E
PYTHONPATH=. $TMPDIR/dev/bin/python $TMPDIR/t3.py 2>/dev/null | head -40
```

```
Thu Dec  3 04:07:12 2026    /tmp/claude-1001/prof

         228347 function calls (226115 primitive calls) in 1.243 seconds

   Ordered by: internal time
   List reduced from 512 to 12 due to restriction <12>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     3930    0.410    0.000    0.410    0.000 {method 'reduce' of 'numpy.ufunc' objects}
     1560    0.203    0.000    0.203    0.000 {method 'cumsum' of 'numpy.ndarray' objects}
      390    0.191    0.000    0.971    0.002 entries/escalona-vargas-2015/mmg.py:273(_corr_valid_batch)
      780    0.110    0.000    0.110    0.000 {built-in method scipy.fft._duccfft.pyduccfft.r2c}
     9750    0.074    0.000    0.084    0.000 entries/escalona-vargas-2015/mmg.py:317(block_shuffle)
      390    0.038    0.000    0.038    0.000 {built-in method scipy.fft._duccfft.pyduccfft.c2r}
     1170    0.032    0.000    0.032    0.000 {built-in method numpy._core._multiarray_umath.correlate2}
        1    0.021    0.021    1.242    1.242 entries/escalona-vargas-2015/mmg.py:328(analyse_record)
      195    0.013    0.000    0.014    0.000 /tmp/claude-1001/dev/lib/python3.13/site-packages/numpy/_core/shape_base.py:378(stack)
      390    0.013    0.000    0.080    0.000 entries/escalona-vargas-2015/mmg.py:255(_corr_valid)
     1170    0.007    0.000    0.011    0.000 /tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/fft/_duccfft/helper.py:146(_fix_shape)
        4    0.006    0.002    0.008    0.002 entries/escalona-vargas-2015/mmg.py:244(quadrant_series)
```

**Agent calls Bash**

```bash
grep -n "relabel\|lr ==\|SWAP" mmg.py
```

```
45:  side is Q1 only relabels pairs (`relabel`).
105:SWAP = {"Q1": "Q2", "Q2": "Q1", "Q3": "Q4", "Q4": "Q3"}
238:def relabel(pair: str) -> str:
240:    a, b = (SWAP[q] for q in pair.split("-"))
490:    if lr == "b":
491:        t["pair"] = t.pair.map(relabel)
516:    if lr == "b":
517:        t["pair"] = t.pair.map(relabel)
```

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('mmg.py').read()
rep=[
('''# Left-right reading (b) swaps Q1 with Q2 and Q3 with Q4.
SWAP = {"Q1": "Q2", "Q2": "Q1", "Q3": "Q4", "Q4": "Q3"}''',
'''# Left-right reading (b) swaps Q1 with Q2 and Q3 with Q4.
SWAP = {"Q1": "Q2", "Q2": "Q1", "Q3": "Q4", "Q4": "Q3"}
# The other vertical orientation of the array (+y towards the symphysis) swaps Q1 with Q4 and Q2
# with Q3.
FLIP = {"Q1": "Q4", "Q4": "Q1", "Q2": "Q3", "Q3": "Q2"}
# Orientation codes: "a" and "b" are the claims file's left-right readings with +y up (the
# assumption of this attempt); "a-down" and "b-down" are the same with +y down.
ORIENTATIONS = ("a", "b", "a-down", "b-down")''',),
('''def relabel(pair: str) -> str:
    """Pair name under left-right reading (b)."""
    a, b = (SWAP[q] for q in pair.split("-"))
    return "-".join(sorted([a, b]))''',
'''def relabel(pair: str, lr: str = "b") -> str:
    """Pair name under orientation `lr` (see ORIENTATIONS); "a" leaves it as it is. Sensors on a
    split line stay in the same set of sensors, which only changes its label."""
    qs = pair.split("-")
    if lr.startswith("b"):
        qs = [SWAP[q] for q in qs]
    if lr.endswith("down"):
        qs = [FLIP[q] for q in qs]
    return "-".join(sorted(qs))'''),
]
for o,n in rep:
    assert o in s; s=s.replace(o,n)
s=s.replace('''    if lr == "b":
        t["pair"] = t.pair.map(relabel)''','''    if lr != "a":
        t["pair"] = t.pair.map(lambda p: relabel(p, lr))''')
# protected LSD
o='''    Tukey-Kramer: significant when
    |diff| / se exceeds the studentized range quantile q(1 - alpha; k, inf) / sqrt(2), as MATLAB's
    multcompare does after kruskalwallis. Reading (b), Fisher's least significant difference:
    when it exceeds the normal quantile z(1 - alpha/2), uncorrected.
    """'''
n='''    Tukey-Kramer: significant when
    |diff| / se exceeds the studentized range quantile q(1 - alpha; k, inf) / sqrt(2), as MATLAB's
    multcompare does after kruskalwallis. Reading (b), Fisher's least significant difference:
    when it exceeds the normal quantile z(1 - alpha/2), uncorrected, and only when the
    Kruskal-Wallis test itself is significant at alpha (Fisher's protected LSD, `lsd`); the same
    without that condition is `lsd_raw`, shown as a variant.
    """'''
assert o in s; s=s.replace(o,n)
o='''"tukey": abs(d / se) > q, "lsd": abs(d / se) > z})'''
n='''"tukey": abs(d / se) > q,
                         "lsd": abs(d / se) > z and p < alpha, "lsd_raw": abs(d / se) > z})'''
assert o in s; s=s.replace(o,n)
# detection diagnostics
o='''def detect_hw(signal: np.ndarray) -> np.ndarray:'''
n='''def marker_snr(y: np.ndarray) -> tuple[float, float]:
    """SNR = max(y) / min(y) of one y(k) (ref 26, eq. 3) and the threshold T * SNR it implies,
    in units of min(y) (ref 26, eq. 6). Every window is marked when T * SNR < 1."""
    snr = float(y.max() / y.min())
    return snr, 1.179 * np.exp(-0.273 * snr) * snr


def detect_hw_summed(y: np.ndarray, keep: np.ndarray) -> np.ndarray:
    """Ref 26 as written: y(k) summed over the sensors (`keep`, a bool mask) and the levels, and
    one contraction marker for the whole record (windows,). A diagnostic only: applied to every
    sensor, it makes every quadrant active in the same windows."""
    return ap_threshold_marker(y[:, keep].sum(axis=1))


def detect_hw(signal: np.ndarray) -> np.ndarray:'''
assert o in s; s=s.replace(o,n)
o='''    return {"amp": np.abs(hilbert(sig[:, col], axis=0)), "hw": hw, "env": detect_envelope(sig),
            "bad": bad_channels(rec), "ap_failed": ap_failures(y)}'''
n='''    bad = bad_channels(rec)
    keep = np.array([c not in bad for c in rec["channels"]])
    return {"amp": np.abs(hilbert(sig[:, col], axis=0)), "hw": hw, "env": detect_envelope(sig),
            "bad": bad, "ap_failed": ap_failures(y), "snr": [marker_snr(y[:, c]) for c in range(y.shape[1])],
            "keep": keep, "hw_summed": detect_hw_summed(y, keep), "snr_summed": marker_snr(y[:, keep].sum(axis=1))}'''
assert o in s; s=s.replace(o,n)
open('mmg.py','w').write(s)
E
grep -n "Contraction detection per sensor" -A 14 mmg.py | head -3
```

```
Traceback (most recent call last):
  File "<stdin>", line 45, in <module>
AssertionError
21:- Contraction detection per sensor (paper: "for each sensor"; ref 24, Introduction: "for each
22-  sensor a contraction marker is computed using the power information from the respective
23-  sensor") by the Hilbert-wavelet method of ref 26, section 2: db2 discrete wavelet
```

**Agent calls Bash**

```bash
sed -n 520,560p mmg.py
```

```
t["lt20_a"] = both_any & ~t.active
    t["lt20_b"] = both_any & (t.frac_a < ACTIVE_FRACTION) & (t.frac_b < ACTIVE_FRACTION)
    seg = segments(tab, config, lr, boot)
    t["with_delay"] = False
    t["without_delay"] = False
    key = ["subject", "pair", "window"]
    t = t.set_index(key)
    s = seg.set_index(key)
    t.loc[s.index, "with_delay"] = s.with_delay
    t.loc[s.index, "without_delay"] = s.detected & ~s.with_delay
    g = t.reset_index().groupby(["subject", "pair"])[["gt20", "lt20_a", "lt20_b", "with_delay", "without_delay"]].sum()
    full = pd.MultiIndex.from_product([subjects, PAIRS], names=["subject", "pair"])
    return g.reindex(full, fill_value=0)


def kw_posthoc(groups: dict[str, np.ndarray], alpha: float = 0.01) -> tuple[float, float, pd.DataFrame]:
    """Kruskal-Wallis over the groups, then every pair of groups compared on mean ranks.

    The standard error of a difference of mean ranks is sqrt(N(N+1)/12 (1/ni + 1/nj)), with the
    tie correction of the Kruskal-Wallis statistic. Reading (a), Tukey-Kramer: significant when
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('mmg.py').read()
rep=[
('''# Left-right reading (b) swaps Q1 with Q2 and Q3 with Q4.
SWAP = {"Q1": "Q2", "Q2": "Q1", "Q3": "Q4", "Q4": "Q3"}''',
'''# Left-right reading (b) swaps Q1 with Q2 and Q3 with Q4.
SWAP = {"Q1": "Q2", "Q2": "Q1", "Q3": "Q4", "Q4": "Q3"}
# The other vertical orientation of the array (+y towards the symphysis) swaps Q1 with Q4 and Q2
# with Q3.
FLIP = {"Q1": "Q4", "Q4": "Q1", "Q2": "Q3", "Q3": "Q2"}
# Orientation codes: "a" and "b" are the claims file's left-right readings with +y up (the
# assumption of this attempt); "a-down" and "b-down" are the same with +y down.
ORIENTATIONS = ("a", "b", "a-down", "b-down")''',),
('''def relabel(pair: str) -> str:
    """Pair name under left-right reading (b)."""
    a, b = (SWAP[q] for q in pair.split("-"))
    return "-".join(sorted([a, b]))''',
'''def relabel(pair: str, lr: str = "b") -> str:
    """Pair name under orientation `lr` (see ORIENTATIONS); "a" leaves it as it is. Sensors on a
    split line stay in the same set of sensors, which only changes its label."""
    qs = pair.split("-")
    if lr.startswith("b"):
        qs = [SWAP[q] for q in qs]
    if lr.endswith("down"):
        qs = [FLIP[q] for q in qs]
    return "-".join(sorted(qs))'''),
('''    multcompare does after kruskalwallis. Reading (b), Fisher's least significant difference:
    when it exceeds the normal quantile z(1 - alpha/2), uncorrected.
    """''','''    multcompare does after kruskalwallis. Reading (b), Fisher's least significant difference:
    when it exceeds the normal quantile z(1 - alpha/2), uncorrected, and only when the
    Kruskal-Wallis test itself is significant at alpha (Fisher's protected LSD, `lsd`); the same
    without that condition is `lsd_raw`, shown as a variant.
    """'''),
('''"tukey": abs(d / se) > q, "lsd": abs(d / se) > z})''','''"tukey": abs(d / se) > q,
                         "lsd": abs(d / se) > z and p < alpha, "lsd_raw": abs(d / se) > z})'''),
('''def detect_hw(signal: np.ndarray) -> np.ndarray:''','''def marker_snr(y: np.ndarray) -> tuple[float, float]:
    """SNR = max(y) / min(y) of one y(k) (ref 26, eq. 3) and the threshold T * SNR it implies,
    in units of min(y) (ref 26, eq. 6). Every window is marked when T * SNR < 1."""
    snr = float(y.max() / y.min())
    return snr, 1.179 * np.exp(-0.273 * snr) * snr


def detect_hw_summed(y: np.ndarray, keep: np.ndarray) -> np.ndarray:
    """Ref 26 as written: y(k) summed over the sensors (`keep`, a bool mask) and the levels, and
    one contraction marker for the whole record (windows,). A diagnostic only: applied to every
    sensor, it makes every quadrant active in the same windows."""
    return ap_threshold_marker(y[:, keep].sum(axis=1))


def detect_hw(signal: np.ndarray) -> np.ndarray:'''),
('''    return {"amp": np.abs(hilbert(sig[:, col], axis=0)), "hw": hw, "env": detect_envelope(sig),
            "bad": bad_channels(rec), "ap_failed": ap_failures(y)}''','''    bad = bad_channels(rec)
    keep = np.array([c not in bad for c in rec["channels"]])
    return {"amp": np.abs(hilbert(sig[:, col], axis=0)), "hw": hw, "env": detect_envelope(sig),
            "bad": bad, "ap_failed": ap_failures(y), "snr": [marker_snr(y[:, c]) for c in range(y.shape[1])],
            "keep": keep, "hw_summed": detect_hw_summed(y, keep), "snr_summed": marker_snr(y[:, keep].sum(axis=1))}'''),
('''    if lr == "b":
        t["pair"] = t.pair.map(relabel)''','''    if lr != "a":
        t["pair"] = t.pair.map(lambda p: relabel(p, lr))'''),
]
for o,n in rep:
    assert o in s, o[:60]; s=s.replace(o,n)
open('mmg.py','w').write(s)
E
grep -c 'lr != "a"' mmg.py
```

```
2
```

**Agent calls Bash**

```bash
cd  && python3 -c "
import json;nb=json.load(open('entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'))
for i in [0,3,4,7,8,15,16,62]:
  c=nb['cells'][i]; print('=== cell',i, c['cell_type']); print(''.join(c['source']))
"
```

```
=== cell 0 markdown
# Reproducing Escalona-Vargas et al. (2015) from PhysioNet mmgdb 1.0.0

**Paper.** Escalona-Vargas D, Govindan RB, Furdea A, Murphy P, Lowery CL, Eswaran H (2015).
Characterizing the propagation of uterine electrophysiological signals recorded with a multi-sensor
abdominal array in term pregnancies. *PLoS ONE* 10(10):e0140894.
[doi:10.1371/journal.pone.0140894](https://doi.org/10.1371/journal.pone.0140894). The claims file was
written from the version of record (open access, PMC4624716); the paper has no supplement and links no code.

**Dataset.** [PhysioNet mmgdb](https://physionet.org/content/mmgdb/1.0.0/), version 1.0.0,
doi:10.13026/c2zw95. It is the only published version, and the paper cites no version (its data statement
points to the authors). The project page asks users to cite this paper. Every file read is checked against
the version's `SHA256SUMS.txt`, whose own SHA-256 is checked against the registry's target list; the
SHA-256 of each file read is printed in the data check.

**Methods taken from cited papers.** The paper gives the contraction detection, the CoG cross-correlation
and the bootstrap only by citation (refs 26, 24 and 27). Their author manuscripts in PMC (PMC2965828,
PMC3428146, PMC2597186) were read, and `mmg.py` says which passage each parameter comes from.

| Claim | Tested |
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "
import re
t=open('ref26.txt').read()
for k in ['symphysis','fundus','lean','concave','shaped']:
  for m in re.finditer(k,t): print('['+k+']',t[max(0,m.start()-300):m.start()+200]); print()
"
```

```
[symphysis] of seven data sets). The uterine activity was recorded with the 151 channel MEG system called SARA (SQUID Array for Reproductive Assessment). The sensors spaced approximately 3 cm apart and covering an area of 1300 cm 2 are arranged in a concave array that covers the maternal abdomen from the pubic symphysis to the uterine fundus and laterally over a similar span ( Eswaran et al 2002 ). The system is placed inside of a three-layer magnetically shielded room to reduce the interference of external

[fundus] uterine activity was recorded with the 151 channel MEG system called SARA (SQUID Array for Reproductive Assessment). The sensors spaced approximately 3 cm apart and covering an area of 1300 cm 2 are arranged in a concave array that covers the maternal abdomen from the pubic symphysis to the uterine fundus and laterally over a similar span ( Eswaran et al 2002 ). The system is placed inside of a three-layer magnetically shielded room to reduce the interference of external magnetic fields with the

[concave] tional age between 36 and 41 weeks were investigated (a total of seven data sets). The uterine activity was recorded with the 151 channel MEG system called SARA (SQUID Array for Reproductive Assessment). The sensors spaced approximately 3 cm apart and covering an area of 1300 cm 2 are arranged in a concave array that covers the maternal abdomen from the pubic symphysis to the uterine fundus and laterally over a similar span ( Eswaran et al 2002 ). The system is placed inside of a three-layer mag
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_nb.py <<'PYEOF'
import json
P = 'entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'
nb = json.load(open(P))
C = nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i, s):
    C[i]['source'] = s.splitlines(keepends=True)
def rep(i, old, new):
    s = src(i); assert old in s, (i, old[:70]); setsrc(i, s.replace(old, new))

# ---- cell 20: diagnostics, bootstrap on every pipeline, keep-bad on every pipeline
setsrc(20, '''t0 = time.time()
preps = [mmg.prepare(r, pos) for r in recs]
print(f"contraction markers and Hilbert amplitudes in {time.time() - t0:.0f} s")
marker = pd.DataFrame([{"subject": r["subject"], "windows": p["hw"].shape[0],
                        "hw_fraction": p["hw"].mean(), "env_fraction": p["env"].mean()} for r, p in zip(recs, preps)])
print("Fraction of sensor-windows marked contractile, by detection (over subjects):")
print(marker[["hw_fraction", "env_fraction"]].describe().round(3).T.to_string())
print("30 s windows per record: %d to %d, total %d" % (marker.windows.min(), marker.windows.max(), marker.windows.sum()))
print("sensors whose affinity propagation did not converge in %d iterations (no burst marked): %d of %d" % (
    mmg.AP_MAX_ITER, sum(p["ap_failed"] for p in preps), sum(p["hw"].shape[1] for p in preps)))
print("channels left out as artefacts:", {r["name"]: p["bad"] for r, p in zip(recs, preps) if p["bad"]})

t0 = time.time()
tab, frac = mmg.run(recs, pos, preps, mmg.all_configs())
print(f"\\n{tab.config.nunique()} pipelines without the bootstrap in {time.time() - t0:.0f} s")
SEED = zlib.crc32(b"escalona-vargas-2015/example-subject-202")
boot_cfgs = mmg.all_configs()
t0 = time.time()
tabs_boot = {0: mmg.run(recs, pos, preps, boot_cfgs, {mmg.config_name(c): SEED for c in boot_cfgs})[0]}
print(f"{len(boot_cfgs)} pipelines with the bootstrap in {time.time() - t0:.0f} s")

# Variant: every pipeline with the artefact channels kept. Only the records that have such channels
# change, so only they are run again; the others are taken from the tables above (same draws, as
# each record's generator is seeded with the subject ID).
bad_idx = [i for i, p in enumerate(preps) if p["bad"]]
bad_subjects = {recs[i]["subject"] for i in bad_idx}
keep_cfgs = [dict(c, exclude=False) for c in mmg.all_configs()]

def with_kept(tb, kept):
    rest = tb[~tb.subject.isin(bad_subjects)].copy()
    rest["config"] = rest.config + "/keep-bad"
    return pd.concat([rest, kept], ignore_index=True)

t0 = time.time()
kb_recs, kb_preps = [recs[i] for i in bad_idx], [preps[i] for i in bad_idx]
tab_keep = with_kept(tab, mmg.run(kb_recs, pos, kb_preps, keep_cfgs)[0])
tab_keep_boot = with_kept(tabs_boot[0], mmg.run(kb_recs, pos, kb_preps, keep_cfgs,
                                                {mmg.config_name(c): SEED for c in keep_cfgs})[0])
print(f"{len(keep_cfgs)} pipelines with the artefact channels kept, with and without the bootstrap, on the "
      f"{len(bad_idx)} records that have them, in {time.time() - t0:.0f} s")
PRIMARY = mmg.config_name(mmg.PRIMARY)
KEEP = PRIMARY + "/keep-bad"
print("primary pipeline:", PRIMARY)
print("peak memory %.1f GB" % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6))
''')

# new cell after 20: detection diagnostics
diag_md = '''### How the cited detection behaves on single sensors

Ref 26 sums y(k) over all sensors and all bands before the clustering and the threshold ("we sum
y j,s (k) from all the sensors and from all the frequency bands and obtain y(k)"), and fitted the threshold
T = 1.179 exp(-0.273 SNR) on synthetic signals whose noise scale ran from 1.2 to 9, said to give "SNRs
similar to those observed in the real MMG data". The paper detects contractions "for each sensor" (Methods,
Recordings, paragraph 1), and ref 24 computes "for each sensor a contraction marker ... using the power
information from the respective sensor", so this attempt applies ref 26's clustering and threshold to each
sensor's own y(k), an assumption. The threshold in units of min(y), T x SNR, never exceeds about 1.59 (at
SNR 3.66) and falls below 1 for SNR over about 8.3, where every window is marked. Below: the per-sensor SNR,
the threshold it implies, and ref 26 as written, one marker per record from y(k) summed over the sensors.'''
diag_code = '''snr = pd.DataFrame([{"subject": r["subject"], "channel": ch, "snr": s, "thr": t}
                    for r, p in zip(recs, preps) for ch, (s, t) in zip(r["channels"], p["snr"])])
snr["hw_fraction"] = np.concatenate([p["hw"].mean(axis=0) for p in preps])
print("Per-sensor SNR = max(y)/min(y), over %d sensors:" % len(snr))
print(snr.snr.describe(percentiles=[0.05, 0.25, 0.5, 0.75, 0.95]).round(2).to_string())
print("share of sensors with SNR <= 1.2: %.3f; 1.2 to 3.66: %.3f; 3.66 to 8.3: %.3f; over 8.3: %.3f" % (
    (snr.snr <= 1.2).mean(), snr.snr.between(1.2, 3.66, inclusive="right").mean(),
    snr.snr.between(3.66, 8.3, inclusive="right").mean(), (snr.snr > 8.3).mean()))
print("share of sensors whose threshold T x SNR is below 1 (every window marked): %.3f" % (snr.thr < 1).mean())
bins = pd.cut(snr.snr, [1, 1.5, 2, 3, 4, 6, 8.3, np.inf])
print("\\nFraction of windows marked, by per-sensor SNR:")
print(snr.groupby(bins, observed=True).agg(sensors=("snr", "size"), threshold=("thr", "median"),
                                           marked=("hw_fraction", "mean")).round(3).to_string())
summed = pd.DataFrame([{"subject": r["subject"], "snr_summed": p["snr_summed"][0], "thr_summed": p["snr_summed"][1],
                        "windows_marked": p["hw_summed"].mean(), "per_sensor_median_snr": np.median([s for s, _ in p["snr"]])}
                       for r, p in zip(recs, preps)])
print("\\nRef 26 as written, y(k) summed over the sensors (artefact channels left out), one marker per record:")
print(summed.round(3).to_string(index=False))
print("summed SNR %.2f to %.2f (median %.2f); windows marked %.2f to %.2f (median %.2f, %d of %d windows over all records)" % (
    summed.snr_summed.min(), summed.snr_summed.max(), summed.snr_summed.median(), summed.windows_marked.min(),
    summed.windows_marked.max(), summed.windows_marked.median(),
    sum(int(p["hw_summed"].sum()) for p in preps), sum(len(p["hw_summed"]) for p in preps)))'''
def mk(cell_type, s, tags=None):
    c = {"cell_type": cell_type, "metadata": ({"tags": tags} if tags else {}), "source": s.splitlines(keepends=True)}
    if cell_type == "code":
        c.update(outputs=[], execution_count=None)
    return c
diag_after = '''Applied to each sensor, the threshold of ref 26 marks most windows, as the counts above show, so under the
Hilbert-wavelet detection the 20% rule removes few windows. A single marker per record, as ref 26 computes
it, would make every quadrant active in the same windows, so the counts of Fig 5 could not differ between
pairs; the paper's per-quadrant fractions of active sensors need a marker per sensor. The per-sensor use is
kept as the reading closest to the paper, stated as an assumption, and the envelope detection (claims file,
reading b) is run beside it.'''

# ---- cell 21: readings with orientation codes
setsrc(21, '''subjects = [r["subject"] for r in recs]

def readings(tb=None, tb_all=None, orients=("a", "b"), suffix=""):
    """Every combination: (boot, pipeline, orientation, distance, table), the primary one first.
    `orients` are the left-right readings (a, b) with +y up, or the same with +y down (a-down, b-down);
    `suffix` "/keep-bad" takes the pipelines with the artefact channels kept."""
    tb = tabs_boot[0] if tb is None else tb
    tb_all = tab if tb_all is None else tb_all
    cfgs = [mmg.config_name(c) + suffix for c in mmg.all_configs()]
    first = ("sig", PRIMARY + suffix, orients[0], "dist3", tb)
    out = [first]
    for boot, t in (("sig", tb), ("all", tb_all)):
        for cfg in cfgs:
            for lr in orients:
                for dist in ("dist3", "dist2"):
                    if (boot, cfg, lr, dist) != first[:4]:
                        out.append((boot, cfg, lr, dist, t))
    return out

def summarise(rows, ok="ok"):
    df = pd.DataFrame(rows)
    print(f"combinations run: {len(df)}; matching: {int(df[ok].sum())}")
    return df

active = tab[tab.config == PRIMARY]
print("Primary pipeline: active pair windows (both quadrants over 20%%): %d of %d" % (active.active.sum(), len(active)))
pb = tabs_boot[0][(tabs_boot[0].config == PRIMARY) & tabs_boot[0].active]
print("of which the bootstrap finds significant: %d (%.1f%%)" % (pb.significant.sum(), 100 * pb.significant.mean()))
print("peak C, median %.3f; surrogate limit, median %.3f" % (pb.c_peak.median(), pb.c_limit.median()))
ab = tabs_boot[0][tabs_boot[0].active]
print("\\nShare of active pair windows the bootstrap finds significant, by pipeline:")
print(ab.groupby("config").significant.agg(["size", "mean"]).round(3).T.to_string())

# Variant: the primary combination with the artefact channels kept.
for cfg, tb in ((PRIMARY, tabs_boot[0]), (KEEP, tab_keep_boot)):
    sg = mmg.segments(tb, cfg, "a", "sig", "dist3")
    ga = mmg.grand_average(sg, "a")
    med = mmg.pair_speeds(sg).median()
    s211 = sg[(sg.subject == "211") & sg.with_delay]
    print(f"\\n{cfg}: segments with delay {int(sg.with_delay.sum())}; subject averages {ga.min():.2f} to {ga.max():.2f} cm/s;"
          f" pair medians {med.round(2).to_dict()}")
    print("   subject 211: %d segments with delay, distance median %.1f cm, distances by pair %s" % (
        len(s211), s211.dist.median(), s211.groupby("pair").dist.median().round(1).to_dict()))
''')

# ---- cell 26: 202 keep-bad variant from tab_keep_boot
rep(26, 'print(pd.DataFrame([eval_202("sig", KEEP, "a", "dist3", tabs_boot[0])]).round(2).to_string(index=False))',
    'print(pd.DataFrame([eval_202("sig", KEEP, "a", "dist3", tab_keep_boot)]).round(2).to_string(index=False))')
rep(26, 'print("\\ncombinations with the fewest out-of-range delays and distances (the envelope detection, which marks fewer windows):")\nprint(r202.sort_values("n").head(8).round(2).to_string(index=False))',
    'print("\\nmatching combinations:")\nprint(r202[r202.ok].round(2).to_string(index=False))')

# ---- cell 30: 4a, speeds do not depend on the labels
rep(30, 'if r[2] == "a" for x', 'if r[2] == "a" for x')

# ---- cell 38/39: protected LSD and raw
rep(38, 'print(f"  {x} vs {y}: rank diff {r.rank_diff:.1f}, z {r.z:.2f}, Tukey {bool(r.tukey)}, LSD {bool(r.lsd)}")',
    'print(f"  {x} vs {y}: rank diff {r.rank_diff:.1f}, z {r.z:.2f}, Tukey {bool(r.tukey)}, LSD {bool(r.lsd)}, LSD without the Kruskal-Wallis condition {bool(r.lsd_raw)}")')
setsrc(39, '''def post_row(rd):
    ps_, h_, p_, ph_ = posthoc_speeds(*rd)
    sig = lambda col, pairs, faster=False: sum(bool(lookup(ph_, x, y)[col]) and (not faster or lookup(ph_, x, y).rank_diff < 0)
                                               for x, y in pairs)
    return {"boot": rd[0], "config": rd[1], "lr": rd[2], "dist": rd[3], "kw_p": p_,
            "within_tukey": sig("tukey", WITHIN), "within_lsd": sig("lsd", WITHIN), "within_lsd_raw": sig("lsd_raw", WITHIN),
            "cross_tukey": sig("tukey", CROSS, True), "cross_lsd": sig("lsd", CROSS, True), "cross_lsd_raw": sig("lsd_raw", CROSS, True),
            "max_abs_z_within": max(abs(lookup(ph_, x, y).z) for x, y in WITHIN)}

rpost = pd.DataFrame([post_row(rd) for rd in readings()])
print("combinations:", len(rpost))
print("within-orientation comparisons significant by Tukey-Kramer:", rpost.within_tukey.value_counts().sort_index().to_dict())
print("by LSD (Kruskal-Wallis significant at 0.01):", rpost.within_lsd.value_counts().sort_index().to_dict(),
      "; by LSD without that condition:", rpost.within_lsd_raw.value_counts().sort_index().to_dict())
print("largest |z| of a within-orientation comparison: %.2f (Tukey-Kramer critical %.2f, LSD %.2f)" % (
    rpost.max_abs_z_within.max(), __import__("scipy").stats.studentized_range.ppf(0.99, 6, 1e6) / np.sqrt(2),
    __import__("scipy").stats.norm.ppf(0.995)))
print(rpost[rpost.within_tukey > 0].round(4).to_string(index=False))
''')

# ---- cell 42: crossed
rep(42, 'print(f"  {x} vs {y}: rank diff {r.rank_diff:.1f}, z {r.z:.2f}, Tukey {bool(r.tukey)}, LSD {bool(r.lsd)}")',
    'print(f"  {x} vs {y}: rank diff {r.rank_diff:.1f}, z {r.z:.2f}, Tukey {bool(r.tukey)}, LSD {bool(r.lsd)}, LSD without the Kruskal-Wallis condition {bool(r.lsd_raw)}")')
rep(42, 'first = rpost[best == 4].iloc[0]', '''print("by bootstrap reading, combinations with all four:", rpost[best == 4].boot.value_counts().to_dict())
print("LSD without the Kruskal-Wallis condition, combinations with all four:", int((rpost.cross_lsd_raw == 4).sum()))
first = rpost[best == 4].iloc[0]''')
rep(42, 'print("first matching combination in the order listed:", first[["boot", "config", "lr", "dist", "cross_tukey", "cross_lsd"]].to_dict())',
    'print("first matching combination in the order listed:", first[["boot", "config", "lr", "dist", "kw_p", "cross_tukey", "cross_lsd"]].to_dict())\nprint("\\nmatching combinations:")\nprint(rpost[best == 4].round(4).to_string(index=False))')

# ---- cell 48: list the matches
rep(48, 'print("\\nenvelope detection, range split, 3D CoG, 15 s:")',
    'print("matching, by bootstrap reading:", r6[r6.ok].boot.value_counts().to_dict())\nprint("\\nmatching combinations:")\nprint(r6[r6.ok].to_string(index=False))\nprint("\\nenvelope detection, range split, 3D CoG, 15 s:")')

# ---- cell 51: 6b with protected LSD, raw as variant
rep(51, '''    for col in ("tukey", "lsd"):''', '''    for col in ("tukey", "lsd", "lsd_raw"):''')
rep(51, '''print("LSD, number of the four significant:", r6b.lsd_n.value_counts().sort_index().to_dict())''',
    '''print("LSD (Kruskal-Wallis significant at 0.01), number of the four significant:", r6b.lsd_n.value_counts().sort_index().to_dict())
print("variant, LSD without the Kruskal-Wallis condition: matching", int(r6b.lsd_raw_ok.sum()), "; number of the four:",
      r6b.lsd_raw_n.value_counts().sort_index().to_dict())''')
rep(51, '''print(r6b[r6b.ok].round(4).to_string(index=False))''', '''print(r6b[r6b.ok].round(4).to_string(index=False))
print("\\ncombinations matching under LSD without the Kruskal-Wallis condition:")
print(r6b[r6b.lsd_raw_ok].round(4).to_string(index=False))''')

# ---- cell 60: seeds over every pipeline
rep(60, 'seed_cfgs = [c for c in boot_cfgs if c.get("exclude", True)]', 'seed_cfgs = boot_cfgs')
rep(60, '''    _, _, p0, ph0 = posthoc_speeds(*rd[0])''', '''    _, _, p0, ph0 = posthoc_speeds(*rd[0])
    ecross = pd.DataFrame([post_row(r) for r in rd])''')
rep(60, '''"cross_tukey_primary": sum(bool(lookup(ph0, x, y).tukey) and lookup(ph0, x, y).rank_diff < 0 for x, y in CROSS),''',
    '''"cross_tukey_primary": sum(bool(lookup(ph0, x, y).tukey) and lookup(ph0, x, y).rank_diff < 0 for x, y in CROSS),
                 "cross_ok": int((ecross[["cross_tukey", "cross_lsd"]].max(axis=1) == 4).sum()),''')
rep(60, '''"6a_ok": int((e6.total_top | e6.median_top).sum()), "6b_ok": int(e6b.ok.sum()), "out_ok": int(eo.ok.sum()),''',
    '''"6a_ok": int((e6.total_top | e6.median_top).sum()), "6b_ok": int(e6b.ok.sum()), "out_ok": int(eo.ok.sum()),
                 "out_min_n_b": int(eo[eo.reading == "b"].n_high.min()),''')

# ---- new variant cells after cell 61
orient_md = '''## Variants: the array's vertical orientation, and the artefact channels kept

Nothing in the dataset says which end of the array is up (finding `finding-orientation-undocumented`). The
dataset's `figure1.png` and `figure2.png` (2D and 3D views of the positions) were inspected outside this
notebook: they label the axes X, Y and Z in cm and the channels by name, and show nothing of the body. This
attempt takes +y as up, with the narrow end of the array (rows A to C) at the symphysis; the cell below
applies every criterion that depends on the quadrant labels with +y down instead (Q1 swapped with Q4, Q2
with Q3), under both left-right readings. The speeds of fig4a and of the outliers, the within-orientation
test and the horizontal and vertical pairs of multidirectional-propagation do not depend on it. The second
cell applies every criterion to the 48 pipelines with the artefact channels kept.'''
orient_code = '''def match_counts(rd, rd5):
    """Matching combinations per claim over readings `rd` (and `rd5` for fig5's own loop)."""
    e202 = pd.DataFrame([eval_202(*r) for r in rd])
    e4b = pd.DataFrame([eval_4b(*r) for r in rd])
    ep = pd.DataFrame([post_row(r) for r in rd])
    e6 = pd.DataFrame([eval_6(*r) for r in rd if r[3] == "dist3"])
    e6b = pd.DataFrame([eval_6b(*r) for r in rd if r[3] == "dist3"])
    out = {"combinations": len(rd),
           "example-subject-202": int(e202.ok.sum()), "202 partial": int(e202.partial.sum()),
           "fig4b-median-speeds best": int(e4b.n_within.max()), "4b with 6": int((e4b.n_within == 6).sum()),
           "fig4b-crossed-differ": int((ep[["cross_tukey", "cross_lsd"]].max(axis=1) == 4).sum()),
           "within, primary Tukey": int(ep.within_tukey.iloc[0]),
           "fig6a-more-delay-q3q4": int((e6.total_top | e6.median_top).sum()),
           "fig6b-delay-count-test": int(e6b.ok.sum()), "6b partial": int(e6b.partial.sum())}
    if rd5 is not None:
        tops = []
        for det, split, lr, tb5, sfx in rd5:
            c = mmg.counts(tb5, f"{det}/{split}/cog-abs/within15{sfx}", subjects, lr)
            tot, med = c.groupby("pair").sum(), c.groupby("pair").median()
            tops.append(bool((tot.gt20["Q3-Q4"] > tot.gt20.drop("Q3-Q4")).all()) or bool((med.gt20["Q3-Q4"] > med.gt20.drop("Q3-Q4")).all()))
        out["fig5-more-active-q3q4"] = f"{sum(tops)} of {len(tops)}"
    return out

grid5 = lambda orients, tb5, sfx="": [(d, s, lr, tb5, sfx) for d in mmg.DETECTIONS for s in mmg.SPLITS for lr in orients]
t0 = time.time()
var = pd.DataFrame({"+y up (as tested)": match_counts(readings(), grid5("ab", tab)),
                    "+y down": match_counts(readings(orients=("a-down", "b-down")), grid5(("a-down", "b-down"), tab))})
print(var.to_string())
r5d = []
for det, split, lr, tb5, sfx in grid5(("a-down", "b-down"), tab):
    tot = mmg.counts(tb5, f"{det}/{split}/cog-abs/within15", subjects, lr).groupby("pair").gt20.sum()
    r5d.append({"detection": det, "split": split, "lr": lr, **tot.to_dict()})
print("\\nfig5 with +y down, windows over 20% in both quadrants, totals:")
print(pd.DataFrame(r5d).to_string(index=False))
print(f"({time.time() - t0:.0f} s)")'''
keep_code = '''t0 = time.time()
rd_keep = readings(tb=tab_keep_boot, tb_all=tab_keep, suffix="/keep-bad")
kb = match_counts(rd_keep, grid5("ab", tab_keep, "/keep-bad"))
e4a_k = pd.DataFrame([x for r in rd_keep if r[2] == "a" for x in eval_4a(*r)])
eo_k = pd.DataFrame([x for r in rd_keep if r[2] == "a" for x in eval_out(*r)])
e6_k = pd.DataFrame([eval_6(*r) for r in rd_keep if r[3] == "dist3"])
md_k = int((e6_k[["Q1-Q2", "Q3-Q4", "Q1-Q4", "Q2-Q3"]] > 0).all(axis=1).sum())
kb.update({"fig4a-speed-range": int(e4a_k.ok.sum()), "multidirectional-propagation": f"{md_k} of {len(e6_k)}",
           "high-speed-outliers": int(eo_k.ok.sum())})
ex = var["+y up (as tested)"].to_dict()
ex.update({"fig4a-speed-range": int(r4a.ok.sum()), "multidirectional-propagation": f"{int(rmd.ok.sum())} of {len(rmd)}",
           "high-speed-outliers": int(rout.ok.sum())})
print(pd.DataFrame({"artefact channels left out (as tested)": ex, "kept": kb}).to_string())
print(f"({time.time() - t0:.0f} s)")'''
dep_md = '''### Combinations shared between dependent claims

fig4b-crossed-differ and fig4b-no-difference-within-orientation use the speeds of fig4b-median-speeds, and
fig6b-delay-count-test and multidirectional-propagation use the counts of fig6a-more-delay-q3q4. The cell
below shows how the combinations that match the dependent claim fare on the claim it uses.'''
dep_code = '''m = rpost.merge(r4b[["boot", "config", "lr", "dist", "n_within"]], on=["boot", "config", "lr", "dist"])
mc = m[m[["cross_tukey", "cross_lsd"]].max(axis=1) == 4]
print("fig4b-crossed-differ matches: %d; their number of fig4b medians within tolerance: %s" % (
    len(mc), mc.n_within.value_counts().sort_index().to_dict()))
print("primary combination: medians within tolerance %d; within-orientation Tukey-Kramer %d" % (
    m.n_within.iloc[0], m.within_tukey.iloc[0]))
m6 = r6b.merge(r6[["boot", "config", "lr", "total_top", "median_top"]], on=["boot", "config", "lr"])
print("\\nfig6b-delay-count-test matches, with fig6a's Q3-Q4 on top by total and by median:")
print(m6[m6.ok][["boot", "config", "lr", "kw_p", "total_top", "median_top"]].round(4).to_string(index=False))'''

# insert from the end so indices stay valid
C.insert(62, mk("code", dep_code))
C.insert(62, mk("markdown", dep_md))
C.insert(62, mk("code", keep_code, ["claim:example-subject-202", "claim:fig4a-speed-range", "claim:fig4b-median-speeds",
                                     "claim:fig4b-crossed-differ", "claim:fig5-more-active-q3q4", "claim:fig6a-more-delay-q3q4",
                                     "claim:fig6b-delay-count-test", "claim:multidirectional-propagation", "claim:high-speed-outliers"]))
C.insert(62, mk("code", orient_code, ["claim:example-subject-202", "claim:fig4b-median-speeds", "claim:fig4b-crossed-differ",
                                       "claim:fig5-more-active-q3q4", "claim:fig6a-more-delay-q3q4", "claim:fig6b-delay-count-test"]))
C.insert(62, mk("markdown", orient_md))
C.insert(21, mk("markdown", diag_after))
C.insert(21, mk("code", diag_code))
C.insert(21, mk("markdown", diag_md))
json.dump(nb, open(P, 'w'), indent=1, ensure_ascii=False)
open(P, 'a').write('\n')
print(len(C))
PYEOF
python3 $TMPDIR/edit_nb.py
```

```
72
```

**Agent calls Bash**

```bash
git diff --stat; date -u
```

```
entries/escalona-vargas-2015/mmg.py                | 101 +++++--
 .../reproduce_escalona_vargas_2015.ipynb           | 305 ++++++++++++++++++---
 2 files changed, 348 insertions(+), 58 deletions(-)
Thu Dec  3 04:10:06 UTC 2026
```

**Agent calls Bash**

```bash
sed -n 640,700p tools/entry.py; $TMPDIR/dev/bin/python -c "import nbclient, ipykernel; print('ok')"
```

```
Exit code 1
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
        if subprocess.run(cmd).returncode != 0:
            print(f"error: could not build the environment ({' '.join(cmd[:3])})", file=sys.stderr)
            return 1

    results, failed = [], False
    for notebook in entry["notebooks"]:
        name = notebook["path"]
        started = time.time()
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/test && ln -sf $PWD/entries/escalona-vargas-2015/mmg.py $TMPDIR/test/mmg.py && python3 - <<'E'
import json, os
nb=json.load(open('entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'))
c=nb['cells'][1]; s=''.join(c['source'])
s=s.replace('names = mmg.record_names()', '''names = [n for n in mmg.record_names() if n.split("_")[0] in ("202", "203", "211", "235")]
_all = mmg.all_configs
mmg.all_configs = lambda: [c for c in _all() if c["split"] == "range" and (c["series"], c["weight"]) in (("cog", "abs"), ("strength", "sq")) and c["max_lag_s"] in (15.0, 30.0)]''')
c['source']=s
json.dump(nb, open(os.environ['TMPDIR']+'/test/t.ipynb','w'))
E
cd $TMPDIR/test && time JUPYTER_PATH=executed/escalona-vargas-2015/.venv/share/jupyter executed/escalona-vargas-2015/.venv/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 --ExecutePreprocessor.kernel_name=registry-escalona-vargas-2015 --output out.ipynb t.ipynb 2>&1 | tail -30
```

```
[31m---------------------------------------------------------------------------[39m
[31mIndexError[39m                                Traceback (most recent call last)
[36mCell[39m[36m [39m[32mIn[22][39m[32m, line 11[39m
[32m      7[39m       [33m"; two or three:"[39m, int(best.between([32m2[39m, [32m3[39m).sum()), [33m"; fewer:"[39m, int((best < [32m2[39m).sum()), [33m"of"[39m, len(rpost))
[32m      8[39m print([33m"\nby left-right reading, combinations with all four:"[39m, rpost[best == [32m4[39m].lr.value_counts().to_dict())
[32m      9[39m print([33m"by bootstrap reading, combinations with all four:"[39m, rpost[best == [32m4[39m].boot.value_counts().to_dict())
[32m     10[39m print([33m"LSD without the Kruskal-Wallis condition, combinations with all four:"[39m, int((rpost.cross_lsd_raw == [32m4[39m).sum()))
[32m---> [39m[32m11[39m first = rpost[best == [32m4[39m].iloc[[32m0[39m]
[32m     12[39m print([33m"first matching combination in the order listed:"[39m, first[[[33m"boot"[39m, [33m"config"[39m, [33m"lr"[39m, [33m"dist"[39m, [33m"kw_p"[39m, [33m"cross_tukey"[39m, [33m"cross_lsd"[39m]].to_dict())
[32m     13[39m print([33m"\nmatching combinations:"[39m)
[32m     14[39m print(rpost[best == [32m4[39m].round([32m4[39m).to_string(index=[38;5;28;01mFalse[39;00m))

[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/escalona-vargas-2015/.venv/lib/python3.13/site-packages/pandas/core/indexing.py:1342[39m, in [36m_LocationIndexer.__getitem__[39m[34m(self, key)[39m
[32m   1340[39m maybe_callable = com.apply_if_callable(key, [38;5;28mself[39m.obj)
[32m   1341[39m maybe_callable = [38;5;28mself[39m._raise_callable_usage(key, maybe_callable)
[32m-> [39m[32m1342[39m [38;5;28;01mreturn[39;00m [30;43mself[39;49m[30;43m.[39;49m[30;43m_getitem_axis[39;49m[30;43m([39;49m[30;43mmaybe_callable[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43maxis[39;49m[
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
P='entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'
nb=json.load(open(P))
for c in nb['cells']:
    s=''.join(c['source'])
    if 'first = rpost[best == 4].iloc[0]' in s:
        s=s.replace('''first = rpost[best == 4].iloc[0]
print("first matching combination in the order listed:", first[["boot", "config", "lr", "dist", "kw_p", "cross_tukey", "cross_lsd"]].to_dict())''','''if (best == 4).any():
    first = rpost[best == 4].iloc[0]
    print("first matching combination in the order listed:", first[["boot", "config", "lr", "dist", "kw_p", "cross_tukey", "cross_lsd"]].to_dict())''')
        c['source']=s.splitlines(keepends=True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cat > $TMPDIR/mktest.sh <<'E'
python3 - <<'P'
import json, os
nb=json.load(open('entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'))
c=nb['cells'][1]; s=''.join(c['source'])
s=s.replace('names = mmg.record_names()', '''names = [n for n in mmg.record_names() if n.split("_")[0] in ("202", "203", "211", "235")]
_all = mmg.all_configs
mmg.all_configs = lambda: [c for c in _all() if c["split"] == "range" and (c["series"], c["weight"]) in (("cog", "abs"), ("strength", "sq")) and c["max_lag_s"] in (15.0, 30.0)]''')
c['source']=s
json.dump(nb, open(os.environ['TMPDIR']+'/test/t.ipynb','w'))
P
cd $TMPDIR/test && JUPYTER_PATH=executed/escalona-vargas-2015/.venv/share/jupyter executed/escalona-vargas-2015/.venv/bin/python -m jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=3000 --ExecutePreprocessor.kernel_name=registry-escalona-vargas-2015 --output out.ipynb t.ipynb 2>&1 | tail -3
python3 -c "
import json;nb=json.load(open('out.ipynb'))
for i,c in enumerate(nb['cells']):
  for o in c.get('outputs',[]):
    if o['output_type']=='error': print('ERR cell',i,o['ename'],o['evalue'][:300])
"
E
bash $TMPDIR/mktest.sh
```

```
_validate(nbdict, ref, version, version_minor, relax_add_props)
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 202797 bytes to out.ipynb
```

**Agent calls Bash**

```bash
cd $TMPDIR/test && python3 -c "
import json;nb=json.load(open('out.ipynb'))
for i in [20,22,24,63,66,67,68,69,70,71]:
  c=nb['cells'][i]
  print('=== cell',i)
  for o in c.get('outputs',[]):
    t=o.get('text') or ''.join(o.get('data',{}).get('text/plain',''))
    print(''.join(t)[:2500])
"
```

```
=== cell 20
contraction markers and Hilbert amplitudes in 6 s
Fraction of sensor-windows marked contractile, by detection (over subjects):
              count   mean    std    min    25%    50%    75%    max
hw_fraction     4.0  0.767  0.089  0.636  0.757  0.801  0.811  0.832
env_fraction    4.0  0.177  0.059  0.131  0.143  0.157  0.192  0.263
30 s windows per record: 21 to 34, total 119
sensors whose affinity propagation did not converge in 2000 iterations (no burst marked): 0 of 592
channels left out as artefacts: {'202_38w0d': ['MLI5', 'MLI6'], '211_37w2d': ['MLP3', 'MLJ3'], '235_39w0d': ['MRC2']}


8 pipelines without the bootstrap in 3 s

8 pipelines with the bootstrap in 10 s

8 pipelines with the artefact channels kept, with and without the bootstrap, on the 3 records that have them, in 12 s
primary pipeline: hw/range/cog-abs/within15
peak memory 0.9 GB

=== cell 22
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
P='entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'
nb=json.load(open(P)); C=nb['cells']
def rep(i, old, new):
    s=''.join(C[i]['source']); assert old in s,(i,old[:60]); C[i]['source']=s.replace(old,new).splitlines(keepends=True)
rep(0, '''value of ref 24; 20 s within the window; 30 s across windows) = 48 pipelines without the bootstrap, and the
bootstrap on the primary pipeline and the six that differ from it in one detail; each then under the two
left-right readings and the two distances.''', '''value of ref 24; 20 s within the window; 30 s across windows) = 48 pipelines, each with and without the
bootstrap filter, and each then under the two left-right readings and the two distances (384 combinations).
Two assumptions of this attempt are also run the other way, as variants: the array's vertical orientation
(+y down in place of up) and the artefact channels (kept in place of left out).''')
rep(8, '''upper on the subject's right, puts Q1 at negative x. Reading (b) swaps the sides; both are run.''',
 '''upper on the subject's right, puts Q1 at negative x. Reading (b) swaps the sides; both are run. Ref 26 fixes
that the array spans the abdomen from the symphysis to the fundus, which puts the long axis, y, vertical,
but not which end is down; taking the narrow end down is this attempt's inference from the shape of a
seated subject's abdomen, and the claims are also tested with +y down, in a variant section near the end.''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 - <<'E'
P='entries/escalona-vargas-2015/mmg.py'
s=open(P).read()
rep=[('''  similarity, Frey and Dueck 2007, the paper ref 26 cites) is used, an assumption.''','''  similarity, Frey and Dueck 2007, the paper ref 26 cites) is used, an assumption. Ref 26 sums
  y(k) over all sensors before the clustering and fitted T on such sums; applying the clustering
  and T to each sensor's own y(k), as the paper's "for each sensor" asks, is an assumption of this
  attempt. T * SNR never exceeds about 1.59 and is below 1 for SNR over about 8.3, where every
  window is marked (`marker_snr`). `detect_hw_summed` is ref 26 as written, one marker per record,
  computed as a diagnostic only.'''),
('''- Quadrants: Q1 and Q2 upper, Q3 and Q4 lower, Q1 above Q4 and Q2 above Q3 (claims file,
  opening comment).''','''- Quadrants: Q1 and Q2 upper, Q3 and Q4 lower, Q1 above Q4 and Q2 above Q3 (claims file,
  opening comment). +y is taken as up, an assumption (the dataset does not say; ref 26 says only
  that the array spans the abdomen from the symphysis to the fundus); +y down is run as a variant
  by relabelling (`ORIENTATIONS`, `relabel`).'''),
('''  exceeds the largest C of every surrogate at any shift (K = 1, alpha about 0.04).''','''  exceeds the largest C of every surrogate at any shift (K = 1, alpha about 0.04). The 50
  surrogates are drawn in turn and correlated as one batch by FFT (`_corr_valid_batch`), which
  gives the values of `_corr_valid` to rounding error.'''),
]
for o,n in rep:
    assert o in s,o[:50]; s=s.replace(o,n)
open(P,'w').write(s)
E
date -u
```

```
Thu Dec  3 04:14:27 UTC 2026
```

**Agent**

Changes are in place and the subset run passed. Starting the full run now; it should take about 40 to 45 minutes.

**Agent calls Bash**

```bash
time python tools/entry.py all entries/escalona-vargas-2015 2>&1 | tail -20; date -u
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-escalona-vargas-2015 in executed/escalona-vargas-2015/.venv/share/jupyter/kernels/registry-escalona-vargas-2015
0 error(s)
pass  reproduce_escalona_vargas_2015.ipynb  (2055 s)

real	34m27.406s
user	107m32.178s
sys	0m57.925s
Thu Dec  3 04:48:58 UTC 2026
```

**Agent calls Bash**

```bash
cd executed/escalona-vargas-2015 && python3 -c "
import json;nb=json.load(open('reproduce_escalona_vargas_2015.ipynb'))
print(nb['nbformat'],nb['nbformat_minor'])
for i in range(20,25):
  c=nb['cells'][i]
  if c['cell_type']!='code': continue
  print('=== cell',i)
  for o in c.get('outputs',[]):
    t=o.get('text') or ''.join(o.get('data',{}).get('text/plain',''))
    print(''.join(t)[:6000])
"
```

```
4 5
=== cell 20
contraction markers and Hilbert amplitudes in 38 s
Fraction of sensor-windows marked contractile, by detection (over subjects):
              count   mean    std    min    25%    50%    75%    max
hw_fraction    25.0  0.740  0.072  0.561  0.700  0.752  0.787  0.832
env_fraction   25.0  0.136  0.040  0.059  0.122  0.132  0.147  0.263
30 s windows per record: 21 to 37, total 795
sensors whose affinity propagation did not converge in 2000 iterations (no burst marked): 0 of 3699
channels left out as artefacts: {'202_38w0d': ['MLI5', 'MLI6'], '211_37w2d': ['MLP3', 'MLJ3'], '229_39w1d': ['MLP3'], '235_39w0d': ['MRC2']}


48 pipelines without the bootstrap in 82 s

48 pipelines with the bootstrap in 302 s

48 pipelines with the artefact channels kept, with and without the bootstrap, on the 4 records that have them, in 61 s
primary pipeline: hw/range/cog-abs/within15
peak memory 2.0 GB

[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;nb=json.load(open('reproduce_escalona_vargas_2015.ipynb'))
for i in range(25,50):
  c=nb['cells'][i]
  if c['cell_type']!='code': continue
  print('=== cell',i, c['metadata'].get('tags'))
  for o in c.get('outputs',[]):
    t=o.get('text') or ''.join(o.get('data',{}).get('text/plain',''))
    print(''.join(t)[:5000])
"
```

```
=== cell 26 ['claim:cohort']
subjects in the dataset: 25 ; all in Table 1: True
gestational age: 37w0d to 40w3d
delivering at most 3 days after (reading a): 16
delivering fewer than 3 days after (reading b): 15
days to delivery: [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 3, 4, 5, 6, 7, 8, 10, 12, 18, 24]

=== cell 29 ['claim:example-subject-202']
combinations run: 384; matching: 20
ranges hold: 36 ; partial: 16

primary combination:
boot                    config lr  dist  n  delay_min  delay_max  dist_min  dist_max  share_Q1Q3Q4  crossed_a  crossed_b  ranges   ok  partial
 sig hw/range/cog-abs/within15  a dist3 42       1.09       15.0     11.16     23.77          0.52       True       True    True True    False

over all combinations: delay min 0.53 to 21.31 s, delay max 4.41 to 30.00 s; distance min 6.0 to 16.7 cm, max 16.2 to 24.6 cm
share of Q1-Q3-Q4 pairs: 0.17 to 1.00, over half in 212; crossed (a) in 364, (b) in 208

variant, the primary combination with the artefact channels kept:
boot                             config lr  dist  n  delay_min  delay_max  dist_min  dist_max  share_Q1Q3Q4  crossed_a  crossed_b  ranges    ok  partial
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;nb=json.load(open('reproduce_escalona_vargas_2015.ipynb'))
for i in range(50,72):
  c=nb['cells'][i]
  if c['cell_type']!='code': continue
  print('=== cell',i, c['metadata'].get('tags'))
  for o in c.get('outputs',[]):
    t=o.get('text') or ''.join(o.get('data',{}).get('text/plain',''))
    print(''.join(t)[:7000])
"
```

```
=== cell 51 ['claim:fig6a-more-delay-q3q4']
combinations: 192 ; Q3-Q4 top by total: 80 ; by median: 44
matching, by detection: {'env': 76, 'hw': 8} ; not matching, by detection: {'hw': 88, 'env': 20}

primary combination and the primary pipeline without the bootstrap filter:
boot                    config lr  Q1-Q2  Q1-Q3  Q1-Q4  Q2-Q3  Q2-Q4  Q3-Q4  without_delay_total  total_top  median_top    ok
 sig hw/range/cog-abs/within15  a    132    151    164    196    152    181                  149      False       False False
 all hw/range/cog-abs/within15  a    558    714    708    707    711    648                  356      False       False False
matching, by bootstrap reading: {'all': 46, 'sig': 38}

matching combinations:
boot                             config lr  Q1-Q2  Q1-Q3  Q1-Q4  Q2-Q3  Q2-Q4  Q3-Q4  without_delay_total  total_top  median_top   ok
 sig      hw/range/strength-sq/within20  a    124    152    141    150    152    156                  576       True       False True
 sig      hw/range/strength-sq/within20  b    124    152    150    141    152    156                  576       True       False True
 sig         hw/median/cog-abs/within20  a    111    118    110    138    123    141                  106       True       False True
 sig         hw/median/cog-abs/within20  b    111    123    138    110    118    141                  106       True       False True
 sig       hw/median/cog-abs/extended30  a    198    235    260    277    256    259                  247      False        True True
 sig       hw/median/cog-abs/extended30  b    198    256    277    260    235    259                  247      False        True True
 sig        hw/median/cog-sq/extended30  a    204    257    240    287    262    300                  210       True        True True
 sig        hw/median/cog-sq/extended30  b    204    262    287    240    257    300                  210       True        True True
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python3 -c "
import json;nb=json.load(open('entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'))
for i,c in enumerate(nb['cells']):
  s=''.join(c['source'])
  if c['cell_type']=='markdown' and (s.startswith('**Result') or i>=61): print(i, s[:80].replace('\n',' '))
"
```

```
27 **Result: reproduced.** The dataset holds the 25 processed subjects of Table 1 (
31 **Result: reproduced, resting on assumptions.** Under the primary combination th
35 **Result: reproduced, resting on the envelope detection.** Under the primary com
39 **Result: partially reproduced.** No combination puts all six medians within 10%
43 **Result: reproduced.** Under the primary combination none of the three within-o
46 **Result: reproduced, resting on the left-right reading.** All four comparisons 
49 **Result: reproduced.** Summed over subjects, Q3-Q4 has more windows with over 2
52 **Result: reproduced, resting on the envelope detection.** With the envelope det
55 **Result: reproduced, under two combinations only.** Q3-Q4 has significantly mor
58 **Result: reproduced.** Every horizontal and vertical pair has segments with del
61 **Result: not reproduced.** No combination meets every part. Three pipelines giv
62 ## How much the bootstrap seed matters  The bootstrap pipelines are run again un
64 Under all five seeds the outcomes stay as above: some bootstrap combination matc
65 ## Variants: the array's vertical orientation, and the artefact channels kept  N
68 ### Combinations shared between dependent claims  fig4b-crossed-differ and fig4b
70 ## Summary  | Claim | Outcome | |---|---| | cohort | reproduced | | example-subj
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'PYEOF'
import json, uuid
P = 'entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'
nb = json.load(open(P)); C = nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i, s): C[i]['source'] = s.splitlines(keepends=True)
def rep(i, old, new):
    s = src(i); assert old in s, (i, old[:70]); setsrc(i, s.replace(old, new))
def mk(cell_type, s):
    c = {"cell_type": cell_type, "id": uuid.uuid4().hex[:8], "metadata": {}, "source": s.splitlines(keepends=True)}
    if cell_type == "code": c.update(outputs=[], execution_count=None)
    return c

rep(24, 'print(ab.groupby("config").significant.agg(["size", "mean"]).round(3).T.to_string())',
        'print(ab.groupby("config").significant.agg(active_windows="size", share_significant="mean").round(3).to_string())')
rep(63, '''                 "4b_best": int(e4b.n_within.max()), "4b_primary": int(e4b.n_within.iloc[0]),''',
'''                 "4b_best": int(e4b.n_within.max()), "4b_primary": int(e4b.n_within.iloc[0]),
                 "4b_six": "; ".join(f"{r.config} {r.lr} {r.dist}" for r in e4b[e4b.n_within == 6].itertuples()),''')
rep(63, '''seeds = pd.DataFrame(rows)
print("Bootstrap combinations only (the others draw nothing):")
print(seeds.to_string(index=False))''', '''    rows[-1]["out_matches"] = "; ".join(f"{r.config} {r.dist} reading {r.reading} (top {r.max_speed:.1f} cm/s, distances {r.high_dist_range})"
                                        for r in eo[eo.ok].itertuples())
seeds = pd.DataFrame(rows)
print("Bootstrap combinations only (the others draw nothing):")
print(seeds.drop(columns=["4b_six", "out_matches"]).to_string(index=False))
for r in seeds.itertuples():
    print(f"\\nseed {r.seed}: fig4b combinations with all six medians within tolerance: {r._8 or 'none'}")
    print(f"   high-speed-outliers matches: {r.out_matches or 'none'}")''')

R = {}
R[23] = '''Applied to each sensor, the threshold of ref 26 marks most windows. The sensors' median SNR is 4.21, close to
3.66, where T x SNR peaks at about 1.59, so a window is marked when its cluster's exemplar exceeds about 1.5
times the sensor's quietest window; 7.2% of sensors have SNR over 8.3 and every window marked, and those
with SNR 6 to 8.3 have 94% marked. Under the Hilbert-wavelet detection the 20% rule therefore removes few
windows. Summed over the sensors, as ref 26 computes it, the SNR runs from 1.69 to 8.38 (median 2.83) and
488 of 795 windows are marked; but a single marker per record makes every quadrant active in the same
windows, so the counts of Fig 5 could not differ between pairs, and the paper's per-quadrant fractions of
active sensors need a marker per sensor. The per-sensor use is kept as the reading closest to the paper,
stated as an assumption, and the envelope detection (claims file, reading b) is run beside it. (Ref 26's
range of 1.2 to 9 is that of its noise scale, not of the SNR, which it does not print.)'''
R[31] = '''**Result: reproduced, resting on assumptions.** Under the primary combination the 42 segments with delay of
subject 202 run from 1.09 to 15.0 s and 11.2 to 23.8 cm, inside the widened ranges; the pairs among Q1, Q3
and Q4 hold 52% of them; the crossed pairs have the largest median distances (22.3 and 21.7 cm against 12.8
to 18.2 cm), and reading (b) holds as well. 20 of 384 combinations match: the primary pipeline under both
left-right readings and both distances, and 16 with the envelope detection, 2 of them without the
bootstrap filter. The share of 0.52 is barely over half, and crossed reading (a) holds in 364 of the 384
combinations, so it separates little. With the artefact channels kept, the primary combination's shortest
distance is 8.9 cm and it does not match. Under the other seeds and with +y down, see the sections below.'''
R[35] = '''**Result: reproduced, resting on the envelope detection.** Under the primary combination the subject averages
run from 2.73 to 6.95 cm/s (grand average a; 2.66 to 6.62 under b), narrower than the paper's 1.3 to 9.5.
Both ends fall within tolerance in 8 of 384 combinations, four pipelines each under both distances, all
with the envelope detection and without the bootstrap filter; for example 1.28 to 8.64 cm/s with the range
split, scalar strength and 15 s lag. No combination with the Hilbert-wavelet detection matches, and none
with the bootstrap filter, which now runs on all 48 pipelines. All subject averages lie inside 1.17 to
10.45 cm/s in 244 combinations; over all combinations the smallest subject average runs from 0.52 to 3.85
cm/s and the largest from 3.10 to 20.62, so a match in 8 is weak evidence.'''
R[39] = '''**Result: partially reproduced.** No combination puts all six medians within 10%. Six put five within, all
with the Hilbert-wavelet detection, scalar strength with squared weights and left-right reading (b), three
pipelines each under both distances: range split and 30 s lag with the bootstrap filter (4.33, 3.71, 2.16,
3.12, 4.40, 2.23 cm/s, Q1-Q3 out), range split and 20 s lag without it (3.53, 4.35, 2.41, 3.15, 3.78, 2.42,
Q1-Q2 out), and median split and 20 s lag with it (Q1-Q2 out). 20 put four within. Under the primary
combination three are within (Q1-Q2 4.27, Q1-Q3 4.39, Q2-Q3 3.29) and Q1-Q4, Q2-Q4 and Q3-Q4 are higher
(3.22, 6.74, 3.22). Under one of the four other seeds a bootstrap combination puts all six within (seed
section below), so the outcome depends on the bootstrap draw.'''
R[43] = '''**Result: reproduced.** Under the primary combination none of the three within-orientation comparisons is
significant by Tukey-Kramer at 0.01 (z = 1.65, 0.68 and -0.49 against a critical 3.36), nor by Fisher's LSD
(critical 2.58), while the Kruskal-Wallis test over the six pairs gives H = 18.0, p = 0.0029. Over all 384
combinations, Tukey-Kramer finds one within-orientation difference in 8 and none in 376; LSD finds one in
64.'''
R[46] = '''**Result: reproduced, resting on the left-right reading.** All four comparisons are significant at 0.01 with
the crossed pairs faster in 56 of 384 combinations (26 of them by Tukey-Kramer), 46 of the 56 under
left-right reading (b) and all 56 without the bootstrap filter. LSD without the Kruskal-Wallis condition
gives the same 56, so requiring a significant Kruskal-Wallis test removes none. The first is the primary
pipeline without the bootstrap filter under reading (b). Under the primary combination the crossed pairs
are faster in all four comparisons (z = -2.03 to -2.94), none significant by Tukey-Kramer and one by LSD.'''
R[49] = '''**Result: reproduced, resting on the array's orientation.** Summed over subjects, Q3-Q4 has more windows with
over 20% of sensors active in both quadrants than any other pair under every detection, split and
left-right reading (750 against 726 to 735 in the primary pipeline; 138 against 86 to 106 with the envelope
detection and range split). The median over subjects (reading b) puts it on top in 6 of the 8. With the
Hilbert-wavelet detection, 4402 of 4770 pair windows are over 20%, so the margins are small. The outcome
rests on taking +y as up; the variant section below gives the result with +y down.'''
R[52] = '''**Result: reproduced, resting on assumptions.** Q3-Q4 has the most segments with delay, by the total or by
the median over subjects, in 84 of 192 combinations: 76 with the envelope detection and 8 with the
Hilbert-wavelet detection, these 8 all with the bootstrap filter; 38 of the 84 use the filter. Under the
primary combination Q3-Q4 has 181 against 132 to 196 (Q2-Q3 most), and without the filter 648 against 558
to 714. The outcome rests on taking +y as up; the variant section below gives the result with +y down.'''
R[55] = '''**Result: reproduced, under one combination only.** Q3-Q4 has significantly more segments with delay than
Q1-Q2, Q1-Q3, Q2-Q3 and Q2-Q4, and not than Q1-Q4, by Fisher's LSD in 1 of 192 combinations (envelope
detection, median split, 3D CoG with squared weights, 30 s lag, no bootstrap filter, left-right reading b;
Kruskal-Wallis p = 0.0005). Without the Kruskal-Wallis condition a second combination, the same with a 20 s
lag, also meets it, but its Kruskal-Wallis p is 0.0125, above 0.01. Tukey-Kramer never finds more than two
of the four. At least two of the four are significant in 9 combinations. Under the primary combination the
Kruskal-Wallis test gives p = 0.11 and no comparison is significant.'''
R[58] = '''**Result: reproduced.** Every horizontal and vertical pair has segments with delay in all 192 combinations;
the fewest in any such pair, summed over subjects, is 10 (132 to 196 under the primary combination).'''
R[61] = '''**Result: not reproduced.** No combination of 384 meets every part. Eight pipelines give exactly two
segments over a threshold, each under both distances, and none has both the speed and the distances. The
only one with a top speed in 36 to 44 cm/s under reading (b), the Hilbert-wavelet detection with range
split, 3D CoG and 30 s lag, with significant delays (36.3 cm/s), has distances of 21.6 and 23.0 cm, outside
18 to 22; the envelope detection with median split, 3D CoG with squared weights and 30 s lag, under reading
(a), tops out at 38.4 cm/s with distances of 14.3 and 20.4 cm; the five whose distances fall in 18 to 22 cm
top out at 30.3 to 34.9 cm/s. Under the primary combination 36 segments exceed 20 cm/s and 12 exceed 30
cm/s, the fastest 39.3 cm/s (delay 0.56 s, 22.1 cm). Under other seeds some bootstrap combinations match
(seed section below).'''
R[64] = '''Under the five seeds the bootstrap combinations give: for example-subject-202, 14 to 20 matches under each
seed, with the primary combination matching only under the claim's own seed; for fig4b-median-speeds, a
best of five medians within tolerance under four seeds and six under one, the combination printed above;
no within-orientation difference by Tukey-Kramer under the primary combination; all four crossed
comparisons in 0 to 8 bootstrap combinations, beside the 56 without the filter that draw nothing; Q3-Q4 on
top of fig6a in 38 to 44; no match for fig4a or fig6b; and for high-speed-outliers no match under the
claim's own seed and 2 to 4 under each of the other four, the combinations printed above. The outcomes of
fig4b-median-speeds and high-speed-outliers therefore depend on the seed; the others do not.'''
for i, s in R.items():
    setsrc(i, s)

orient_after = '''With +y down, fig5-more-active-q3q4 holds in 0 of 8 detection, split and left-right cases (the pair labelled
Q1-Q2 here, at the narrow end of the array, is on top in all 8), fig6b-delay-count-test in none of 192
combinations, fig6a-more-delay-q3q4 in 6 of 192, fig4b-crossed-differ in 26 and example-subject-202 in 4 of
384, and the best count of fig4b medians within tolerance is 4. The outcomes of fig5 and fig6b therefore
rest on taking +y as up: the data show that the pair at the narrow end of the array has the most active
windows, and which end is lower comes from this attempt's assumption. With the artefact channels kept,
the counts of matching combinations change little (example-subject-202 20 to 8, fig6a 84 to 80) and no
outcome changes.'''
dep_after = '''Of the 56 combinations that meet fig4b-crossed-differ, 2 also put five fig4b medians within tolerance and 16
put none; the primary combination puts three within and finds no within-orientation difference. The one
combination that meets fig6b-delay-count-test also has Q3-Q4 on top in fig6a by the total and the median.'''
C.insert(70, mk("markdown", dep_after))
C.insert(68, mk("markdown", orient_after))
for c in C:
    c.setdefault("id", uuid.uuid4().hex[:8])
json.dump(nb, open(P, 'w'), indent=1, ensure_ascii=False); open(P, 'a').write('\n')
PYEOF
python3 $TMPDIR/edit2.py && python3 -c "
import json;nb=json.load(open('entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'))
for i,c in enumerate(nb['cells'][60:],60): print(i,c['cell_type'],''.join(c['source'])[:70].replace('\n',' '))"; git diff HEAD --stat
```

```
60 code def eval_out(boot, cfg, lr, dist, tb):     seg = mmg.segments(tb, cfg,
61 markdown **Result: not reproduced.** No combination of 384 meets every part. Ei
62 markdown ## How much the bootstrap seed matters  The bootstrap pipelines are ru
63 code t0 = time.time() seed_cfgs = boot_cfgs for k in (1000, 2000, 3000, 400
64 markdown Under the five seeds the bootstrap combinations give: for example-subj
65 markdown ## Variants: the array's vertical orientation, and the artefact channe
66 code def match_counts(rd, rd5):     """Matching combinations per claim over
67 code t0 = time.time() rd_keep = readings(tb=tab_keep_boot, tb_all=tab_keep,
68 markdown With +y down, fig5-more-active-q3q4 holds in 0 of 8 detection, split a
69 markdown ### Combinations shared between dependent claims  fig4b-crossed-differ
70 code m = rpost.merge(r4b[["boot", "config", "lr", "dist", "n_within"]], on=
71 markdown Of the 56 combinations that meet fig4b-crossed-differ, 2 also put five
72 markdown ## Summary  | Claim | Outcome | |---|---| | cohort | reproduced | | ex
73 code print(f"notebook ran in {(time.time() - started) / 60:.1f} min; peak m
 entries/escalona-vargas-2015/mmg.py                | 116 ++++-
 .../reproduce_escalona_vargas_2015.ipynb           | 476 +++++++++++++++++----
 2 files changed, 479 insertions(+), 113 deletions(-)
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
P='entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'
nb=json.load(open(P)); C=nb['cells']
s=''.join(C[63]['source'])
old='''for r in seeds.itertuples():
    print(f"\\nseed {r.seed}: fig4b combinations with all six medians within tolerance: {r._8 or 'none'}")
    print(f"   high-speed-outliers matches: {r.out_matches or 'none'}")'''
new='''for _, r in seeds.iterrows():
    print(f"\\nseed {r['seed']}: fig4b combinations with all six medians within tolerance: {r['4b_six'] or 'none'}")
    print(f"   high-speed-outliers matches: {r['out_matches'] or 'none'}")'''
assert old in s; C[63]['source']=s.replace(old,new).splitlines(keepends=True)
summ='''## Summary

| Claim | Outcome |
|---|---|
| cohort | reproduced |
| example-subject-202 | reproduced (20 of 384 combinations; the primary one only with the artefact channels left out) |
| fig4a-speed-range | reproduced (envelope detection only, 8 of 384) |
| fig4b-median-speeds | partially reproduced (at best 5 of 6; 6 under one other seed) |
| fig4b-no-difference-within-orientation | reproduced |
| fig4b-crossed-differ | reproduced (no bootstrap filter, mostly left-right reading b) |
| fig5-more-active-q3q4 | reproduced (rests on +y up) |
| fig6a-more-delay-q3q4 | reproduced (84 of 192) |
| fig6b-delay-count-test | reproduced (one combination, protected LSD; rests on +y up) |
| multidirectional-propagation | reproduced |
| high-speed-outliers | not reproduced (matches under other seeds) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

**How the analysis differs from the paper's.** The dataset holds the processed signals (downsampled,
filtered, movement removed), so those steps are the authors'. Contraction detection, the CoG, the delay
and the bootstrap follow the cited papers (refs 26, 24, 27), with these choices of this attempt: ref 26's
clustering and threshold applied to each sensor's own y(k) (ref 26 sums over the sensors), where it marks
74% of sensor-windows; the preference of affinity propagation (scikit-learn's default); centring the CoGs
before the correlation; the factor 1.5 of the envelope detection; and leaving out channels whose SD exceeds
10 times the record's median. Which way the array points on the body is assumed (+y up, MR the subject's
right); both left-right readings are run, and +y down is run as a variant, under which fig5 and fig6b do
not hold. Most outcomes match only under some combinations of the readings, as the criteria allow; the
notes say which.

**What was found about the dataset.** The 25 records are the 25 processed subjects of Table 1, each of the
analysed length, with Table 1's days to delivery and dilation in the headers; no record is duplicated. The
project page points to array diagrams (SARAarray.eps, .tif) that are not in the version, and nothing in the
files says how the sensor coordinates lie on the body. Four records hold channels with artefacts 11 to
16,000 times the median channel SD (211 MLJ3, 235 MRC2 the worst), not marked. The dataset holds no
contraction markers, so the detection is this attempt's, following ref 26.

Most outcomes rest on a few of many combinations of readings, as the criteria allow, and on assumptions
of this attempt; the attempt record gives, for each claim, how many combinations match. The details the
paper leaves open are put to its authors as questions.'''
C[72]['source']=summ.splitlines(keepends=True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
date -u
```

```
Thu Dec  3 04:51:18 UTC 2026
```

**Agent calls Bash**

```bash
bash $TMPDIR/mktest.sh; cd $TMPDIR/test && python3 -c "
import json;nb=json.load(open('out.ipynb'))
for i in [24,63]:
  for o in nb['cells'][i].get('outputs',[]):
    t=o.get('text') or ''; print(''.join(t)[-1500:])
"
```

```
[NbConvertApp] Converting notebook t.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 209434 bytes to out.ipynb
dian 0.487

Share of active pair windows the bootstrap finds significant, by pipeline:
                                  active_windows share_significant
config                                                            
env/range/cog-abs/extended30                 119          0.462185
env/range/cog-abs/within15                   119          0.310924
env/range/strength-sq/extended30             119          0.571429
env/range/strength-sq/within15               119          0.529412
hw/range/cog-abs/extended30                  668          0.420659
hw/range/cog-abs/within15                    668          0.232036
hw/range/strength-sq/extended30              668           0.55988
hw/range/strength-sq/within15                668          0.414671

hw/range/cog-abs/within15: segments with delay 137; subject averages 3.74 to 5.57 cm/s; pair medians {'Q1-Q2': 5.07, 'Q1-Q3': 4.29, 'Q1-Q4': 3.21, 'Q2-Q3': 2.85, 'Q2-Q4': 5.37, 'Q3-Q4': 3.19}
   subject 211: 37 segments with delay, distance median 17.2 cm, distances by pair {'Q1-Q2': 15.9, 'Q1-Q3': 22.1, 'Q1-Q4': 16.8, 'Q2-Q3': 17.2, 'Q2-Q4': 22.5, 'Q3-Q4': 13.0}

[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/escalona-vargas-2015 2>&1 | grep -v Warning | tail -5; date -u
```

```
Installed kernelspec registry-escalona-vargas-2015 in executed/escalona-vargas-2015/.venv/share/jupyter/kernels/registry-escalona-vargas-2015
0 error(s)
pass  reproduce_escalona_vargas_2015.ipynb  (2085 s)
Thu Dec  3 05:28:34 UTC 2026
```

**Agent calls Bash**

```bash
cd executed/escalona-vargas-2015 && python3 -c "
import json;nb=json.load(open('reproduce_escalona_vargas_2015.ipynb'))
import re
for i in [22,29,33,37,42,45,48,51,54,57,60,63,66,67,70,73]:
  c=nb['cells'][i]
  out=''.join(''.join(o.get('text') or o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[]))
  lines=out.splitlines()
  print('=== cell',i); print('\n'.join(l for l in lines if re.search(r'combinations|matching|share|summed|seed|four more|ran in|best|primary|example|fig|within|LSD|Tukey|all four|exactly',l))[:3000])
"
```

```
=== cell 22
share of sensors with SNR <= 1.2: 0.000; 1.2 to 3.66: 0.354; 3.66 to 8.3: 0.571; over 8.3: 0.075
share of sensors whose threshold T x SNR is below 1 (every window marked): 0.072
Ref 26 as written, y(k) summed over the sensors (artefact channels left out), one marker per record:
subject  snr_summed  thr_summed  windows_marked  per_sensor_median_snr
summed SNR 1.69 to 8.38 (median 2.83); windows marked 0.29 to 1.00 (median 0.63, 488 of 795 windows over all records)
=== cell 29
combinations run: 384; matching: 20
primary combination:
boot                    config lr  dist  n  delay_min  delay_max  dist_min  dist_max  share_Q1Q3Q4  crossed_a  crossed_b  ranges   ok  partial
 sig hw/range/cog-abs/within15  a dist3 42       1.09       15.0     11.16     23.77          0.52       True       True    True True    False
over all combinations: delay min 0.53 to 21.31 s, delay max 4.41 to 30.00 s; distance min 6.0 to 16.7 cm, max 16.2 to 24.6 cm
share of Q1-Q3-Q4 pairs: 0.17 to 1.00, over half in 212; crossed (a) in 364, (b) in 208
variant, the primary combination with the artefact channels kept:
boot                             config lr  dist  n  delay_min  delay_max  dist_min  dist_max  share_Q1Q3Q4  crossed_a  crossed_b  ranges    ok  partial
 sig hw/range/cog-abs/within15/keep-bad  a dist3 50       0.69      14.78       8.9     23.68          0.52       True       True   False False    False
matching combinations:
boot                           config lr  dist  n  delay_min  delay_max  dist_min  dist_max  share_Q1Q3Q4  crossed_a  crossed_b  ranges   ok  partial
 sig        hw/range/cog-abs/within15  a dist3 42       1.09      15.00     11.16     23.77          0.52       True       True    True True    False
 sig        hw/range/cog-abs/within15  a dist2 42       1.09      15.00     11.16     23.76          0.52       True       True    True True    False
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;nb=json.load(open('reproduce_escalona_vargas_2015.ipynb'))
c=nb['cells'][63]
print(''.join(''.join(o.get('text') or '') for o in c.get('outputs',[])))
c=nb['cells'][66]
print(''.join(''.join(o.get('text') or '') for o in c.get('outputs',[])))
"
```

```
four more seeds in 1194 s
Bootstrap combinations only (the others draw nothing):
      seed  significant_primary  202_ok  202_primary        202_primary_ranges  4a_ok   4a_primary  4b_best  4b_primary  within_tukey_primary  cross_tukey_primary  cross_ok  6a_ok  6b_ok  out_ok  out_min_n_b  out_primary_n20
1612066337                 1125      18         True  (1.09, 15.0, 11.2, 23.8)      0 (2.73, 6.95)        5           3                     0                    0         0     38      0       0            0               36
1612067337                 1114      14        False (0.94, 14.75, 10.7, 23.8)      0 (3.04, 6.38)        5           4                     0                    0         2     44      0       4            0               33
1612068337                 1141      14        False (0.81, 14.75, 10.7, 23.8)      0  (2.72, 6.4)        5           3                     0                    0         2     40      0       2            0               33
1612069337                 1129      14        False (0.94, 14.75, 10.7, 23.8)      0 (2.68, 6.15)        5           2                     0                    1         8     42      0       2            0               30
1612070337                 1075      20        False (0.81, 14.75, 10.7, 23.8)      0 (2.78, 7.13)        6           3                     0                    0         8     44      0       2            0               35

seed 1612066337: fig4b combinations with all six medians within tolerance: none
   high-speed-outliers matches: none

seed 1612067337: fig4b combinations with all six medians within tolerance: none
   high-speed-outliers matches: hw/range/cog-sq/extended30 dist3 reading b (top 36.7 cm/s, distances (np.float64(19.5), np.float64(20.8))); hw/range/cog-sq/extended30 dist2 reading b (top 36.6 cm/s, distances (np.float64(19.4), np.float64(20.8))); env/range/strength-abs/within15 dist3 reading b (top 40.5 cm/s, distances (np.float64(21.5), np.float64(21.6))); env/range
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && cat entries/escalona-vargas-2015/README.md; grep -n "verifications" -A 40 attempts/*.yaml | grep -v "^--$" | head -80; ls schemas
```

```
# Escalona-Vargas et al. (2015) from PhysioNet mmgdb

Tests the findings of [Escalona-Vargas et al. (2015)](https://doi.org/10.1371/journal.pone.0140894) on
[PhysioNet mmgdb 1.0.0](https://physionet.org/content/mmgdb/1.0.0/), which holds the processed uterine
magnetomyogram (32 Hz, filtered, movement removed) of the paper's 25 term subjects, and the positions of the
SARA sensors.

| Claim | Outcome |
|---|---|
| 25 subjects processed, 15 delivering within 3 days | Reproduced |
| Subject 202: delays 1 to 16 s, distances 11 to 26 cm, crossed pairs farther apart | Reproduced (rests on assumptions) |
| Subject average speeds 1.3 to 9.5 cm/s | Reproduced (envelope detection only) |
| Median speeds per quadrant pair | Partially reproduced |
| No difference in speed within an orientation | Reproduced |
| Q1-Q4 and Q3-Q4 differ from both crossed pairs | Reproduced (left-right reading b) |
| Most active segments in Q3-Q4 | Reproduced |
| Most segments with delay in Q3-Q4 | Reproduced (envelope detection only) |
| Q3-Q4 has more segments with delay than every pair but Q1-Q4 | Reproduced (two combinations) |
| Propagation between vertical and horizontal pairs | Reproduced |
| Two high-speed segments near 40 cm/s | Not reproduced |
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
def find(o,k,path=''):
  if isinstance(o,dict):
    for kk,v in o.items():
      if kk==k: print(path+'/'+kk, json.dumps(v)[:2500]); 
      find(v,k,path+'/'+kk)
  elif isinstance(o,list):
    for i,v in enumerate(o): find(v,k,path+f'[{i}]')
find(s,'verifications')
"; grep -n "^  round\|  round:" attempts/allen-2026-01.yaml | head
```

```
/properties/verifications {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {"description": "Whether the verifier agreed that the outputs show the finding and that it is critical.", "type": "boolean"}, "severity": {"description": "The severity the verifier would give, where it differs.", "enum": ["critical", "major", "minor", "none"]}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied.", "type": "string"}}}}}}}
```

**Agent calls Bash**

```bash
head -c 0 /dev/null; python3 -c "import yaml; print(yaml.__version__)"; grep -n "provenance" -A 12 attempts/escalona-vargas-2015-01.yaml | head -5; date -u
```

```
6.0.4
12:provenance:
13-  kind: agent
14-  accountable:
15-    name: CatalystNeuro
16-  agent:
Thu Dec  3 05:29:24 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'PYEOF'
import yaml
P = 'attempts/escalona-vargas-2015-01.yaml'
r = yaml.safe_load(open(P))
O = {o['claim']: o for o in r['outcomes']}

common = [
 "Contraction detection, CoG, delay and bootstrap follow the cited methods (paper, Methods, Recordings, paragraphs 1 and 2, citing Furdea et al. 2009 [ref 26], Furdea et al. 2011 [ref 24] and Govindan et al. 2008 [ref 27]); mmg.py cites the passage for each parameter.",
 "Assumed, as the paper and the cited methods do not say, and run the same way in every combination. Ref 26's clustering and threshold are applied to each sensor's own y(k), as the paper's 'for each sensor' asks, while ref 26 sums y(k) over the sensors and fitted its threshold on such sums; per sensor it marks 74% of sensor-windows, and ref 26 as written (one marker per record) would make every quadrant active in the same windows. The CoG segments are centred before the correlation of ref 24 (eq. 3), which is uninformative on positions that are never near zero; affinity propagation uses scikit-learn's default preference; channels whose SD exceeds 10 times the record's median channel SD are left out (6 channels in 4 records; kept as a variant); +y of the sensor positions is up, with the narrow end of the array at the symphysis (+y down as a variant), and channels named MR are on the subject's right.",
 "The 15 s maximum lag within the window is ref 24's (section II.C) and is run in addition to the claims file's readings of 20 s and 30 s.",
 "Detection reading (b), the envelope threshold, uses 1.5 times the sensor's median window amplitude, a factor chosen here.",
 "Post hoc reading (b), Fisher's LSD, counts a comparison only when the Kruskal-Wallis test is significant at 0.01 (Fisher's protected LSD); the result without that condition is shown as a variant.",
]
no_lag = [d for d in common if not d.startswith("The 15 s")]

O['example-subject-202'].update(
 notes="Under the primary combination (Hilbert-wavelet detection, range split, 3D CoG with Hilbert-amplitude weights, 15 s lag, significant delays, left-right reading a, 3D distance) the 42 segments with delay of subject 202 run from 1.09 to 15.0 s and 11.16 to 23.77 cm, inside 0.9 to 17.6 s and 9.9 to 28.6 cm. Pairs among Q1, Q3 and Q4 hold 52% of them, the crossed pairs have the largest median distances (22.3 and 21.7 cm against 12.8 to 18.2), and reading (b) holds too. 20 of 384 combinations match: the primary pipeline under both left-right readings and distances, and 16 with the envelope detection, 2 of them without the bootstrap filter. The result is fragile: the share of 0.52 is barely over half, and crossed reading (a) holds in 364 of 384 combinations. With the artefact channels kept, the primary combination's shortest distance is 8.9 cm and it does not match, and 8 of 384 combinations match; with +y down 4 match. Under the seed plus 1000 to 4000 the primary combination's shortest delay is 0.94, 0.81, 0.94 and 0.81 s and it does not match, but 14 to 20 bootstrap combinations do under each seed, so the outcome is the same under all five seeds. The 15 s maximum lag cannot give the paper's 16 s delay; the criterion asks only that the delays fall within the widened range.",
 deviations=common + ["Reproduced under 20 of 384 combinations of the readings, as the criterion allows (one combination suffices)."])
O['fig4a-speed-range'].update(
 notes="Under the primary combination the subject averages run from 2.73 to 6.95 cm/s (grand average a; 2.66 to 6.62 under b). Both ends fall within tolerance in 8 of 384 combinations, four pipelines each under both distances, all with the envelope detection (reading b) and no bootstrap filter: range split with scalar strength and 15 s lag (1.28 to 8.64 cm/s, given as measured), median split with 3D CoG and 30 s lag (grand average b, 1.27 to 8.94), median split with scalar strength and 15 s lag (1.38 to 10.14), and median split with scalar strength, squared weights and 20 s lag (1.33 to 9.72). No combination with the Hilbert-wavelet detection of ref 26 matches, and none with the bootstrap filter, run on all 48 pipelines, under any of the five seeds. All subject averages lie inside 1.17 to 10.45 cm/s in 244 combinations; over all combinations the smallest subject average runs from 0.52 to 3.85 cm/s and the largest from 3.10 to 20.62, so a match in 8 is weak evidence. The artefact channels kept give the same 8.",
 deviations=common + ["The outcome rests on detection reading (b), the envelope threshold, whose factor of 1.5 is this attempt's choice; the cited detection of ref 26 does not reproduce the range."])
O['fig4b-median-speeds'].update(
 seed_sensitive=True,
 notes="No combination of 384 puts all six medians within 10% under the claim's seed. Six put five within, all Hilbert-wavelet detection with scalar strength, squared weights and left-right reading (b): range split and 20 s lag without the bootstrap filter (3.53, 4.35, 2.41, 3.15, 3.78 and 2.42 cm/s, given as measured, Q1-Q2 out), range split and 30 s lag with it (4.33, 3.71, 2.16, 3.12, 4.40, 2.23, Q1-Q3 out) and median split and 20 s lag with it (Q1-Q2 out), each under both distances; 20 put four within. The primary combination gives 4.27, 4.39, 3.22, 3.29, 6.74 and 3.22 cm/s, three within. Among bootstrap combinations the best count is 5, 5, 5, 5 and 6 under the five seeds; under the seed plus 4000 the range split with 30 s lag (scalar strength, squared weights, reading b) puts all six within, so the outcome depends on the seed. With +y down the best is 4; with the artefact channels kept, 5.",
 deviations=common)
O['fig4b-no-difference-within-orientation'].update(
 notes="Judged on the primary combination with Tukey-Kramer on Kruskal-Wallis mean ranks at 0.01. Kruskal-Wallis over the six pairs gives H = 18.0, p = 0.0029. The within-orientation comparisons give z = 1.65 (Q1-Q2 against Q3-Q4), 0.68 (Q1-Q4 against Q2-Q3) and -0.49 (Q1-Q3 against Q2-Q4), against a critical 3.36; none is significant by Fisher's LSD either (critical 2.58). Over all 384 combinations Tukey-Kramer finds one within-orientation difference in 8 and none in 376; LSD finds one in 64. Under all five seeds the primary combination finds none. The vertical orientation of the array and the artefact channels do not change it.",
 deviations=common + ["As a claim of absence it is judged on one pipeline, the primary combination, which follows the cited methods; the other combinations are shown as variants."])
O['fig4b-crossed-differ'].update(
 notes="All four comparisons (Q1-Q4 and Q3-Q4 against Q1-Q3 and Q2-Q4) are significant at 0.01 with the crossed pair faster in 56 of 384 combinations, 26 of them by Tukey-Kramer, 46 of the 56 under left-right reading (b), all 56 without the bootstrap filter. Requiring a significant Kruskal-Wallis test for LSD removes none. The first is the primary pipeline without the bootstrap filter under reading (b), where both post hoc tests find all four. Under the primary combination the crossed pairs are faster in all four comparisons (z = -2.03 to -2.94), none significant by Tukey-Kramer and one by LSD. Two or three are significant in 94 combinations and fewer in 234. Of the 56, 2 also put five fig4b medians within tolerance and 16 none. Under the other seeds 2 to 8 bootstrap combinations also match; with +y down 26 combinations match, with the artefact channels kept 56.",
 deviations=common + ["The outcome rests mostly on left-right reading (b), Q1 upper on the subject's left; the paper's Fig 3a, which fixes it, was not seen, and the dataset does not say which side is which."])
O['fig5-more-active-q3q4'].update(
 notes="Summed over subjects, Q3-Q4 has more windows with over 20% of sensors active in both quadrants than every other pair under all 8 combinations of detection, split and left-right reading (primary pipeline 750 against 726 to 735; envelope detection with range split 138 against 86 to 106). By the median over subjects it is on top in 6 of 8. With the Hilbert-wavelet detection 4402 of 4770 pair windows are over 20%, so the margins are small; per sensor that detection marks 74% of sensor-windows, and every window of the 7.2% of sensors whose SNR exceeds 8.3. The '< 20%' class totals 356 windows under reading (a) and 43 under reading (b) in the primary pipeline. With +y down the result holds in 0 of 8: the pair at the narrow end of the array, labelled Q1-Q2 here, is on top in all 8, so the outcome rests on taking that end as lower. With the artefact channels kept it holds in 8 of 8.",
 deviations=no_lag + ["The outcome rests on the assumption that +y is up, with the narrow end of the array at the symphysis; the dataset does not say, and with +y down the claim does not hold."])
O['fig6a-more-delay-q3q4'].update(
 notes="Q3-Q4 has the most segments with delay by the total in 80 of 192 combinations and by the median in 44, together 84: 76 with the envelope detection and 8 with the Hilbert-wavelet detection, these 8 all with the bootstrap filter; 38 of the 84 use the filter (for example envelope detection, range split, 3D CoG, 15 s lag, no filter, 122 against 79 to 102). Under the primary combination it has 181 against 132 to 196 (Q2-Q3 most), and without the filter 648 against 558 to 714. Under the five seeds 38 to 44 bootstrap combinations match. With +y down 6 of 192 match; with the artefact channels kept 80.",
 deviations=common + ["The outcome rests on the assumption that +y is up (with +y down 6 of 192 combinations match), and mostly on the envelope detection; the cited detection of ref 26 marks 74% of sensor-windows contractile, so nearly every window is active in every pair."])
O['fig6b-delay-count-test'].update(
 notes="Q3-Q4 has significantly more segments with delay than Q1-Q2, Q1-Q3, Q2-Q3 and Q2-Q4, and not than Q1-Q4, by Fisher's protected LSD in 1 of 192 combinations (envelope detection, median split, 3D CoG with squared weights, 30 s lag, no bootstrap filter, left-right reading b; Kruskal-Wallis p = 0.0005); in it Q3-Q4 is also on top in fig6a. The same with a 20 s lag meets it only without the Kruskal-Wallis condition (p = 0.0125). Tukey-Kramer never finds more than two of the four. At least two of the four are significant in 9 combinations. Under the primary combination Kruskal-Wallis gives p = 0.11 and no comparison is significant. No bootstrap combination matches under any seed. With +y down no combination matches and none partly; with the artefact channels kept the same one matches.",
 deviations=common + ["Reproduced under 1 of 192 combinations, by post hoc reading (b) only, and resting on the assumption that +y is up (with +y down no combination matches)."])
O['multidirectional-propagation'].update(
 notes="Every horizontal and vertical pair has segments with delay in all 192 combinations; the fewest in such a pair, summed over subjects, is 10. Under the primary combination the counts are 132 (Q1-Q2), 181 (Q3-Q4), 164 (Q1-Q4) and 196 (Q2-Q3). The vertical orientation of the array does not change which pairs are horizontal or vertical, and the artefact channels kept give 192 of 192.",
 deviations=common)
O['high-speed-outliers'].update(
 seed_sensitive=True,
 notes="No combination of 384 meets every part under the claim's seed. Under the primary combination 36 segments exceed 20 cm/s (reading a, given as measured) and 12 exceed 30 cm/s (reading b); the fastest is 39.26 cm/s (subject 218, Q2-Q4, delay 0.56 s, 22.1 cm). Over combinations 1 to 164 segments exceed 20 cm/s and 0 to 49 exceed 30 cm/s. Eight pipelines give exactly two segments over a threshold; the one with a top speed in 36 to 44 cm/s (Hilbert-wavelet detection, range split, 3D CoG, 30 s lag, significant delays, reading b, 36.3 cm/s) has distances of 21.6 and 23.0 cm, outside 18 to 22; the five whose distances fall in 18 to 22 cm top out at 30.3 to 34.9 cm/s. Under each of the four other seeds the Hilbert-wavelet detection with range split, 3D CoG with squared weights, 30 s lag and significant delays meets every part under reading (b) (top 36.7 cm/s, distances 19.5 and 20.8 cm), and under the seed plus 1000 also the envelope detection with range split, scalar strength and 15 s lag (40.5 cm/s, 21.5 and 21.6 cm), so the outcome depends on the seed.",
 deviations=common)

F = r['findings']
F[1]['severity'] = 'major'
F[1]['statement'] = ("The sensor positions (record sensorpositions, x, y, z in cm) carry no orientation; its only comment is 'SARA sensors', and neither the headers, the project page nor the figures figure1.png and figure2.png (axes X, Y, Z in cm and channel names only) say which axis points to the fundus or which side is the subject's right. The paper's quadrants (Q1 and Q2 upper, Q3-Q4 the lower pair, and which side is Q1) cannot be placed on the array from the dataset alone. The channel names (MR at negative x, ML at positive x) and the array's narrowing towards row A suggest an orientation but do not state it, and the paper's findings on the lower pair change with it: with +y down, the pair found most active here is the upper one.")
F[4]['statement'] = F[4]['statement'].replace(
 "(5) Where were the quadrant boundaries drawn, and which side of the array is Q1 (Fig 3a)?",
 "(5) Where were the quadrant boundaries drawn, which end of the array (in the sensorpositions coordinates) was at the symphysis, and which side is Q1 (Fig 3a)?")
F[4]['statement'] = F[4]['statement'].replace(
 "Applied so, it marks 74% of sensor-windows contractile in these records, and nearly every window is active in every quadrant;",
 "Applied so, it marks 74% of sensor-windows contractile in these records, and nearly every window is active in every quadrant; ref 26 sums y(k) over all sensors before the threshold, which gives one marker for the whole array;")
assert "which end of the array" in F[4]['statement'] and "sums y(k)" in F[4]['statement']

BY = "Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)"
res = [
 ("cohort", "reproduced", "Cells 5 and 23 match the 25 subject IDs to Table 1, and gestational age runs from 37w0d to 40w3d. Reading (b), fewer than 3 days, gives 15, the claimed value; reading (a) gives 16. The 36 recordings and 11 exclusions are not deposited and so are untestable, which the criterion accepts.",
  "No change."),
 ("example-subject-202", "reproduced", "The primary combination passes in cell 25: delays 1.09 to 15.0 s, distances 11.2 to 23.8 cm, Q1/Q3/Q4 share 0.52, crossed (a) and (b) both hold. 8 of 220 combinations match. The result is fragile: the share of 0.52 is barely over half; the primary passes only under the claim's own seed (cell 49), because under other seeds the shortest delay is 0.81 to 0.94 s; and it fails with the artefact channels kept (cell 25 variant, shortest distance 8.9 cm). Crossed (a) holds in all 220 combinations, so it follows from the geometry and does not discriminate. (Problems 5 to 7) The keep-bad variant was run only on the primary; the 15 s lag cannot produce the paper's 16 s delay, though the range test passes; the primary matches under 1 of 5 seeds.",
  "The bootstrap now runs on all 48 pipelines and 20 of 384 combinations match, 16 of them with the envelope detection. The keep-bad variant now runs on all 48 pipelines with and without the bootstrap (8 of 384 match with the channels kept), and +y down is run as a variant (4 match). The notes and conclusion state the fragility (share 0.52, crossed reading a in 364 of 384, the primary only under the claim's seed with 14 to 20 other bootstrap combinations matching under each seed) and that the 15 s lag cannot give 16 s while the criterion asks only that delays fall within the range. Outcome unchanged."),
 ("fig4a-speed-range", "reproduced", "8 of 220 combinations meet the criterion in cell 28, for example env/range/strength-abs/within15, which gives 1.28 to 8.64 cm/s. These are 4 distinct pipelines, all using envelope detection without the bootstrap. The primary gives 2.73 to 6.95 cm/s. Over all combinations the smallest subject average spans 0.70 to 3.85 and the largest 3.10 to 20.10, so one match out of many is weak evidence.",
  "The matching combinations are listed (cell for fig4a) and named in the notes. With the bootstrap on all 48 pipelines, 8 of 384 combinations match, the same 8; over all combinations the smallest subject average spans 0.52 to 3.85 and the largest 3.10 to 20.62 cm/s, and the notes say a match in 8 is weak evidence. Outcome unchanged."),
 ("fig4b-median-speeds", "partially_reproduced", "At best 5 of 6 medians are within tolerance (hw/range/strength-sq/within20, no bootstrap, left-right (b); cell 31), and no combination gets all 6. The primary gets 3 of 6, with Q2-Q4 at 6.74 against 4.06. (Problem 3) The bootstrap reading was run on just 7 of the 48 pipelines; the 41 untested combinations could change the outcome.",
  "The bootstrap now runs on all 48 pipelines under all five seeds. Under the claim's seed the best is still 5 of 6 (6 combinations, 2 of the 3 pipelines with the bootstrap). Under the seed plus 4000 one bootstrap combination (hw/range/strength-sq/extended30, reading b) puts all six within, so seed_sensitive is now true; the outcome stays partially reproduced, as the protocol takes the outcome under the claim's own seed."),
 ("fig4b-no-difference-within-orientation", "reproduced", "Under the primary combination with Tukey-Kramer, none of the three within-orientation comparisons is significant: largest |z| 1.65 against a critical 3.36 (cell 34). 212 of 220 combinations agree.",
  "With the bootstrap on all 48 pipelines, 376 of 384 combinations find no within-orientation difference by Tukey-Kramer. Outcome unchanged."),
 ("fig4b-crossed-differ", "reproduced", "All four comparisons are significant with the crossed pairs faster in 56 of 220 combinations, 26 of them by Tukey-Kramer (cell 37). The primary has 0 by Tukey-Kramer and 1 by LSD. 46 of the 56 are under left-right reading (b).",
  "LSD now requires a significant Kruskal-Wallis test (Fisher's protected LSD), which removes none of the 56. With the bootstrap on all 48 pipelines, 56 of 384 match, all without the bootstrap filter; with +y down 26 match. A new cell shows that of the 56, 2 also put five fig4b medians within tolerance. Outcome unchanged."),
 ("fig5-more-active-q3q4", "reproduced", "Q3-Q4 has the largest total in all 8 detection x split x left-right cases (cell 39). Under the cited detector the margin is small (750 against 735) because almost every window is active (problem 1). (Problem 2) Up and down are assumed (+y toward the fundus) and never run the other way; flipping them makes Q3-Q4 the upper pair, which bears directly on fig5, fig6a and fig6b. The dataset's figure1.png and figure2.png were not inspected for orientation.",
  "The per-sensor SNR and threshold are now printed: 7.2% of sensors have SNR over 8.3 and every window marked, and ref 26 as written (summed over sensors) marks 488 of 795 windows but gives one marker per record, which cannot make pairs differ; the per-sensor use is kept as the reading closest to the paper's 'for each sensor' and is stated as an assumption. figure1.png and figure2.png were inspected (axes and channel names only, no body orientation), and +y down is run as a variant: there the claim holds in 0 of 8 cases (the narrow-end pair on top). The outcome is kept, marked as resting on the assumption that +y is up, which is now stated as a deviation; the orientation finding is raised to major."),
 ("fig6a-more-delay-q3q4", "reproduced", "46 of 110 combinations meet it, all with envelope detection; 0 of 60 with the cited Hilbert-wavelet detector do (cell 41). The primary has Q2-Q3 on top (196 against 181). (Problem 1) The cited detector saturates and marks 74% of sensor-windows, which explains why fig6a fails in all 60 Hilbert-wavelet combinations.",
  "With the bootstrap on all 48 pipelines, 84 of 192 combinations match, 8 of them with the Hilbert-wavelet detection (all with the bootstrap filter); the matches are listed. With +y down 6 of 192 match. The detector's behaviour per sensor is shown (see fig5). Outcome unchanged."),
 ("fig6b-delay-count-test", "reproduced", "2 of 110 combinations meet it, both env/median/cog-sq, left-right (b), no bootstrap, uncorrected LSD only (cell 43). One of the two (within20) has Kruskal-Wallis p = 0.0125, above 0.01, so a protected LSD would not run; only extended30 (p = 0.0005) stands. Tukey-Kramer never finds more than 1 of the 4. This rests on a single combination.",
  "LSD now counts a comparison only when Kruskal-Wallis is significant at 0.01; the within20 combination drops out and 1 of 192 matches (extended30, p = 0.0005), with the unprotected result shown as a variant. With the bootstrap on all 48 pipelines Tukey-Kramer finds at most 2 of the 4. With +y down no combination matches. The outcome is kept, as the criterion's reading (b) is met, with the notes saying it rests on one combination and on +y up."),
 ("multidirectional-propagation", "reproduced", "Every horizontal and vertical pair has segments with delay in all 110 combinations; the smallest total is 23 (cell 45).",
  "With the bootstrap on all 48 pipelines all 192 combinations hold; the smallest total is now 10. Outcome unchanged."),
 ("high-speed-outliers", "not_reproduced", "0 of 220 combinations match (cell 47). Where exactly two segments qualify, either the distances are 21.6 to 23.0 cm (outside 18 to 22) or the top speed is 31 to 35 cm/s (below 36). The primary has 36 segments over 20 cm/s and 12 over 30 cm/s. 41 of the 48 pipelines were never run with the bootstrap filter (problem 3).",
  "The bootstrap now runs on all 48 pipelines under all five seeds. Under the claim's seed 0 of 384 match. Under each of the other four seeds hw/range/cog-sq/extended30 with significant delays matches under reading (b) (36.7 cm/s, distances 19.5 and 20.8 cm), so seed_sensitive is now true. The outcome stays not reproduced, as the protocol takes the outcome under the claim's own seed."),
]
r['verifications'] = [{
 'date': '2026-12-03', 'kind': 'agent', 'by': BY,
 'reviewed': "The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier tested _corr_valid, hdcc_within and kw_posthoc on synthetic inputs and the detection helper on synthetic noise. It had no attempt record and took the claims from the claims file. Its report is transcripts/escalona-vargas-2015/verifier-1-report.md.",
 'results': [{'claim': c, 'agrees': True, 'outcome': o, 'reason': rs, 'response': rp} for c, o, rs, rp in res],
}]
yaml.safe_dump(r, open(P, 'w'), sort_keys=False, width=110, allow_unicode=True)
PYEOF
python3 $TMPDIR/rec.py && git diff --stat attempts/ && python tools/entry.py check entries/escalona-vargas-2015 2>&1 | tail -5
```

```
attempts/escalona-vargas-2015-01.yaml | 785 +++++++++++++++++++++-------------
 1 file changed, 491 insertions(+), 294 deletions(-)
0 error(s)
```

**Agent calls Bash**

```bash
ls tools; git diff attempts/ | head -30
```

```
__pycache__
agent_run.py
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_reuse_targets.py
build_site.py
build_targets.py
changed_entries.py
claims_check.py
colab.py
contributors.py
conversion_issue.py
datasets.py
entry.py
flagged.py
get_papers.sh
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
class D(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False):
        return super().increase_indent(flow, False)
    def ignore_aliases(self, data): return True
P='attempts/escalona-vargas-2015-01.yaml'
r=yaml.safe_load(open(P))
open(P,'w').write(yaml.dump(r, Dumper=D, sort_keys=False, width=110, allow_unicode=True))
E
git diff --stat attempts/; python tools/entry.py check entries/escalona-vargas-2015 2>&1 | tail -3; grep -rn "def check\|attempt" tools/entry.py | grep -i "def \|schema" | head
```

```
attempts/escalona-vargas-2015-01.yaml | 647 +++++++++++++++++++++++-----------
 1 file changed, 442 insertions(+), 205 deletions(-)
0 error(s)
110:def lookup(index: dict, attempt: dict):
179:def check(entry_dir: Path) -> Report:
```

**Agent calls Bash**

```bash
python3 - <<'E'
P='entries/escalona-vargas-2015/README.md'
s=open(P).read()
rep=[("| Subject 202: delays 1 to 16 s, distances 11 to 26 cm, crossed pairs farther apart | Reproduced (rests on assumptions) |",
      "| Subject 202: delays 1 to 16 s, distances 11 to 26 cm, crossed pairs farther apart | Reproduced (rests on assumptions, 20 of 384 combinations) |"),
("| Median speeds per quadrant pair | Partially reproduced |","| Median speeds per quadrant pair | Partially reproduced (all six match under one other bootstrap seed) |"),
("| Most active segments in Q3-Q4 | Reproduced |","| Most active segments in Q3-Q4 | Reproduced (rests on the array's assumed orientation) |"),
("| Most segments with delay in Q3-Q4 | Reproduced (envelope detection only) |","| Most segments with delay in Q3-Q4 | Reproduced (mostly with the envelope detection) |"),
("| Q3-Q4 has more segments with delay than every pair but Q1-Q4 | Reproduced (two combinations) |","| Q3-Q4 has more segments with delay than every pair but Q1-Q4 | Reproduced (one combination; rests on the assumed orientation) |"),
("| Two high-speed segments near 40 cm/s | Not reproduced |","| Two high-speed segments near 40 cm/s | Not reproduced (matches under the four other bootstrap seeds) |"),
("most outcomes hold under some combinations only.","most outcomes hold under some combinations only. Two assumptions are also run the other way: the array's\nvertical orientation, on which the findings about the lower pair Q3-Q4 depend, and the exclusion of\nartefact channels."),
("recordings deposited twice; sensor positions and channel names; channel artefacts.","recordings deposited twice; sensor positions and channel names; channel artefacts; the per-sensor SNR on\nwhich the cited contraction detection depends."),
]
for o,n in rep:
    assert o in s,o[:40]; s=s.replace(o,n)
open(P,'w').write(s)
P='entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'
import json
nb=json.load(open(P))
for c in nb['cells']:
    s=''.join(c['source'])
    o='(top {r.max_speed:.1f} cm/s, distances {r.high_dist_range})'
    if o in s:
        c['source']=s.replace(o,'(top {r.max_speed:.1f} cm/s, distances {r.high_dist_range[0]:.1f} and {r.high_dist_range[1]:.1f} cm)').splitlines(keepends=True)
        print('fixed')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
date -u
```

```
fixed
Thu Dec  3 05:31:02 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/escalona-vargas-2015 2>&1 | grep -v Warning | tail -3; date -u
```

```
Installed kernelspec registry-escalona-vargas-2015 in executed/escalona-vargas-2015/.venv/share/jupyter/kernels/registry-escalona-vargas-2015
0 error(s)
pass  reproduce_escalona_vargas_2015.ipynb  (2343 s)
Thu Dec  3 06:10:22 UTC 2026
```

**Agent**

Run passed. Verifying the conclusion numbers against this final executed copy.

**Agent calls Bash**

```bash
cd executed/escalona-vargas-2015 && python3 - <<'E'
import json,re
nb=json.load(open('reproduce_escalona_vargas_2015.ipynb'))
allout=''
for c in nb['cells']:
    for o in c.get('outputs',[]):
        allout+=''.join(o.get('text') or o.get('data',{}).get('text/plain',''))
for k in ['matching: 20','matching: 8','5: 6 ; 4: 20','{0: 376, 1: 8}','{0: 320, 1: 64}','all four (either post hoc): 56','with 4 by Tukey-Kramer: 26','two or three: 94','top by total: 80 ; by median: 44',"{'env': 76, 'hw': 8}","{'all': 46, 'sig': 38}",'matching: 1','{0: 160, 1: 30, 2: 2}','smallest total over subjects of a horizontal or vertical pair, over combinations: 10','reading (a) 1 to 164, reading (b) 0 to 49','inside 1.17 to 10.45 cm/s: 244','0.52 to 3.85; of the largest: 3.10 to 20.62','488 of 795','over 8.3: 0.075','median 2.83','crossed (a) in 364','{0: 16, 1: 12, 2: 6, 3: 10, 4: 10, 5: 2}','distances 19.5 and 20.8 cm','hw/range/strength-sq/extended30 b dist3','notebook ran in']:
    i=allout.find(k); print('OK ' if i>=0 else 'MISSING', k, allout[i:i+60].replace('\n',' ') if k=='notebook ran in' else '')
E
```

```
OK  matching: 20 
OK  matching: 8 
OK  5: 6 ; 4: 20 
OK  {0: 376, 1: 8} 
OK  {0: 320, 1: 64} 
OK  all four (either post hoc): 56 
OK  with 4 by Tukey-Kramer: 26 
OK  two or three: 94 
OK  top by total: 80 ; by median: 44 
OK  {'env': 76, 'hw': 8} 
OK  {'all': 46, 'sig': 38} 
OK  matching: 1 
OK  {0: 160, 1: 30, 2: 2} 
OK  smallest total over subjects of a horizontal or vertical pair, over combinations: 10 
OK  reading (a) 1 to 164, reading (b) 0 to 49 
OK  inside 1.17 to 10.45 cm/s: 244 
OK  0.52 to 3.85; of the largest: 3.10 to 20.62 
OK  488 of 795 
OK  over 8.3: 0.075 
OK  median 2.83 
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python tools/entry.py check entries/escalona-vargas-2015 2>&1 | tail -2; git status --short | head; grep -n "\—\|rather" attempts/escalona-vargas-2015-01.yaml entries/escalona-vargas-2015/README.md entries/escalona-vargas-2015/mmg.py | head; python3 -c "
import json;nb=json.load(open('entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb'))
s=''.join(''.join(c['source']) for c in nb['cells'] if c['cell_type']=='markdown'); print('emdash' , '—' in s, 'rather', 'rather' in s)"
```

```
0 error(s)
 M attempts/escalona-vargas-2015-01.yaml
 M entries/escalona-vargas-2015/README.md
 M entries/escalona-vargas-2015/mmg.py
 M entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
emdash False rather False
```

**Agent**

No outcome changed in this round. The entry passes `python tools/entry.py all` (the last run took 39 minutes with 0 errors), I checked the conclusions against that run's output, and the round is recorded under `verifications` in `attempts/escalona-vargas-2015-01.yaml`. The verifier agreed with all 11 outcomes.

**Outcomes**
- All 11 stay as they were. With the bootstrap now run on every pipeline, two claims turn out to depend on the random seed, so I set `seed_sensitive: true` on them:
  - **fig4b-median-speeds:** under the claim's own seed the best is still 5 of 6 medians, so it stays partially reproduced. Under the seed plus 4000, one bootstrap combination gets all 6.
  - **high-speed-outliers:** under the claim's own seed none of 384 combinations matches, so it stays not reproduced. Under each of the four other seeds one combination matches every part (top speed 36.7 cm/s, distances 19.5 and 20.8 cm).
- **fig6b-delay-count-test** now rests on one combination, not two (the protected LSD below drops the second). It stays reproduced, noted as fragile.

**What I changed for each point in the report**
1. **Detector saturation:** the notebook now prints each sensor's SNR and threshold. 7.2% of sensors have every window marked. It also prints the cited detection as written, summed over all sensors: that marks 488 of 795 windows but gives one marker per record, so every quadrant would be active in the same windows and the Fig 5 counts could not differ between pairs. I kept detection per sensor, which is what the paper's "for each sensor" asks for, and now state it as an assumption. The 1.2 to 9 range in the cited paper is its noise scale, not its SNR.
2. **Array orientation:** I looked at `figure1.png` and `figure2.png` outside the notebook. They show axes and channel names only, nothing about the body. The notebook now also runs the array upside down (+y down). That variant decides two claims:
   - fig5 holds in 0 of 8 cases and fig6b in none, so both rest on the assumption that +y is up. This is now a stated deviation and marked `assumed`.
   - I raised the finding that the orientation is undocumented from minor to major, and added the question to the paper's authors.
3. **Bootstrap on every pipeline:** it now runs on all 48 pipelines under all five seeds. To fit the time, the 50 surrogates are computed in one batch, which gives the same results about three times faster. The combinations now total 384.
4. **Protected LSD:** an LSD comparison now counts only when the Kruskal-Wallis test is significant at 0.01. The unprotected result is shown as a variant.
5. **Artefact channels:** the variant that keeps them now runs on all 48 pipelines, with and without the bootstrap. No outcome changes.
6. **15 s maximum lag:** the notes now say it cannot give the paper's 16 s delay, and that the criterion only asks for delays inside the range.
7. **Seeds:** the notes give the per-seed results for subject 202.
- From the verifier's "not checked" list: the matching combinations for fig4a and fig6a are now printed, and a new cell shows whether combinations that pass a claim also pass the claim it depends on.
- The README, the notebook summary and the helper's docstring are updated to match.

**What I did not do**
- I added nothing to `questions/escalona-vargas-2015.yaml`, because the report names no place where the claims file misreads the paper.
- I did not check the cited bootstrap rule against its source, or MATLAB's tie handling in the post hoc test. The verifier also left both unchecked.
- `runtime_minutes` in `entry.yaml` still says 35, but the last two runs took 35 and 39 minutes. Editing it would make the next run a real one, so I left it.
- Untracked files in the repository root (`.bashrc`, `.gitconfig` and others) are not mine and I left them alone. Nothing is committed.

## End of run

60 turns, 129 minutes, $5.40 at API prices, result: success.
