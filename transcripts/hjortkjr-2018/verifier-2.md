# hjortkjr-2018 · verifier-2 · run 52087250339

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; cat round-1-report.md
```

```
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 09:14 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 09:14 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 27 09:46 ./.env
-rw-r--r-- 1 runner runner        0 Dec 27 09:46 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 27 09:46 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 27 09:46 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 27 09:46 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 27 09:46 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 27 09:46 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 27 09:46 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 09:14 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 09:14 ./.github
-rw-r--r-- 1 runner runner        0 Dec 27 09:46 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 09:14 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 09:14 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 27 09:46 ./.npmrc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 09:14 ./.profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 09:14 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 09:14 ./.vscode
-rw-r--r-- 1 runner runner        0 Dec 27 09:46 ./.yarnrc
[... 94 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "hjortkjr-2018-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: hjortkjr-2018-01
3	datasets:
4	  - archive: zenodo
5	    id: '1158410'
6	    version: '1158410'
7	    doi: 10.5281/zenodo.1158410
8	    relation: primary
9	paper: doi:10.1111/ejn.13855
10	date: 2026-12-27
11	entry: hjortkjr-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 855 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Hjortkjaer, Marcher-Rorsted, Fuglsang & Dau (2018) from Zenodo record 1158410
2	
3	Tests the findings of [Hjortkjaer et al. (2018)](https://doi.org/10.1111/ejn.13855) on
4	[Zenodo 1158410](https://zenodo.org/records/1158410), which holds raw EEG and clean speech envelopes of 22 listeners who did a
5	1-back or 2-back task on spoken numbers in low or high noise.
6	
7	| Claim | Outcome |
8	|---|---|
9	| Sensitivity (d') in the n-back task is lower in the 2-back than in the 1-back condition. | Blocked: data missing |
10	| Sensitivity (d') is not affected by the level of the background noise. | Blocked: data missing |
11	| Detection of 1-back targets stays high throughout the trial, while detection of 2-back targets declines as the trial progresses. | Blocked: data missing |
12	| In all conditions the pupil dilates to a peak 5 to 10 s after trial onset and then gradually decreases for the rest of the trial. | Blocked: data missing |
13	| Mean and peak pupil dilation are larger in the 2-back than in the 1-back task. | Blocked: data missing |
14	| The level of the background noise has no significant effect on mean or peak pupil dilation. | Blocked: data missing |
15	| Posterior alpha power (8-13 Hz, electrode Oz) is lower in the 2-back than in the 1-back task. | Reproduced |
16	| The decrease in alpha power with n-back level covers a widespread cluster of posterior and central electrodes. | Reproduced |
17	| Frontal theta power (4-7 Hz, electrode AFz) is higher in the 2-back than in the 1-back task. | Reproduced |
18	| Frontal theta power rises at the start of the trial and stays high for the rest of it. | Reproduced, on an assumption |
19	| Across all electrodes, trial-averaged theta power shows no significant cluster. | Reproduced, on an assumption |
20	| The level of the background noise has no significant effect on alpha power at Oz. | Reproduced |
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json
n=json.load(open('reproduce_hjortkjr_2018.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n##### CELL {i} {c['cell_type']}")
    print(''.join(c['source']) if c['cell_type']=='markdown' else 'SRC '+str(len(''.join(c['source']))))
    for o in c.get('outputs',[]):
        if 'text' in o: print('OUT:',''.join(o['text']))
        elif 'data' in o: print('OUT data:',''.join(o['data'].get('text/plain','')) , list(o['data']))
        else: print('ERR',o.get('ename'))
E
python3 $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; echo $TMPDIR
```

```
1635  17225 116090 /tmp/claude-1001/nb.txt
/tmp/claude-1001
```

**Agent calls Bash**

```bash
head -c 60000 $TMPDIR/nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
head -c 58000 $TMPDIR/nb.txt | tail -c 29000
```

```
##### CELL 0 markdown
# Reproducing Hjortkjaer et al. (2018) from Zenodo record 1158410

**Paper.** Hjortkjaer J, Marcher-Rorsted J, Fuglsang SA, Dau T (2018). Cortical oscillations and entrainment in speech
processing during working memory load. *European Journal of Neuroscience*.
[doi:10.1111/ejn.13855](https://doi.org/10.1111/ejn.13855). The claims file was written from the full text in Europe PMC
(PMC7155003) and the published peer review file, whose author responses give details of the methods ("Response" below).

**Dataset.** [Zenodo 1158410](https://zenodo.org/records/1158410), doi:10.5281/zenodo.1158410, record 1158410. It is the
record the paper names and the only version of the deposit. It holds one file, `DATA.zip` (3.2 GB, MD5
0cef9e94fb5f6deec8ee5fec8ca54187), with one MATLAB file per subject. The zip is streamed in full and its MD5 checked.

**What it holds.** For 22 subjects, 40 trials each of raw EEG (64 scalp channels, mastoids, EOG) and the envelope of the
clean speech, at 128 Hz, with a condition code. There are no button presses, pupil sizes, noise or noisy speech.

**Readings.** The claims file lists the details the paper leaves open as O1 to O7, with the readings it allows. Every
reading is run. The main reading is (a) of each. Under O1 that is automatic cleaning in place of the cleaning by eye.
Where the readings give different outcomes, the outcome is the main reading's and is marked as resting on an assumption.
Condition means are given over the 19 subjects left after cleaning. "On an assumption" is also used where the outcome depends on which
three subjects are excluded (see "How much the outcomes depend on the subjects").
[... 411 more lines not kept]
```

```
50% rule, with 4, 5, 4 and 7 trials left.

## Band power, shared steps
Shared by the power claims: the normalized band power (M3) and its ANOVA (M9) under the readings. O1: (a) automatic
cleaning, (b) none. O2: (a) windows inside 5 to 45 s, (b) centred from 5 s. O3: divisor (a) per electrode, (b) over
all electrodes, over (i) 5 to 45 s or (ii) the whole epoch. The main reading is the first of each. The
clock variant takes the files' time 0 as speech onset, in case the authors did.

##### CELL 20 code
SRC 3052
OUT: theta AFz 1-back group trace from 0.839 to 1.158
theta AFz 2-back group trace from 0.827 to 1.122
alpha Oz 1-back group trace from 1.021 to 1.178
alpha Oz 2-back group trace from 0.896 to 1.14

OUT data: <Figure size 900x306 with 2 Axes> ['image/png', 'text/plain']

##### CELL 21 markdown
### alpha-oz-decreases-2back

[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 87000 $TMPDIR/nb.txt | tail -c 29000
```

```
## CELL 44 markdown
**Result: reproduced, on an assumption (eeg part only).** Neither theta at AFz nor alpha at Oz falls more over the trial in 2-back than in 1-back: 64 comparisons over the readings of O1 to O3 and the two measures, smallest p = 0.137. The main reading's slopes differ by -0.062 (theta, p = 0.40) and -0.032 (alpha, p = 0.48) over 40 s. Pupil size could not be tested, as the record has none.

##### CELL 45 markdown
## Envelope entrainment

Shared by the TRF claims (M5 to M8). O4: penalty (a) first derivative, (b) identity. O5: (a) training trials joined for one
fit, (b) TRFs of single trials averaged. O6: (a) r averaged over held-out trials, (b) one r over them joined. The main reading is (a) of each: the
derivative is the linked toolbox's default, a joined fit is the plain reading of TRFs "fitted separately on
the data from each subject in each of the four experimental conditions", and the toolbox's demonstration averages r over trials.

##### CELL 46 code
SRC 443
OUT: FindTRF.m
  40  %                 - 'Ridge', K (default K=[10 0], ranges [0:Inf] [0 1]) : ridge regression
  41  %                      K(2) specifies the order of the derivative of the
  42  %                      penalty (0: normal ridge, 1: first order derivative)
 123                  K=[10,0];
 211          case 'ridge'
 212              XX = gpuConvert(XX,gpu); XY = gpuConvert(XY,gpu);
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87001 $TMPDIR/nb.txt
```

```
[4, 4, 4]  partially
664587648 O7b pooled subjects mean of 4 [0.0776, 0.0652, 0.0143]  [0.0191, 0.0167, 0.014] [True, True, True]  partially
664587648 O7b pooled subjects      each [0.0605, 0.0479, 0.0087] [0.0392, 0.0356, 0.0296]          [4, 4, 0] reproduced
664588648      O7a group mean mean of 4 [0.0776, 0.0652, 0.0143] [0.0045, 0.0035, 0.0031] [True, True, True]  partially
664588648      O7a group mean      each [0.0605, 0.0479, 0.0087]  [0.009, 0.0078, 0.0068]          [4, 4, 4]  partially
664588648 O7b pooled subjects mean of 4 [0.0776, 0.0652, 0.0143]  [0.019, 0.0166, 0.0141] [True, True, True]  partially
664588648 O7b pooled subjects      each [0.0605, 0.0479, 0.0087] [0.0391, 0.0357, 0.0295]          [4, 4, 0] reproduced
664589648      O7a group mean mean of 4 [0.0776, 0.0652, 0.0143] [0.0045, 0.0033, 0.0031] [True, True, True]  partially
664589648      O7a group mean      each [0.0605, 0.0479, 0.0087] [0.0091, 0.0081, 0.0067]          [4, 4, 4]  partially
664589648 O7b pooled subjects mean of 4 [0.0776, 0.0652, 0.0143]   [0.019, 0.0165, 0.014] [True, True, True]  partially
664589648 O7b pooled subjects      each [0.0605, 0.0479, 0.0087] [0.0389, 0.0358, 0.0296]          [4, 4, 0] reproduced
664590648      O7a group mean mean of 4 [0.0776, 0.0652, 0.0143] [0.0045, 0.0033, 0.0031] [True, True, True]  partially
664590648      O7a group mean      each [0.0605, 0.0479, 0.0087]   [0.009, 0.008, 0.0069]          [4, 4, 4]  partially
664590648 O7b pooled subjects mean of 4 [0.0776, 0.0652, 0.0143]  [0.0191, 0.0167, 0.014] [True, True, True]  partially
664590648 O7b pooled subjects      each [0.0605, 0.0479, 0.0087] [0.0392, 0.0356, 0.0294]          [4, 4, 0] reproduced
664591648      O7a group mean mean of 4 [0.0776, 0.0652, 0.0143] [0.0046, 0.0034, 0.0031] [True, True, True]  partially
664591648      O7a group mean      each [0.0605, 0.0479, 0.0087] [0.0089, 0.0079, 0.0068]          [4, 4, 4]  partially
664591648 O7b pooled subjects mean of 4 [0.0776, 0.0652, 0.
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 hjortkjr-2018.yaml
```

```
# Claims for Hjortkjaer, Marcher-Rorsted, Fuglsang & Dau (2018), Eur. J. Neurosci.,
# "Cortical oscillations and entrainment in speech processing during working memory load",
# doi:10.1111/ejn.13855.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read. The full text from Europe PMC (PMC7155003, open access JATS), in
# paper/10.1111-ejn.13855.txt (abstract, Introduction, Methods, Results, legends of Figures 1 to
# 4, Discussion, Limitations, data statement), and its one supplied supplement,
# EJN-51-1279-s001.pdf, which is the journal's peer review file (reviews and the authors'
# responses). The responses describe methods and are cited below as "Response". The text lists
# a second supporting file with no name or description; it was not supplied, and no result or
# method in the text cites it. No PDF of the article was supplied, so the figures were not seen.
# Values shown only in figures (condition means of d', pupil size, power, TRF peaks and
# prediction accuracies, and the noise floor) are not known here.
#
# Code read. The Methods link http://www.ine-web.org/software/decoding for the TRF models. That
# address now serves an unrelated site. Its Internet Archive copy of 2018-12-28 is the page of the
# Telluride Decoding Toolbox and points to github.com/Neuromorphs/telluride-decoding-toolbox,
# read at commit 4d64f96b4d0ca3932ad56fe2a31558c4b8510c5f (2017-03-24, the last before the paper).
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 hjortkjr-2018.yaml; python3 - <<'E'
import json
n=json.load(open('reproduce_hjortkjr_2018.ipynb'))
for i,c in enumerate(n['cells']):
    if c['cell_type']=='code': print(i,c.get('execution_count'),c['metadata'].get('tags'))
E
```

```
h noise;
      not reproduced otherwise. The group means of the conditions and the effect size are reported
      either way.
  - id: trf-peak-no-nback-effect
    statement: The n-back level changes neither the amplitude nor the latency of the late TRF peak
      significantly.
    source: Results, Influence of WM load on speech envelope entrainment, paragraph 1; Figure 4C
    quote: No significant changes in peak amplitude ... or latency ... were found for the change in
      n-back level
    statistics:
      - about: peak amplitude
        test: repeated measures ANOVA, main effect of n-back
        statistic: F(1, 18) = 0.80
        p: 0.381
        n: 19 subjects
      - about: peak latency
        test: repeated measures ANOVA, main effect of n-back
        statistic: F(1, 18) = 0.84
        p: 0.371
        n: 19 subjects
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('reproduce_hjortkjr_2018.ipynb'))
for i in (3,20,37,40,43,46,49,75,78,93):
    print('\n#### ',i); print(''.join(n['cells'][i]['source']))
E
```

```
####  3
print("Fields:", S[0]["fields"], "| channels:", len(S[0]["labels"]), "same in all files:", len({tuple(s["labels"]) for s in S}) == 1)
print("Last six channels:", S[0]["labels"][64:])
print("Sampling rate:", {s["fs"] for s in S}, "Hz; largest irregularity of a time axis:", max(s["dt"].max() for s in S), "s; NaN values:", sum(s["nan"] for s in S))
print("Trials per subject:", {len(s["cond"]) for s in S}, "; per condition:", {tuple(np.bincount(s["cond"])[1:].tolist()) for s in S})
print("First time stamp:", {float(t) for s in S for t in s["t0"]}, "s; last time stamp from", min(s["n"].min() for s in S) / 128 - 2, "to", max(s["n"].max() for s in S) / 128 - 2, "s")
print("Largest channel offset (mean of a trial):", round(max(s["dc"].max() for s in S)), "; median SD of a scalp channel after the 0.5 Hz high-pass:",
      round(float(np.median([s["scalp_sd"] for s in S])), 1), "(consistent with microvolts, raw BioSemi offsets; the record states no unit)")
env = S[0]["env"]
print("Envelope range over the lists:", round(min(e.min() for e in env.values()), 4), "to", round(max(e.max() for e in env.values()), 4))
lists = sorted(env)
rows = []
for l in lists:
    c = np.concatenate([s["cond"][s["list"] == l] for s in S])
    e = env[l]
    last = np.where(e > 0.02)[0][-1]
    rows.append(dict(list=l, trials=len(c), conditions=sorted({CN[q - 1] for q in c}), after_onset_s=round((len(e) - nb.SPEECH_ON) / 128, 2),
                     speech_span_s=round((last - nb.SPEECH_ON) / 128, 2), mean_env=round(e[nb.SPEECH_ON:last].mean(), 4)))
L = pd.DataFrame(rows)
print("\nDistinct envelopes:", len(lists), "; every subject has each of them twice:", all((np.unique(s["list"], return_counts=True)[1] == 2).all() for s in S))
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "noise floor|97\.5|ridge|quadratic|pupil.*(15|fifteen)|excluded|7\.6|40 mm|30\.15|10\.88|F\(?1, ?18|F1,18|percentile|telluride|lists|epoched|average.*trials|interaction" paper/10.1111-ejn.13855.txt | cut -c1-1500
```

**Agent calls Read**

```json
{
 "file_path": "nback.py"
}
```

```
1	"""Loading, cleaning and measures for Zenodo record 1158410 (Hjortkjaer et al. 2018).
2	
3	DATA.zip holds one MATLAB file per subject: 40 trials of 70 channels at 128 Hz (64 scalp, two
4	mastoids, three EOG, one speech envelope), raw except for the resampling. `load_all` streams the
5	zip once, checks its MD5, and reduces each subject in a worker process to what the claims need:
6	band power in 5 s windows, and the sums of products from which any TRF is fitted and scored.
7	
8	Where each parameter comes from. "M" and "O" numbers are those of claims/hjortkjr-2018.yaml.
9	
10	From the paper (EEG data pre-processing, and M1 to M9 of the claims file)
11	- HP_HZ, ICA_HP_HZ, BANDS, the 5 s windows with 0.5 s steps, LAGS (0 to 51 samples), LAMBDA, the
12	  electrodes FRONTAL, the 100 to 300 ms peak window, the 40 mm neighbourhood, P < 0.01.
13	- One subject re-referenced to the mean of the scalp electrodes for noisy mastoids.
14	- PENALTY: FindTRF.m of the toolbox the Methods link (telluride-decoding-toolbox, commit
15	  4d64f96b), 'Ridge' with its default order 1: tridiagonal 2, -1 with 1 at the two corners.
16	
17	Assumptions (O1a: automatic rules in place of cleaning by eye, set to give the paper's counts,
18	before any claim was tested)
19	- BAD_*: a channel is bad when its log SD (1-45 Hz) is more than 4 robust SD above the median
20	  channel, or its log SD at 30-55 Hz more than 5, or its best correlation with a neighbour is under
[... 653 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

# Verification report, round 2: doi:10.1111/ejn.13855, Zenodo 1158410

`docs/protocol.md` was not among my files, so I followed the request, the claims file and the attempt record. I did not re-run anything.

**Main result.** I agree with all 28 outcomes. However, much of the prose quotes a different run from the one printed in this notebook. In one place this changes what can be said: the claim that the theta n-back effect depends on excluding subject 6 is not supported by the printed numbers.

## 1. Outcomes and assumptions

The record has 28 outcomes: 19 reproduced, 1 partially reproduced, 1 not reproduced and 7 blocked. **I agree with every one.** The printed outputs meet the claims-file criteria under the main reading. I found no place where the claims file misreads the paper.

Nine outcomes are marked `assumed: true`, and each states its assumption.

| Claim | Is the assumption reasonable? |
|---|---|
| theta-rises-at-trial-start, theta-no-clusters, theta-no-noise-effect | Yes. O1a is closer to the paper, and O1b gives the opposite result (cells 40, 37, 31). |
| no-2back-specific-decline-in-power-or-pupil | Yes. The paper names no test. |
| band-entrainment-above-noise-floor | Yes. The claim is about group means, and the alternative is stated. |
| delta-entrainment-decreases-nback | Yes, but fragile: 4 of 16 readings pass (cell 84). |
| theta-entrainment-decreases-nback | Marking it is reasonable, but the subject 6 explanation needs correcting (section 2B). |
| trf-peak-no-nback-effect | The choice is allowed, but **the reason given is wrong**. |
| theta-entrainment-decreases-noise | The choice is allowed, but the reason is incomplete. |

- **Penalty (O4a).** The record adopts the derivative penalty "as the default of the toolbox the Methods link". Cell 45 says "the derivative is the linked toolbox's default".
  - Cell 46 prints the default as `K=[10,0]`, and order 0 is ordinary ridge. The derivative applies only when `K` is given as one number.
  - Cell 47 says this correctly and so contradicts cell 45.
  - The same error is in the record's `inputs`, in its TRF question ("that FindTRF.m applies by default") and in `nback.py:14-15`.
  - It matters because the identity penalty with averaged TRFs (O4b with O5b) makes this claim partial (p = 0.026 and 0.028, cell 61). The toolbox demonstration also averages TRFs.
- **Joining trials (O5a).** For theta noise, the record cites the demonstration in support of O6a. It does not say that the same demonstration goes against O5a. Cell 47 does say so. With O5b, p is 0.054 (cell 87).

## 2. Sentences against the printed outputs

### A. The prose comes from a different run

The printed main results are the same as those in my round-1 report. The conclusions, README and record give other values. No outcome changes.

| Text cell | Text says | Output prints (cell) |
|---|---|---|
| 29 | "F(1, 18) = 10.85"; "close to the paper's 10.88" | 10.88, equal to the paper's (28) |
| 32 | "p = 0.97, difference 0.0006" | p = 0.96, 0.0009 (31) |
| 38 | "P = 0.020 in the main reading, at Fp1, Fpz and AFz; 0.016 to 0.022 over five seeds" | P = 0.0232 at Fpz and AFz only; 0.0206 to 0.0256 (37) |
| 44 | "-0.062 (theta…) and -0.032 (alpha…)" | -0.061 and -0.031 (43) |
| 59 | "F(1, 18) = 19.23" | 19.08 (58) |
| 62 | "F(1, 18) = 1.30"; "p = 0.027 with cleaning" | 1.32; 0.026 (61) |
| 65 | "r = 0.0725 … 0.0486" | 0.0727, 0.0487 (64) |
| 68 | "0.0117 (F(1, 18) = 16.10" | 0.0116, 16.06 (67) |
| 73 | "F(1, 18) = 12.38"; "0.0177" | 12.26 (72); 0.0176 (70) |
| 76 | "F(1, 18) = 0.24, p = 0.63"; "0.0142 in 2-back"; "-0.0077" | 0.23, 0.64; 0.0141; -0.0078 (75) |
| 82 | "0.0181 (F(1, 18) = 15.06, p = 0.0011" | 0.0180, 14.81, 0.0012 (81) |
| 85 | "0.0124 (F(1, 18) = 4.93, p = 0.040"; "0.052 to 0.062" | 0.0125, 4.94, 0.039; 0.052 to 0.061 (84) |
| 88 | "0.0171 (F(1, 18) = 4.76, p = 0.043"; "0.052 to 0.070"; "p = 0.17"; "0.017 to 0.084" | 0.0170, 4.67, 0.0445; 0.054 to 0.072; 0.18 (87); 0.018 to 0.088 (93) |
| 91 | "0.0130 (F(1, 18) = 6.90, p = 0.017"; "p = 0.10" | 0.0131, 7.02, 0.016 (90); 0.094 (93) |
| 94 | Delta: "18.6%", "p = 0.099" | 20.1%, 0.092 (93) |
| 94 | Theta noise: "51.7%", "p = 0.031" | 49.0%, 0.033 (93) |
| 94 | Theta n-back: "9.5%", "p = 0.10", "p = 0.050" | 11.0%, 0.094, 0.046 (93) |
| 94 | Broadband n-back: "p = 0.017", "76%" | 0.016, 81.8% (93) |

The same values recur in these places:
- **README:** "p = 0.040", "p = 0.043", "p = 0.017, or 0.10 with all 22 subjects".
- **Cell 97:** "p = 0.040 and 0.043".
- **Attempt record:** the notes and deviations for these claims, the list finding ("0.0177"), and several responses. Those responses are "F is 10.85 in the new run", "0.016 to 0.022 over seeds", "76%", "18.6%", "51.7%" and "p = 0.050 with that subject, 0.10 with all 22".

### B. Sentences wrong in substance

- **Cell 97:** "The theta n-back effect depends on excluding subject 6." Not supported. With subject 6 put back alone, p = 0.046 and the effect holds (cell 93).
  - It is lost when subject 6 returns with subject 10 (0.057) or 13 (0.078), or when all three return (0.094).
  - The record's response, "it depends on leaving out subject 6 (p = 0.050 with that subject…)", has the same problem.
  - Dependence on the choice of exclusions in general is supported: 11.0% of choices give p < 0.05.
- **Cell 97:** "Between the run reviewed in round 1 and this one, the F values … differed by up to 2%". The printed F values here equal those of round 1. The 2% is the gap between the prose and the outputs.
- **Cell 45, and the record:** the "toolbox's default" statement (section 1).
- **README:** "'On an assumption' means that another reading … gives a different outcome, or that the outcome depends on which three subjects are excluded". This does not cover no-2back-specific-decline, where no reading changes the outcome (cell 43). It is assumed because the paper names no test.
- **Cell 19:** "Theta at AFz loses 0.4 to 5.7 dB". Cell 17 prints up to 5.8.

I found no other unsupported sentence in the "**Result:" cells, the Summary, the README or the record's notes.

### C. My round-1 reasons in the record

They are stated accurately, with the right numbers and close to my wording. Two points are not attached to any claim:
- Problem 11 (the 0.821 trial pair). Cells 3 and 4 and the last finding answer it.
- The general part of problem 1, on the cleaning thresholds.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Cleaning rules, O1a against O1b | Resolved. The outcomes are marked, and cells 16 to 18 show what was removed. |
| 2. Noise-floor level | Resolved as far as the paper allows. |
| 3. Fragile delta n-back and theta noise effects | Resolved. Both are called not robust. |
| 4. "Before the noise" window | Resolved (cells 40, 41). |
| 5. Lists confounded with noise | Resolved. The wording is corrected. |
| 6. Unequal trial rejection | Resolved (cells 13, 14). |
| 7. Joined r against an averaged floor | Resolved in code and output (cell 78). |
| 8. Whole-epoch divisor | Resolved. 64 comparisons, smallest p = 0.137. |
| 9. 3.8 against 7.6 neighbours | Disclosed. It does not affect a conclusion. |
| 10. Rank test for latency | Resolved. Wilcoxon p = 0.0036 (cell 55). |
| 11. The 0.821 pair | Resolved. Subject 22, trials 22 and 23, a transient at the first samples. |
| 12. Zenodo search output | Resolved (cell 96). |
| Lambda sweep, exclusion table, toolbox code | Supplied (cells 49, 93, 46). |

**What remains that bears on a conclusion**
1. Correct the subject 6 statement in cells 94 and 97 and in the record.
2. Correct the reason for O4a, on which trf-peak-no-nback-effect rests. State that the demonstration goes against O5a.
3. Make the prose, README and record match the printed run. This changes no outcome.
4. Some points cannot be settled from the deposit:
   - the paper's three excluded subjects
   - its cleaning choices
   - the noise-floor level
   - the penalty and trial joining
   - whether the n-back codes are correct

## 4. Critical findings

**No finding is rated `critical`.** The record has 12 findings, rated `major` or `minor` or left unrated. None gives `versions` or `fixed_in`. I see none that should be raised to `critical`, because the printed checks show no mislabelled, duplicated or misaligned data. The n-back code cannot be checked independently.

Some findings name a cell that shows only part of what they state:
- **Finding 3:** the offsets of "about 128,000" are in cell 3. The named cell 8 shows 15,841 for one subject.
- **Finding 4:** the evoked response at time 0 is in cell 5, not the named cell 7.
- **Finding 5:** "12 of 22 subjects" comes from cell 13, not the named cell 9.
- **Finding 12:** "16 of 22 subjects" and r = 0.82 are in cell 3. The named cell 10 shows subject 7 only.

## End of run

14 turns, 2 minutes, $1.49 at API prices, result: success.
