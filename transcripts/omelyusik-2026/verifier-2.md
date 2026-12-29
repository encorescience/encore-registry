# omelyusik-2026 · verifier-2 · run 52551353967

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '^total' | head -60; cat round-1-report.md; wc *
```

```
Exit code 1
.:
drwxr-xr-x 6 runner runner     4096 Dec 29 15:47 .
drwxr-xr-x 8 runner runner     4096 Dec 29 15:47 ..
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 15:23 .bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 15:23 .bashrc
drwxr-xr-x 5 runner runner     4096 Dec 29 15:47 .claude
-rw-r--r-- 1 runner runner        0 Dec 29 15:47 .env
-rw-r--r-- 1 runner runner        0 Dec 29 15:47 .env.development
-rw-r--r-- 1 runner runner        0 Dec 29 15:47 .env.development.local
-rw-r--r-- 1 runner runner        0 Dec 29 15:47 .env.local
-rw-r--r-- 1 runner runner        0 Dec 29 15:47 .env.production
-rw-r--r-- 1 runner runner        0 Dec 29 15:47 .env.production.local
-rw-r--r-- 1 runner runner        0 Dec 29 15:47 .env.test
-rw-r--r-- 1 runner runner        0 Dec 29 15:47 .env.test.local
drwx------ 2 runner runner     4096 Dec 29 15:47 .git
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 15:23 .gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 15:23 .github
-rw-r--r-- 1 runner runner        0 Dec 29 15:47 .gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 15:23 .idea
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 7000 round-1-report.md | tail -c 5200; ls -la paper
```

```
4c-rmfg-burst-rate | reproduced | No cluster under any variant. |
| fig2d-lmfg-anticorrelation | partially_reproduced | r = -0.047 (T-a) and -0.057 (T-b), with 9 of 12 channels negative. The paper's own burst code matches (B2). |
| figs4d-rmfg-anticorrelation | partially_reproduced | r = -0.016, with 8 of 14 channels negative. The paper's own burst code matches (B2). |
| figs5-short-window-correlations | reproduced | 88% of windows have both a positive and a negative channel. |
| fig3a-rmtg-power | partially_reproduced | High gamma falls in 1500-2700 ms, which spills 200 ms into the delay. Beta has none. |
| fig3c-rmtg-beta-burst-rate | reproduced, borderline | The delay cluster is robust. The encoding cluster (17.1 against 17.4) passes in 3 of 5 seeds; the main seed alone gives partial. |
| figs3-rmtg-delay-rate | reproduced | 0.72 and 0.19 bursts/s. |
| figs6c-lmtg-beta-late-delay | not_reproduced | The 5600-6300 ms cluster (13.8) is below threshold (17.7) in all seeds. It appears only under N-b. |
| figs6a-lmtg-power | reproduced | No cluster under any variant. |
| fig3d-rmtg-anticorrelation | reproduced | T-a gives -0.040 with 24 of 30 channels. Time shifts reach this r in 0 to 2% of cases. |
| figs6d-lmtg-anticorrelation | reproduced (values only) | r = -0.008 with 12 of 15 channels. Only 7 are negative, and 30 to 43% of time shifts do as well. |
| fig4a-lmfg-gamma-performance | not_reproduced | Largest cluster 13.4 against 32.6; none in any seed. |
| fig4a-lmfg-beta-performance | not_reproduced | Largest cluster 9.0 against 28.9. |
| fig4a-rmtg-beta-performance | not_reproduced | Largest cluster 16.1 against 22.8. |
| fig4b-lmfg-period-averages | not_reproduced | Every coding gives at least one p < 0.05 (adopted coding: beta period p = 0.036). |
| fig4b-rmtg-beta-period | partially_reproduced | The period effect holds. G-a (F, incorrect) gives reproduced and G-b adds a performance effect (p = 0.038). The criterion asks for the outcome both give (B1). |
| figs7
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +7000 round-1-report.md | head -c 3500; cat README.md
```

```
(B2). |
| figs15c-missouri-mtg-anticorrelation | partially_reproduced | Both averages are negative, but the LMTG value does not match (-0.013 and -0.018 against -0.03). |
| figs15c-missouri-rmfg-positive | partially_reproduced | r = +0.046, with 4 of 6 channels positive. |
| figs14e-missouri-pbc | reproduced | No cluster in either direction. |
| figs17b-mu7-rmtg-beta | blocked (data_missing) | MU7 is not in the archive. |
| figs17c-mu7-pbc | blocked (data_missing) | Same. |
| mu7-performance | blocked (data_missing) | Same. |

**Blocked claims, checked in the archive (part 4)**
- I listed snapshots 1.0.0 (103 files) and 1.0.1 (117 files) through the API. These are the only two snapshots.
- Neither has an MU7 file, and the README says 13 subjects. No part of the three MU7 claims can be tested.
- The performance tables hold only `channel, perf1, perf2, perf3`. The README says these mark whether each presented stimulus was selected, and it gives neither position nor identity. There are no events files.
- The position claim therefore cannot be tested. An effect of column number would test something else, because no file says what the column order means.

## B. Problems

1. **[affects a conclusion]** Cell 93, `by_coding`. The fig4b-rmtg-beta-period criterion says "Run under G-a and G-b; the outcome is the one both give". The notebook prints the outcome of one adopted coding ("reproduced") although G-b gives "partially reproduced".

2. **[affects a conclusion]** `detect_bursts(edge=False)`, cells 57 to 71.
   - The paper's toolbox never applies the duration test to runs cut by the trial's edge. I confirmed this in `bursts.py` at bc43e00. The notebook tests those runs, following the Methods, and discloses it.
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; python3 -I - <<'E'
import json,os
nb=json.load(open('reproduce_omelyusik_2026.ipynb'))
o=open(os.environ['TMPDIR']+'/w/nb.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n##### CELL {i} {c['cell_type']}\n"+''.join(c['source'])+'\n')
    for x in c.get('outputs',[]):
        t=x.get('text') or x.get('data',{}).get('text/plain') or x.get('traceback') or ''
        o.write('--- OUT\n'+''.join(t)+'\n')
o.close()
E
wc $TMPDIR/w/nb.txt; echo $TMPDIR; python3 -c "import yaml;print(1)"
```

```
4064  44436 308481 /tmp/claude-1001/w/nb.txt
/tmp/claude-1001
1
```

**Agent calls Bash**

```bash
head -c 45000 omelyusik-2026-01.yaml
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/67e4f4c0-24be-48d7-9bf2-8d1024165de7/tool-results/bnobkzyex.txt

Preview (first 2KB):
schema_version: 3
id: omelyusik-2026-01
datasets:
- archive: openneuro
  id: ds006136
  version: 1.0.1
  doi: 10.18112/openneuro.ds006136.v1.0.1
  relation: primary
paper: doi:10.1016/j.neuroimage.2026.121718
date: 2026-12-29
entry: omelyusik-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +45001 omelyusik-2026-01.yaml | head -c 68000
```

```
<persisted-output>
Output too large (65.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/67e4f4c0-24be-48d7-9bf2-8d1024165de7/tool-results/bo4j8ef5r.txt

Preview (first 2KB):
er in sign over the delay (P1 +0.021, P6
    -0.035). Which was intended, and whether Figure 5a holds with wrapped phases, is a question for the
    paper's authors.
  deviations:
  - The phase difference is assumed to be wrapped to -180 to 180 degrees before its sign is taken, reading
    (a), as in Stam and van Straaten (2012), whom the paper cites for the measure (Results, Directional
    phase lag index). The paper's code takes the raw difference of unwrapped phases, reading (b), which
    is shown beside it and gives the paper's result. The definition is followed here, while the coding
    of the GLMEs is chosen by its fit to the printed values, because the paper cites a definition of this
    index and gives nothing that settles the coding.
- claim: fig5b-pbc-delay-raw
  outcome: reproduced
  notebook: reproduce_omelyusik_2026.ipynb
  output: claim:fig5b-pbc-delay-raw
  notes: PBC of LMFG phase and RMTG bursts is 0.0109 in fixation, 0.0184 in encoding and 0.0235 in the
    delay (F(2, 195) = 9.17, p = 1.6e-04; Tukey, delay against fixation, p = 9.4e-05). The rise is in
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "omelyusik-2026-01.yaml",
 "limit": 640
}
```

```
1	schema_version: 3
2	id: omelyusik-2026-01
3	datasets:
4	- archive: openneuro
5	  id: ds006136
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds006136.v1.0.1
8	  relation: primary
9	paper: doi:10.1016/j.neuroimage.2026.121718
10	date: 2026-12-29
11	entry: omelyusik-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 620 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "omelyusik-2026-01.yaml",
 "offset": 641,
 "limit": 560
}
```

```
641	    of the GLMEs is chosen by its fit to the printed values, because the paper cites a definition of this
642	    index and gives nothing that settles the coding.
643	- claim: fig5a-dpli-incorrect
644	  outcome: not_reproduced
645	  notebook: reproduce_omelyusik_2026.ipynb
646	  output: claim:fig5a-dpli-incorrect
647	  assumed: true
648	  notes: With the phase difference wrapped, no cluster is found (largest summed |t| 3.2 against a threshold
649	    of 9.2). With the raw difference, as the code has it, RMTG leads at 5.06 to 5.28 s and 5.73 to 6.18
650	    s and few earlier bins are significant, and the claim would be reproduced. The paper's code thus does
651	    give the paper's result, and this outcome rests entirely on wrapping the difference. All five seeds
652	    agree in each reading. In reading (b) the two subjects differ in sign over the delay (P1 +0.021, P6
653	    -0.035). Which was intended, and whether Figure 5a holds with wrapped phases, is a question for the
654	    paper's authors.
655	  deviations:
656	  - The phase difference is assumed to be wrapped to -180 to 180 degrees before its sign is taken, reading
657	    (a), as in Stam and van Straaten (2012), whom the paper cites for the measure (Results, Directional
658	    phase lag index). The paper's code takes the raw difference of unwrapped phases, reading (b), which
659	    is shown beside it and gives the paper's result. The definition is followed here, while the coding
660	    of the GLMEs is chosen by its fit to the printed values, because the paper cites a definition of this
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "omelyusik-2026-01.yaml",
 "offset": 1201
}
```

```
1201	  fixed_in: 1.0.1
1202	- kind: code_mismatch
1203	  about: paper
1204	  statement: The cluster test of the paper's code (stats.py of burst_toolbox at bc43e00) does not form
1205	    the null of Maris and Oostenveld (2007), which the Methods cite. It passes windows by permutations
1206	    to a function that expects permutations by windows, so the null's largest clusters run across permutations
1207	    within one window. On sign-flipped data without an effect it finds a cluster in 52% (LMFG high gamma)
1208	    and 60% (RMTG beta) of tests, against 7% and 2% for the cited method. Seven claims that are not or
1209	    only partly reproduced here are reproduced with the code's null (fig2a-lmfg-power, fig2c-lmfg-burst-rate,
1210	    fig3c-rmtg-beta-burst-rate, figs6c-lmtg-beta-late-delay, fig4a-lmfg-gamma-performance, fig4a-lmfg-beta-performance
1211	    and figs7bc-lmtg-gamma-incorrect).
1212	- kind: code_mismatch
1213	  about: paper
1214	  statement: The paper's code computes the directional phase lag index (Figure 5a) from the raw difference
1215	    of phases that scipy's spectrogram (mode "phase") has unwrapped over frequency, though the code's
1216	    comment on that call is "phase = without unwrapping". The index of Stam and van Straaten (2012), which
1217	    the paper cites, takes the sign of the difference wrapped to -180 to 180 degrees. The two signs agree
1218	    in 58.5% of cells, and with the wrapped difference no cluster is found in correct or in incorrect
1219	    trials. Do the authors intend the raw difference, and does Figure 5a hold with the wrapped one?
1220	- kind: methods_unavailable
[... 472 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^##### CELL' $TMPDIR/w/nb.txt | awk -F: '{print $1,$2}' | tr '\n' ';'
```

```
2 ##### CELL 0 markdown;76 ##### CELL 1 code;106 ##### CELL 2 markdown;109 ##### CELL 3 code;160 ##### CELL 4 code;212 ##### CELL 5 code;239 ##### CELL 6 markdown;242 ##### CELL 7 markdown;247 ##### CELL 8 code;261 ##### CELL 9 code;302 ##### CELL 10 code;312 ##### CELL 11 code;331 ##### CELL 12 code;347 ##### CELL 13 code;362 ##### CELL 14 code;455 ##### CELL 15 markdown;460 ##### CELL 16 code;479 ##### CELL 17 markdown;482 ##### CELL 18 markdown;487 ##### CELL 19 code;546 ##### CELL 20 markdown;549 ##### CELL 21 markdown;552 ##### CELL 22 markdown;561 ##### CELL 23 code;587 ##### CELL 24 markdown;590 ##### CELL 25 markdown;599 ##### CELL 26 code;624 ##### CELL 27 markdown;627 ##### CELL 28 markdown;636 ##### CELL 29 code;662 ##### CELL 30 markdown;665 ##### CELL 31 markdown;668 ##### CELL 32 markdown;677 ##### CELL 33 code;738 ##### CELL 34 markdown;741 ##### CELL 35 markdown;746 ##### CELL 36 code;767 ##### CELL 37 markdown;776 ##### CELL 38 code;815 ##### CELL 39 markdown;818 ##### CELL 40 markdown;827 ##### CELL 41 code;862 ##### CELL 42 markdown;865 ##### CELL 43 markdown;874 ##### CELL 44 code;904 ##### CELL 45 markdown;907 ##### CELL 46 markdown;916 ##### CELL 47 code;958 ##### CELL 48 markdown;961 ##### CELL 49 markdown;970 ##### CELL 50 code;1008 ##### CELL 51 markdown;1011 ##### CELL 52 markdown;1020 ##### CELL 53 code;1065 ##### CELL 54 markdown;1068 ##### CELL 55 markdown;1077 ##### CELL 56 code;1117 ##### CELL 57 markdown;1120 ##### CELL 58 markdown;1129 ##### CELL 59 code;1154 ##### CELL 60 markdown;1157 ##### CELL 61 markdown;1166 ##### CELL 62 code;1198 ##### CELL 63 markdown;1201 ##### CELL 64 markdown;1210 ##### CELL 65 code;1234 ##### CELL 66 markdown;1237 ##### CELL 67 markdown;1246 ##### CELL 68 code;1283 ##### CELL 69 markdown;1286 ##### CELL 70 code;1307 ##### CELL 71 markdown;1312 ##### CELL 72 code;1349 ##### CELL 73 markdown;1358 ##### CELL 74 code;1388 ##### CELL 75 markdown;1391 ##### CELL 76 markdown;1400 ##### CELL 77 code;1430 ##### C
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb.txt",
 "limit": 1000,
 "allow_large": true
}
```

```
1	
2	##### CELL 0 markdown
3	# Frontotemporal bursting in human working memory (Omelyusik et al. 2026)
4	
5	Paper. Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston and Kundu, "Frontotemporal bursting supports human working memory", NeuroImage 327 (2026), 121718, [doi:10.1016/j.neuroimage.2026.121718](https://doi.org/10.1016/j.neuroimage.2026.121718).
6	
7	Dataset. OpenNeuro [ds006136](https://openneuro.org/datasets/ds006136/versions/1.0.1), snapshot 1.0.1 (doi:10.18112/openneuro.ds006136.v1.0.1), read from the archive as it is needed and never written to disk.
8	
9	Why this version. The paper cites 1.0.0. This notebook pins 1.0.1, the newest snapshot, which was named in the request for this attempt. All EDF files are the same in both. Snapshot 1.0.1 adds 14 tables that give the number of each kept trial, and without them the trials of two channels cannot be paired, which every coupling analysis needs. The cell `finding-trialids-missing-in-1-0-0` shows the difference.
10	
11	Text the claims were written from. The full text at PubMed Central (PMC13143355) and the supplement (NIHMS2147048), with the paper's code. The claims, their expected values and their criteria are in `claims/omelyusik-2026.yaml`, written before this analysis.
12	
13	From outside the dataset. Method details come from the paper's code, [V-Marco/FT-bursting-WM](https://github.com/V-Marco/FT-bursting-WM) at commit ba9ab09, and the toolbox it requires, [V-Marco/burst_toolbox](https://github.com/V-Marco/burst_toolbox) at bc43e00. No data come from there. The helper `owm.py` says where each parameter comes from.
14	
15	Terms. LMFG, RMFG, LMTG and RMTG are the left and right middle frontal and middle temporal gyri. Beta is 12 to 30 Hz and high gamma 70 to 140 Hz. A trial has fixation (F, 0 to 1000 ms), encoding (E, 1000 to 2500 ms) and delay (D, 2500 to 6500 ms). "Correct" is 3 of 3 items and "incorrect" 0 or 1. PBC is phase-burst coupling.
16	
17	| Claim | Status |
18	|---|---|
19	| f
[... 981 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb.txt",
 "offset": 1001,
 "limit": 950,
 "allow_large": true
}
```

```
1001	   N-a, finer null              none
1002	   main, seeds +1000 to +4000   none | none | none | none
1003	   less baseline, mean over F E D: all -0.02289±0.05 -0.04033±0.059 -0.05989±0.076; P1 (n=5) +0.04276 +0.04231 +0.02192; P4 (n=2) +0.008266 +0.01568 -0.003722; P5 (n=5) -0.1034 -0.1559 -0.1738; P7 (n=2) -0.01692 -0.0141 -0.03574
1004	   outcome by variant: main (N-a, q 0.95): partially reproduced; N-a, finer null: partially reproduced; N-a, q 0.975: partially reproduced; N-a, windows to 6498 ms: partially reproduced; N-b, q 0.95: partially reproduced; N-b, q 0.975: partially reproduced; toolbox edges, order 6: partially reproduced; seed +1000: partially reproduced; seed +2000: partially reproduced; seed +3000: partially reproduced; seed +4000: partially reproduced
1005	   OUTCOME partially reproduced; the five seeds agree
1006	
1007	
1008	##### CELL 51 markdown
1009	**Result: partially reproduced.** RMFG beta power falls in encoding, as the paper says, over 1100 to 1900 and 1900 to 2700 ms. The second cluster has one window that lies in the delay (2500 to 2700 ms), so the absence in the delay fails by the period rule, by the smallest possible margin. High gamma has no cluster at all. Every variant and seed gives the same outcome. Most of the mean decrease comes from P1 (-46.0 in encoding, against -8.6, -0.0 and -1.7 in the other subjects).
1010	
1011	##### CELL 52 markdown
1012	### figs4c-rmfg-burst-rate
1013	
1014	**Claim.** In RMFG, beta and high gamma burst rates do not change during the trial.
1015	
1016	> While beta and high gamma bursts were detected in this area ... their rates did not change during the trial
1017	
1018	(Results, Humans show bursts of power in PFC during WM, paragraph 2; Figure S4c)
1019	
1020	##### CELL 53 code
[... 930 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb.txt",
 "offset": 1951,
 "limit": 1050,
 "allow_large": true
}
```

```
1951	### figs7bc-lmtg-gamma-incorrect
1952	
1953	**Claim.** In LMTG, the high gamma burst rate is higher in incorrect than in correct trials, primarily during encoding and delay.
1954	
1955	> we did find elevated high gamma burst rate in LMTG for incorrect trials primarily during encoding and delay periods
1956	
1957	(Discussion, Bursting in PFC and multisensory areas during human WM, paragraph 5; Figure S7b and S7c)
1958	
1959	##### CELL 114 code
1960	judge([against_incorrect("figs7bc-lmtg-gamma-incorrect", "LMTG", "gamma", None)[0]], lambda x: [NOT, PART, REP][has(x, -1, *E_) + has(x, -1, *D_)])
1961	print("\nFigure S7c, period averages less baseline (reported, does not decide); paper: period F = 6.05, interaction F = 3.76")
1962	glme_table(*rate_cells(chans, "LMTG", "gamma", "sub"), "LMTG gamma");
1963	--- OUT
1964	-- LMTG, gamma, correct less incorrect
1965	   n = 15; threshold on summed |t| 21.5; largest clusters before the threshold: -[750-1400] 24.9, -[1950-2450] 17.4, -[3850-4300] 14.3
1966	   windows with nan 0 of 1830
1967	   p of the largest clusters from all 32768 sign flips: -[750-1400] 0.0335, -[1950-2450] 0.0900, -[3850-4300] 0.1340
1968	
1969	--- OUT
1970	   main (N-a, q 0.95)           -[750-1400]
[... 1030 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb.txt",
 "offset": 3001,
 "limit": 1070,
 "allow_large": true
}
```

```
3001	v = {k: [REP if has(x, 1, *D_) else NOT for x in r] for k, r in o.items()}
3002	for k in v: print(k, v[k])
3003	print("OUTCOME", v[(400, 600), False][0], "under (a) and", v[(200, 800), False][0], "under (b)")
3004	size = np.array([(len(owm.common(a, b, "correct")[0]), len(owm.common(a, b, "incorrect")[0])) for a, b in TOP])
3005	ratio = size[:, 0] / size[:, 1]
3006	print(f"whole parts per pair {(ratio // 1).mean():.2f} on average, {(ratio // 1).min():.0f} to {(ratio // 1).max():.0f}; correct over incorrect trials {ratio.mean():.2f}; the supplement gives the same mean trial numbers (80.35 and 29.3) and '~5 partitions'")
3007	balanced_mismatch("figs9-pbc-performance", TOP)
3008	
3009	--- OUT
3010	-- LMFG phase, RMTG bursts: 66 pairs or channels; correct trials 80.3, incorrect 29.3, parts 2.36 on average, 156 in all; none left out: True
3011	   raw PBC F E D: correct [0.0523, 0.0684, 0.0767], incorrect [0.04, 0.0434, 0.0405]; Tukey, delay, correct against incorrect p = 3.3e-13 (156 rows without gaps)
3012	   baseline (400, 600), all parts pooled: +[4100-4500], +[4500-5400], +[5900-6300] | N-b -[900-1200], +[1900-2300], +[2500-2800], +[3400-3800], +[4100-4500], +[4500-5400], +[5400-5800], +[5900-6300]
3013	      seeds +1000 to +4000: +[1400-1800], +[4100-4400], +[4500-5400], +[5400-5800], +[5900-6300] | +[1400-1800], +[1900-2400], +[3600-4100], +[4100-4400], +[4400-5800], +[5800-6300] | +[1900-2300], +[4100-4400], +[4500-5300], +[5400-5800], +[5800-6300] | +[4100-4400], +[4500-5300], +[5400-5800], +[5900-6300]
3014	
3015	--- OUT
3016	   baseline (400, 600), one value per pair: +[4100-5400] | N-b -[900-1200], +[4100-5400], +[5900-6300]
3017	      seeds +1000 to +4000: +[4100-4400], +[4500-5400] | +[4100-5700] | +[4100-5400], +[5800-6300] | +[4400-5400]
3018	
3019	--- OUT
3020	   baseline (200, 800), all parts pooled: +[1400-2400], +[2500-2800], +[3300-5800], +[5800-6300] | N-b +[1400-2400], +[2500-2800], +[3300-5800], +[5800-6300]
[... 1045 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,330p' omelyusik-2026.yaml
```

```
# Claims for Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston & Kundu,
# "Frontotemporal bursting supports human working memory", NeuroImage 327 (2026), 121718, on
# OPENNEURO:ds006136.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the full text as served by PubMed Central (PMC13143355, open access, JATS flattened
# to paper/10.1016-j.neuroimage.2026.121718.txt), with main text, Methods, Tables 1 and 2 and
# the legends of Figures 1 to 5; and the supplement (NIHMS2147048-supplement-1.docx, SI Methods
# and Results, Figures S1 to S18 with their images, Tables S1 and S2). No PDF was supplied, so
# the images of main Figures 1 to 5 were not seen. Quotes marked "supplement" in `source` are in
# the docx, not in the .txt; check them against text extracted from the docx.
#
# Code read: github.com/V-Marco/FT-bursting-WM, commit ba9ab099e8bd19a64af156172f8b90e64e312b1d
# (utils.py, figure_23.ipynb, figure_4.ipynb, figure_5.ipynb, matlab_scripts), and the package it
# requires, github.com/V-Marco/burst_toolbox, commit bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054
# (dsp.py, bursts.py, stats.py, coupling.py). They cover Figures 2 to 5. They hold no code for
# the behaviour, the Spearman correlations, the trial-balanced PBC, the mutual information, or
# the choice of broadband-modulated channels. Listing the notebooks also showed the first rows
# of the printed LFP and power tables; no use was made of them. The stored figure outputs of the
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '330,800p' omelyusik-2026.yaml
```

```
the last printed digit, which is wider than 10%.
- id: figs5-short-window-correlations
  statement: Over 150 ms windows, LMFG channels show both significant positive and significant
    negative correlations between beta and high gamma burst rates, so the anticorrelation of
    the whole trial is not seen at short times.
  source: Results, Humans show bursts of power in PFC during WM, paragraph 3; Figure S5a
  quote: over short time windows, individual channels within an ROI showed both significant positive
    and negative correlations (150 ms duration windows, Figure S5a ). This effect was not
    patient-specific ( p s < 0.05, 1-way ANOVA at each time point)
  statistics:
  - about: correlations by patient, at each time point
    test: 1-way ANOVA
    p: 0.05
    p_relation: "<"
  criterion: Per channel, Spearman's correlation of the two 1/trial rates (correct trials) in 150 ms
    windows with 90% overlap (15 ms steps; Figure S5 legend). Reproduced when, in most windows,
    LMFG has at least one channel with a significant positive (p < 0.05) and one with a
    significant negative correlation. The paper gives no count of windows, so "most" (over half)
    is this file's reading of a panel where both averages persist through the trial. The ANOVA of
    r on patient is reported and does not decide, since a p below 0.05 there would usually mean
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '800,1200p' omelyusik-2026.yaml
```

```
expected:
  - quantity: first mode, LMFG beta phase and RMTG bursts
    value: 40
    tolerance: 20
    unit: degrees
  - quantity: second mode, LMFG beta phase and RMTG bursts
    value: 0
    tolerance: 20
    unit: degrees
  - quantity: first mode, RMTG beta phase and LMFG bursts
    value: -20
    tolerance: 20
    unit: degrees
  - quantity: second mode, RMTG beta phase and LMFG bursts
    value: 80
    tolerance: 20
    unit: degrees
  criterion: The pairs that pass in fig5d-nonuniform-pairs, each pair's counts normalised to a
    density, then averaged over pairs (figure_5.ipynb). The modes are the two phase bins with the
    highest mean density, labelled by the left edge (code). The tolerance is one bin of 20 degrees,
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json,re,yaml
nb=json.load(open('reproduce_omelyusik_2026.ipynb'))
a=yaml.safe_load(open('omelyusik-2026-01.yaml')); c=yaml.safe_load(open('omelyusik-2026.yaml'))
from collections import Counter
o={x['claim']:x for x in a['outcomes']}
print(len(o),Counter(x['outcome'] for x in o.values()),len(a['findings']),[f.get('severity') for f in a['findings']])
print([k for k,x in o.items() if x.get('assumed')],[k for k,x in o.items() if x.get('seed_sensitive')])
cl=c.get('claims',c) 
print(c.keys()); ids=[x['id'] for x in c['claims']]; print(len(ids),set(ids)==set(o))
cells=nb['cells']; print(cells[80].get('id'),cells[80]['metadata'])
tags={}
for i,x in enumerate(cells):
    for t in [x.get('id')]+x['metadata'].get('tags',[])+[x['metadata'].get('name')]: tags.setdefault(t,[]).append(i)
for x in a['outcomes']+a['findings']:
    if x.get('output') : 
        t=x['output']; 
        if t not in tags: print('missing',t)
print({f['output']:tags.get(f['output']) for f in a['findings'] if f.get('output')})
print('errors',[i for i,x in enumerate(cells) for y in x.get('outputs',[]) if y['output_type']=='error'], [x.get('execution_count') for x in cells if x['cell_type']=='code'][:200])
norm=lambda s:re.sub(r'\s+',' ',s).strip()
# conclusions vs notes
md={}
cur=None
for i,x in enumerate(cells):
    s=''.join(x['source'])
    if x['cell_type']=='markdown':
        m=re.match(r'### (\S+)',s)
        if m and m[1] in o: cur=m[1]
        m=re.match(r'\*\*Result: ([^*]+)\.\*\*\s*(.*)',s,re.S)
        if m:
            md[cur]=i
            if m[1].replace(' ','_')!=o[cur]['outcome']: print('OUTCOME DIFF',cur,i)
            if norm(m[2])!=norm(o[cur]['notes']): print('NOTE DIFF',cur,i,'\n A',norm(m[2])[:3000],'\n B',norm(o[cur]['notes'])[:3000])
print(len(md))
# summary table
s=''.join(cells[204]['source'])
for m in re.finditer(r'\| (\S+) \| ([^|]+) \|',s):
    if m[1] in o and m[2].split(':')[0].strip().replace(' ','_')!=o[m[1]]['outcome']: print('SUM',m[0])
# round1 reasons
r=open('round-1-report.md').read()
rr={}
for m in re.finditer(r'^\| (\S+) \| ([^|]+) \| (.+) \|$',r,re.M): rr[m[1]]=(m[2],m[3])
for v in a['verifications'][0]['results']:
    q=rr.get(v['claim'])
    if not q: print('no r1',v['claim']);continue
    if norm(q[1])!=norm(v['reason']) or q[0].replace(' ','_')!=v['outcome']: print(v['claim'],'|',q,'|',v['outcome'],v['reason'])
E
```

```
56 Counter({'reproduced': 25, 'partially_reproduced': 16, 'not_reproduced': 11, 'blocked': 4}) 19 ['major', 'major', 'minor', 'minor', 'minor', 'major', None, None, None, None, None, None, None, None, None, None, None, None, None]
['figs7a-rmfg-lmtg-raw-rate', 'figs8b-parallel-dynamics', 'fig5a-dpli-correct', 'fig5a-dpli-incorrect', 'figs11-top-pbc-performance', 'figs12-mutual-information'] ['fig3c-rmtg-beta-burst-rate', 'figs7bc-lmtg-gamma-incorrect', 'figs9-pbc-bottom-up-performance', 'figs10-pbc-other-rois']
dict_keys(['schema_version', 'paper', 'claims', 'checks'])
56 True
c080 {'execution': {'iopub.execute_input': '2026-12-29T15:26:02.232409Z', 'iopub.status.busy': '2026-12-29T15:26:02.232168Z', 'iopub.status.idle': '2026-12-29T15:26:06.659415Z', 'shell.execute_reply': '2026-12-29T15:26:06.658750Z'}, 'tags': ['claim:fig3d-rmtg-anticorrelation']}
{'finding-mu7-missing': [8], 'finding-electrode-locations': [9], 'finding-no-item-position': [10], 'finding-behaviour-only-kept-trials': [11], 'finding-sidecar-metadata': [12], 'finding-trialids-missing-in-1-0-0': [13]}
errors [] [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80]
52
behaviour-no-position-effect | ('blocked (data_missing)', 'The archive has no item position or identity (section 4).') | blocked The archive has no item position or identity (section 4).
fig3c-rmtg-beta-burst-rate | ('reproduced, borderline', 'The delay cluster is robust. The encoding cluster (17.1 against 17.4) passes in 3 of 5 seeds; the main seed alone gives partial.') | reproduced Borderline. The delay cluster is robust. The encoding cluster (17.1 against 17.4) passes in 3 of 5 seeds; the main seed alone gives partial.
figs6d-lmtg-anticorrelation | ('reproduced (values only)', 'r =
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A14 'def has\|def judge\|def cluster_runs\|def mismatched_pbc\|def seed\|def balanced_pbc\|def by_coding\|def fine_test\|^SEEDS\|^ADOPTED\|def starts_for' owm.py; cd paper; grep -n -i -o '.\{200\}opposite in RMTG.\{200\}' *.txt; grep -n -i -o '.\{120\}MU7.\{120\}' *.txt | head; grep -n -i -o '.\{100\}14 patients.\{60\}\|.\{100\}six patients.\{60\}\|.\{80\}n = 7.\{60\}' *.txt | head; grep -n 'openneuro\|1\.0\.0' *.txt | cut -c1-400
```

```
44:def seed(claim, extra=0):
45-    return zlib.crc32(f"omelyusik-2026/{claim}".encode()) + extra
46-
47-
48-# ---------------------------------------------------------------- reading the archive
49-def list_files(tag=TAG):
50-    """{filename: {size, id, url}} of one snapshot, from OpenNeuro's GraphQL API."""
51-    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
52-         '{ filename size annexed id urls } } }' % (DATASET, tag))
53-    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
54-                               {"Content-Type": "application/json"})
55-    files = json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]
56-    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0]) for f in files if f["size"]}
57-
58-
--
293:def starts_for(step=100, to_end=False):
294-    """Window starts: 100 to 6100 ms (6150 with step 50) as the code reads them, or to the trial's end."""
295-    return np.arange(100, (T - 200 if to_end else 6199) + 1, step)
296-
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd ..; python3 -I - <<'E'
import yaml,json
a=yaml.safe_load(open('omelyusik-2026-01.yaml')); nb=json.load(open('reproduce_omelyusik_2026.ipynb'))['cells']
t={}
for i,x in enumerate(nb):
    for g in x['metadata'].get('tags',[]): t[g]=i
for o in a['outcomes']:
    d=' '.join(o.get('deviations',[]))
    if '"toolbox edges"' in d:
        i=t[o['output']]; out=''.join(''.join(y.get('text','')) for y in nb[i]['outputs'])
        print(o['claim'],i,'toolbox' in out or 'bursts_code' in out)
E
grep -n '^E_\|^D_\|D_ *=\|E_ *=\|D_, *E_\|E_, *D_' owm.py; sed -n '535,552p' owm.py; ls docs 2>&1
cd paper; python3 -I - <<'E'
import zipfile,re,glob
x=zipfile.ZipFile(glob.glob('*.docx')[0]).read('word/document.xml').decode()
s=re.sub(r'<[^>]+>','',x.replace('</w:p>','\n'))
for k in ['partition','stimulus 1 period','top 20%','Mutual information','S11']:
    for m in list(re.finditer(k,s))[:3]: print(k,'>>',s[max(0,m.start()-250):m.end()+350].replace('\n',' / '),'\n')
E
```

```
fig2b-single-trial-bursts 41 False
figs3-lmfg-delay-rate 44 True
fig2c-lmfg-burst-rate 47 True
figs4c-rmfg-burst-rate 53 True
fig2d-lmfg-anticorrelation 74 True
figs4d-rmfg-anticorrelation 77 True
figs5-short-window-correlations 97 False
fig3c-rmtg-beta-burst-rate 59 True
figs3-rmtg-delay-rate 62 True
figs6c-lmtg-beta-late-delay 65 True
fig3d-rmtg-anticorrelation 80 True
figs6d-lmtg-anticorrelation 83 True
fig4a-lmfg-gamma-performance 105 True
fig4a-lmfg-beta-performance 108 True
fig4a-rmtg-beta-performance 111 True
fig4b-lmfg-period-averages 122 False
fig4b-rmtg-beta-period 125 False
figs7a-raw-rate-performance 128 False
figs7a-rmfg-lmtg-raw-rate 131 False
figs7bc-lmtg-gamma-incorrect 114 True
[... 63 more lines not kept]
```

**Agent**

# Verifier report, round 2: omelyusik-2026

**Basis**
- The claims file has 56 claims, and the attempt record has the same 56 ids. The record gives 25 reproduced, 16 partially reproduced, 11 not reproduced and 4 blocked.
- I compared the conclusions, record notes, summary and tagged outputs by script and by reading.
    - All 52 "Result" conclusions match the record's notes word for word.
    - The summary table matches the record.
    - Every `output` name in the record exists in the notebook, and no cell has an error.
- `docs/protocol.md` was not in my materials. I therefore take the "claim's own seed decides" rule from the record and could not check it.
- I did not download the recordings or re-run the notebook.

## 1. Outcomes

I agree with 54 of the 56 outcomes, including the 4 blocked ones. The two disagreements both depend on the seed rule.

| Claim | Record | Mine | Reason |
|---|---|---|---|
| figs10-pbc-other-rois | reproduced | partially reproduced | Cell 174: with all 32768 sign flips, which leaves nothing to random draws, the within-LMTG cluster has p = 0.058. It also fails in the other four seeds and at quantile 0.975. |
| figs9-pbc-bottom-up-performance | not reproduced | reproduced, fragile | Cell 171: the claim holds in 93 of 100 splits with the 400–600 ms baseline. Averaged over splits, with one value per pair, p = 0.011. It holds in only 27 of 100 with the other baseline. |

If the seed rule is as the record quotes it, both recorded outcomes follow it. Both are marked `seed_sensitive`, and the evidence against them is disclosed.

**Changed since round 1**
- **fig3c-rmtg-beta-burst-rate:** I now agree with partially reproduced. The encoding cluster has p = 0.0535 with 10,000 flips (cell 59).
- **fig4b-rmtg-beta-period:** the record now gives the outcome I gave.

**Assumptions (`assumed: true`, 6 claims).** All are stated, and I find all reasonable.

| Claim | Assumption | Comment |
|---|---|---|
| fig5a-dpli-correct, fig5a-dpli-incorrect | wrapped phase difference | It is the definition the paper cites. The record says the paper's code gives the opposite outcome. |
| figs7a-rmfg-lmtg-raw-rate | GLME coding | Six of seven codings give the outcome. |
| figs12-mutual-information | GLME coding and estimator | This is the weakest one. The outcome holds in 6 of 9 and 2 of 9 codings, and neither estimator is the paper's. The conclusion says so. |
| figs8b-parallel-dynamics | measure of likeness | Set by the claims file. |
| figs11-top-pbc-performance | ranking and baseline | All four combinations are shown. |

**Claims file.** I found no misreading of the paper that changes an outcome.

## 2. Sentences the numbers do not support

**Bearing on a conclusion**

1. **Attempt record, deviations of 13 claims.** Each says of the toolbox's edge rule: "Its rule is shown as the variant 'toolbox edges'". No such variant is printed for these claims:

   | Claim | Cell |
   |---|---|
   | fig2b-single-trial-bursts | 41 |
   | figs5-short-window-correlations | 97 |
   | figs8b-parallel-dynamics | 100 |
   | fig4b-lmfg-period-averages | 122 |
   | fig4b-rmtg-beta-period | 125 |
   | figs7a-raw-rate-performance | 128 |
   | figs7a-rmfg-lmtg-raw-rate | 131 |
   | figs3-trial-by-trial-glme | 134 |
   | figs9-pbc-performance | 168 |
   | figs9-pbc-bottom-up-performance | 171 |
   | figs11-top-pbc-performance | 177 |
   | figs12-mutual-information | 182 |
   | figs14c-rmtg-beta-rate-cohorts | 195 |

   Several of these have p values near 0.05, for example 0.055 and 0.060 in cell 134 and 0.040 in cell 128. Their dependence on edge handling is untested.

2. **Finding 18: "Four outcomes depend on it."**
   - The count covers only the claims where the variant was run (see point 1).
   - fig5c-pbc-bottom-up does not change with the edge rule alone. Its cluster stays under "toolbox edges" and goes only when order 6 is added (cell 154).
   - figs6d-lmtg-anticorrelation does change with the edge rule alone, to partially reproduced (cell 83). Neither its conclusion nor the finding says so.

3. **Cell 204 and finding 7: "Seven claims that are not or only partly reproduced ... are reproduced" with the code's null.** The outputs show nine. The two missing ones, both with the 400–600 ms baseline, are:
   - figs9-pbc-bottom-up-performance, where N-b gives -[900-1300] and -[1300-1700] (cell 171);
   - figs11-top-pbc-performance, where N-b gives a positive delay cluster in all three comparisons, including +[2500-2800] within RMTG (cell 177).

4. **README: "The reproduced PBC results repeat the paper's numbers ... PBC rises in the delay, and is higher in correct trials, just as much when phase and bursts come from different trials."**
   - This is too general. It holds for LMFG phase with RMTG bursts (cells 151, 158, 168).
   - For figs10, which is recorded as reproduced, the mismatched reference has no cluster against fixation (cell 174).
   - Most of the PBC claims have no printed PBC value in the paper to repeat.

5. **Cell 180, figs11.** The conclusion says the within-LMTG comparison has "a delay cluster with correct above incorrect".
   - That is true only after baseline subtraction. Raw delay PBC within LMTG is lower in correct trials, 0.2153 against 0.2339 (cell 177).
   - Observed less mismatched PBC within LMTG has negative clusters late in the delay (cell 179).
   - The conclusion mentions neither. The criterion asks for the size of the effect, and the conclusion does not give it.

**Minor**

6. **Cell 87, figs15c-missouri-lmfg.** "r is -0.018 to -0.036 ... still outside tolerance in every reading". The value -0.0359 is within 0.005 of -0.04. It is the channel count (10 or 6 against 9) that fails (cell 86).
7. **Cell 152, fig5c-pbc-top-down.** The spans, including 1300–1900 ms, are said to hold "under every null, variant and seed". The 1300–1900 ms cluster is absent at N-a, quantile 0.975 (cell 151). The outcome is not affected.
8. **Cell 135, figs3-trial-by-trial-glme.** "Two post hoc comparisons hold" is true only when bursts across a border are left out. When they are counted, fixation to delay has p = 0.196 and 0.451, and period is not significant under the adopted coding (cell 134). The outcome is the same, but different parts carry it.
9. **Cell 6.** "Channel, pair and subject counts equal the paper's" conflicts with cell 8 and finding 1, since MU7 is missing.
10. **Cell 6 and README.** The weak stimulus response is assigned to P4, MU1 and MU5. MU4 is as weak during the first stimulus (1.17 and 1.30 over 1100–1500 ms, cell 5).
11. **README table.** Toolbox dependence is marked for fig2d, figs4d and figs15c-missouri-lmfg, but not for fig5c-pbc-bottom-up, which also changes.

I found no other sentence in the conclusions, summary, README or notes that the outputs contradict.

**My round-1 reasons.** The record states them in my words, and the `agrees` values are right. The only changes are qualifiers moved from my outcome column, which leaves fragments such as "(weak). Both differences...". "Same." and "As above." have lost the row they referred to.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. fig4b-rmtg-beta-period rule | Resolved (cell 125). The cell still prints a first "OUTCOME ... reproduced" line before the final one. |
| 2. Burst edges | Resolved for the four claims I named (cells 74, 77, 86, 95, 154). Section 2, points 1 and 2 remain. |
| 3. dPLI wrapping | Resolved (cells 138 to 145). |
| 4. Mismatched-trial reference | Resolved in the notebook (cells 158, 168, 171, 174, 179). The README wording remains. |
| 5. figs11 selection and dependence | Resolved (cells 177 to 179), except for the raw within-LMTG values. |
| 6. figs12 codings and estimators | Resolved (cell 183). |
| 7. Seeds and permutations | Resolved by exact or 10,000-flip tests and 100 splits. Two disagreements remain. |
| 8. Choice of GLME coding | Resolved. The same coding stays closest when the tested values are left out (cell 19). |
| 9. scipy unwrapping axis | Resolved (cell 138: 0.0% of steps in frequency, 87.0% in time). |
| 10. Time-shift reference | Resolved. |
| 11. Number of partitions | Resolved (cell 168, finding 19). |
| 12. Opposite-hemisphere channels | Resolved (cell 201), with the limit below. |
| 13. Reading (a) and the partial branch | Resolved (cells 23 and 29). |

My round-1 question on why figs1 fails is also answered. Edge transients do not explain the zeros (cell 33).

**What remains and bears on a conclusion**
- The outcomes of figs10-pbc-other-rois and figs9-pbc-bottom-up-performance.
- The toolbox variant that 13 records say is shown and is not. The GLME claims matter most.
- The count of claims that depend on the code's null, nine and not seven.
- The within-LMTG raw values in figs11.
- Cell 201 removes 3 of 30 Utah and 4 of 12 Missouri RMTG channels. No reference removes the same number of other channels, so a changed outcome may reflect fewer channels and not wrong labels. The conclusions that cite this cell should say so.

## 4. Findings

**No finding is rated `critical`.** The six findings about the data are rated major (1, 2, 6) or minor (3, 4, 5). The 13 about the paper have no severity. I would not raise any to critical.

- **Finding 1 (major), cell 8:** shown for both versions. Rating right.
- **Finding 2 (major), cell 9:**
    - The counts, the 7 channels and the P3 pair are shown.
    - Major is right. If the labels are the wrong part, this would be data filed under the wrong area. However, the coordinates in the files contradict the labels, so a user can see the problem.
    - "Seven claims on RMTG have another outcome" comes from cell 201, not cell 9. For fig4b-rmtg-beta-period and figs3-trial-by-trial-glme it holds only under the adopted coding. Cell 204 says this and the finding does not.
- **Finding 3 (minor), cell 10:** shown. Rating right.
- **Finding 4 (minor), cell 11:** shown. The sentence on gaps in `trial_idx` can apply only to 1.0.1, because 1.0.0 has no trialids tables (cell 13).
- **Finding 5 (minor), cell 12:** shown for P1 and MU3, the only recordings printed. The MU3 trialids mismatch also cannot exist in 1.0.0, although the finding lists both versions.
- **Finding 6 (major, 1.0.0, fixed in 1.0.1), cell 13:** the 14 trialids tables are only in 1.0.1, and every EDF is the same file in both. The output supports both the problem and the fix. Rating right.

## End of run

21 turns, 3 minutes, $2.91 at API prices, result: success.
