# wickramasuriya-2019 · recorder · run 52494964347

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; python tools/readme_row.py wickramasuriya-2019; ls -la transcripts/wickramasuriya-2019 summaries | head -40; wc attempts/wickramasuriya-2019-01.yaml claims/wickramasuriya-2019.yaml transcripts/wickramasuriya-2019/*.md
```

**Agent calls Bash**

```bash
cat claims/wickramasuriya-2019.yaml; grep -n -i -B3 -A25 'noneeg' targets/dandisets.json | head -80
```

```
<persisted-output>
Output too large (40.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3ec3c1f0-6352-4b15-80e6-f0d67b8f0763/tool-results/bxcx0i9py.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
# Claims for Wickramasuriya, Amin and Faghih (2019), Frontiers in Neuroscience,
# doi:10.3389/fnins.2019.00780, on PhysioNet noneeg.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC6692489, JATS
# flattened to paper/10.3389-fnins.2019.00780.txt). Introduction, Materials and Methods,
# Results, Discussion, Tables 1 to 3 and the figure legends. The paper has no supplement. No
# PDF was supplied, so Figures 2 to 4 were not seen, only their legends and the sentences
# that cite them. The equations (1) to (20) and the HAI definition are missing from the
# flattened text; the prose around them names the model (two first-order ODEs driven by a
# sparse impulse train; a random-walk state with a sigmoid Bernoulli observation, after Smith
# et al. 2004) and the steps, and that prose is what the criteria use.
#
# Code read: the paper links no code. The FOCUSS+ and GCV-FOCUSS+ settings, the p of the
# lp-norm, the number of random initializations of tau and the stopping rule of the
# coordinate descent are not given.
#
# Data the paper used: the Non-EEG Dataset for Assessment of Neurological Status (Birjandtalab
# et al. 2016, PhysioNet noneeg, physionet.org/physiobank/database/noneeg/), 20 healthy college
[... 298 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wickramasuriya-2019-01.yaml"
}
```

**Agent calls Bash**

```bash
cat transcripts/wickramasuriya-2019/*report.md
```

```
1	schema_version: 3
2	id: wickramasuriya-2019-01
3	datasets:
4	- archive: physionet
5	  id: noneeg
6	  version: 1.0.0
7	  doi: 10.13026/c26q2z
8	  relation: primary
9	paper: doi:10.3389/fnins.2019.00780
10	date: 2026-12-21
11	entry: wickramasuriya-2019
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 693 more lines not kept]
```

```
<persisted-output>
Output too large (43.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3ec3c1f0-6352-4b15-80e6-f0d67b8f0763/tool-results/bon5a7xia.txt

Preview (first 2KB):
There was one question, on `table2-time-constants`, and I left the claims file as it was.

**Question:** should the header say the paper uses p below 1 for its penalty and leaves the value open, instead of naming p = 1 as the case the paper cites?

**Answer:** No change. The paper never gives p and never says it is below 1. Methods 1.2.2 says only "We consider l p -norm penalization in this particular formulation". It then calls the u step "a sparse recovery problem with a constrained convex optimization formulation", which is true only for p of 1 or more. "The l1 case the paper cites" means the paper's sentence that l1 penalization is typically used (Faghih, 2018). The header already lists p among the details the paper leaves open and names p = 1 as a standard choice the outcomes rest on. Picking p is a method detail for the author (Author, step 1.6). The author can keep showing p = 0.5 as an alternative and should mark the Table 2 and Figure 4 outcomes as resting on p.

I set `answered: 2026-12-21` and wrote the answer in `questions/wickramasuriya-2019.yaml`. `python tools/claims_check.py` reports 13 claims, 13 quotes and 0 problems. Nothing is committed or pushed.
The reader's answer changed nothing in the claims file, so every outcome is the same as before. Each affected claim was re-run as the file has it, the entry passed `check` and a clean `all` run (568 s), and the handover is written to `executed/wickramasuriya-2019/handover/`. Nothing was committed or pushed.

**The question** (claim `table2-time-constants`): should the claims header say the paper uses p below 1 for its lp penalty, instead of calling p = 1 "the l1 case the paper cites"?

...
</persisted-output>
```

**Agent calls Bash**

```bash
head -c 21000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3ec3c1f0-6352-4b15-80e6-f0d67b8f0763/tool-results/bxcx0i9py.txt
```

```
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +21000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3ec3c1f0-6352-4b15-80e6-f0d67b8f0763/tool-results/bxcx0i9py.txt
```

```
rated minor; 116 SHA-256 values do not fit in the
notebook's header, so the first code cell prints them; reading only what is
needed was much slower than reading whole files into memory, as the small data
streams are scattered through each file; and the supplement's bucket gives no
object version, so it was pinned by hash.
== docs/pilot-notes/aimon-2019-01.md
# aimon-2019, Aimon et al. 2019

Four claims reproduced on the dataset and 21 blocked, 14 for insufficient
metadata and seven for missing data; the two claims on data elsewhere are
counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths
in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the
two-photon data of Mann and colleagues cannot be identified. Two outcomes rest
on an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take
the inverted V and claw-like shapes from the colours the paper's code gives the
components, as the shapes could not be judged from the maps. The first
verification round agreed with 25 of the 27 outcomes and gave
`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`
as blocked where the record had reproduced and not reproduced; the author kept
the first, and with saved checkpoint copies of the turning notebooks that
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la transcripts/wickramasuriya-2019; cat transcripts/wickramasuriya-2019/author-report.md
```

**Agent calls Bash**

```bash
python tools/readme_row.py wickramasuriya-2019; grep -rn -i 'noneeg' targets | cut -c1-600 | head; ls summaries | tail -5; for f in $(ls -t summaries/*.md | head -3); do cat $f; echo; done; head -c 700 docs/pilot-notes/knierim-2000-02.md
```

```
total 796
drwxr-xr-x   2 runner runner   4096 Dec 29 09:56 .
drwxr-xr-x 679 runner runner  20480 Dec 29 09:56 ..
-rw-r--r--   1 runner runner   1186 Dec 29 09:56 answer-report.md
-rw-r--r--   1 runner runner   5848 Dec 29 09:56 answer.md
-rw-r--r--   1 runner runner   2673 Dec 29 09:56 author-answers-report.md
-rw-r--r--   1 runner runner  45655 Dec 29 09:56 author-answers.md
-rw-r--r--   1 runner runner   4573 Dec 29 09:56 author-report.md
-rw-r--r--   1 runner runner   2581 Dec 29 09:56 author-revise-1-report.md
-rw-r--r--   1 runner runner 172920 Dec 29 09:56 author-revise-1.md
-rw-r--r--   1 runner runner   2948 Dec 29 09:56 author-revise-2-report.md
-rw-r--r--   1 runner runner 127829 Dec 29 09:56 author-revise-2.md
-rw-r--r--   1 runner runner   2237 Dec 29 09:56 author-revise-3-report.md
-rw-r--r--   1 runner runner  65241 Dec 29 09:56 author-revise-3.md
-rw-r--r--   1 runner runner 161516 Dec 29 09:56 author.md
-rw-r--r--   1 runner runner   2546 Dec 29 09:56 claims-check-report.md
-rw-r--r--   1 runner runner  14333 Dec 29 09:56 claims-check.md
-rw-r--r--   1 runner runner   3358 Dec 29 09:56 claims-report.md
-rw-r--r--   1 runner runner  32182 Dec 29 09:56 claims.md
-rw-r--r--   1 runner runner   6480 Dec 29 09:56 verifier-1-report.md
[... 54 more lines not kept]
```

```
| [PHYSIONET:noneeg](https://physionet.org/content/noneeg/1.0.0/) | [Wickramasuriya et al. 2019](https://doi.org/10.3389/fnins.2019.00780) | 9 | 2 | 2 | 0 | [`wickramasuriya-2019`](entries/wickramasuriya-2019) |
targets/physionet.json:40576:   "id": "noneeg",
targets/physionet.json:40578:   "url": "https://physionet.org/content/noneeg/1.0.0/",
targets/physionet.json:40602:    "url": "https://physionet.org/files/noneeg/1.0.0/SHA256SUMS.txt",
zhu-2022-01.md
zhu-2023-02.md
zhu-2026-01.md
zhuang-2025-01.md
zynudheen-2026-01.md
The behavioural findings held up in this data, the population state shift held for hard boundaries only, and the neuron-level findings could not be tested. Hard boundaries lowered temporal order accuracy, slowed responses and lowered confidence, and scene recognition did not differ by boundary type. The population state moved further after hard boundaries than before them, but after soft boundaries it was no larger than before. Boundary and event cells could not be tested because the Methods do not give a procedure that reproduces the paper's counts (1 unit found here against 42). Links to memory and reinstatement could not be tested because test trials cannot be matched to their clips, and theta phase needs field potentials the dataset lacks.

Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with odours was not seen. The circuit model, simulated from the printed equations, behaved as described.

Most of the behavioural findings 
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40570,40625p targets/physionet.json; cd transcripts/wickramasuriya-2019; cat answer-report.md author-answers-report.md author-revise-1-report.md author-revise-2-report.md author-revise-3-report.md claims-report.md
```

```
"preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "noneeg",
   "name": "Non-EEG Dataset for Assessment of Neurological Status",
   "url": "https://physionet.org/content/noneeg/1.0.0/",
   "doi": "10.13026/c26q2z",
   "published_version": "1.0.0",
   "core_doi": "",
   "versions": [
    "1.0.0"
   ],
   "version_dois": [
    "10.13026/c26q2z"
   ],
   "resource_type": "Database",
   "access_policy": "Open",
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/wickramasuriya-2019; cat verifier-1-report.md verifier-2-report.md
```

```
**A. Outcomes**

The claims file has 13 claims. The notebook tests 4 and records 9 as blocked (too_large).

| claim | my outcome | reason |
|---|---|---|
| table1-participants | reproduced | Cell 13: age, sex and BMI match for all six subjects (BMI within 0.01). I checked this against the live `subjectinfo.csv` on PhysioNet and it agrees (for example subject 12 is 53 kg and 162 cm, BMI 20.195). |
| table2-time-constants | not_reproduced | Cells 17 and 18: at most 2 of 12 values are within tolerance, under resampling readings (a) and (b) with p = 1, and 1 and 0 of 12 with p = 0.5. The criterion needs 6 for partial. τd settles near 2.0 to 2.3 s for most participants. The result is probably an artifact of the implementation (problem 1). |
| table2-impulse-counts | partially_reproduced (by the letter of the criterion) | Cell 21: no count is within tolerance under any reading. Under (a), p = 1 the counts are [121, 113, 73, 64, 314, 167] against the paper's [20, 17, 14, 8, 35, 28], 4 to 9 times too many. The ranking (P4 lowest, P5 highest) holds only under that one reading, and the criterion grants partial for the ranking alone. As evidence this is weak. |
| table2-goodness-of-fit | reproduced (by the letter of the criterion) | Cell 23: R2 is above 0.93 for all six under every reading (0.996 to 1.0). The values are well above the paper's 0.94 to 0.99 because the fits use 4 to 9 times more impulses, so the match says little about the paper's fit. |
| table3-simulated-recovery | blocked (other: not run; data available) | Not run. The claim needs nothing beyond the τ and u already in `FIT`, and it costs about as much as cell 16. "too_large" does not hold: the data are small and the cost is runtime. |
| fig4-participant1 | blocked (other: not run; data available) | The EM, HAI and measures exist in `scr.py` but were never executed. The archive has everything needed: 8 Hz EDA and the period annotations for all six subjects (cells 3 and 10). |
| fig4-participant2 | blocked (sam
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/wickramasuriya-2019; cat verifier-3-report.md claims-check-report.md; cat ../../summaries/README.md
```

```
# Verifier report, round 3

The attempt record has a `proposed` outcome on 3 of its 13 claims. I agree with all three; the agreement on `table2-impulse-counts` is weak and has conditions. Cell numbers refer to `paper_order.ipynb` unless marked "main". I did not re-run anything. I read the code and recomputed the impulse-count tallies and rankings from the printed values, and the time-constant tallies wherever the fitted times are printed.

| claim id | proposed outcome | agree? | my outcome if different | reason |
|---|---|---|---|---|
| table2-time-constants | not_reproduced | **yes** | – | Between 0 and 5 of the 12 values are within 10% in all 16 runs (cell 8), and partial needs 6. Under the claim's seed with resampling (a), 3 are within at p = 0.5 and 2 at p = 1. The smallest squared error over 50 starts gives 3 and 1. |
| table2-impulse-counts | partially_reproduced | **yes, weakly** | – | No count is within 10% in any run. Participant 4 is lowest and participant 5 highest under the claim's seed, at both p values and both resamplings (cell 10). The criterion calls that partial. It must be marked seed-sensitive. |
| table3-simulated-recovery | not_reproduced | **yes** | – | Only the R2 part holds, in all five draws at both p values (cell 14), and partial needs two parts. In the deciding first draw, both tau errors are below 10% for 3 of 6 participants (p = 0.5) and 1 of 6 (p = 1). Counts are off by up to 29 and 159. |

## Was the choice made to reach the result?

All three proposals rest on using FOCUSS+ once per start.

- **The choice comes from the paper.** The last paragraph of Methods 1.2.2 and the claims header both describe this order, and I asked for these runs in round 2.
- **It was not selected for agreement with the paper.** It weakens two outcomes and strengthens one. The p values, seeds, number of starts and kappa carry over from the main notebook or the header.
- **The code does what is claimed.** With `restart=False`, `deconvolve` calls FOCUSS+ once
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
for f in ('dandisets','physionet'):
    d=json.load(open(f'targets/{f}.json'))
    def w(o):
        if isinstance(o,dict):
            if str(o.get('id')).lower()=='noneeg': print(f,json.dumps({k:v for k,v in o.items() if k!='files'},indent=1)[:5000])
            for v in o.values(): w(v)
        elif isinstance(o,list):
            for v in o: w(v)
    w(d)
E
git status --short
```

```
physionet {
 "id": "noneeg",
 "name": "Non-EEG Dataset for Assessment of Neurological Status",
 "url": "https://physionet.org/content/noneeg/1.0.0/",
 "doi": "10.13026/c26q2z",
 "published_version": "1.0.0",
 "core_doi": "",
 "versions": [
  "1.0.0"
 ],
 "version_dois": [
  "10.13026/c26q2z"
 ],
 "resource_type": "Database",
 "access_policy": "Open",
 "dua": null,
 "published": "2017-07-19",
 "license": "Open Data Commons Attribution License v1.0",
 "description": "This database contains non-EEG physiological signals collected at Quality of Life Laboratory at University of Texas at Dallas, used to infer the neurological status (including physical stress, cognitive stress, emotional stress and relaxation) of 20 healthy subjects. The data was collected using non-invasive wrist worn biosensors and consists of electrodermal activity (EDA), temperature, acceleration, heart rate (HR), and arterial oxygen level (SpO2).",
 "asset_count": 103,
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Nine claims reproduced on the dataset, two partially and two not reproduced; none is blocked. Twelve outcomes, all but `table1-participants`, rest on an assumption, the settings of the sparse recovery, which the paper does not give, and `table2-impulse-counts` is marked seed sensitive. The first verification round agreed with the four outcomes then tested and gave the other nine as blocked too, but rejected the recorded reason, `too_large`; all nine were then run. The second round agreed with 12 of the 13 outcomes, eight Figure 4 claims and `table3-simulated-recovery` conditionally, and gave `table2-time-constants` as not reproduced where the record had partially reproduced. The author then proposed changing three outcomes, `table2-time-constants` and `table3-simulated-recovery` from partially to not reproduced and `table2-impulse-counts` from not to partially reproduced, and a third round reviewed those three and agreed, weakly for the last. It pins version 1.0.0, the only published one. The paper, Wickramasuriya, Amin and Faghih, "Skin Conductance as a Viable Alternative for Closing the Deep Brain Stimulation Loop in Neuropsychiatric Disorders" (Frontiers in Neuroscience, doi:10.3389/fnins.2019.00780), takes wrist skin conductance from six of the dataset's 20 subjects, deconvolves its phasic part into neural impulses with rise and decay times for each subject, estimates an arousal state and a high arousal index (HAI) from the impulses, and reports that HAI is high during cognitive stress, drops in relaxation and rises moderately at the start of a horror movie. The claims were written from the version of record as flattened text, without the equations or the images of Figures 2 to 4; the paper has no supplement and links no code. Every claim could be tested in the end, but the Figure 4 claims rest on measures chosen in the claims file, as the paper describes the figure only in words, and the choice of six subjects was not retested, as no rule for it is given. The cognitive mean of HAI exceeds the emotional mean in all six participants under every reading, seed and variant. The profiles of participants 1, 3, 4, 5 and 6 reproduce, those of 1 and 3 only when "remains above 90%" is read as more than half of the bins, and participant 3 by a small margin (54% of the bins); participant 2 is partial, as no peak appears in the middle of relaxation in the window where the other parts hold. That the arousal state follows HAI is expected, as HAI is computed from it. In the paper's order of steps, FOCUSS+ once per start, 3 of the 12 rise and decay times are within 10% of Table 2, and 0 to 5 in all 16 runs, where 6 are needed for a partial outcome. The impulse counts are 68, 59, 46, 41, 79 and 58 against 20, 17, 14, 8, 35 and 28, and the partial outcome shows only that participant 4 is lowest and participant 5 highest, which holds under one of five seeds at p = 0.5 and three of five at p = 1. R2 is 0.9879 to 0.9970, above the paper's own values, in line with the larger number of impulses fitted, and says little about whether the paper's fits were found. In the simulated recovery only the R2 part holds, in all five noise draws. Both failures may belong to this implementation and not to the paper, since in the paper's order it recovers known impulses in at most 4 of 12 simulated cases at any setting tried; it passes all 12 only at p = 0.5 with FOCUSS+ in every round, a departure from the paper that the recorded R2 and Figure 4 values use. In the paper's order at p = 0.5 the Figure 4 outcomes stay the same, participant 5's under one of the two resampling readings only. Round 1 found that the sparse recovery detected 31 to 144 impulses on synthetic data with 8 to 35 true ones, that the input to cvxEDA was not z-scored and that only one seed was run; in reply the settings were chosen on simulated data and the z-scored input and five seeds were added. Round 2 found that the record wrongly said the paper leaves the use of FOCUSS+ open, and the paper's order was then run in a second notebook, `paper_order.ipynb`, though without the z-scored input. One question went to a reader in `questions/wickramasuriya-2019.yaml`, whether the claims header should say that p is below 1, and the answer changed nothing. The author's first full run was cut off at 75 min with no output kept and a development run hung for 55 min, which is why nine claims were blocked at first; two later runs failed on HTTP 502 errors from PhysioNet, and a retry was added. The first notebook kept ran in about 12 min with peak memory 0.35 GB, and at the end the two notebooks took 29 min each.

The findings on the data are all minor. The 40 s instruction period before the cognitive tasks is annotated "EmotionalStress", the same label as the horror movie period, and the counting and Stroop tasks share one "CognitiveStress" annotation, 346 to 364 s long where the description gives 5 min, with no boundary between them, so an analysis of the counting task has to assume its first 3 min; wrist movement rises at 180 to 210 s in all six recordings, which is consistent with that. The unit of the EDA channel is "NU" in every WFDB header; the values (0 to 9.15) are in the range of microsiemens, but no file or the project page says so. The emotional stress period lasts 355 to 368 s in 18 subjects but 610 s in subject 11 and 601 s in subject 20, with no explanation. The annotation files of subjects 9 and 13 are identical, which was noted as unremarkable and not recorded as a finding. In the paper, the p of the lp penalty, the FOCUSS+ and GCV-FOCUSS+ settings, the number of random starts, the stopping rule of the coordinate descent, the scale of the input to cvxEDA and the EM starting values are not given, and these settings change the number of impulses in a 3 min segment several-fold (20 to 325 over the settings of the main notebook, against the paper's 8 to 35). The question put to the paper's authors is which p, lambda_max, number of starts and input scale produced Table 2, and whether the code could be published.

The author's points on the protocol: the time rule gives no way to check the length of a full run before committing to it, and a run that is cut off keeps no output; the 60 min notebook limit and the rule to run every reading under five seeds multiply beyond what fits for slow, iterative methods, with no order given for what to cut; editing an entry's README forces a full re-run (12 min here), and it is not said whether an edit outside the notebook needs one; it is unclear whether choices written in the header of a claims file, like p = 1, bind the author or are open method details, and the header was followed and a reader asked; and the schema validator reads the unquoted `date` as a date object and not a string, which was left as in the example record.
E
python3 - <<'E'
import textwrap,os
t=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
o="# wickramasuriya-2019, Wickramasuriya et al. 2019\n\n"+"\n\n".join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in t)+"\n"
open('docs/pilot-notes/wickramasuriya-2019-01.md','w').write(o)
s="""The paper's arousal findings mostly held up in this data, but its estimates of the underlying skin conductance responses did not. Arousal was higher during cognitive than emotional stress in all six participants, and five of the six individual arousal profiles matched, two of them only under a lenient reading of "remains above 90%". The rise and decay times did not reproduce (3 of 12 within 10%), and neither did the recovery of known impulses from simulated signals. The most likely reason is that the paper does not give its sparse recovery settings, and this attempt's implementation may be at fault. Impulse counts were well above the paper's, though the participants with the fewest and most impulses matched under some random seeds."""
open('summaries/wickramasuriya-2019-01.md','w').write(s+"\n")
print(len(s.split()),len(o.split()))
E
grep -n -i -E 'rather|—|\*\*' docs/pilot-notes/wickramasuriya-2019-01.md summaries/wickramasuriya-2019-01.md; wc -w docs/pilot-notes/a{bramson-2023,dams-2017,imon-2019,ksenov-2026}-01.md; git status --short docs summaries; cat docs/pilot-notes/wickramasuriya-2019-01.md
```

```
122 1225
 1312 docs/pilot-notes/abramson-2023-01.md
 1134 docs/pilot-notes/adams-2017-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1422 docs/pilot-notes/aksenov-2026-01.md
 5098 total
?? docs/pilot-notes/wickramasuriya-2019-01.md
?? summaries/wickramasuriya-2019-01.md
# wickramasuriya-2019, Wickramasuriya et al. 2019

Nine claims reproduced on the dataset, two partially and two not reproduced;
none is blocked. Twelve outcomes, all but `table1-participants`, rest on an
assumption, the settings of the sparse recovery, which the paper does not give,
and `table2-impulse-counts` is marked seed sensitive. The first verification
round agreed with the four outcomes then tested and gave the other nine as
blocked too, but rejected the recorded reason, `too_large`; all nine were then
run. The second round agreed with 12 of the 13 outcomes, eight Figure 4 claims
and `table3-simulated-recovery` conditionally, and gave `table2-time-constants`
as not reproduced where the record had partially reproduced. The author then
proposed changing three outcomes, `table2-time-constants` and
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import textwrap
f='docs/pilot-notes/wickramasuriya-2019-01.md'
ps=open(f).read().strip().split('\n\n')
p=' '.join(ps[1].split('\n'))
a="The author's first full run was cut off at 75 min with no output kept and a development run hung for 55 min, which is why nine claims were blocked at first; two later runs"
b="The author's first full run was cut off at 75 min with no output kept, so nine claims were blocked at first, and a development run hung for 55 min; two later runs"
assert a in p
ps[1]=textwrap.fill(p.replace(a,b),79,break_long_words=False,break_on_hyphens=False)
open(f,'w').write('\n\n'.join(ps)+'\n')
s="""The paper's arousal findings mostly held up in this data, but its estimates of the skin conductance responses behind them did not. Arousal was higher during cognitive than emotional stress in all six participants, and most individual arousal profiles matched, some only under a lenient reading of how long arousal stayed high. The rise and decay times did not reproduce (3 of 12 within tolerance), nor did the recovery of known impulses from simulated signals. The most likely reason is that the paper does not give its sparse recovery settings, though this attempt's implementation may be at fault. Impulse counts were well above the paper's, and only the participants with the fewest and the most impulses matched, not under every random seed."""
print(len(s.split()))
open('summaries/wickramasuriya-2019-01.md','w').write(s+'\n')
E
sed -n 68,80p docs/pilot-notes/wickramasuriya-2019-01.md; git status --short docs summaries; git diff --stat
```

```
122
annotation, 346 to 364 s long where the description gives 5 min, with no
boundary between them, so an analysis of the counting task has to assume its
first 3 min; wrist movement rises at 180 to 210 s in all six recordings, which
is consistent with that. The unit of the EDA channel is "NU" in every WFDB
header; the values (0 to 9.15) are in the range of microsiemens, but no file or
the project page says so. The emotional stress period lasts 355 to 368 s in 18
subjects but 610 s in subject 11 and 601 s in subject 20, with no explanation.
The annotation files of subjects 9 and 13 are identical, which was noted as
unremarkable and not recorded as a finding. In the paper, the p of the lp
penalty, the FOCUSS+ and GCV-FOCUSS+ settings, the number of random starts, the
stopping rule of the coordinate descent, the scale of the input to cvxEDA and
the EM starting values are not given, and these settings change the number of
impulses in a 3 min segment several-fold (20 to 325 over the settings of the
?? docs/pilot-notes/wickramasuriya-2019-01.md
?? summaries/wickramasuriya-2019-01.md
```

**Agent**

Still 122 words, so I'm trimming the last sentence.

**Agent calls Bash**

```bash
python3 - <<'E'
f='summaries/wickramasuriya-2019-01.md'
s=open(f).read()
a="Impulse counts were well above the paper's, and only the participants with the fewest and the most impulses matched, not under every random seed."
assert a in s
s=s.replace(a,"Impulse counts were well above the paper's, though the participants with the fewest and most impulses matched under some seeds.")
open(f,'w').write(s); print(len(s.split()))
E
cat summaries/wickramasuriya-2019-01.md; sed -n 60,66p docs/pilot-notes/wickramasuriya-2019-01.md; grep -n "cut off at" -A4 docs/pilot-notes/wickramasuriya-2019-01.md
```

```
118
The paper's arousal findings mostly held up in this data, but its estimates of the skin conductance responses behind them did not. Arousal was higher during cognitive than emotional stress in all six participants, and most individual arousal profiles matched, some only under a lenient reading of how long arousal stayed high. The rise and decay times did not reproduce (3 of 12 within tolerance), nor did the recovery of known impulses from simulated signals. The most likely reason is that the paper does not give its sparse recovery settings, though this attempt's implementation may be at fault. Impulse counts were well above the paper's, though the participants with the fewest and most impulses matched under some seeds.
blocked at first, and a development run hung for 55 min; two later runs failed
on HTTP 502 errors from PhysioNet, and a retry was added. The first notebook
kept ran in about 12 min with peak memory 0.35 GB, and at the end the two
notebooks took 29 min each.

The findings on the data are all minor. The 40 s instruction period before the
cognitive tasks is annotated "EmotionalStress", the same label as the horror
59:first full run was cut off at 75 min with no output kept, so nine claims were
60-blocked at first, and a development run hung for 55 min; two later runs failed
61-on HTTP 502 errors from PhysioNet, and a retry was added. The first notebook
62-kept ran in about 12 min with peak memory 0.35 GB, and at the end the two
63-notebooks took 29 min each.
```

**Agent**

# wickramasuriya-2019, Wickramasuriya et al. 2019

Nine claims reproduced on the dataset, two partially and two not reproduced; none is blocked. Twelve outcomes, all but `table1-participants`, rest on an assumption, the settings of the sparse recovery, which the paper does not give, and `table2-impulse-counts` is marked seed sensitive. The first verification round agreed with the four outcomes then tested and gave the other nine as blocked too, but rejected the recorded reason, `too_large`; all nine were then run. The second round agreed with 12 of the 13 outcomes, eight Figure 4 claims and `table3-simulated-recovery` conditionally, and gave `table2-time-constants` as not reproduced where the record had partially reproduced. The author then proposed changing three outcomes, `table2-time-constants` and `table3-simulated-recovery` from partially to not reproduced and `table2-impulse-counts` from not to partially reproduced, and a third round reviewed those three and agreed, weakly for the last. It pins version 1.0.0, the only published one. The paper, Wickramasuriya, Amin and Faghih, "Skin Conductance as a Viable Alternative for Closing the Deep Brain Stimulation Loop in Neuropsychiatric Disorders" (Frontiers in Neuroscience, doi:10.3389/fnins.2019.00780), takes wrist skin conductance from six of the dataset's 20 subjects, deconvolves its phasic part into neural impulses with rise and decay times for each subject, estimates an arousal state and a high arousal index (HAI) from the impulses, and reports that HAI is high during cognitive stress, drops in relaxation and rises moderately at the start of a horror movie. The claims were written from the version of record as flattened text, without the equations or the images of Figures 2 to 4; the paper has no supplement and links no code. Every claim could be tested in the end, but the Figure 4 claims rest on measures chosen in the claims file, as the paper describes the figure only in words, and the choice of six subjects was not retested, as no rule for it is given. The cognitive mean of HAI exceeds the emotional mean in all six participants under every reading, seed and variant. The profiles of participants 1, 3, 4, 5 and 6 reproduce, those of 1 and 3 only when "remains above 90%" is read as more than half of the bins, and participant 3 by a small margin (54% of the bins); participant 2 is partial, as no peak appears in the middle of relaxation in the window where the other parts hold. That the arousal state follows HAI is expected, as HAI is computed from it. In the paper's order of steps, FOCUSS+ once per start, 3 of the 12 rise and decay times are within 10% of Table 2, and 0 to 5 in all 16 runs, where 6 are needed for a partial outcome. The impulse counts are 68, 59, 46, 41, 79 and 58 against 20, 17, 14, 8, 35 and 28, and the partial outcome shows only that participant 4 is lowest and participant 5 highest, which holds under one of five seeds at p = 0.5 and three of five at p = 1. R2 is 0.9879 to 0.9970, above the paper's own values, in line with the larger number of impulses fitted, and says little about whether the paper's fits were found. In the simulated recovery only the R2 part holds, in all five noise draws. Both failures may belong to this implementation and not to the paper, since in the paper's order it recovers known impulses in at most 4 of 12 simulated cases at any setting tried; it passes all 12 only at p = 0.5 with FOCUSS+ in every round, a departure from the paper that the recorded R2 and Figure 4 values use. In the paper's order at p = 0.5 the Figure 4 outcomes stay the same, participant 5's under one of the two resampling readings only. Round 1 found that the sparse recovery detected 31 to 144 impulses on synthetic data with 8 to 35 true ones, that the input to cvxEDA was not z-scored and that only one seed was run; in reply the settings were chosen on simulated data and the z-scored input and five seeds were added. Round 2 found that the record wrongly said the paper leaves the use of FOCUSS+ open, and the paper's order was then run in a second notebook, `paper_order.ipynb`, though without the z-scored input. One question went to a reader in `questions/wickramasuriya-2019.yaml`, whether the claims header should say that p is below 1, and the answer changed nothing. The author's first full run was cut off at 75 min with no output kept, so nine claims were blocked at first, and a development run hung for 55 min; two later runs failed on HTTP 502 errors from PhysioNet, and a retry was added. The first notebook kept ran in about 12 min with peak memory 0.35 GB, and at the end the two notebooks took 29 min each.

The findings on the data are all minor. The 40 s instruction period before the cognitive tasks is annotated "EmotionalStress", the same label as the horror movie period, and the counting and Stroop tasks share one "CognitiveStress" annotation, 346 to 364 s long where the description gives 5 min, with no boundary between them, so an analysis of the counting task has to assume its first 3 min; wrist movement rises at 180 to 210 s in all six recordings, which is consistent with that. The unit of the EDA channel is "NU" in every WFDB header; the values (0 to 9.15) are in the range of microsiemens, but no file or the project page says so. The emotional stress period lasts 355 to 368 s in 18 subjects but 610 s in subject 11 and 601 s in subject 20, with no explanation. The annotation files of subjects 9 and 13 are identical, which was noted as unremarkable and not recorded as a finding. In the paper, the p of the lp penalty, the FOCUSS+ and GCV-FOCUSS+ settings, the number of random starts, the stopping rule of the coordinate descent, the scale of the input to cvxEDA and the EM starting values are not given, and these settings change the number of impulses in a 3 min segment several-fold (20 to 325 over the settings of the main notebook, against the paper's 8 to 35). The question put to the paper's authors is which p, lambda_max, number of starts and input scale produced Table 2, and whether the code could be published.

The author's points on the protocol: the time rule gives no way to check the length of a full run before committing to it, and a run that is cut off keeps no output; the 60 min notebook limit and the rule to run every reading under five seeds multiply beyond what fits for slow, iterative methods, with no order given for what to cut; editing an entry's README forces a full re-run (12 min here), and it is not said whether an edit outside the notebook needs one; it is unclear whether choices written in the header of a claims file, like p = 1, bind the author or are open method details, and the header was followed and a reader asked; and the schema validator reads the unquoted `date` as a date object and not a string, which was left as in the example record.

## Summary

The paper's arousal findings mostly held up in this data, but its estimates of the skin conductance responses behind them did not. Arousal was higher during cognitive than emotional stress in all six participants, and most individual arousal profiles matched, some only under a lenient reading of how long arousal stayed high. The rise and decay times did not reproduce (3 of 12 within tolerance), nor did the recovery of known impulses from simulated signals. The most likely reason is that the paper does not give its sparse recovery settings, though this attempt's implementation may be at fault. Impulse counts were well above the paper's, though the participants with the fewest and most impulses matched under some seeds.

(`noneeg` has no entry in `targets/dandisets.json`. I used its entry in `targets/physionet.json` for the paper's title and the `catalystneuro` field, which is empty, so the notes have no conversion sentence.)

## End of run

16 turns, 1 minutes, $0.98 at API prices, result: success.
