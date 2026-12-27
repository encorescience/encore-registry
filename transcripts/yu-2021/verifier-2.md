# yu-2021 · verifier-2 · run 51910552457

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -50 | xargs ls -la; cat round-1-report.md
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:40 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:40 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 26 06:50 ./.env
-rw-r--r-- 1 runner runner       0 Dec 26 06:50 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 26 06:50 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 26 06:50 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 26 06:50 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 26 06:50 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 26 06:50 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 26 06:50 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:40 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:40 ./.github
-rw-r--r-- 1 runner runner       0 Dec 26 06:50 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:40 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:40 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 26 06:50 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:40 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:40 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:40 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 26 06:50 ./.yarnrc
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; wc -l *.yaml; head -c 6000 yu-2021.yaml; echo; echo =======; head -c 28000 yu-2021-01.yaml
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/51ef58de-4d92-47d2-b811-8b1bbda97e70/tool-results/bq2i133j2.txt

Preview (first 2KB):
# Yu, Niu, Krook-Magnuson & He (2021) from FIGSHARE:14150336

Tests the findings of [Yu et al. (2021)](https://doi.org/10.1038/s41467-021-22743-7) that can be tested on
[FIGSHARE:14150336](https://doi.org/10.6084/m9.figshare.14150336.v2), version 2: the sorted spikes of ten rats
under isoflurane, with focused ultrasound at S1 and at the electrode shank (Figure 5).

| Claim | Outcome |
|---|---|
| fig5ab-unit-classes | reproduced |
| fig5a-rsu-prf-effect | reproduced |
| fig5a-rsu-posthoc | reproduced (assumption) |
| fig5b-fsu-no-prf-effect | reproduced |
| fig5c-interaction | reproduced |
| fig5eg-sshk-unit-classes | reproduced (assumption) |
| fig5e-sshk100-rsu-no-effect | reproduced |
| fig5f-sshk100-fsu-no-effect | reproduced |
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 yu-2021-01.yaml
```

```
fig7c-pv-camkii-waveforms
  outcome: blocked
  blocked_by: data_missing
  notes: The mouse recordings are not in the deposit. The paper's Data availability offers other data on request.
    It also names a Source Data file, which could not be fetched here (the journal's site answered 503, and Europe
    PMC could not be reached), so what it holds is not known.
- claim: fig7d-pv-prefer-30hz
  outcome: blocked
  blocked_by: data_missing
  notes: The mouse recordings are not in the deposit. The paper's Data availability offers other data on request.
    It also names a Source Data file, which could not be fetched here (the journal's site answered 503, and Europe
    PMC could not be reached), so what it holds is not known.
- claim: fig7e-camkii-prefer-300hz
  outcome: blocked
  blocked_by: data_missing
  notes: The mouse recordings are not in the deposit. The paper's Data availability offers other data on request.
    It also names a Source Data file, which could not be fetched here (the journal's site answered 503, and Europe
    PMC could not be reached), so what it holds is not known.
- claim: supp2-a1-not-activated
  outcome: blocked
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/nb.txt
import json
n=json.load(open('reproduce_yu_2021.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n#### [{i}] {c['cell_type']} ec={c.get('execution_count')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--OUT--',o.get('name',o['output_type'])); print(''.join(t))
E
wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
1792  15762 112069 /tmp/claude-1001/nb.txt

#### [0] markdown ec=None
# Reproducing Yu et al. (2021) from FIGSHARE:14150336

Paper: Yu K, Niu X, Krook-Magnuson E, He B (2021). Intrinsic functional neuron-type selectivity of
transcranial focused ultrasound neuromodulation. Nature Communications 12, 2519.
[doi:10.1038/s41467-021-22743-7](https://doi.org/10.1038/s41467-021-22743-7). The claims file was
written from the version of record (main text and Methods). The supplement was not supplied.

Dataset: [FIGSHARE:14150336](https://doi.org/10.6084/m9.figshare.14150336.v2), version 2, the newest.
The paper cites the record without a version. Versions 1 and 2 hold the same single file (id 26670974,
MD5 9273355423001a311e2d605ac5e9899d), so the choice does not change any result.

The deposit holds the sorted spikes of ten rats under isoflurane, for ultrasound at S1 (tFUS) and at the
electrode shank at 100% and 43% (SSHK_100, SSHK_43), at five pulse repetition frequencies (PRF). That is the
experiment of Figure 5. It also holds the paper's script for the normalized spike rate and the script's
output for tFUS. RSU is a regular-spiking unit and FSU a fast-spiking unit.

| Claim | Status |
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29000
```

```
#7                    True      1.125      1.125          True                2417               2170     False RSU to RSU

76 pairs; 76 SSHK_100 units and 76 of 525 SSHK_43 units, in animals [np.int64(1), np.int64(2), np.int64(5), np.int64(6), np.int64(8), np.int64(9), np.int64(10)]
Every spike before onset identical: True ; IP and AHP identical: True
Time after onset, SSHK_43 / SSHK_100: 1.12500 to 1.12500; trials where SSHK_43 has more spikes: 0
Filed under the same PRF: 22 ; under another PRF: 54
Labels: {'RSU to FSU': 35, 'FSU to FSU': 24, 'RSU to RSU': 17}

Example, SSHK100_Animal1_PRF30 #3 and SSHK43_Animal1_PRF30 #2, trial 1 (ms):
   [-34.73 -19.71  29.81  46.42  48.6   62.15]
   [-34.73 -19.71  33.54  52.23  54.67]


#### [13] code ec=7
# tFUS recordings filed under different PRFs that hold the same spikes.
t = between[between.cond_a == "tFUS"]
print(t.assign(pair=t.file_a + " #" + t.unit_a.astype(str) + " / " + t.file_b + " #" + t.unit_b.astype(str))[["pair", "shared", "type_a", "type_b"]].round(3).to_string(index=False))
print("Units involved:", len(set(t.a) | set(t.b)), "of", (units.cond == "tFUS").sum())
s = between[(between.cond_a == "SSHK_100") & (between.cond_b == "SSHK_100")]
print("SSHK_100 pairs of the same kind:", len(s), s.shared.round(3).tolist())
[... 442 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +87001 $TMPDIR/nb.txt | head -c 29000
```

```
efore it, and the group means are 0.969 to 1.110. This rests on the assumed absolute scale and does not change the outcome.

#### [33] markdown ec=None
## fig5a-rsu-posthoc

> Under isoflurane regular-spiking units respond more at every higher PRF than at 30 Hz, and more at 4500 Hz than at 300 and 1500 Hz.

One-tailed, higher rate at the higher PRF. Reading p1 judges the uncorrected p at 0.005; p2 multiplies it by ten first.

#### [34] code ec=17
PRINTED = {(30, 300): 8.42e-4, (30, 1500): 1.76e-3, (30, 3000): 4.84e-5, (30, 4500): 8.36e-9, (300, 4500): 8.43e-6, (1500, 4500): 1.25e-3}
g = units[(units.cond == "tFUS") & (units.type == "RSU")]
main = tfus.posthoc(g.norm, g.prf)
print(pd.DataFrame([{"pair": k, "p": f"{p:.3g}", "printed": f"{PRINTED[k]:.3g}" if k in PRINTED else "not listed", "p1 (p < 0.005)": p < 0.005, "p2 (10p < 0.005)": 10 * p < 0.005} for k, p in main.items()]).to_string(index=False))
rows = []
for c, cname in CLASSES.items():
    for v, vname in RATES.items():
        h = units[(units.cond == "tFUS") & (units[c] == "RSU")]
        q = tfus.posthoc(h[v], h.prf)
        rows.append({"classes": cname, "rate": vname, "p1: pairs of 6": sum(q[k] < 0.005 for k in PRINTED), "p2: pairs of 6": sum(10 * q[k] < 0.005 for k in PRINTED),
[... 432 more lines not kept]
```

```
script as written 442  4.50    0.342
      size   mean    sem  median
prf                             
30      67  0.993  0.022   0.975
300     57  1.007  0.020   1.003
1500    54  1.027  0.027   1.051
3000    57  0.995  0.028   0.995
4500    65  1.022  0.028   1.001
Mean normalized rate by animal (units in brackets):
prf          30        300        1500       3000       4500
animal                                                      
1        1.24 (2)  1.09 (6)   1.08 (2)   0.96 (6)   1.28 (3)
2        0.87 (1)  0.72 (1)    0.8 (1)   0.81 (2)   0.68 (1)
3        0.82 (1)                                   0.79 (1)
4        0.76 (1)             0.77 (2)   0.99 (5)   0.63 (1)
5        1.06 (1)  1.23 (1)               0.8 (1)   1.1 (11)
6        0.83 (6)              0.9 (3)              0.92 (8)
7                  0.71 (1)   0.79 (3)   0.74 (2)   0.74 (4)
8       0.86 (11)  0.91 (8)   0.77 (1)   0.74 (3)   0.84 (2)
9        1.0 (29)  1.0 (35)   1.1 (17)  1.12 (13)  1.06 (30)
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cat tfus.py
```

```
"""Loading and measures for the sorted spikes of FIGSHARE:14150336, version 2.

Yu, Niu, Krook-Magnuson & He (2021), Nature Communications 12, 2519,
doi:10.1038/s41467-021-22743-7.

The deposit is one zip file. It holds one MATLAB file per condition (tFUS, SSHK_100, SSHK_43), animal
(1 to 10) and pulse repetition frequency (PRF), each a list of sorted units with the initial phase
(IP) and afterhyperpolarization (AHP) durations in seconds, a class label (RSU or FSU), and the spike
times of every trial from -67 to 67 ms around ultrasound onset. The zip is read into memory.

Where the parameters come from:

- WINDOW, 67 ms before and after onset, and the normalized rate, the mean rate after onset divided by
  the mean rate before it, each over all trials: Determine_Normalized_Spike_Rate.m in the deposit, which
  the paper's Code availability names, and steps 1 to 3 of its closing comment. The claims file (M2)
  makes that code the main reading.
- `code_as_written` repeats what that script computes. It fills np_rate and SD_rate trial by trial and
  never clears them, so a unit with fewer trials than an earlier one keeps the earlier unit's last
  trials in its averages. Files are taken in name order, the order of the deposited tFUS.csv.
- The other windows and formulas (50 ms, ratio per trial) are the readings M2 of the claims file names.
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +6001 yu-2021.yaml | head -c 28000
```

```
er does not say this in words. It is read from the unpaired tests (Kruskal-Wallis,
#   two-sample Wilcoxon), from the printed p-values, which fit a chi-squared with 4 degrees of
#   freedom, and from the group sizes, 31 of the 146 RSUs being at PRF 3000 Hz (Figure 4h) and
#   28 + 25 = 53 PV neurons being split over two PRFs (Figure 7). So the printed unit counts are
#   totals over the five PRFs. Against independence, the paper shows one unit under two PRFs (Figure 3
#   legend, "same unit under tFUS stimulation at 300 Hz and 3000 Hz PRF") and speaks of "each single
#   unit in different ultrasound sessions" (Results, Rat somatosensory cortex, paragraph 4). A unit
#   recorded under several PRFs then gives one value to each of those groups.
#   Selection: "single-unit preselection" was made in Offline Sorter (Methods, MUA and LFP data
#   processing), with no criteria given. The units as deposited are used, with no further selection.
#
# M6. Tests, in R. Kruskal-Wallis over the five PRFs, significant at p < 0.05. The paper states no
#   level for it; 0.05 is read from its calling p = 0.006 and p = 0.042 significant and p = 0.078
#   not. Post hoc one-tailed two-sample Wilcoxon tests over the 10 pairs of PRFs with Bonferroni
#   correction. OPEN: whether the printed p-values are before or after the correction. Readings:
#   (p1) uncorrected and judged at 0.005, the main reading, as the legends' first star is p < 0.005,
#   which is 0.05/10; (p2) already multiplied by 10 and judged at the same star, p < 0.005, as the
#   legends' words "with Bonferroni correction" also allow. The tail is not stated; the main reading is a higher rate at the
#   higher PRF ("significantly increase their firing rates", Results, paragraph 5), unless a claim says otherwise.
#
[... 465 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +34001 yu-2021.yaml
```

```
d when the three-way interaction has p < 0.05.
    It needs the recordings under both anesthetics.
- id: supp6i-rsu-prf-and-anesthesia
  statement: The spike rate of regular-spiking units depends on both the PRF level and the anesthesia method.
  source: Results, Rat somatosensory cortex, paragraph 7; Supplementary Fig. 6i (not read)
  quote: Significant effects of the PRF ( p = 1.97 × 10 −6 ) and the anesthesia method ( p = 0.0069) were found
  statistics:
  - about: main effect of PRF, RSUs
    test: two-way ANOVA
    p: 1.97e-06
  - about: main effect of anesthesia method, RSUs
    test: two-way ANOVA
    p: 0.0069
  depends_on:
  - fig4a-unit-classes
  - fig5ab-unit-classes
  criterion: Two-way ANOVA of PRF and anesthesia (M7) on the RSU values of three-way-anova-anesthesia, with the
    readings of M7 for the sums of squares. The figure was not supplied; that the rates are normalized is read
    from the sentences before. Reproduced when both main effects have p < 0.05, partially when one does. It
    needs the recordings under both anesthetics.
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
tail -n +38 README.md; echo; echo =====ATTEMPT; head -c 27000 yu-2021-01.yaml | head -c 15000
```

```
- `tfus.py`: loading the deposit, the normalized rate as described and as the script computes it, k-means
  classes, the tests, the comparison of spike trains between units, and the scale of the time axis.

=====ATTEMPT
schema_version: 3
id: yu-2021-01
datasets:
- archive: figshare
  id: '14150336'
  version: '2'
  doi: 10.6084/m9.figshare.14150336.v2
  relation: primary
paper: doi:10.1038/s41467-021-22743-7
date: 2026-12-26
entry: yu-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 yu-2021-01.yaml | tail -c +15001
```

```
the formula in the closing comment of the deposited Determine_Normalized_Spike_Rate.m
    (mean rate 0 to 67 ms after onset over mean rate in the 67 ms before it, over the unit's trials), applied to
    each unit's own trials. The script as written also mixes in trials of earlier units; it is shown as a variant.
  - Variants on restored time put the spike times before and after onset back on one scale, taken as multiples of
    0.1 sample (assumption, measured in the cell finding-time-scales). They decide no outcome.
- claim: fig5c-interaction
  outcome: reproduced
  notebook: reproduce_yu_2021.ipynb
  output: claim:fig5c-interaction
  notes: Interaction F = 9.37, p = 2.4e-07 (printed 4.09e-07). It holds with the 50 ms window, with every class
    definition and with any one animal left out (largest p 0.00015). With the ratio taken per trial, which the deposited
    script does not use, p is 0.0842 to 0.171. With the first 67 ms of restored time there is no interaction (p
    = 0.331 and 0.377).
  deviations:
  - The normalized rate follows the formula in the closing comment of the deposited Determine_Normalized_Spike_Rate.m
    (mean rate 0 to 67 ms after onset over mean rate in the 67 ms before it, over the unit's trials), applied to
    each unit's own trials. The script as written also mixes in trials of earlier units; it is shown as a variant.
  - Variants on restored time put the spike times before and after onset back on one scale, taken as multiples of
    0.1 sample (assumption, measured in the cell finding-time-scales). They decide no outcome.
- claim: three-way-anova-anesthesia
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 6100 yu-2021.yaml; python3 - <<'E'
import json,yaml,collections
c=yaml.safe_load(open('yu-2021.yaml'));a=yaml.safe_load(open('yu-2021-01.yaml'))
print(len(c['claims']));print(a.keys())
k=[x for x in a if isinstance(a[x],list)]
for x in k: print(x,len(a[x]))
o=a.get('claims') or a.get('outcomes') or a.get('results')
print(collections.Counter(x['outcome'] for x in o), set(x['id'] for x in c['claims'])^set(x['claim'] for x in o))
print([(x['claim'],x['outcome'],x.get('assumed')) for x in o if x['outcome']!='blocked'])
for i,f in enumerate(a['findings'],1): print(i,f['kind'],f.get('severity'),f.get('output'),f.get('versions'),f.get('fixed_in'))
n=json.load(open('reproduce_yu_2021.ipynb'))
for i,x in enumerate(n['cells']): print(i,x.get('id'),x['metadata'])
E
```

```
# Claims for Yu, Niu, Krook-Magnuson & He (2021), "Intrinsic functional neuron-type selectivity of
# transcranial focused ultrasound neuromodulation", Nature Communications 12, 2519,
# doi:10.1038/s41467-021-22743-7, on FIGSHARE:14150336.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1038-s41467-021-22743-7.txt, the version of record (PubMed Central,
# PMC8097024, JATS XML flattened), main text, Methods, tables and legends. No PDF was supplied, so
# no figure was seen, and values shown only in panels are not recorded.
# Not read: the Supplementary Information (Supplementary Figs. 1 to 12, Table 1, Notes 1 to 3), the
# Source Data file, the Reporting Summary and the peer review file. None was supplied. The claims on
# Figures 2 to 7 rest on the main text, which carries their tests, sample sizes and Methods. The
# claims whose id starts with "supp" rest on sentences of the main text alone, and each says so.
# Code: the paper's Code availability places its code for the normalized spike rate in the same
# Figshare record as the data (10.6084/m9.figshare.14150336). That record is one zip file holding the
# data, which a reader may not open, so the code was NOT read. Other code is on request only.
# The quote checker does not find p = 9.3e-05 (Figure 6b, PRF 1500 against 3000 Hz), as the paper
# prints it "9.30 x 10-5"; confirmed by reading.
# The title and description of the record on Figshare (version 2) were read. They describe
# sorted units of 10 rats under isoflurane, five PRFs, in three conditions, tFUS at S1, SSHK 100%
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "bonferroni|rescal|resampl|10 animals|Data availability|Code availability|source data|67 ms|trail-specific|normaliz" paper/*.txt | cut -c1-900 | head -50
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 28,40p README.md; grep -o -i -E ".{200}Bonferroni.{200}" paper/*.txt | sed -n 1,12p; echo; grep -o -i -E ".{120}isoflurane.{0,60}%.{60}|.{80}[0-9.–-]+% isoflurane.{60}" paper/*.txt; grep -o -E ".{100}trail.{200}" paper/*.txt | head; sed -n 131p paper/*.txt | tail -c 1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np
try:
    import tfus
    fs=24414.0625; r=np.random.default_rng(0)
    for name,s in list(tfus.STEPS.items())+[('2/15',2/15),('1/5',.2),('4/27',4/27),('1/30',1/30),('1',1.)]:
        t=r.integers(1,15000,3000)*s/fs
        print(name,tfus.time_step(t,fs))
except Exception as e: print(repr(e))
# deposited end of first 67 restored ms, tFUS
print(67*(2/27)/.1)
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent**

# Verifier report, round 2: Yu et al. 2021, FIGSHARE:14150336 v2

I counted 48 claims and 48 outcomes with matching ids: 9 reproduced, 1 partially reproduced, 3 not reproduced and 35 blocked. I worked from printed outputs, `tfus.py`, the claims file and the paper text, and re-ran nothing. Cell numbers are 0-based positions in the round-2 notebook. `docs/protocol.md` was not supplied.

## 1. Outcomes and assumptions

I agree with all 48 outcomes.

| Claim | Agree | Assumption stated and reasonable? |
|---|---|---|
| fig5ab-unit-classes, fig5a-rsu-prf-effect, fig5b-fsu-no-prf-effect, fig5c-interaction, fig5e-sshk100-rsu-no-effect, fig5f-sshk100-fsu-no-effect | yes, reproduced | None flagged, none needed. The script as written gives the same outcomes for the five rate claims (cell 22, cell 40). |
| fig5a-rsu-posthoc | yes, reproduced | Yes. The printed p-values are read as uncorrected, and the match in cell 34 supports this. |
| fig5eg-sshk-unit-classes | yes, reproduced | Yes. The durations are taken as unscaled, with 99.7% and 99.4% agreement with the labels (cell 43). |
| fig5gh-sshk43-no-effect | yes, partially reproduced, low confidence | Stated and defensible. It departs from the most literal reading of M2, where the deposited code is the main result. That reading gives "reproduced". |
| supp6ad-firing-only-with-tfus | yes, not reproduced | Yes. The claims file sets the rule, and the claim fails in both windows and on both time scales (cell 55). |
| fig3a-mua-time-locked | yes, not reproduced (SSHK part) | Yes. The dependence on the bin is stated. |
| arf-range | yes, not reproduced | None flagged. The missing Supplementary Table 1 is disclosed. |
| safety-low-mi-and-heating | yes, reproduced | None flagged. |
| The 35 blocked claims | yes, data_missing | Not applicable. |

**Claims file against the paper**
- M6 and fig5gh still omit that the Figure 5e–h legend describes the Kruskal-Wallis tests as "with Bonferroni correction". The Figure 6b text and legend use similar wording. The attempt handles this openly.
- I found no other misreading that affects a tested outcome.

## 2. Statements against the outputs

The numbers in the "Result" cells, the Summary, the README and the outcome notes match the outputs, with these exceptions.

**Not supported, or worded too strongly**
1. Cell 17: "No unit shares spikes with a unit of another animal." Cell 14 prints a largest shared fraction of 0.0119. It should say that no unit shares more than 1.2% of its pre-onset spikes.
2. Cell 21: the three SSHK groups respond at the same delay, "which supports the scale".
   - This supports the relative scales between groups. It does not support the absolute 0.1-sample scale, because any common factor would keep the alignment.
   - The equal 0.135 ms shortest intervals (cell 18) have the same limit.
   - Cell 19 and finding 14 correctly say the absolute scale is not known.
3. Cell 66: the fig5a and fig5c effects come mostly from the end of the window, "which on the restored scale lies after the ultrasound".
   - The first half holds whatever the absolute scale. The first 67 restored ms are the first 49.6 deposited ms, and the interaction is absent there (cell 40).
   - The second half depends entirely on the assumed absolute scale. The Summary does not say so, although cell 32 does.
4. Cell 53: "The outcome rests on the choice of own trials (assumption)." This is incomplete, because cell 52 shows other readings that change the result:
   - RSU p is 0.152 with the ratio per trial over 67 ms, and 0.0952 with z-scored classes.
   - FSU p is 0.00191 with the ratio per trial over 50 ms.
   - Neither the conclusion nor the record's note mentions these.
5. Cell 59 and the fig3a note call animal 2's shank shams "flat". They are 0.93 and 0.80 times baseline (cell 58), so they are below baseline.
6. Cell 4 and finding 8 give "for example 184 and 503" trials within one recording. Cell 3 prints only overall trial counts and the number of mixed recordings, so this pairing is not shown.

**Omissions**
- Cell 13 prints two pairs of SSHK_100 units from different recordings sharing 20% and 20.9% of spikes. No text or finding mentions them.
- On restored time, three tFUS recordings rise in the first 50 ms at each PRF (cell 58). Cell 59 reports only that no animal shows the full pattern at both PRFs.
- On restored time, tFUS FSUs rise in the first 50 ms (64.7 ± 4.2 against 57.9, cell 55). Cell 56 does not say so. The criterion concerns RSUs, so the outcome stands.

**Not checkable from the notebook**
- The 503 errors when fetching Source Data.
- The isoflurane level in "the archive's description" (finding 9). The README level is in cell 6.
- The question said to be in `questions/yu-2021.yaml`.

**My round-1 reasons in the record**
- They are faithful and close to my wording, with `agrees: true` correct throughout.
- One omission matters. The fig5gh entry gives my Bonferroni point without my conclusion: the printed p-values for 5e and 5f are uncorrected, so I kept the uncorrected reading.
- Problems 4 (R script), 8 (short intervals) and 9 (duplicate search) have no recorded response, although the notebook now addresses all three.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Script as written against own trials | Resolved. Both results are stated (cells 23, 53). |
| 2. The 76 copies | Resolved. The result without them is stated, as is "not good evidence for or against". |
| 3. Dependence on the 50 ms bin; late tFUS onset | Bin dependence resolved. The late onset is still unexplained, and this is disclosed. |
| 4. R script not shown | Resolved (cell 6). It uses `kruskal.test` with no correction, and leaves the Wilcoxon tail and the ANOVA open. |
| 5. supp6ad and fig3a without the copies | Resolved (cells 55, 58). |
| 6. Circular labels; z-scored failure | Resolved (cells 29, 44). |
| 7. Fragile absence results | Resolved. The animals are named (cells 38, 47, 50, 66). |
| 8. Doubtful single units | Resolved (cell 16, finding 3). |
| 9. Duplicate search across animals | Resolved (cell 14), apart from the wording in item 1 of section 2. |
| 10. Bonferroni wording | Resolved in the attempt: p × 2 = 0.043, p × 4 = 0.0861. The claims file is unchanged. |
| Requests: script and README printed, sample-grid check, p per omitted animal, exact and asymptotic p | All done (cells 6, 18, 31–52, 34). |

**What remains that bears on a conclusion**
- **fig5gh:** the result changes with own trials, copies, time scale, rate formula and correction. On restored durations without the copies, both classes show an effect (p = 0.0167 and 0.000338). The outcome label should carry little weight, and the conclusion should add the readings in item 4 of section 2.
- **Absolute time scale:** it is assumed, not measured. `time_step` tries only four candidate steps, so "largest step" means the largest of those four. Whether the tFUS response falls inside or after the ultrasound stays open. No outcome depends on it.
- **Onset alignment:** the late tFUS onset, 45 ms against 5 ms under SSHK_100, cannot be checked without a stimulus record. It bears on supp6ad and fig3a.
- **Supplement and Source Data:** neither was available. They bear on arf-range, supp6ad and possibly some blocked claims.

## 4. Findings rated `critical`

Two findings are rated `critical`: numbers 1 and 14.

**Finding 1 (76 SSHK_43 units are SSHK_100 units with altered times)**
- **Shown:** yes. It names `finding-scaled-copies`, which is cell 12. That cell prints:
  - 76 pairs, in animals 1, 2, 5, 6, 8, 9 and 10;
  - all pre-onset spikes, IP and AHP identical;
  - a post-onset ratio of 1.12500 throughout, with no trial where SSHK_43 has more spikes;
  - 54 pairs under another PRF, and 35 going from RSU to FSU.
- The link between 1.125 and the two time scales comes from cell 18, not cell 12: (1/12)/(2/27) = 1.125.
- **Limit:** the outputs show the same units filed twice. The fewer late spikes fit SSHK_43 being the truncated copy, but they do not prove which condition was really recorded.
- **Rating:** `critical` is right. One unit is deposited as two, under different conditions and often different PRFs and labels, and nothing in the files says so.

**Finding 14 (different time scales before and after onset)**
- **Shown:** yes. It names `finding-time-scales`, which is cell 18. That cell prints:
  - all 1,503 units assigned a pair of steps, with one pair per recording;
  - ratios of 0.9, 0.8 (292 units) and 0.741 (233 units);
  - matching ratios from shortest intervals (0.900, 0.800, 0.741) and from rates around onset (0.892 to 0.904, 0.792, 0.747);
  - the split by PRF in SSHK_43, with `SSHK43_Animal6_PRF300` the only exception.
- The README's silence on scaling is shown in cell 6. The window lengths are correctly presented as conditional.
- **Rating:** `critical` is right. Times before and after onset are on different clocks with no notice. Normalized rates are biased everywhere, and comparisons across PRFs in SSHK_43 are confounded. Comparisons across PRFs within tFUS and within SSHK_100 are unaffected.

**Versions**
- Both findings list versions 1 and 2, and neither gives `fixed_in`.
- The outputs show the problems only in version 2 (cell 1). Version 1 rests on the statement in cell 0 that both versions hold the same file with the same MD5. No output prints the version 1 listing, so printing it would close this.

## End of run

17 turns, 2 minutes, $1.51 at API prices, result: success.
