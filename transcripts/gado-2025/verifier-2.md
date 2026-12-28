# gado-2025 · verifier-2 · run 50744456619

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; cat round-1-report.md
```

```
total 384
drwxr-xr-x 6 runner runner    4096 Dec 21 06:58 .
drwxr-xr-x 8 runner runner    4096 Dec 21 06:58 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 06:37 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 06:37 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 21 06:58 .claude
-rw-r--r-- 1 runner runner       0 Dec 21 06:58 .env
-rw-r--r-- 1 runner runner       0 Dec 21 06:58 .env.development
-rw-r--r-- 1 runner runner       0 Dec 21 06:58 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 21 06:58 .env.local
-rw-r--r-- 1 runner runner       0 Dec 21 06:58 .env.production
-rw-r--r-- 1 runner runner       0 Dec 21 06:58 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 21 06:58 .env.test
-rw-r--r-- 1 runner runner       0 Dec 21 06:58 .env.test.local
drwx------ 2 runner runner    4096 Dec 21 06:58 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 06:37 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 06:37 .github
-rw-r--r-- 1 runner runner       0 Dec 21 06:58 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 06:37 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 06:37 .mcp.json
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; head -50 gado-2025.yaml; echo ----; cat gado-2025-01.yaml
```

```
<persisted-output>
Output too large (46.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e4e4177a-09ac-4bc3-9623-3b966e76d375/tool-results/bi2k327hz.txt

Preview (first 2KB):
# Gado & Gamer (2025) from OSF mc85y

Tests the findings of [Gado & Gamer (2025)](https://doi.org/10.3758/s13428-025-02627-0) on the aggregated
data of [OSF mc85y](https://osf.io/mc85y/). The project holds the data of both experiments: the agent
ratings, gaze, interpersonal distances, room events and clicks, and the physiology of 48 participants per
experiment. The paper says the project also holds its code, but it does not; the code is read from the first
author's public repository (github.com/sabrinagado/virtualvisit).

| Claim | Outcome |
|---|---|
| Samples of both experiments (48 each, age) | Reproduced |
| Ratings: likeability, fear, anger, attractiveness, previous behavior; SPAI effects on fear; no other effects | Reproduced (7 claims) |
| Acquisition heart rate, biphasic, Experiment 1 | Reproduced, sensitive to the seed (the early cluster's p is at .05) |
| Acquisition heart rate Experiment 2, pupil, no skin conductance effect, no SPAI clusters | Reproduced (4 claims) |
| Usable physiological data and exclusions | Partially reproduced |
| Acquisition gaze: dwell time and shifts (5 claims) | Reproduced |
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; echo ======; cat gado-2025-01.yaml
```

```
<persisted-output>
Output too large (42.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e4e4177a-09ac-4bc3-9623-3b966e76d375/tool-results/bjar12k86.txt

Preview (first 2KB):
# Gado & Gamer (2025) from OSF mc85y

Tests the findings of [Gado & Gamer (2025)](https://doi.org/10.3758/s13428-025-02627-0) on the aggregated
data of [OSF mc85y](https://osf.io/mc85y/). The project holds the data of both experiments: the agent
ratings, gaze, interpersonal distances, room events and clicks, and the physiology of 48 participants per
experiment. The paper says the project also holds its code, but it does not; the code is read from the first
author's public repository (github.com/sabrinagado/virtualvisit).

| Claim | Outcome |
|---|---|
| Samples of both experiments (48 each, age) | Reproduced |
| Ratings: likeability, fear, anger, attractiveness, previous behavior; SPAI effects on fear; no other effects | Reproduced (7 claims) |
| Acquisition heart rate, biphasic, Experiment 1 | Reproduced, sensitive to the seed (the early cluster's p is at .05) |
| Acquisition heart rate Experiment 2, pupil, no skin conductance effect, no SPAI clusters | Reproduced (4 claims) |
| Usable physiological data and exclusions | Partially reproduced |
| Acquisition gaze: dwell time and shifts (5 claims) | Reproduced |
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/e4e4177a-09ac-4bc3-9623-3b966e76d375/tool-results/bjar12k86.txt"
}
```

```
1	# Gado & Gamer (2025) from OSF mc85y
2	
3	Tests the findings of [Gado & Gamer (2025)](https://doi.org/10.3758/s13428-025-02627-0) on the aggregated
4	data of [OSF mc85y](https://osf.io/mc85y/). The project holds the data of both experiments: the agent
5	ratings, gaze, interpersonal distances, room events and clicks, and the physiology of 48 participants per
6	experiment. The paper says the project also holds its code, but it does not; the code is read from the first
7	author's public repository (github.com/sabrinagado/virtualvisit).
8	
9	| Claim | Outcome |
10	|---|---|
11	| Samples of both experiments (48 each, age) | Reproduced |
12	| Ratings: likeability, fear, anger, attractiveness, previous behavior; SPAI effects on fear; no other effects | Reproduced (7 claims) |
13	| Acquisition heart rate, biphasic, Experiment 1 | Reproduced, sensitive to the seed (the early cluster's p is at .05) |
14	| Acquisition heart rate Experiment 2, pupil, no skin conductance effect, no SPAI clusters | Reproduced (4 claims) |
15	| Usable physiological data and exclusions | Partially reproduced |
16	| Acquisition gaze: dwell time and shifts (5 claims) | Reproduced |
17	| Test-phase gaze (4 claims) | Reproduced |
18	| Minimal distance, Experiment 1 (3 claims) | Reproduced |
19	| Minimal distance, Experiment 2, condition effect | Partially reproduced: only with the code's selection of samples, not with every test-phase sample |
20	| Minimal distance, Experiment 2, visible only and no SPAI effect | Reproduced (2 claims) |
[... 738 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "assumed" gado-2025-01.yaml; python3 - <<'EOF'
import json
nb=json.load(open('reproduce_gado_2025.ipynb'))
out=[]
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    out.append(f"\n===== CELL {i} [{c['cell_type']}] id={c.get('id')}\n{src}")
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            if 'text' in o: out.append('--- OUT:\n'+''.join(o['text']))
            elif 'data' in o and 'text/plain' in o['data']: out.append('--- OUT:\n'+''.join(o['data']['text/plain']))
            elif o.get('output_type')=='error': out.append('--- ERR '+o['ename'])
open('/tmp/claude/nb.txt','w').write('\n'.join(out)) if False else None
import os
p=os.environ.get('TMPDIR','/tmp/claude')+'/nb.txt'
open(p,'w').write('\n'.join(out)); print(p, len(nb['cells']))
EOF
```

```
662:    response: Outcome changed from reproduced (assumed) to partially_reproduced, and the assumption removed. The
/tmp/claude-1001/nb.txt 130
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001; wc -l nb.txt; grep -n "===== CELL" nb.txt | awk -F'CELL ' '{print $2}' | tr '\n' ' ' | head -c 4000
```

```
2429 nb.txt
0 [markdown] id=8867c560 1 [code] id=1e302477 2 [markdown] id=c4a95777 3 [code] id=a302d706 4 [code] id=5bf31470 5 [markdown] id=9657e02c 6 [markdown] id=e375d0e9 7 [code] id=921c268c 8 [markdown] id=0226f46c 9 [code] id=617c8a03 10 [code] id=c4d56b74 11 [code] id=220cae1c 12 [code] id=4f781a01 13 [markdown] id=443beb25 14 [markdown] id=4de8bcee 15 [code] id=6637a369 16 [markdown] id=299598b1 17 [markdown] id=32a4e885 18 [code] id=493503a9 19 [markdown] id=efae8b51 20 [code] id=b73ab79d 21 [markdown] id=5774cdd5 22 [markdown] id=908f8472 23 [code] id=25019395 24 [markdown] id=9d41733b 25 [markdown] id=3dd5383c 26 [code] id=adccf09f 27 [markdown] id=6141196d 28 [markdown] id=a0e02bf0 29 [code] id=32a37744 30 [markdown] id=5452d9dc 31 [markdown] id=36c641f2 32 [code] id=ffb0ce2c 33 [markdown] id=429e086b 34 [markdown] id=7ac0d0d4 35 [code] id=7f2dae9c 36 [markdown] id=8c54c61c 37 [markdown] id=1a4a3b84 38 [code] id=6eb3f70d 39 [markdown] id=d1ba26ff 40 [markdown] id=65bb09ae 41 [code] id=f79e78ad 42 [markdown] id=84c30d73 43 [code] id=9370e385 44 [code] id=bc8ee53e 45 [markdown] id=2975c663 46 [markdown] id=9498fdae 47 [code] id=12bf94ab 48 [markdown] id=4a17e59d 49 [markdown] id=cb7ccd8d 50 [code] id=6ba6586a 51 [markdown] id=42fe5f07 52 [markdown] id=75e65d92 53 [code] id=5b638a18 54 [markdown] id=55bb6c36 55 [markdown] id=fc6da97e 56 [code] id=98928454 57 [markdown] id=01d6c77d 58 [markdown] id=8e781845 59 [code] id=1d24b40e 60 [markdown] id=676ae253 61 [markdown] id=9391dfd8 62 [code] id=bbb1520e 63 [markdown] id=a679e2d2 64 [code] id=60229ae7 65 [markdown] id=82924c0b 66 [markdown] id=64a7ddf2 67 [code] id=69537115 68 [markdown] id=0521f324 69 [markdown] id=57d67ba9 70 [code] id=49a1d6ce 71 [markdown] id=994a0620 72 [markdown] id=733d14f3 73 [code] id=351b3886 74 [markdown] id=536bb1db 75 [markdown] id=881b9210 76 [code] id=8f1a2ef0 77 [markdown] id=a7adb5fc 78 [markdown] id=33963190 79 [code] id=174b5b83 80 [markdown] id=fde96cbd 81 [markdown] id=f56
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 700
}
```

```
1	
2	===== CELL 0 [markdown] id=8867c560
3	# Reproducing Gado & Gamer (2025) from OSF:mc85y
4	
5	**Paper.** Gado, S. & Gamer, M. (2025). Studying the influence of single social interactions on approach and
6	avoidance behavior: A multimodal investigation in immersive virtual reality. *Behavior Research Methods*.
7	doi:10.3758/s13428-025-02627-0.
8	
9	**Dataset.** OSF project mc85y, "Virtual Social Conditioning" (doi:10.17605/osf.io/mc85y), the folder
10	`Aggregated Data/`, with `Data-Wave1` for Experiment 1 and `Data-Wave2` for Experiment 2. The paper
11	names this project for its aggregated data and its code (Availability of data and materials; Code
12	availability), but the project holds no code: OSF Storage is its only file store, with a demo video, the
13	aggregated data, the preprint and the supplement. The paper does not link any other repository. As the claims
14	file says, the analysis code is read from the first author's public repository github.com/sabrinagado/virtualvisit
15	(commit 67bbbad), the authors' code for this study, whose models give the paper's degrees of freedom. It is read
16	for method details only, never run.
17	
18	**Version.** OSF does not version a project as a whole; each file in OSF Storage has its own numbered
19	versions. The record names the project's last modification, 2025-02-05T10:29:53.033055, as listed in
20	the registry's target list, and `vsc.FILES` pins every file read by its version and SHA-256, which is checked on
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 700,
 "limit": 800
}
```

```
700	claim: reproduced
701	
702	
703	===== CELL 27 [markdown] id=6141196d
704	**Result: reproduced.** F(1, 46) = 98.14 and 99.83, more anger towards the unfriendly agent (45.2 and 47.9 against 7.4 and 8.4).
705	
706	===== CELL 28 [markdown] id=a0e02bf0
707	### ratings-attractiveness-behavior
708	
709	> The friendly and unfriendly agents also differ in rated attractiveness and in rated previous behavior, in both experiments.
710	
711	===== CELL 29 [code] id=32a37744
712	n_hold = 0
713	for crit, exp, tol, higher in [("Attractiveness", (28.47, 26.42), (2.85, 2.64), None),
714	                               ("Behavior", (327.91, 299.68), (32.79, 29.97), "friendly")]:
715	    for w in (1, 2):
716	        t, mn = RT[(w, crit)]["tab"], RT[(w, crit)]["means"]
717	        ok_dir = True if higher is None else mn["friendly"] > mn["unfriendly"]
718	        res = vsc.judge_f(t, "Condition", exp[w - 1], tol[w - 1], ok_dir)
719	        n_hold += res == "reproduced"
[... 780 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1500,
 "limit": 930
}
```

```
1500	term                                         
1501	Condition           5.86      1  138.0  0.017
1502	ROI                 0.88      1  138.0  0.351
1503	SPAI                0.24      1   46.0  0.627
1504	Condition:ROI       0.34      1  138.0  0.559
1505	Condition:SPAI      1.60      1  138.0  0.208
1506	ROI:SPAI            0.02      1  138.0  0.884
1507	Condition:ROI:SPAI  0.15      1  138.0  0.698
1508	   means
1509	 ROI          body   head
1510	Condition               
1511	friendly    0.034  0.029
1512	unfriendly  0.023  0.022
1513	
1514	--- OUT:
1515	Exp 1 Test Switches: 192 rows, 48 participants
1516	                        F  NumDF  DenDF      p
1517	term                                          
1518	Condition            8.95      1  138.0  0.003
1519	ROI                 30.55      1  138.0  0.000
[... 910 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:\|^  - id:" gado-2025.yaml; grep -n "id: " gado-2025.yaml | head -60; grep -n "p_value\|midpoint\|>=\|ties" vsc.py | head -30
```

```
36
61:- id: sample-exp1
84:- id: sample-exp2
104:- id: ratings-likeability
138:- id: ratings-fear
165:- id: ratings-anger
192:- id: ratings-attractiveness-behavior
239:- id: ratings-fear-spai
267:- id: ratings-fear-interaction-exp2
285:- id: ratings-other-effects-ns
296:- id: acq-hr-exp1
331:- id: acq-hr-exp2
346:- id: acq-pupil
369:- id: acq-scr-none
383:- id: acq-physio-no-spai
394:- id: physio-data-quality
432:- id: acq-dwell-roi
462:- id: acq-dwell-condition
489:- id: acq-dwell-spai-exp2
512:- id: acq-shifts-condition
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p gado-2025.yaml; sed -n 296,432p gado-2025.yaml; sed -n 702,724p gado-2025.yaml; grep -n "def cluster_test" -A60 vsc.py | grep -n "p_cluster\|mean()\|null\|>" | head
```

```
# Claims for Gado & Gamer (2025), "Studying the influence of single social interactions on
# approach and avoidance behavior: A multimodal investigation in immersive virtual reality",
# Behavior Research Methods, doi:10.3758/s13428-025-02627-0, tested on OSF:mc85y.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC12031922, open access JATS,
# flattened), main text with Methods, Results and figure legends, and the supplement
# (13428_2025_2627_MOESM1_ESM.pdf, Supplementary file 1, from the publisher's site; Supplementary
# Methods, Figures S1 to S11 legends, Tables S1 to S11; the text cites a Figure S12 for the
# test-phase physiology, printed as Figure S11). The supplement's tables are read from
# the extracted text, one cell per line. The supplement's physiology text cites its tables one
# number off (text "Table S10" for heart rate is printed as Table S9, and so on); the tables are
# identified here by their titles. Three partial eta squared values in that text differ from the
# tables (Experiment 2 heart rate phase .06 against .07, skin conductance phase .32 against .34,
# pupil phase .33 against .36); no claim rests on them.
#
# Code. The paper says the code for all analyses and plots is on OSF at osf.io/mc85y, but that
# project holds no code: only a demo video, aggregated data, the preprint and the supplement.
# The first author's public repository github.com/sabrinagado/virtualvisit (commit 67bbbad,
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 490,540p vsc.py
```

```
EFFECTS = ["condition", "SPAI", "condition:SPAI"]


def cluster_test(obs, Y, rng, method="rm", nperm=1000):
    """Cluster-based permutation test (see the module docstring). method: "rm" (reading (b),
    repeated-measures ANCOVA on complete pairs), "ols" (reading (a), the code's OLS), or "lmm"
    (per-time-point LMM). Returns a table of observed clusters with their permutation p-values,
    the observed p-values per time point, and the null distributions of the longest cluster."""
    vps, Yf, Yu, s = _pairs(obs, Y)

    def pvals(cond_labels, spai_vals):
        if method == "rm":
            # swap within participant where cond_labels says so
            sw = cond_labels
            A = np.where(sw[:, None], Yu, Yf)
            B = np.where(sw[:, None], Yf, Yu)
            return rm_ancova_p(A, B, spai_vals)[0]
        o = obs.copy()
        swap = dict(zip(vps, cond_labels))
        smap = dict(zip(vps, spai_vals))
[... 31 more lines not kept]
```

**Agent**

**Verifier report, round 2: Gado & Gamer (2025), OSF:mc85y**

I count 36 claims in the claims file and 36 outcomes in the attempt record: 34 reproduced and 2 partially reproduced (physio-data-quality and dist-exp2-condition). None is blocked. No outcome is marked `assumed: true`; the only assumed outcome from round 1, dist-exp2-condition, now has the assumption removed.

### 1. Outcomes

I agree with 35 of the 36 outcomes. The notebook's printed values support each of them. Cell indices have changed since round 1: the conclusions are now in cells 16–127.

The one I disagree with is **acq-hr-exp1**. I would rate it partially reproduced; the record says reproduced, with `seed_sensitive: true`.
- **The criterion's own rule.** The claims file says a cluster is significant "when its length exceeds the 95th percentile" of the null. The notebook instead decides on `p_cluster < .05` (`sig_clusters`, cell 41). That p is computed with `percentileofscore`, which counts ties at half weight (the midpoint).
- **Under the claim's seed, the cluster passes.** The early cluster is 11 samples long and the critical length is 10.0, so it is significant (cell 43).
- **Every more precise estimate puts the critical length at 11.0.** This holds for the pooled 5,000-permutation null and for all five 10,000-permutation runs (cell 44), and for the acq-physio-no-spai reruns (cell 56). An 11-sample cluster does not exceed 11, so under the criterion's rule it is significant in none of those runs.
- **The pooled p only falls below .05 with ties at half weight.** Over 50,000 permutations, P(longest ≥ 11) is .055 and P(> 11) is .042. The ".049 as the code computes it" depends on the midpoint convention. The notebook does not show that the paper's code uses that convention.
- **Conclusion.** With a stable estimate, the rule the claims file states gives one significant cluster, so partially reproduced. The record's reasoning (take the claim's seed with 1,000 permutations) is stated openly. But it rests on one draw that lands on the critical length, not on a stable property of the data.

### 2. Sentences the outputs do not support

- **Cell 51 (acq-pupil):** "The legend's N of 48 is not met in the data: 47 and 48 participants have pupil traces". Cell 10 prints 48 and 48 participants in `pupil_interaction.csv`, which equals the legend's N. Cell 13, the record's acq-pupil notes and the Summary all say the legend's N is met. 47 is the number with a friendly or unfriendly trace.
- **Cell 45 (acq-hr-exp1):** "under other draws the early cluster is not significant". With `p_cluster` as the measure, it is significant under seed +3000 (cell 43) and in 4 of the 5 runs with 10,000 permutations (cell 44). "Under some other draws" would be accurate.
- **Cell 30:** "For previous behavior the participant variance is estimated at zero". Cell 29 prints `False` for Experiment 1 and `True` only for Experiment 2. The record's wording, "at or near zero", is correct.
- **Cell 54:** the Experiment 2 skin conductance cluster is "at 3.6 to 4.7 s … p = .10 with the LMM". The LMM cluster is at 3.7 to 4.6 s (cell 53).
- **Cell 13 and finding 3:** the gaze windows are "shorter than the phase durations". For the test phase the ratio runs from 0.85 to 1.04 (cell 12), so some windows are longer. It is true on average.
- **Statements with no printed output behind them.** These appear in the physio-data-quality notes, finding 1 and cell 0:
  - "the paper's code printed 88.23% (SD 3.09) … (physio.ipynb output)";
  - "Earlier versions of pupil.csv have no Proportion column";
  - "the API listing … gave the same versions and hashes".

  No notebook cell prints any of these.
- **Cell 101 and the record's notes:** "13,930 samples where both agents are flagged as visible at once". The 13,930 includes 6 samples with the neutral agent (cell 100); 13,924 samples have exactly the friendly and unfriendly agents.
- **Summary, README and finding 2:** "both interactions for only 17 and 18 participants". Cell 10 supports this for the file as deposited. The judged test runs on 17 and 16 (cell 41), after the code's check drops 2 more interactions. The record's acq-scr-none notes give 17 and 16 correctly; the Summary should say which count it means.

Everything else checks against the outputs: the other "**Result:**" cells, the Summary table, the README table (whose rows add up to 36 claims) and the record's remaining notes.

The record states my round-1 reasons in my own words, almost verbatim, with problems 1–5 and 7 attached to their claims and problems 6 and 8 in `reviewed`. The cell numbers in those reasons refer to the round-1 notebook.

**A point in the claims file, reported and not corrected.** The acq-scr-none criterion says the code's skin conductance response check "gives the Figure 3 legend's N of 37 and 41". Cell 10 shows the legend's N is the number of participants in `eda_interaction.csv` after the exclusion. The check itself drops 0 and 2 interactions (cell 41).

### 3. Round-1 points

**Resolved:**
- **2, dist-exp2-condition:** now partially reproduced. The missing rule for combining the readings is asked of a reader, and the question for the authors remains as finding 5.
- **3, pupil usable data:** other phase selections give 96.05 to 96.72% (cell 9), and the 50 Hz samples are not in the dataset.
- **4, skin conductance N:** explained in cell 10 and finding 2.
- **5, ECG absences:** cell 11 lists the participants; no file gives a reason.
- **6, code location:** cell 0 now agrees with the claims file.
- **7, Experiment 1 pupil N:** cell 10 names participant 22. Cell 51's conclusion now misstates the legend's N (section 2).
- **8, scores_summary rows:** no change needed.
- **Gaze definitions** (from "could not check"): shown in cell 12.

**Remaining, bearing on a conclusion:**
- **acq-hr-exp1:** the 10,000-permutation runs settle the early cluster's p only under the midpoint tie rule. Under the criterion's "exceeds the 95th percentile" rule they show it is not significant (section 1). I keep partially reproduced.
- **Cell 51:** its statement about the legend's N should be corrected.

### 4. Critical findings

No finding in the attempt record is rated `critical`. Findings 1 and 3 are minor and finding 2 is major; findings 4 and 5 have no severity. Finding 2 is not critical: the selection can be seen by comparing `eda.csv` with `eda_interaction.csv`, which is how the notebook found it (cell 10).

## End of run

13 turns, 2 minutes, $1.37 at API prices, result: success.
