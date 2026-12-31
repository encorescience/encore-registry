# brennan-2016 · author-revise-2 · run 52928868598

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/brennan-2016/verifier-2-report.md; ls -la entries/brennan-2016 paper transcripts/brennan-2016 questions; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7fad57f3-682c-447a-9d11-e52134787029/tool-results/b10jr7ah7.txt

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

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7fad57f3-682c-447a-9d11-e52134787029/tool-results/b4wlhbae7.txt

Preview (first 2KB):
Thu Dec 31 08:26:43 UTC 2026
# Verifier report, round 2: brennan-2016-01

I read the outputs and code and did not re-run anything. Cell numbers are those of the current notebook.

## 1. Outcomes and assumptions

**The record has 25 outcomes: 7 reproduced, 8 partially reproduced and 10 not reproduced. I agree with all 25 as the result of the stated main reading.** They match the printed verdicts (cells 21 to 101, and cell 104) and the criteria as coded in `judge` and `judge_maps`. For `fig5-word-rate-localizer` my agreement is conditional (second bullet below).

18 outcomes carry `assumed: true`. My view of each assumption:

- **Frequency and breaks orthogonal to Word Rate, reading (b): stated and reasonable, but the support is weaker than the text says.**
  - The match to r = −0.54 also depends on dropping the clitics. With clitics added, reading (b) gives −0.031, not −0.517 (cell 24). No text says this.
  - Cell 29 in turn defends dropping clitics by "five of six values against four". That holds only under (b); under (a) it is four against four. The two choices support each other.
  - The −0.54 concerns the predictors. The six region outcomes that change do so because the localizer picks different spheres. With the same regions, the largest change in a nested p is 0.024 and in a coefficient 0.010 (cell 30). The text never says this.
- **The same assumption for `fig5-word-rate-localizer`: incompletely stated.**
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7fad57f3-682c-447a-9d11-e52134787029/tool-results/b4wlhbae7.txt"
}
```

```
1	Thu Dec 31 08:26:43 UTC 2026
2	# Verifier report, round 2: brennan-2016-01
3	
4	I read the outputs and code and did not re-run anything. Cell numbers are those of the current notebook.
5	
6	## 1. Outcomes and assumptions
7	
8	**The record has 25 outcomes: 7 reproduced, 8 partially reproduced and 10 not reproduced. I agree with all 25 as the result of the stated main reading.** They match the printed verdicts (cells 21 to 101, and cell 104) and the criteria as coded in `judge` and `judge_maps`. For `fig5-word-rate-localizer` my agreement is conditional (second bullet below).
9	
10	18 outcomes carry `assumed: true`. My view of each assumption:
11	
12	- **Frequency and breaks orthogonal to Word Rate, reading (b): stated and reasonable, but the support is weaker than the text says.**
13	  - The match to r = −0.54 also depends on dropping the clitics. With clitics added, reading (b) gives −0.031, not −0.517 (cell 24). No text says this.
14	  - Cell 29 in turn defends dropping clitics by "five of six values against four". That holds only under (b); under (a) it is four against four. The two choices support each other.
15	  - The −0.54 concerns the predictors. The six region outcomes that change do so because the localizer picks different spheres. With the same regions, the largest change in a nested p is 0.024 and in a coefficient 0.010 (cell 30). The text never says this.
16	- **The same assumption for `fig5-word-rate-localizer`: incompletely stated.**
17	  - Results 3.3, paragraph 1, says the predictors were entered "along with non-syntactic control predictors, including the language localizer Word Rate predictor after being residualized against lower-level covariates".
18	  - The sentence is ambiguous. If it applies to Word Rate, the map tests Word Rate's unique effect, which is what reading (a) estimates.
19	  - Reading (a) gives not reproduced as adopted, and reproduced at mid-volume.
20	  - The claims file, the notebook and the record all omit this passage, and I 
[... 507 more lines not kept]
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
ls -la entries/brennan-2016 paper transcripts/brennan-2016 questions tools; wc questions/brennan-2016.yaml entries/brennan-2016/*; df -h . | tail -1; nproc; free -g
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7fad57f3-682c-447a-9d11-e52134787029/tool-results/b1o4e6chu.txt

Preview (first 2KB):
entries/brennan-2016:
total 320
drwxr-xr-x   2 runner runner   4096 Dec 31 08:09 .
drwxr-xr-x 756 runner runner  32768 Dec 31 08:09 ..
-rw-r--r--   1 runner runner   3584 Dec 31 08:09 README.md
-rw-r--r--   1 runner runner  51655 Dec 31 08:09 alice.py
-rw-r--r--   1 runner runner    919 Dec 31 08:09 entry.yaml
-rw-r--r--   1 runner runner  98654 Dec 31 08:09 reproduce_brennan_2016.ipynb
-rw-r--r--   1 runner runner     83 Dec 31 08:09 requirements.in
-rw-r--r--   1 runner runner 117402 Dec 31 08:09 requirements.lock.txt

paper:
total 80
drwxr-xr-x  2 runner runner  4096 Dec 31 08:26 .
drwxr-xr-x 21 runner runner  4096 Dec 31 08:26 ..
-rw-r--r--  1 runner runner 72001 Dec 31 08:26 10.1016-j.bandl.2016.04.008.txt
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/brennan-2016.yaml entries/brennan-2016/README.md entries/brennan-2016/entry.yaml; ls -la executed/brennan-2016* attempts/brennan*; cat transcripts/brennan-2016/author-revise-1-report.md; grep -n "fig5-word-rate-localizer" -A75 claims/brennan-2016.yaml | head -120
```

```
paper: doi:10.1016/j.bandl.2016.04.008
questions:
- claim: predictor-correlations
  asked: '2026-12-31'
  question: The criterion of fig4-cfg-surprisal-all-rois, which this claim uses for its predictors, says
    'Only the syntactic predictors are orthogonalised'. The paper says that all syntactic predictors were;
    it does not say 'only'. Its own r of -0.54 between cfg.surp and word frequency suggests that word
    frequency was too. Should the criterion list, as a second reading, word frequency and prosodic breaks
    also made orthogonal to Word Rate?
  passage: We orthogonalize all syntactic predictors against this baseline, after it has been convolved
    with the HRF (Methods 2.4.2). The cfg.surp model was anti-correlated with unigram frequency (r = −0.54)
    (Methods 2.5).
  why: With frequency orthogonal to Word Rate the correlation is -0.517, within tolerance of -0.54; without
    it, -0.082. The claim stays partially reproduced, as cfg.surp with 3gram.p is 0.384 either way.
  answer: 'Amended. The word ''Only'' said more than the paper does. Methods 2.4.2 says "We
    orthogonalize all syntactic predictors against this baseline" and the Figure 2E legend describes
    the same step, but neither says how word frequency and prosodic breaks were treated. Point (4)
    of fig4-cfg-surprisal-all-rois now gives two readings, (a) these two not orthogonalised, which
    the wording favours, and (b) both made orthogonal to Word Rate. The r of -0.54 bears on (b) but
    does not prove it, since the paper does not say how word frequency was centred or built. This
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/brennan-2016-01.yaml | wc; head -c 60000 attempts/brennan-2016-01.yaml > $TMPDIR/a.txt; cat paper/*.txt | grep -n -i "residualiz\|orthogonal\|Word Rate"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "attempts/brennan-2016-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: brennan-2016-01
3	datasets:
4	- archive: openneuro
5	  id: ds002322
6	  version: 1.0.4
7	  doi: 10.18112/openneuro.ds002322.v1.0.4
8	  relation: primary
9	paper: doi:10.1016/j.bandl.2016.04.008
10	date: '2026-12-31'
11	entry: brennan-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1195 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/brennan-2016/reproduce_brennan_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (76.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7fad57f3-682c-447a-9d11-e52134787029/tool-results/bg3g26a9k.txt

Preview (first 2KB):
##### 0 markdown 
# Reproducing Brennan et al. (2016) from OpenNeuro ds002322

**Paper.** Brennan JR, Stabler EP, Van Wagenen SE, Luh WM, Hale JT (2016). Abstract linguistic
structure correlates with temporal activity during naturalistic comprehension. *Brain and Language*
157, 81-94. [doi:10.1016/j.bandl.2016.04.008](https://doi.org/10.1016/j.bandl.2016.04.008). The claims
file was written from the accepted manuscript in PubMed Central (PMC4893969). The supplement was not
supplied, so Tables S1 to S8 were not available to the claims file or to this analysis.

**Dataset.** [ds002322](https://openneuro.org/datasets/ds002322/versions/1.0.4), snapshot 1.0.4,
doi:10.18112/openneuro.ds002322.v1.0.4. The paper names no deposit, so the most recent snapshot is
pinned. The file `CHANGES` says that 1.0.1 added the word annotations and 1.0.4 replaced the audio file;
the damaged file described below has the same checksum in all five snapshots.

**What it holds.** Raw fMRI of 26 participants, the authors' SPM8 preprocessed images for 23 of them, the
audio, and the authors' word by word values of all nine syntactic predictors, word frequency and
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - > $TMPDIR/nb.txt <<'E'
import json
nb=json.load(open('executed/brennan-2016/reproduce_brennan_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
    if c['cell_type']=='code':
        print("---OUT"); 
        for o in c['outputs']: print(''.join(o.get('text',o.get('data',{}).get('text/plain',''))))
E
wc $TMPDIR/nb.txt; echo $TMPDIR; cat executed/brennan-2016/result.json executed/brennan-2016/.clean-run.json; grep -n "^##### 5[0-9]\|^##### 3[0-9]" $TMPDIR/nb.txt
```

```
2457  24515 185595 /tmp/claude-1001/nb.txt
/tmp/claude-1001
{
 "entry": "brennan-2016",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_brennan_2016.ipynb",
   "ok": true,
   "seconds": 812,
   "error": null
  }
 ]
}
{
 "entry": "brennan-2016",
 "hash": "53ad83cf47acd83cf682212a2678d0333df3a946276713a2085d788ca3a524a5",
 "finished": 1798703055,
 "results": [
  {
[... 27 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 950,
 "allow_large": true
}
```

```
1	
2	##### 0 markdown 
3	# Reproducing Brennan et al. (2016) from OpenNeuro ds002322
4	
5	**Paper.** Brennan JR, Stabler EP, Van Wagenen SE, Luh WM, Hale JT (2016). Abstract linguistic
6	structure correlates with temporal activity during naturalistic comprehension. *Brain and Language*
7	157, 81-94. [doi:10.1016/j.bandl.2016.04.008](https://doi.org/10.1016/j.bandl.2016.04.008). The claims
8	file was written from the accepted manuscript in PubMed Central (PMC4893969). The supplement was not
9	supplied, so Tables S1 to S8 were not available to the claims file or to this analysis.
10	
11	**Dataset.** [ds002322](https://openneuro.org/datasets/ds002322/versions/1.0.4), snapshot 1.0.4,
12	doi:10.18112/openneuro.ds002322.v1.0.4. The paper names no deposit, so the most recent snapshot is
13	pinned. The file `CHANGES` says that 1.0.1 added the word annotations and 1.0.4 replaced the audio file;
14	the damaged file described below has the same checksum in all five snapshots.
15	
16	**What it holds.** Raw fMRI of 26 participants, the authors' SPM8 preprocessed images for 23 of them, the
17	audio, and the authors' word by word values of all nine syntactic predictors, word frequency and
18	prosodic breaks. It does not hold the movement parameters, the sound power predictor, or the regions.
19	
20	**Outside inputs.** SPM8's T1 template (`spm/spm8`, commit 29d67c0), for one variant. The Harvard-Oxford probabilistic atlas the paper names (copy in
[... 930 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 951,
 "limit": 760,
 "allow_large": true
}
```

```
951	##### 32 markdown 
952	## One predictor at a time (Figure 4)
953	
954	##### 33 markdown 
955	### fig4-cfg-surprisal-all-rois
956	
957	**Claim.** Taken alone with the non-syntactic predictors, CFG surprisal is a significant predictor of the BOLD timecourse in all six regions.
958	
959	> CFG surprisal estimates were significant in all six ROIs.
960	
961	(Results, 3.2 fMRI Region of Interest Results, paragraph 1; Figure 4)
962	
963	##### 34 code ['claim:fig4-cfg-surprisal-all-rois']
964	show("Main reading, 95% Wald interval", A.ROIS, ["cfg.surp"], single=True)
965	verdict("fig4-cfg-surprisal-all-rois")
966	---OUT
967	Reading (b), frequency and breaks orthogonal to Word Rate (adopted); the first reading of every other point, 95% Wald interval
968	  LATL (n = 21)
969	    cfg.surp  b +0.903 [+0.536, +1.271] *   significant in  79% of readings, positive in 100%
970	  RATL (n = 17)
[... 740 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1711,
 "allow_large": true
}
```

```
1711	    mg.td     (a) chi2   0.71 p 0.40043 b -0.375     (b) chi2   0.27 p 0.60638 b -0.093     significant in   0% /   0% of readings
1712	  LPreM (n = 11)
1713	    2gram.l   (a) chi2   1.98 p 0.15951 b -0.274     (b) chi2   1.98 p 0.15951 b -0.274     significant in   0% /   0% of readings
1714	    3gram.l   (a) chi2   0.02 p 0.89422 b +0.029     (b) chi2   0.00 p 0.97069 b -0.008     significant in  19% /  19% of readings
1715	    2gram.p   (a) chi2   5.41 p 0.01998 b -0.458     (b) chi2   5.90 p 0.01518 b -0.477     significant in   0% /   0% of readings
1716	    3gram.p   (a) chi2   0.91 p 0.34103 b -0.351     (b) chi2   6.95 p 0.00837 b -0.516     significant in   0% /   6% of readings
1717	    cfg.surp  (a) chi2   0.86 p 0.35478 b -0.244     (b) chi2   4.53 p 0.03331 b -0.491     significant in  19% /  19% of readings
1718	
1719	    cfg.bu    (a) chi2   2.76 p 0.09644 b +0.344     (b) chi2   2.37 p 0.12355 b +0.313     significant in   0% /   0% of readings
1720	
1721	    cfg.td    (a) chi2   0.07 p 0.78482 b -0.061     (b) chi2   0.07 p 0.79563 b +0.052     significant in   9% /  19% of readings
1722	    mg.bu     (a) chi2   0.51 p 0.47549 b +0.156     (b) chi2   0.70 p 0.40363 b +0.163     significant in   6% /   6% of readings
1723	    mg.td     (a) chi2   5.09 p 0.02406 b -1.120     (b) chi2   0.20 p 0.65433 b -0.088     significant in   0% /   0% of readings
1724	
1725	Outcome, comparison orders (a), (b):
1726	  Reading (b), frequency and breaks orthogonal to Word Rate (adopted): not_reproduced, not_reproduced
1727	    over its joint readings: {'not_reproduced': '74.2%', 'partially_reproduced': '24.2%', 'reproduced': '1.6%'}
1728	  Reading (a), neither orthogonal: not_reproduced, not_reproduced
1729	    over its joint readings: {'not_reproduced': '78.9%', 'partially_reproduced': '19.5%', 'reproduced': '1.6%'}
1730	  over all joint readings: {'not_reproduced': '76.6%', 'partially_reproduced': '21.9%', 'reproduced': '1.6%'}
[... 728 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/brennan-2016/alice.py
```

```
<persisted-output>
Output too large (50.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7fad57f3-682c-447a-9d11-e52134787029/tool-results/b1gkq43a6.txt

Preview (first 2KB):
"""Loading and measures for OpenNeuro ds002322 (the Alice fMRI dataset), snapshot 1.0.4.

Everything is read from the pinned snapshot into memory; nothing is written to disk.

Where the parameters come from ("criterion" is the claims file claims/brennan-2016.yaml, which
cites the paper; "paper" is a passage of the paper):

- point events at word offsets, canonical HRF, orthogonalised to Word Rate, sampled at 0.5 Hz, first
  10 volumes left out: criterion of fig4-cfg-surprisal-all-rois (paper 2.4.1, 2.4.2, Figure 2).
- word frequency and prosodic breaks: point (4) of the same criterion leaves open whether they were made
  orthogonal to Word Rate too. Both readings are run through the localizer, the region models and the
  whole brain model: (a) "asis", not orthogonal, and (b) "orth", orthogonal. Reading (b) is adopted, an
  assumption: it alone gives the paper's correlation of -0.54 between cfg.surp and word frequency (2.5).
- sampling at the start of each volume: an assumption, as Figure 2 says only "sampled at 0.5 Hz". It is
  the default of SPM8, the paper's software (fmri_t0 = 1 in spm_defaults.m, github.com/spm/spm8 at commit
  29d67c0; SPM12 changed it to the middle of the volume).
[... 11 more lines not kept]
```

**Agent**

The round-2 report needs mostly text fixes plus a few added outputs. I'll look at the helper functions those outputs need and at the round-1 wording next.

**Agent calls Bash**

```bash
date -u; cat transcripts/brennan-2016/verifier-1-report.md; grep -n "^def \|^class \|^[A-Z_]* = " entries/brennan-2016/alice.py; sed -n 28,75p entries/brennan-2016/alice.py
```

```
Thu Dec 31 08:27:32 UTC 2026
## A. Outcomes

These follow the notebook's adopted reading: the first reading listed for each open point, comparison order (a), 2 mm voxels. "(b)" means point (4) reading (b), with word frequency and prosodic breaks made orthogonal to Word Rate. A † marks an outcome that changes under (b), which I think is the better-supported reading (problem 1).

The claims file has 25 claims, all tested and none blocked. My count is 6 reproduced, 9 partially reproduced and 10 not reproduced.

| Claim | Outcome | Reason |
|---|---|---|
| quiz-scores-above-chance | reproduced | Cell 17: median 10, range 7 to 12, P = 0.0143. This is on 24 of the paper's 26 participants; two women are not deposited. |
| table1-roi-timecourse-counts | partially_reproduced | Cell 21: LATL 21 and RATL 21 are within tolerance. LIFG 16, LPTL 16, LIPL 15 and LPreM 11 are not. No uniform set of rules gives more than 2 of 6. |
| predictor-correlations | partially_reproduced | Cell 19: 4 of 6 under (a, a), and 5 of 6 at best under (a, b). cfg.surp with 3gram.p is 0.384, below the 0.405 limit. |
| fig4-cfg-surprisal-all-rois | partially_reproduced | Cell 27: significant in LATL, RATL, LPTL and LPreM, but negative in RATL and LPreM. Not significant in LIFG or LIPL. |
| fig4-pos-ngrams-four-rois | partially_reproduced | Cell 29: 2 of 8 tests are significant, both in LPTL. |
| fig4-cfg-node-counts-latl-lptl | partially_reproduced | Cell 31: cfg.td is significant in LATL and nothing is in LPTL. cfg.bu is significant and negative in LIFG and LIPL. |
| fig4-mg-node-counts-four-rois | partially_reproduced † | Cell 33: LATL only. All four regions are significant under (b), which gives reproduced. |
| table1-latl-markov | not_reproduced † | Cell 36: p = 0.068 and 0.205 against 0.0083; reading (c) also fails. Under (b), p = 0.003 and 0.0006, which gives reproduced. |
| table1-latl-cfg | partially_reproduced | Cell 38: cfg.td p = 0.0006, cfg.surp p = 0.115. Under (b) the significant one is c
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/brennan-2016; for f in flip_fit variant variants judge select main_key region_keys orth_controls predictors prediction_sets template grid grid_outcomes subject; do awk "/^def $f\\(/{p=1;print;next} /^(def|class|[A-Z@])/{p=0} p" alice.py; done; cd ../..; grep -n "question\|proposed\|asked" tools/entry.py | head -40; git -C . status --short | head
```

```
def flip_fit(args):
    """Mutual information of the raw EPI with the participant's own T1 after a rigid fit, by flip of the EPI.

    flips: names -> axes reversed. The header's affine is kept, so the best flip should be none.
    """
    import ants
    F, sub, flips = args
    t1, a1, _ = t1_image(F, sub)
    h, raw = image(F, raw_name(F, sub))
    v = raw[..., 10:30].mean(-1)
    out = {}
    for name, ax in flips.items():
        w = np.flip(v, ax) if ax else v
        fit = ants.registration(fixed=_ants(w, h.get_best_affine()), moving=_ants(t1, a1),
                                type_of_transform="Rigid")
        o, k = fit["warpedmovout"].numpy(), w > .3 * np.percentile(w, 98)
        p = np.histogram2d(w[k], o[k], bins=32)[0]
        p /= p.sum()
        q = p.sum(1, keepdims=True) @ p.sum(0, keepdims=True)
        out[name] = round(float((p[p > 0] * np.log(p[p > 0] / q[p > 0])).sum()), 3)
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/README.md; sed -n 286,360p entries/brennan-2016/alice.py; ls executed/brennan-2016/.venv/bin | grep -i python; sed -n 395,470p tools/entry.py; ls tools; tail -30 entries/brennan-2016/alice.py | head -5; grep -n "verifications" -r docs/*.md | head; grep -ln "findings:" attempts/*.yaml | xargs grep -l "agrees" | head -400 | xargs grep -l -- "- finding: " | head -3
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
    return a.reshape((NVOL - first,) + SHAPE[::-1]).transpose(0, 3, 2, 1), first


# sub-38's raw image is stored with its second axis reversed against its header (cell finding-sub38-reversed)
REVERSED = {"38"}


def _ants(a, affine):
    """An array with a RAS affine as an ANTs image (LPS)."""
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/brennan-2016/alice.py.new <<'E'
E
rm entries/brennan-2016/alice.py.new
python3 - <<'E'
p='entries/brennan-2016/alice.py'
s=open(p).read()
old='''        o, k = fit["warpedmovout"].numpy(), w > .3 * np.percentile(w, 98)
        p = np.histogram2d(w[k], o[k], bins=32)[0]
        p /= p.sum()
        q = p.sum(1, keepdims=True) @ p.sum(0, keepdims=True)
        out[name] = round(float((p[p > 0] * np.log(p[p > 0] / q[p > 0])).sum()), 3)
    return sub, out
'''
new='''        o, k = fit["warpedmovout"].numpy(), w > .3 * np.percentile(w, 98)
        out[name] = _mutual(w[k], o[k])
    return sub, out


def _mutual(x, y):
    """Mutual information of two sets of values, from a histogram of 32 by 32 bins."""
    p = np.histogram2d(x, y, bins=32)[0]
    p /= p.sum()
    q = p.sum(1, keepdims=True) @ p.sum(0, keepdims=True)
    return round(float((p[p > 0] * np.log(p[p > 0] / q[p > 0])).sum()), 3)


def template_fit(args):
    """Which of a participant's two images is reversed: each one against SPM8's T1 template.

    Mutual information over the template's head after an affine fit, for the T1 and the mean raw EPI, each as
    deposited and with front and back reversed. The other checks compare the two images only with each other.
    """
    import ants
    F, sub = args
    tpl = nib.Nifti1Image.from_bytes(fetch(SPM_T1))
    ref = tpl.get_fdata().astype(np.float32)
    head = ref > .3 * np.percentile(ref, 98)
    t1, a1, _ = t1_image(F, sub)
    h, raw = image(F, raw_name(F, sub))
    out = {}
    for name, v, aff in (("T1", t1, a1), ("EPI", raw[..., 10:30].mean(-1), h.get_best_affine())):
        front = int(np.abs(np.linalg.inv(aff)[:3, 1]).argmax())        # the array axis that runs front to back
        for flip, w in (("as deposited", v), ("front-back reversed", np.flip(v, front))):
            fit = ants.registration(fixed=_ants(ref, tpl.affine), moving=_ants(w, aff), type_of_transform="Affine",
                                    aff_random_sampling_rate=1.0)
            out[f"{name} {flip}"] = _mutual(ref[head], fit["warpedmovout"].numpy()[head])
    return sub, out
'''
assert s.count(old)==1
open(p,'w').write(s.replace(old,new))
E
cat > $TMPDIR/t.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1";os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"
sys.path.insert(0,"entries/brennan-2016")
import alice as A, multiprocessing as mp, pandas as pd, resource
t=time.time();F=A.files()
with mp.get_context("fork").Pool(4) as p: r=dict(p.map(A.template_fit,[(F,s) for s in ["38","23","30","36","37","39","41"]],chunksize=1))
print(pd.DataFrame(r).T.to_string(),time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
E
executed/brennan-2016/.venv/bin/python $TMPDIR/t.py
```

```
T1 as deposited  T1 front-back reversed  EPI as deposited  EPI front-back reversed
38            0.262                   0.108             0.282                    0.484
23            0.262                   0.116             0.436                    0.159
30            0.306                   0.106             0.169                    0.142
36            0.313                   0.117             0.195                    0.281
37            0.261                   0.108             0.179                    0.167
39            0.268                   0.101             0.169                    0.178
41            0.282                   0.108             0.160                    0.186 194.30043935775757 899176
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
p='entries/brennan-2016/alice.py'; s=open(p).read()
i=s.index("def template_fit(args):"); j=s.index("def own_series(")
s=s[:i]+'''def template_fit(args):
    """Is a participant's T1 stored the right way round? Its fit to SPM8's T1 template.

    Mutual information over the template's head after an affine fit, as deposited and with front and back
    reversed. flip_fit() compares the EPI and the T1 only with each other; this says which of them is wrong.
    """
    import ants
    F, sub = args
    tpl = nib.Nifti1Image.from_bytes(fetch(SPM_T1))
    ref = tpl.get_fdata().astype(np.float32)
    head = ref > .3 * np.percentile(ref, 98)
    t1, aff, _ = t1_image(F, sub)
    front = int(np.abs(np.linalg.inv(aff)[:3, 1]).argmax())            # the array axis that runs front to back
    out = {}
    for name, w in (("as deposited", t1), ("front-back reversed", np.flip(t1, front))):
        fit = ants.registration(fixed=_ants(ref, tpl.affine), moving=_ants(w, aff), type_of_transform="Affine",
                                aff_random_sampling_rate=1.0)
        out[name] = _mutual(ref[head], fit["warpedmovout"].numpy()[head])
    return sub, out


'''+s[j:]
a='''  whole brain model: (a) "asis", not orthogonal, and (b) "orth", orthogonal. Reading (b) is adopted, an
  assumption: it alone gives the paper's correlation of -0.54 between cfg.surp and word frequency (2.5).
'''
assert a in s
s=s.replace(a,'''  whole brain model: (a) "asis", not orthogonal, and (b) "orth", orthogonal. Reading (b) is adopted, an
  assumption: of the two it alone gives the paper's correlation of -0.54 between cfg.surp and word frequency
  (2.5), and only with the clitics that have no time left out.
''')
open(p,'w').write(s)

q='entries/brennan-2016/reproduce_brennan_2016.ipynb'; nb=json.load(open(q)); C=nb['cells']
raw=open(q).read()
def sub(i,old,new):
    t=''.join(C[i]['source']); assert t.count(old)==1,(i,old,t.count(old))
    C[i]['source']=t.replace(old,new).splitlines(keepends=True)
# batch file table moves to the finding cell
t=''.join(C[16]['source']); k=t.index('print("\\nPreprocessed here against')
table=t[t.index('rows = []'):k]
C[16]['source']=t[k:].replace('print("\\nPreprocessed','print("Preprocessed',1).splitlines(keepends=True)
C[5]['source']=("import io\nimport scipy.io as sio\n"+''.join(C[5]['source'])+"\n"+table.replace('print("Scans the','print("\\nScans the').rstrip()).splitlines(keepends=True)
# sub-38
sub(7,'''    fits = dict(pool.map(A.flip_fit, [(F, s, flips if s in full else two) for s in subs], chunksize=1))
''','''    fits = dict(pool.map(A.flip_fit, [(F, s, flips if s in full else two) for s in subs], chunksize=1))
    t1fit = dict(pool.map(A.template_fit, [(F, s) for s in full], chunksize=1))
''')
sub(7,'h = A.image(F, A.raw_name(F, "38"))[0]\n','''print("\\nWhich of the two images is wrong? Mutual information of the T1 with SPM8's T1 template, after an affine fit:")
print(pd.DataFrame(t1fit).T.to_string())
h = A.image(F, A.raw_name(F, "38"))[0]
''')
sub(7,'''[x["id"] for x in got if x["filename"] == A.raw_name(F, "38")])''','''[x["id"] for x in got if x["filename"] in (A.raw_name(F, "38"), "sub-38/anat/sub-38_T1w.nii.gz")])''')
# regions
sub(30,'''same = A.variant(R, D)                                       # regions of (a), models of (b)
''','''same = A.variant(R, D)                                       # regions of (a), models of (b)
other = A.variant(R, sets["conv", "asis"], "orth")           # regions of (b), models of (a)
''')
sub(30,'jobs = {}\n','''def differ(T, U):
    return {o: [k for k, v in A.judge(T, *c).items() if v != A.judge(U, *c)[k]] for o, c in (("order (a)", ("p", "b")), ("order (b)", ("p_step", "b_step")))}
print("Region claims whose outcome changes when only the models' controls change:")
print("  regions of (a), models of (a) to (b):", differ(Ma, same), "\\n  regions of (b), models of (b) to (a):", differ(M, other))
print("Region claims whose outcome changes when only the regions change:")
print("  models of (b), regions of (b) to (a):", differ(M, same), "\\n  models of (a), regions of (a) to (b):", differ(Ma, other))
jobs = {}
''')
sub(30,'''             ("AR(1) residuals", ctrl): dict(R=R, D=q, loc=loc, ar1=True)}
''','''             ("AR(1) residuals", ctrl): dict(R=R, D=q, loc=loc, ar1=True),
             (ALONE, ctrl): dict(R=R, D=q, loc="alone")}
''')
sub(30,'jobs = {}\nfor ctrl','ALONE = "Word Rate alone"                                    # reading (b) of the localizer\'s covariates\njobs = {}\nfor ctrl')
sub(30,'''    print("Variants, orders (a), (b), under reading (b) of the controls | under reading (a):")
    for k in dict.fromkeys(k for k, _ in V):
''','''    print("Regions from a localizer with Word Rate alone, the predictor Methods 2.4.3 names, all else as above:")
    for ctrl in ("orth", "asis"):
        T = V[ALONE, ctrl]
        print(f"  models with controls {'orthogonal' if ctrl == 'orth' else 'not orthogonal'}: {A.judge(T)[c]}, {A.judge(T, 'p_step', 'b_step')[c]}")
    print("Variants, orders (a), (b), under reading (b) of the controls | under reading (a):")
    for k in dict.fromkeys(k for k, _ in V if k != ALONE):
''')
sub(83,'by_reading("fig5-word-rate-localizer")','''by_reading("fig5-word-rate-localizer")

print("\\nResults 3.3 may say that Word Rate itself was residualised against lower-level covariates. What that would test,")
print("as the t of Word Rate in a regression of each participant's auditory timecourse (largest change over participants):")
def rate_t(r, ctrl, against=()):
    T = sets["conv", ctrl][r["sub"]][A.CTRL + A.MOVE].copy()
    if against:
        T["rate"] = A.residualise(T, "rate", list(against))
    X, y = np.c_[np.ones(len(T)), A.z(T)], r["auditory"]
    b, C = np.linalg.lstsq(X, y, rcond=None)[0], np.linalg.inv(X.T @ X)
    return b[2] / np.sqrt(C[2, 2] * ((y - X @ b) ** 2).sum() / (len(y) - X.shape[1]))
change = lambda x, y: f"{max(abs(rate_t(r, *x) - rate_t(r, *y)) for r in R):.2g}"
print("  residualised against sound, frequency and breaks, against reading (a):", change(("asis", ("sound", "freq", "breaks")), ("asis",)))
print("  residualised against sound only, frequency and breaks orthogonal, against reading (b):", change(("orth", ("sound",)), ("orth",)))
print("  for comparison, reading (a) against reading (b):", change(("asis",), ("orth",)))''')
sub(104,'print(f"Total time','''print("\\nRegion claims, order (a), by the localizer's covariates (models with controls orthogonal):")
alone = A.judge(V[ALONE, "orth"])
for c in alone:
    print(f"{c:42s} adopted {first[c]:22s} Word Rate alone {alone[c]:22s}", "differs" if first[c] != alone[c] else "")
print(f"Total time''')
json.dump(nb,open(q,'w'),indent=1,ensure_ascii=False); 
if raw.endswith('\n'): open(q,'a').write('\n')
E
git diff --stat; grep -n "def residualise" -A5 entries/brennan-2016/alice.py; grep -n "^A.*subparsers\|add_parser\|fresh" tools/entry.py | head
(time python tools/entry.py run entries/brennan-2016) > $TMPDIR/run.log 2>&1; tail -15 $TMPDIR/run.log; date -u
```

```
entries/brennan-2016/alice.py                     | 37 ++++++++++--
 entries/brennan-2016/reproduce_brennan_2016.ipynb | 72 +++++++++++++++++------
 2 files changed, 85 insertions(+), 24 deletions(-)
481:def residualise(D, target, against):
482-    X = np.c_[np.ones(len(D)), D[against].to_numpy()]
483-    return D[target].to_numpy() - X @ np.linalg.lstsq(X, D[target].to_numpy(), rcond=None)[0]
484-
485-
486-WHOLE = ["rate", "freq", "2gram.p", "cfg.surp", "mg.td"]     # maps kept from the whole brain model
25:`run` builds a fresh virtual environment from the lock file and executes each
33:so, without executing anything; --fresh executes all the same.
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
742:    parser.add_argument("--fresh", action="store_true",
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
Installed kernelspec registry-brennan-2016 in executed/brennan-2016/.venv/share/jupyter/kernels/registry-brennan-2016
pass  reproduce_brennan_2016.ipynb  (694 s)

[... 5 more lines not kept]
```

**Agent**

The run passed in 694 s. Checking the new outputs, and diffing the old ones for any drift.

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open('executed/brennan-2016/reproduce_brennan_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
    if c['cell_type']=='code':
        print("---OUT"); 
        for o in c['outputs']: print(''.join(o.get('text',o.get('data',{}).get('text/plain',''))))
E
python3 $TMPDIR/dump.py > $TMPDIR/nb2.txt
diff -B $TMPDIR/nb.txt $TMPDIR/nb2.txt
```

```
214a215,216
> import io
> import scipy.io as sio
221a224,234
> rows = []
> for s in subs:
>     n = f"derivatives/sub-{s}/sub-{s}_preprocess.mat"
>     if n in F:
>         m = sio.loadmat(io.BytesIO(A.fetch(F[n]["url"])), struct_as_record=False, squeeze_me=True)["matlabbatch"]
>         g = m[0].spm.spatial.realign.estwrite
>         name = lambda x: str(x).split("/")[-1]
>         rows.append(dict(sub=s, scans=len(g.data), first=name(g.data[0]), last=name(g.data[-1]), realigned_to="mean" if g.eoptions.rtm else "first",
>                          smoothing_mm=tuple(int(q) for q in m[4].spm.spatial.smooth.fwhm)))
> print("\nScans the authors' batch files list, and two of their settings:")
> print(pd.DataFrame(rows).to_string(index=False))
230a244,271
> Scans the authors' batch files list, and two of their settings:
> sub  scans                                      first                                       last realigned_to smoothing_mm
>  18    372              epiRTwm2_scan_0004__003.nii,1            epiRTwm2_scan_0004__003.nii,372        first    (3, 3, 3)
>  22    372              epiRTwm2_scan_0004__003.nii,1            epiRTwm2_scan_0004__003.nii,372        first    (3, 3, 3)
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Assumption. Word frequency\|^  notes" attempts/brennan-2016-01.yaml | wc -l; python3 - <<'E'
import re
s=open('attempts/brennan-2016-01.yaml').read()
# how was it dumped?
import yaml
d=yaml.safe_load(s)
for w in (110,112,115,118,120):
    t=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)
    print(w,t==s, sum(a!=b for a,b in zip(t.split('\n'),s.split('\n'))))
E
python3 - <<'E'
import yaml,glob
for f in sorted(glob.glob('attempts/*.yaml'))[:60]:
    d=yaml.safe_load(open(f))
    for r in d.get('verifications') or []:
        if r.get('findings'): print(f, r['findings'][:2]); break
E
sed -n 60,72p docs/protocol.md >/dev/null; grep -n "verifications" -A60 schemas/attempt*.json 2>/dev/null | grep -n "findings" | head; ls schemas 2>/dev/null; sed -n 94,175p claims/brennan-2016.yaml; grep -n "(4)" claims/brennan-2016.yaml
```

```
41
110 False 1119
112 False 1112
115 False 1114
118 False 1096
120 False 1089
attempts/agarwal-2018-01.yaml [{'finding': 1, 'agrees': True, 'reason': '2017_05_15_0005 and 2017_05_25_0004 have the same probe, group, species, strain, age, weight range and event markers. They differ only in subject, sample and date. None of the seven search words occurs in the 45 recordings. The only hit in the documents is "control" in award.csv. One treated recording is proven. More are inferred from the counts, and the finding says so correctly. The defect is a missing label, not a false one. Even so, a treated cell sits in a group described as one condition, nothing in the files reveals it, and an analysis of the 3 nM Iso group would mix conditions unnoticed. The finding could cite cells 16 and 22 as well.', 'response': "Rating kept. The finding now names the cell with the match to the paper's traces. One fact was not in the outputs the verifier saw. The dataset holds a copy of the paper as a PDF, which the word search had skipped. The paper says that MbCD-treated cells were given 3 nM Iso, but names no recording, and nothing says that such cells are among the 45. The statement is corrected to say so."}]
attempts/aksenov-2026-01.yaml [{'finding': 1, 'agrees': True, 'reason': 'Reproduce cell 5 shows everything the finding states except the repository part: 1 of 43 LFP files has the same-number single-unit PO2; every LFP file matches exactly one single-unit file, one to one, at a shift of 2 with r from 0.99984 to 1.0; same-number pairs correlate at a median of 0.012; the mapping is the single-unit numbers in text order. "The paper\'s code repository has the same numbering" is shown for the LFP CSVs only. The finding gives no versions or fixed_in. Critical is right: recordings are filed under the wrong subject in one of the two folders, nothing in the files shows it, and an analysis that joins bands with units by subject comes out wrong.', 'response': "Severity kept. The single-unit C
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,itertools
s=open('attempts/brennan-2016-01.yaml').read(); d=yaml.safe_load(s)
best=None
for w in range(98,125):
  for u in (True,False):
    t=yaml.safe_dump(d,sort_keys=False,allow_unicode=u,width=w)
    import difflib
    a,b=t.split('\n'),s.split('\n')
    n=len(set(b)-set(a))
    if best is None or n<best[0]: best=(n,w,u,t)
print(best[:3])
import difflib
print('\n'.join(list(difflib.unified_diff(s.split('\n'),best[3].split('\n'),lineterm='',n=0))[:40]))
E
python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'))
def f(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='verifications': print(json.dumps(v,indent=0)[:3500])
            f(v,p+'/'+k)
f(d)"; python3 tools/entry.py check entries/brennan-2016 | tail -5
```

**Agent calls Bash**

```bash
sed -n 189,195p paper/*.txt | cut -c1-1500; grep -n "20 s\|seven outcomes\|six of\|13 voxels" entries/brennan-2016/README.md attempts/brennan-2016-01.yaml; head -12 questions/brennan-2016.yaml; python3 - <<'E'
import json
d=json.load(open('entries/brennan-2016/reproduce_brennan_2016.ipynb'))
print({k:v for k,v in d.items() if k!='cells'}, d['cells'][0].keys(), d['cells'][5].keys())
E
```

```
(0, 105, True)

{
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"date",
"kind",
"by",
"results"
],
"properties": {
"date": {
"type": "string",
"format": "date"
},
"kind": {
"enum": [
[... 92 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

Dumping at width 105 reproduces the record exactly, so I can edit it safely as data. Now the notebook text, README and question.

**Agent calls Bash**

```bash
grep -n "id: fig4-mg-node-counts-four-rois" -A28 claims/brennan-2016.yaml | grep -n "criterion" -A12; grep -n "id: fig5-cfg-surprisal-uncorrected-trends" -A45 claims/brennan-2016.yaml | grep -A22 "criterion"
cat > $TMPDIR/text.py <<'E'
import json
q='entries/brennan-2016/reproduce_brennan_2016.ipynb'; raw=open(q).read(); nb=json.loads(raw); C=nb['cells']
def sub(i,*prs):
    t=''.join(C[i]['source'])
    for old,new in prs:
        assert t.count(old)==1,(i,old,t.count(old)); t=t.replace(old,new)
    C[i]['source']=t.splitlines(keepends=True)
sub(0,('''- The paper reports r = -0.54 between CFG surprisal and word frequency. Reading (b) gives -0.52 and reading (a)
  -0.08. Centring or z-scoring frequency over words, the other treatments tried, gives -0.44 under (a), outside the 10% tolerance.
''','''- The paper reports r = -0.54 between CFG surprisal and word frequency. Reading (b) gives -0.52 and reading (a)
  -0.08. Centring or z-scoring frequency over words, the other treatments tried, gives -0.44 under (a), outside the 10% tolerance.
  This match has a second condition: the 31 clitics that have no time must be left out. With them added to the word
  before, (b) gives -0.03. They are left out because the file gives them no time, a choice of this attempt.
'''),
('''Against (b), the criterion notes that the paper's wording favours (a): it describes the step for "all syntactic
predictors" and is silent on the other two. The change''','''Against (b), the criterion notes that the paper's wording favours (a): it describes the step for "all syntactic
predictors" and is silent on the other two. Results 3.3 may also speak against it for the Word Rate map; that
sentence is quoted and weighed in the section on `fig5-word-rate-localizer`. So (b) is the better supported reading
here, but not by much. The -0.54 is about the predictors. The six region outcomes that change with the reading
change only because the localizer then puts the regions elsewhere (shown under "Models for all region claims"). The change'''))
sub(6,('from the raw images.\n','''from the raw images. The batch file of sub-38 differs from the
other 23: it lists 374 scans, realigns to the mean image and smooths by 6 mm.
'''))
sub(8,('front-back axis is wrong. All five snapshots hold the same file.','''front-back axis is wrong. The T1 is not the image at fault: against SPM8's template it fits as deposited (0.262, and
0.108 reversed), as the T1 images of the six others do. The functional images were not compared with the template
directly here. That was tried while preparing and was not reliable, as it chose the wrong direction for three of the
six others. All five snapshots hold the same two files.'''))
sub(12,('Anyone who took the README at its word would place every event 20 s late.','''Anyone who took the README at its word would subtract 20 s from every onset, and place every event 20 s too early.'''))
sub(17,("and the authors' batch files list scans 1 to 372. The batch","and the authors' batch files, printed with the missing files above, list scans 1 to 372. The batch"))
sub(25,('With clitics added to the word before, four of six agree under either reading.','''With clitics added to the word before, four of six agree under either reading, and the correlation of cfg.surp with word frequency is near zero under both (-0.007 and -0.031). So the match to -0.54 needs both frequency orthogonal to Word Rate and the clitics left out.'''))
sub(29,('''model of it are shown for each claim. They matter: ignoring it makes p-values too small. Clitics are left out,
which fits the paper's correlations better than adding them (five of six values against four); both are shown.''','''model of it are shown for each claim. They matter: ignoring it makes p-values too small.

Clitics are left out because the file gives them no time; variants add them to the word before. The paper's correlations
do not settle this choice on their own. Leaving them out matches five of six values against four under reading (b) of
the control predictors, and four against four under (a). As (b) is itself supported by one of those values, the two choices
lean on each other.

The next cell also separates the two things the control predictors change. With the regions held fixed, making the controls
orthogonal in the models changes no region outcome (no nested p by more than 0.024). With the models held fixed, moving
the regions changes the same six outcomes in order (a) as the full change does. So those six depend on where the localizer
puts the regions, and the paper's -0.54, which concerns the predictors, bears on them only through that.

The criterion also allows a localizer with Word Rate alone, the only predictor Methods 2.4.3 names. Its outcomes are
in the shares and are given on their own for each claim.'''))
sub(44,('at least one MG node count is significant and positive in each of the four regions: both in LATL, RATL and LPTL, and mg.td in LIFG (+0.549, interval +0.084 to +1.015).','''at least one MG node count is significant and positive in each of the four regions: both in LATL, RATL and LPTL, and mg.td in LIFG (+0.549, interval +0.084 to +1.015). That is the criterion's second reading. The first, both counts in all four regions, is not met, as mg.bu is not significant in LIFG (+0.382, interval -0.082 to +0.846).'''),
 ('Without sub-53, or with serial correlation modelled, it is partially reproduced.','Without sub-53, with serial correlation modelled, or with regions from a localizer with Word Rate alone, it is partially reproduced.'))
sub(48,('With serial correlation modelled neither passes under either reading. It holds without','With serial correlation modelled neither passes under either reading, which would be not reproduced, so this outcome is not firm. It holds with regions from a localizer with Word Rate alone, without'))
sub(51,('and reproduced under (a).','and reproduced under (a). With regions from a localizer with Word Rate alone both pass in order (a), which would be reproduced, and one does in order (b).'))
sub(54,('With sub-38, at mid-volume','With regions from a localizer with Word Rate alone it passes in order (b) only. With sub-38, at mid-volume'),
 ('and these data do not settle it.','and these data do not settle it: the outcome is not firm.'))
sub(60,('in order (a). So the outcome','in order (a), and so does one with regions from a localizer with Word Rate alone, in both orders. So the outcome'))
sub(84,('Even so, sampled at mid-volume, reading (a) also gives left temporal and left frontal clusters.','''Even so, sampled at mid-volume, reading (a) also gives left temporal and left frontal clusters, which would be reproduced.

**A sentence that bears on the reading.** Results 3.3, paragraph 1, says of the three syntactic predictors: "They were entered into a whole brain GLM along with non-syntactic control predictors, including the language localizer Word Rate predictor after being residualized against lower-level covariates." It can be read in two ways.

- "After being residualized" goes with "They", the syntactic predictors. This agrees with Methods 2.6, which residualises those three "against all lower-level predictors" and lists word rate among the non-syntactic predictors with no such step. It then says nothing about readings (a) and (b).
- It goes with Word Rate, the words next to it. If the "lower-level covariates" include word frequency and breaks, the map tests what Word Rate explains beyond them. That is reading (a): the t of Word Rate is the same to rounding (largest change 1.1e-13). If they are sound power alone, the t is that of the reading in use, and (b) is not excluded (9.5e-14).

The first is taken here because Methods 2.6 describes the step in full, so (b) is kept. The sentence is ambiguous, and under its second sense with frequency and breaks included the outcome would be not reproduced as sampled here, and reproduced at mid-volume. The outcome is conditional on this. The claims file does not cite the sentence; a question to a reader asks whether it should.'''))
sub(96,('With no size limit the largest there has 13 voxels, and with sound','''The criterion also lists no size limit as a reading. Under it the claim is partially reproduced in the adopted model, from a left anterior temporal cluster of 13 voxels. The limit of 50 is adopted, as it is the only extent the paper states. With no limit and sound'''),
 ('Sampled at mid-volume there is a left anterior temporal one of 97 voxels.','Sampled at mid-volume there is a left anterior temporal cluster of 97 voxels, so the claim is then partially reproduced with the limit too.'))
sub(103,('Serial correlation. The criterion models none.','''Regions from a localizer with Word Rate alone, the predictor Methods 2.4.3 names, with every other point as adopted, give three
other outcomes in order (a):

| Claim | Adopted | Localizer with Word Rate alone |
|---|---|---|
| fig4-mg-node-counts-four-rois | Reproduced | Partially reproduced |
| table1-latl-cfg | Partially reproduced | Reproduced |
| table1-lifg-markov | Not reproduced | Partially reproduced |

Serial correlation. The criterion models none.'''),
('\nWhat the first verification changed.','''
These eight outcomes are not firm, `table1-latl-markov` and `table1-latl-mg` among them.

What the first verification changed.'''),
('| fig5-word-rate-localizer | Reproduced | Not reproduced |\n','''| fig5-word-rate-localizer | Reproduced | Not reproduced |

The first six change only because the localizer places the regions differently; with the regions held fixed none does.
The last is conditional on how a sentence of Results 3.3 is read, as its section says.
'''),
('- Voxels take their most probable','''- The 31 clitics that have no time are left out. Variants add them for the region claims; none was run for the whole brain maps.
- Voxels take their most probable'''),
('only centred over words (-0.44).','only centred over words (-0.44). The match also needs the clitics left out; with them added it is -0.03.'))
open(q,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))

p='entries/brennan-2016/README.md'; s=open(p).read()
i=s.index('The region outcomes depend heavily'); j=s.index('Checks made:')
s=s[:i]+'''The region outcomes depend heavily on details the paper leaves open. The notebook runs every reading, and
seven variants. Two details matter most.

- Serial correlation in the models, which the paper does not mention. Modelling it would change eight region
  outcomes, the word trigram, part-of-speech bigram and Minimalist Grammar results in LATL among them.
- Whether word frequency and prosodic breaks were made orthogonal to Word Rate. The outcomes above take them as
  orthogonal. The paper's correlation of -0.54 between CFG surprisal and word frequency then comes out (-0.52,
  against -0.08), though only with the clitics that have no time left out. This was changed after the first
  verification, when the results of both readings were known. With the other reading seven outcomes would differ,
  among them the Word Rate map (not reproduced) and the Minimalist Grammar effect in LATL (reproduced). The six
  region outcomes among the seven differ only because the regions then lie elsewhere. The outcome for the Word
  Rate map also depends on how an ambiguous sentence of Results 3.3 is read, which its section quotes.

The notebook's summary lists these outcomes, and those with regions from a localizer with Word Rate alone. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/brennan-2016-01.yaml`](../../attempts/brennan-2016-01.yaml).

'''+s[j:]
s=s.replace("the raw images against the T1 images;","the raw images against the T1 images, and\nseven T1 images against a template;")
open(p,'w').write(s)

import yaml
p='questions/brennan-2016.yaml'; s=open(p).read()
new=[dict(claim='fig5-word-rate-localizer',asked='2026-12-31',
 question="Point (4) of the criterion does not cite a sentence of Results 3.3, paragraph 1, that may say how Word Rate entered the whole brain model. Should the criterion cite it, and does it apply to Word Rate or to the three syntactic predictors? If to Word Rate, do the lower-level covariates include word frequency and prosodic breaks, so that the map tests what Word Rate explains beyond them, as reading (a) does?",
 passage="They were entered into a whole brain GLM along with non-syntactic control predictors, including the language localizer Word Rate predictor after being residualized against lower-level covariates (Results 3.3, paragraph 1). Compare Methods 2.6, where 'the three syntactic predictors were first residualized against all lower-level predictors' and word rate is listed among the non-syntactic predictors.",
 why="The verifier of round 2 reported the omission. Reading (b) is adopted and gives reproduced. If the sentence selects reading (a), the outcome is not reproduced with predictors sampled at the start of each volume, and reproduced at mid-volume.")]
s=s.rstrip('\n')+'\n'+yaml.safe_dump(new,sort_keys=False,allow_unicode=True,width=105)
yaml.safe_load(s); open(p,'w').write(s)
E
python3 $TMPDIR/text.py && git diff --stat -- entries questions; tail -22 questions/brennan-2016.yaml
```

```
8:263-  criterion: The regression, the significance rule (Wald 95% confidence interval excluding zero) and
9-264-    the readings of fig4-cfg-surprisal-all-rois, with mg.bu and with mg.td as the one syntactic
10-265-    predictor. The sentence does not say whether each of the two is significant in every region. The
11-266-    readings are (a) both are significant in all four regions, and (b) at least one is in each.
12-267-    Reproduced when a reading holds, partially reproduced when an effect is found in some of the four
13-268-    regions only. The results in LIPL and LPreM are reported and do not decide the outcome.
14-269-- id: table1-latl-markov
15-270-  statement: In LATL, surprisal from word trigrams and from part-of-speech bigrams each improves the
16-271-    fit of the regression.
17-272-  source: Results, 3.2 fMRI Region of Interest Results, paragraph 4; Table 1, LATL, rows B and C
18-273-  quote: Surprisal based on word trigrams and POS bigrams improved the fit of a regression over the
19-274-    null model.
20-275-  statistics:
635-  criterion: The model and readings (2) and (3) of fig5-word-rate-localizer, for cfg.surp, at voxel p <
636-    0.01 uncorrected. The left anterior temporal lobe is taken as in the paper's LATL region (Methods
637-    2.4.3), the superior, middle or inferior temporal gyrus anterior to Heschl's gyrus, temporal pole
638-    included. The cluster at the central sulcus is one that covers both the right precentral and the
639-    right postcentral gyrus in the Harvard-Oxford atlas. Open is the smallest cluster shown at this
640-    threshold; the readings are (a) 50 voxels, the paper's only stated extent, and (b) none.
641-    Reproduced when both clusters are found and both have corrected p above 0.05, partially
[... 47 more lines not kept]
```

**Agent**

Now the record: the corrected notes, assumptions and findings, the round-1 reasons put back word for word, and round 2.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re
p='attempts/brennan-2016-01.yaml'; d=yaml.safe_load(open(p))
O={o['claim']:o for o in d['outcomes']}
def note(c,*prs):
    t=O[c]['notes']
    for a,b in prs:
        assert t.count(a)==1,(c,a,t.count(a)); t=t.replace(a,b)
    O[c]['notes']=t
OLD="comes out under (b) (-0.52) and not under (a) (-0.08), and under (a) Word Rate and frequency correlate at 0.987."
NEW="comes out under (b) (-0.52) and not under (a) (-0.08), but only with the 31 clitics that have no time left out; with them added to the word before, (b) gives -0.03. Under (a) Word Rate and frequency correlate at 0.987."
ALONE='table1-roi-timecourse-counts'
region=[c for c in O if c.startswith(('fig4-','table1-')) and c!=ALONE]
n=0
for c,o in O.items():
    D=o['deviations']
    for i,x in enumerate(D):
        if OLD in x:
            n+=1; x=x.replace(OLD,NEW)
            if c in region: x+=" The -0.54 concerns the predictors. The region outcomes that differ between (a) and (b) do so only because the localizer then puts the regions elsewhere; with the regions held fixed none changes."
            D[i]=x
    if c in region or c==ALONE:
        D.append(("" if not o.get('assumed') else "Assumption. ")+"The 31 clitics without a time in the annotations are left out, as the file gives them no time. The paper does not say how it treated them. Adding them to the word before is shown as a variant.")
    elif c.startswith(('fig5-','whole-brain-')):
        D.append(("Assumption. " if c=='fig5-word-rate-localizer' else "")+"The 31 clitics without a time in the annotations are left out, as the file gives them no time. No variant with them added was run for the whole brain maps.")
print(n)
W=O['fig5-word-rate-localizer']; k=next(i for i,x in enumerate(W['deviations']) if x.startswith('Assumption. Word frequency'))
W['deviations'].insert(k+1,"Assumption. Results 3.3, paragraph 1, says of the three syntactic predictors 'They were entered into a whole brain GLM along with non-syntactic control predictors, including the language localizer Word Rate predictor after being residualized against lower-level covariates'. 'After being residualized' is taken to go with 'They', as Methods 2.6 residualises those three 'against all lower-level predictors' and describes no such step for word rate. If it goes with Word Rate, and the covariates include word frequency and breaks, the map tests what reading (a) tests.")
note('fig5-word-rate-localizer',("gives left temporal and left frontal clusters.","gives left temporal and left frontal clusters, which would be reproduced. The outcome is conditional on how a sentence of Results 3.3, paragraph 1, is read ('including the language localizer Word Rate predictor after being residualized against lower-level covariates'). If it means that Word Rate was residualised against word frequency and breaks, that is reading (a). A question to a reader asks whether the criterion should cite it."),
 ("in the whole brain model, and where","in the whole brain model, was Word Rate itself residualised and against what (Results 3.3), and where"))
note('predictor-correlations',("four of six agree under either reading.","four of six agree under either reading, and cfg.surp with word frequency is near zero under both (-0.007 and -0.031). So the match to -0.54 needs both word frequency orthogonal to Word Rate and the clitics left out."),
 ("as r = -0.54 suggests?","as r = -0.54 suggests, and how were clitics treated?"))
note('fig4-mg-node-counts-four-rois',("interval +0.084 to +1.015).","interval +0.084 to +1.015). That is the criterion's second reading. The first, both counts in all four regions, is not met, as mg.bu is not significant in LIFG (+0.382, interval -0.082 to +0.846)."),
 ("Without sub-53, or with serial correlation modelled, it","Without sub-53, with serial correlation modelled, or with regions from a localizer with Word Rate alone, it"))
note('table1-latl-markov',("neither passes under either reading. It holds without","neither passes under either reading, which would be not reproduced, so this outcome is not firm. It holds with regions from a localizer with Word Rate alone, without"))
note('table1-latl-cfg',("and reproduced under (a).","and reproduced under (a). With regions from a localizer with Word Rate alone both pass in order (a), which would be reproduced, and one does in order (b)."))
note('table1-latl-mg',("With sub-38, at mid-volume","With regions from a localizer with Word Rate alone it passes in order (b) only. With sub-38, at mid-volume"),
 ("and these data do not settle it.","and these data do not settle it, so the outcome is not firm."))
note('table1-lifg-markov',("in order (a). So the outcome","in order (a), and so does one with regions from a localizer with Word Rate alone, in both orders. So the outcome"))
note('fig5-cfg-surprisal-uncorrected-trends',("With no size limit the largest there has 13 voxels, and with sound","The criterion also lists no size limit as a reading. Under it the claim is partially reproduced in the adopted model, from a left anterior temporal cluster of 13 voxels. With no limit and sound"),
 ("a left anterior temporal one of 97 voxels.","a left anterior temporal cluster of 97 voxels, so the claim is then partially reproduced with the limit too."))
F=d['findings']
def fs(i,a,b):
    t=F[i-1]['statement']; assert t.count(a)==1,(i,a); F[i-1]['statement']=t.replace(a,b)
fs(2,"places every event 20 s late.","places every event 20 s too early, as 20 s would be subtracted from onsets that are already right.")
fs(7,"With it the Word Rate map has left temporal and left frontal clusters, as in Figure 5, and without it no positive cluster survives correction.",
 "The match also needs the clitics that have no time left out; with them added to the word before it is -0.03. With frequency orthogonal the Word Rate map has left temporal and left frontal clusters, as in Figure 5. Without it no positive cluster survives correction in the main model (start of volume sampling, sound convolved, 2 mm, 23 participants). One left temporal cluster does with sound not convolved or with sub-38 added, and a left temporal and a left frontal one do at mid-volume. Results 3.3, paragraph 1, may add that Word Rate itself was 'residualized against lower-level covariates', which Methods 2.6 does not say. Was it, and against which predictors?")
fs(8,"the start leaves the Word Rate map with","and sound convolved, the start leaves the Word Rate map with")
fs(11,"The header gives no sign of it","The T1 is not at fault, as it fits SPM8's template as deposited (0.26, and 0.11 reversed) like the T1 images of six others. The header gives no sign of it")
F[10]['statement']=F[10]['statement'].replace("The header gives no sign of it","The functional image's header gives no sign of the reversal")
# Round 1: the reasons as the verifier wrote them
r1=d['verifications'][0]['results']; m=0
for r in r1:
    t=r['reason']; u=re.sub(r"\s*Its outcome is marked as one that changes.*?\(problem 1\)\.","",t); u=re.sub(r"\s*Marked as fragile\.","",u)
    m+=u!=t; r['reason']=u
rep=open('transcripts/brennan-2016/verifier-1-report.md').read()
for r in r1:
    assert r['reason'].strip() in rep,(r['claim'],r['reason'])
print('round-1 reasons restored',m)
G="I agree with all 25 as the result of the stated main reading. They match the printed verdicts and the criteria as coded in judge and judge_maps."
SAMP=" Start-of-volume sampling, first-listed readings, and comparison order (a) where the orders disagree are stated and reasonable."
B=" Frequency and breaks orthogonal to Word Rate, reading (b), is stated and reasonable, but the support is weaker than the text says."
AR=" Eight region outcomes change with serial correlation modelled. This is disclosed, but those outcomes are not firm."
SIX=" The six region outcomes that change do so because the localizer picks different spheres. The text never says this."
RESP="No change of outcome. The assumption now says that the match to -0.54 also needs the clitics left out. The outcome with regions from a localizer with Word Rate alone is printed on its own"
ar={'fig4-pos-ngrams-four-rois','fig4-mg-node-counts-four-rois','table1-latl-markov','table1-latl-cfg','table1-latl-mg','table1-lifg-no-hierarchical','table1-lptl-markov','table1-mg-absent-outside-left-temporal'}
six={'fig4-mg-node-counts-four-rois','table1-latl-markov','table1-latl-mg','table1-lifg-markov','table1-lptl-cfg','table1-mg-absent-outside-left-temporal'}
alone={'fig4-mg-node-counts-four-rois':'partially reproduced','table1-latl-cfg':'reproduced in order (a)','table1-lifg-markov':'partially reproduced'}
res=[]
for c,o in O.items():
    a,b=G,"No change."
    if c in region:
        if o.get('assumed'): a+=B+SAMP
        if c in six: a+=SIX
        if c in ar: a+=AR
        b=RESP+(f" and would be {alone[c]}." if c in alone else " and is the same in order (a).")
        if c in six: b+=" The notebook prints that this outcome changes when only the regions change, and not when only the models change, and the text says so."
        if c in ar: b+=" The summary now calls the outcomes that change with serial correlation not firm."
    if c==ALONE:
        a+=B+SAMP; b="No change of outcome. The assumption now says that the match to -0.54 also needs the clitics left out, and the clitics are listed as an assumption."
    if c=='predictor-correlations':
        a+=" The match to r = -0.54 also depends on dropping the clitics. With clitics added, reading (b) gives -0.031, not -0.517. No text says this. 'Four of six agree under either reading' omits that the frequency correlation falls to -0.031 under (b)."
        b="No change of outcome. The conclusion, the header, the README and finding 7 now say that the match needs both reading (b) and the clitics left out. The text on the models no longer defends leaving them out by the count of matched values, since that count is four against four under (a); the reason given is that the file has no time for them."
    if c=='fig4-mg-node-counts-four-rois':
        a+=" 'At least one MG node count' is the criterion's second reading. The first, both counts in all four regions, fails because mg.bu in LIFG is not significant. The text does not say so."; b+=" The conclusion now says which reading holds and which fails."
    if c=='table1-lifg-no-hierarchical': a+=" The criterion itself fixes order (a)."
    if c=='fig5-word-rate-localizer':
        a="My agreement is conditional. The assumption is incompletely stated. Results 3.3, paragraph 1, says the predictors were entered 'along with non-syntactic control predictors, including the language localizer Word Rate predictor after being residualized against lower-level covariates'. The sentence is ambiguous. If it applies to Word Rate, the map tests Word Rate's unique effect, which is what reading (a) estimates. Reading (a) gives not reproduced as adopted, and reproduced at mid-volume. The claims file, the notebook and the record all omit this passage, and I missed it in round 1."
        b="Outcome kept, and no change is proposed. The section now quotes the sentence and weighs it. 'After being residualized' is taken to go with the three syntactic predictors, as Methods 2.6 describes that step for them and for no other. The notebook shows that residualising Word Rate against sound, frequency and breaks is the same as reading (a), and that residualising it against sound alone leaves (b) as it is. The outcome is stated as conditional on this. The omission from the criterion is asked of a reader in questions/brennan-2016.yaml, and the authors are asked in finding 7."
    if c in ('fig5-pos-bigram-fusiform','whole-brain-no-cfg-mg-effects','whole-brain-frequency-lifg'):
        a+=" The outcome changes at 3 mm. All 23 batch files write 2 mm, which settles that reading."
    if c=='fig5-cfg-surprisal-uncorrected-trends':
        a+=" 50 voxels, and the most probable label, are stated and reasonable. The criterion lists 'no size limit' as a reading, and it gives partially reproduced in the adopted model. Mid-volume sampling also gives partially reproduced. Neither outcome is stated."
        b="No change of outcome. The conclusion and the notes now state both."
    if c=='whole-brain-mg-no-clusters-liberal': a+=" 50 voxels is stated and reasonable."
    res.append(dict(claim=c,agrees=True,outcome=o['outcome'],reason=a,response=b))
d['verifications'].append(dict(date='2026-12-31',kind='agent',by=d['verifications'][0]['by'],
 reviewed="The full executed notebook of the revised version with its conclusions and summary, the helper module, the README, the claims file and this record, with the paper under paper/. The verifier read outputs and code and did not re-run anything.",
 results=res,findings=[
 dict(finding=1,agrees=True,reason="Shown, yes. The MD5 matches, the gzip CRC check fails, and the stream is 600 bytes too long. nibabel opens the file without an error. Counted from the end of the file, the sampled volumes from 15 to 371 correlate at 0.999 to 1.0. The same file key is printed for all five snapshots. `critical` is right. A strict gzip check does reveal the damage, so it is not wholly hidden. But the usual reader returns a full-size series without an error, with most volumes displaced.",response="Rating kept. No change."),
 dict(finding=11,agrees=True,reason="Shown, yes for the mismatch. Not directly shown is that the functional image is the wrong one and not the T1. The test only compares the two. Comparing each with the template would settle it. The T1's key is not printed for the other versions. `critical` is right. The printed header directions give no warning, and a rigid fit that trusts them fails. A visual check of the registration would reveal it.",
  response="Rating kept. The cell now compares the T1 of sub-38 and of six others with SPM8's T1 template. All seven fit better as deposited (sub-38 0.262, and 0.108 reversed), so the functional image is the wrong one. The functional images were not compared with the template in the notebook. Tried while preparing, that fit chose the wrong direction for three of the six others. The T1's key is now printed and is the same in all five snapshots.")]))
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=105))
E
python3 $TMPDIR/rec.py && python3 tools/entry.py check entries/brennan-2016 | tail -5
git diff -U0 -- attempts entries questions | grep '^+' | grep -n "—\|\brather\b"; date -u
(time python tools/entry.py all entries/brennan-2016) > $TMPDIR/run.log 2>&1; tail -8 $TMPDIR/run.log; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

The final run passes. Last checks: any output drift, consistency across notebook, README and record, and one small addition. The clitics question belongs in the methods finding too.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
p='attempts/brennan-2016-01.yaml'; d=yaml.safe_load(open(p)); s=d['findings'][8]
a="whether word frequency and breaks were made orthogonal to Word Rate, and which"
assert s['statement'].count(a)==1
s['statement']=s['statement'].replace(a,"whether word frequency and breaks were made orthogonal to Word Rate, how clitics without a time were treated, and which")
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=105))
E
python3 $TMPDIR/dump.py > $TMPDIR/nb3.txt
python3 - <<'E'
import json,os,re,yaml,subprocess
T=os.environ['TMPDIR']
out=lambda f:[l.rstrip() for b in re.findall(r"---OUT\n(.*?)(?=\n##### |\Z)",open(f).read(),re.S) for l in b.split('\n') if l.strip()]
from collections import Counter
a,b=Counter(out(T+'/nb2.txt')),Counter(out(T+'/nb3.txt'))
print("output lines that differ:",list((a-b))[:5],list((b-a))[:5])
d=yaml.safe_load(open('attempts/brennan-2016-01.yaml')); old=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/brennan-2016-01.yaml']))
n=[o['outcome'] for o in d['outcomes']]; print(n==[o['outcome'] for o in old['outcomes']],Counter(n), [f['kind'] for f in d['findings']]==[f['kind'] for f in old['findings']], len(d['verifications']))
name=dict(reproduced='Reproduced',partially_reproduced='Partially reproduced',not_reproduced='Not reproduced')
nb=json.load(open('executed/brennan-2016/reproduce_brennan_2016.ipynb')); md='\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type']=='markdown'); rd=open('entries/brennan-2016/README.md').read()
for o in d['outcomes']:
    row=f"| {o['claim']} | {name[o['outcome']]} | {'yes' if o.get('assumed') else 'no'} |"
    assert row in md and row in rd,row
for i in (1,6,8,10): print(d['findings'][i]['statement'],'\n')
E
python3 tools/entry.py check entries/brennan-2016 | tail -2; git status --short | grep -v '^??'; date -u
```

```
output lines that differ: ['Brain mask 230571 voxels of 2 mm; 743.6 s of audio; 510 s so far', 'Total time 11.5 min'] ['Brain mask 230571 voxels of 2 mm; 743.6 s of audio; 490 s so far', 'Total time 11.2 min']
True Counter({'not_reproduced': 10, 'partially_reproduced': 8, 'reproduced': 7}) True 2
The README says the preprocessed images are high-pass filtered at 1/128 Hz and lack the first 10 volumes. They have all 372 volumes from the start of the scan, including the start-up transient (the first volume of sub-18 is 39% above the mean), and keep slow drift (36% of the variance of a central block in sub-18). Taking the README at its word places every event 20 s too early, as 20 s would be subtracted from onsets that are already right. 

Methods 2.4.2 says the syntactic predictors were made orthogonal to Word Rate, and does not say how word frequency was treated. The reported correlation of cfg.surp with word frequency (-0.54) is matched with the authors' values when frequency is made orthogonal too (-0.52), and not when it is left as it is (-0.08) or only centred over words (-0.44). To the authors, was this done for word frequency and prosodic breaks? This attempt assumes it was. It changes what Word Rate measures in the localizer and the whole brain model, and seven outcomes. The match also needs the clitics that have no time left out; with them added to the word before it is -0.03. With frequency orthogonal the Word Rate map has left temporal and left frontal clusters, as in Figure 5. Without it no positive cluster survives correction in the main model (start of volume sampling, sound convolved, 2 mm, 23 participants). One left temporal cluster does with sound not convolved or with sub-38 added, and a left temporal and a left frontal one do at mid-volume. Results 3.3, paragraph 1, may add that Word Rate itself was 'residualized against lower-level covariates', which Methods 2.6 does not say. Was it, and against which predictors? 

To the authors, how were the regio
[... 10 more lines not kept]
```

**Agent**

I've answered round 2 of the verifier's report for `brennan-2016-01`: no outcome changed and none is proposed, so a third round isn't needed. The totals stay at 7 reproduced, 8 partially reproduced and 10 not reproduced. The full run, `python tools/entry.py all entries/brennan-2016`, passes with 0 errors in 675 s. Nothing is committed or pushed.

## Outcome kept with a condition
**`fig5-word-rate-localizer` stays reproduced, but conditionally.** The verifier pointed to an ambiguous sentence in Results 3.3 that may say Word Rate itself was residualised.
- I take the sentence to describe the three syntactic predictors, because Methods 2.6 describes that step only for them.
- If it means Word Rate was residualised against word frequency and breaks, the outcome would be not reproduced as sampled here, and reproduced at mid-volume.
- The notebook now quotes and weighs the sentence, and I added a question for a reader because the claims file omits it.

## Added
- **Why six region outcomes depend on the control predictors:** they change only because the regions move. Changing just the models changes none.
- **Regions from Word Rate alone:** these are now shown separately, and three claims would differ:

| Claim | Now | With Word Rate alone |
|---|---|---|
| `fig4-mg-node-counts-four-rois` | reproduced | partially reproduced |
| `table1-latl-cfg` | partially reproduced | reproduced |
| `table1-lifg-markov` | not reproduced | partially reproduced |

- **sub-38:** its T1 fits the template as deposited, so the functional image is the reversed one. Both critical findings keep their rating, as the verifier agreed.

## Corrected
- **Timing error:** taking the dataset's README at its word places events 20 s too early, not late.
- **The -0.54 correlation:** the text now says the match also needs the clitics left out.
- **Finding 7:** its statement about surviving clusters is now limited to the main model.
- **Unstated results:** the "no size limit" result and which reading of the Minimalist Grammar node-count claim holds are now given.
- **Entry README:** it now names serial correlation, which changes eight region outcomes, as one of the two details that matter most. The notebook summary calls those eight not firm.
- **Round-1 reasons:** eight had wording of mine added; they are back to the verifier's own words.

## Not done
- **sub-38's functional image was not compared with the template in the notebook.** I tried it beforehand, and it picked the wrong direction for three of six other participants.
- **Adding the clitics was not tested for the whole-brain maps.** The record now says so.
- **Two earlier points stay open, as disclosed:** head movement above 1 mm is still unexplained, and the paper's preference for non-contiguous peaks is not implemented.

## End of run

27 turns, 31 minutes, $3.29 at API prices, result: success.
