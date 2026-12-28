# li-2021 · verifier-2 · run 50713244858

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la; cat round-1-report.md; ls paper
```

```
total 576
drwxr-xr-x 6 runner runner    4096 Dec 21 02:25 .
drwxr-xr-x 8 runner runner    4096 Dec 21 02:25 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 02:17 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 02:17 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 21 02:25 .claude
-rw-r--r-- 1 runner runner       0 Dec 21 02:25 .env
-rw-r--r-- 1 runner runner       0 Dec 21 02:25 .env.development
-rw-r--r-- 1 runner runner       0 Dec 21 02:25 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 21 02:25 .env.local
-rw-r--r-- 1 runner runner       0 Dec 21 02:25 .env.production
-rw-r--r-- 1 runner runner       0 Dec 21 02:25 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 21 02:25 .env.test
-rw-r--r-- 1 runner runner       0 Dec 21 02:25 .env.test.local
drwx------ 2 runner runner    4096 Dec 21 02:25 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 02:17 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 02:17 .github
-rw-r--r-- 1 runner runner       0 Dec 21 02:25 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 02:17 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 02:17 .mcp.json
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
head -50 li-2021.yaml; echo ----; head -30 li-2021-01.yaml; cat README.md
```

```
# Claims for Li, Zhang, He, Ma, Zhang, Xun, Yuan, Hou, Li, Lv, Jia, Tai (2021), eLife 10:e67638,
# doi:10.7554/elife.67638, "Dorsal raphe nucleus to anterior cingulate cortex 5-HTergic neural
# circuit modulates consolation and sociability", on Dryad dataset 8931zcrq7
# (doi:10.5061/dryad.8931zcrq7).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md (Reader).
#
# Text read. The version of record from Europe PMC (PMC8213405, open access JATS, flattened to
# text) as supplied under paper/: Introduction, Results, Discussion, Materials and methods, Key
# Resources Table, and the legends of Figures 1 to 6 and of every figure supplement (Figure 1
# supplements 1 to 5, Figure 2 supplements 1 and 2, Figure 3 supplements 1 and 2, Figure 4
# supplements 1 and 2, Figure 5 supplements 1 and 2, Figure 6 supplements 1 and 2). eLife has no
# separate supplementary text; the figure supplements are the supplement. No PDF was supplied, so
# the figures were not seen; the panels' means are not printed in the text, and every claim rests
# on the test statistics in the legends. The statistics come from JASP 14.0 (Methods, Data
# analysis).
#
# Code read. The paper links one repository, the photometry software
# https://github.com/ganenlife1980/MultiFiberPhotometry__MetLab at commit
# e89f3a67bb9d40d5e82017f895b2bed74f17a42c (the commit the paper archives). It holds a README and
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cat li-2021-01.yaml
```

```
<persisted-output>
Output too large (62.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/b63u6ywbm.txt

Preview (first 2KB):
schema_version: 3
id: li-2021-01
datasets:
- archive: dryad
  id: 8931zcrq7
  version: '124618'
  doi: 10.5061/dryad.8931zcrq7
  relation: primary
paper: doi:10.7554/elife.67638
date: '2026-12-21'
entry: li-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_li_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    tags=c.get('metadata',{}).get('tags',[])
    print(f"===== CELL {i} [{c['cell_type']}] tags={tags}")
    print(src)
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            if 'text' in o: print('--OUT--'); print(''.join(o['text']))
            elif 'data' in o and 'text/plain' in o['data']: print('--OUT--'); print(''.join(o['data']['text/plain']))
            elif o.get('output_type')=='error': print('--ERR--', o['ename'], o['evalue'])
EOF
```

```
<persisted-output>
Output too large (296.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt

Preview (first 2KB):
===== CELL 0 [markdown] tags=[]
# Reproducing Li et al. (2021) from Dryad dataset 8931zcrq7

**Paper.** Li L-F, Zhang L-Z, He Z-X, Ma H, Zhang Y-T, Xun Y-F, Yuan W, Hou W-J, Li Y-T, Lv Z-J, Jia R,
Tai F-D (2021). Dorsal raphe nucleus to anterior cingulate cortex 5-HTergic neural circuit modulates
consolation and sociability. *eLife* 10:e67638.
[doi:10.7554/elife.67638](https://doi.org/10.7554/elife.67638). The claims file
(`claims/li-2021.yaml`) was written from the version of record in Europe PMC (PMC8213405), with the
legends of every figure supplement; this attempt read the same text.

**Dataset.** Dryad [doi:10.5061/dryad.8931zcrq7](https://doi.org/10.5061/dryad.8931zcrq7), version id
124618 (published 2021-06-13). The paper cites the dataset by its DOI, which resolves to the latest
version, and names no version. Dryad lists one published version for this dataset, 124618, so it is
both the newest and the only one; it is pinned here. Dryad's files need a token to download, so the
files of this version were staged before the run and checked against the SHA-256 digests in Dryad's
file list (docs/archives/dryad.md); the notebook reads them in place, and below compares each file's digest with Dryad's public file list.
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/b63u6ywbm.txt"
}
```

```
1	schema_version: 3
2	id: li-2021-01
3	datasets:
4	- archive: dryad
5	  id: 8931zcrq7
6	  version: '124618'
7	  doi: 10.5061/dryad.8931zcrq7
8	  relation: primary
9	paper: doi:10.7554/elife.67638
10	date: '2026-12-21'
11	entry: li-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 808 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/b63u6ywbm.txt",
 "offset": 828
}
```

```
828	    agrees: true
829	    outcome: reproduced
830	    reason: None of the six tests or two light effects has p < 0.05. Affected by the shared (OFF, ON)
831	      pairs in S1-4E (problem 1).
832	    response: Added the cell integrity-by-claim, which names for each tested claim the panels it uses
833	      that hold anomalous values, and a sentence in the notebook result and the record notes saying that
834	      the outcome shows the deposit gives the printed statistics, not that independent measurements support
835	      the claim. Outcome unchanged.
836	  - claim: figs1-4b-enphr-dr-chasing-reduced
837	    agrees: true
838	    outcome: reproduced
839	    reason: G1, male t = 8.086 (exact). Female t = 9.022, p < 1e-6, which fits the printed BF of 53961
840	      and not the printed t of -1.092.
841	    response: No change.
842	  - claim: figs1-4d-enphr-dr-selfgrooming-unchanged
843	    agrees: true
844	    outcome: reproduced
845	    reason: No test has p < 0.05. Affected by the shared (OFF, ON) pairs (problem 1).
846	    response: Added the cell integrity-by-claim, which names for each tested claim the panels it uses
847	      that hold anomalous values, and a sentence in the notebook result and the record notes saying that
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt; wc -l $F; grep -n "===== CELL" $F | head -150
```

```
3590 /home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt
1:===== CELL 0 [markdown] tags=[]
37:===== CELL 1 [code] tags=[]
74:===== CELL 2 [markdown] tags=[]
79:===== CELL 3 [code] tags=['sanity']
171:===== CELL 4 [code] tags=['sanity']
697:===== CELL 5 [markdown] tags=[]
721:===== CELL 6 [code] tags=['sanity']
779:===== CELL 7 [markdown] tags=[]
787:===== CELL 8 [code] tags=['finding-fig2h-female-groups-shared']
823:===== CELL 9 [code] tags=['finding-fig2-s2-male-24h-is-female-control']
847:===== CELL 10 [code] tags=['finding-open-field-values-recur']
924:===== CELL 11 [code] tags=['finding-fig3-values-shared']
949:===== CELL 12 [code] tags=['finding-photometry-derived-values']
983:===== CELL 13 [code] tags=['parsing-listing']
1850:===== CELL 14 [code] tags=['finding-numbers-as-text']
1862:===== CELL 15 [code] tags=['finding-labels']
1880:===== CELL 16 [code] tags=['finding-data-missing']
1901:===== CELL 17 [markdown] tags=[]
1910:===== CELL 18 [code] tags=[]
[... 131 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt",
 "limit": 200
}
```

```
1	===== CELL 0 [markdown] tags=[]
2	# Reproducing Li et al. (2021) from Dryad dataset 8931zcrq7
3	
4	**Paper.** Li L-F, Zhang L-Z, He Z-X, Ma H, Zhang Y-T, Xun Y-F, Yuan W, Hou W-J, Li Y-T, Lv Z-J, Jia R,
5	Tai F-D (2021). Dorsal raphe nucleus to anterior cingulate cortex 5-HTergic neural circuit modulates
6	consolation and sociability. *eLife* 10:e67638.
7	[doi:10.7554/elife.67638](https://doi.org/10.7554/elife.67638). The claims file
8	(`claims/li-2021.yaml`) was written from the version of record in Europe PMC (PMC8213405), with the
9	legends of every figure supplement; this attempt read the same text.
10	
11	**Dataset.** Dryad [doi:10.5061/dryad.8931zcrq7](https://doi.org/10.5061/dryad.8931zcrq7), version id
12	124618 (published 2021-06-13). The paper cites the dataset by its DOI, which resolves to the latest
13	version, and names no version. Dryad lists one published version for this dataset, 124618, so it is
14	both the newest and the only one; it is pinned here. Dryad's files need a token to download, so the
15	files of this version were staged before the run and checked against the SHA-256 digests in Dryad's
16	file list (docs/archives/dryad.md); the notebook reads them in place, and below compares each file's digest with Dryad's public file list.
17	
18	**What the dataset holds.** The paper's source data: 16 Excel workbooks, one per figure or figure
19	supplement, with one value per animal (behaviour time as a percentage, frequencies, social
20	preference ratios, open-field centre time and distance, and the mean dF/F before and after a
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt",
 "offset": 697,
 "limit": 320
}
```

```
697	===== CELL 5 [markdown] tags=[]
698	Checks of the description against the values:
699	
700	- **Counts.** The animals per group match the paper's n in every panel: 8 per group in Figures 1
701	  and 2, with 7 in the groups the Methods say lost an animal for immobility (1I ChR2, 1L male
702	  mCherry, 2H male groups); Figure 3 male Dio 8, Gq 7, Gi 7 and female Dio 7, Gq 8, Gi 8 (Figure 3
703	  legend); 6 GCaMP6 or 5-HT sensor and 5 GFP voles per sex (Figures 4 and 5); 5 per group for
704	  metergoline and vehicle (the legend says N = 6, its F(1, 8) fits 5); Figure 6, 5 males and 6
705	  females per group for 8-OH-DPAT and 6 per group for MDL 100907. The 24 h test of Figure 2
706	  supplement 2 has 7 males (no animal 7), which fits the printed t(6).
707	- **Ranges.** Behaviour percentages lie between 0 and 13.5 (of a 10 min test), preference ratios
708	  between -0.13 and 0.66 (the formula bounds them to -1 to 1), centre time between 1.5 and 41
709	  percent, and distances between 270 and 6847 (no unit is given anywhere in the dataset; the open
710	  field is 50 cm wide, so these are likely cm over 5 min). The 24 h frequencies are counts from 0
711	  to 9.
712	- **Photometry.** The values are per animal, the mean dF/F before and after the event, already
713	  averaged over bouts (the claims file's reading W3). The "before" values lie within 0.554 of
714	  zero and are much smaller than the "after" values at the onset of social behaviours,
715	  consistent with a pre window close to the F0 baseline; the dataset does not say which windows
716	  were used.
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt; grep -n "^--- " $F | head -60
```

```
1017:--- Figure 1K: sheet as read
1029:--- Figure 1K: parsed (block 0)
1043:--- Figure 1L: sheet as read
1055:--- Figure 1L: parsed (block 0)
1069:--- Figure 2H: sheet as read
1081:--- Figure 2H: parsed (block 0)
1095:--- Figure_1_Supplemental_4E: sheet as read
1107:--- Figure_1_Supplemental_4E: parsed (block 0)
1121:--- Figure_1_Supplemental_4F: sheet as read
1133:--- Figure_1_Supplemental_4F: parsed (block 0)
1147:--- Figure 2_Supple_2E: sheet as read
1169:--- Figure 2_Supple_2E: parsed (block 1)
1183:--- Figure 2_Supple_2F: sheet as read
1205:--- Figure 2_Supple_2F: parsed (block 1)
1219:--- Figure 2D: sheet as read
1231:--- Figure 2D: parsed (in row order)
1236:--- Figure 2_figure supplement_2: sheet as read
1270:--- Figure 2 supplement 2: parsed
1302:--- Figure 3G: sheet as read
1337:--- Figure 3G: parsed
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt",
 "offset": 1017,
 "limit": 300
}
```

```
1017	--- Figure 1K: sheet as read
1018	                                   1      2      3                                    5      6      7                                     9      10     11                                     13     14     15
1019	0  Male_Dio_Central Area Time Percent                Male_ChR2_Central Area Time Percent                Female_Dio_Central Area Time_Percent                Female_ChR2_Central Area Time_Percent              
1020	1                             Animals    OFF     ON                              Animals    OFF     ON                               Animals    OFF     ON                                Animals    OFF     ON
1021	2                                  1#  13.28  10.23                                   1#  12.75  10.49                                    1#  11.59  12.18                                     1#   18.2  15.21
1022	3                                  2#   19.5   13.3                                   2#  11.93   7.15                                    2#  18.81  16.62                                     2#   22.8  19.23
1023	4                                  3#   6.74  17.66                                   3#  19.53   8.42                                    3#   7.47  15.35                                     3#  27.85  24.85
1024	5                                  4#  14.34  18.19                                   4#  14.37  12.39                                    4#  14.08  17.13                                     4#  19.15  13.75
1025	6                                  5#  11.05   9.11                                   5#  12.65  14.26                                    5#  17.06  23.08                                     5#   6.09   7.78
1026	7                                  6#  21.44  27.99                                   6#  21.55  17.26                                    6#  12.02  13.11                                     6#  27.73  25.52
1027	8                                  7#  19.57
[... 289 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt",
 "offset": 1683,
 "limit": 420
}
```

```
1683	--- Figure_E2-I2: sheet as read
1684	               0       1         2         4     7         8         10
1685	0            Allo  Female                      Male                    
1686	1                             After    Before           After    Before
1687	2                       1  3.339881  0.002453     1  3.442337  0.009136
1688	3                       2  2.392017  0.009117     2  1.598475  0.075867
1689	4                       3  1.835846    0.0257     3  1.289006  0.001108
1690	5                       4  1.507883  0.020693     4  2.482355  0.003063
1691	6                       5  2.735194  0.037512     5  3.044943  0.002095
1692	7                       6  3.662225  0.001947     6  4.042428  0.005997
1693	11       Sniffing  Female                      Male                    
1694	12                            After    Before           After    Before
1695	13                      1  1.405662  0.025851     1  1.545409  0.074261
1696	14                      2  1.250379  0.233124     2  0.720356  0.061601
1697	15                      3    0.4858  0.512769     3  0.948103  0.033474
1698	16                      4  0.667313  0.070008     4  1.201581  0.134688
1699	17                      5  1.815827  0.010743     5  0.391538  0.423282
1700	18                      6  1.917365  0.060993     6  0.825138  0.078331
1701	23     Approching  Female                      Male                    
1702	24                            After    Before           After    Before
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt",
 "offset": 2102,
 "limit": 560
}
```

```
2102	st = L.offon_sets(B1s4["Figure_1_Supplemental_4E"])[0]
2103	for sex, (c, o) in [("Male", (st[0], st[1])), ("Female", (st[2], st[3]))]:
2104	    a, _ = rm(c, o, f"distance, {sex}")
2105	    ps += [("distance interaction " + sex, a["p_interaction"]), ("distance light " + sex, a["p_within"])]
2106	sig = [k for k, p in ps if p < 0.05]
2107	print("tests with p < 0.05:", sig)
2108	verdict("figs1-4-chr2-dr-control-behaviours", "reproduced" if not sig else "not_reproduced")
2109	--OUT--
2110	  chasing, Male: t(14) = -0.224, p = 0.826 (two-sided); means 4.948 (n 8) and 5.110 (n 8)
2111	  selfgrooming, Male: t(14) = 0.114, p = 0.911 (two-sided); means 5.112 (n 8) and 4.999 (n 8)
2112	  chasing, Female: t(14) = -0.277, p = 0.786 (two-sided); means 5.387 (n 8) and 5.587 (n 8)
2113	  selfgrooming, Female: t(14) = 1.092, p = 0.293 (two-sided); means 5.470 (n 8) and 4.475 (n 8)
2114	
2115	--OUT--
2116	  distance, Male: n control 8, opsin 8; group F(1, 14) = 0.024, p = 0.878; light F(1, 14) = 0.359, p = 0.558; group x light F(1, 14) = 2.266, p = 0.154
2117	     control off 2520.2250 on 2701.2675; Tukey p = 0.917 (unpooled 0.952, paired uncorrected 0.62)
2118	     opsin   off 2861.7600 on 2441.1263; Tukey p = 0.47 (unpooled 0.224, paired uncorrected 0.0676)
2119	  distance, Female: n control 8, opsin 8; group F(1, 14) = 1.828, p = 0.198; light F(1, 14) = 0.156, p = 0.699; group x light F(1, 14) = 0.000, p = 0.99
2120	     control off 2935.5938 on 3027.2587; Tukey p = 0.991 (unpooled 0.993, paired uncorrected 0.799)
2121	     opsin   off 2402.8812 on 2488.5650; Tukey p = 0.993 (unpooled 0.99, paired uncorrected 0.774)
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt",
 "offset": 2660,
 "limit": 940
}
```

```
File content (38356 tokens) exceeds maximum allowed tokens (25000). Use offset and limit parameters to read specific portions of the file, or search for specific content instead of reading the whole file.
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt",
 "offset": 2660,
 "limit": 370
}
```

```
2660	## Figures 4 and 5: photometry
2661	
2662	Procedure FP. The dataset holds, per animal, the mean dF/F before and after the event, averaged
2663	over bouts (reading W3), so the window readings W1 and W2 and the baseline readings B1 and B2 do
2664	not arise: the windows and baseline are whatever the authors used, which the dataset does not
2665	state. Paired t-test of before against after per sex; t = before minus after, so an increase gives
2666	a negative t, as the paper prints.
2667	===== CELL 91 [code] tags=[]
2668	def fp(blocks, beh, sex, alt="two-sided", label=None):
2669	    d = blocks[(beh, sex)]
2670	    return paired(d.before, d.after, label or f"{beh}, {sex} (n {len(d)})", alt)
2671	
2672	
2673	P4, P4g, P4e = L.photometry(B4["Figure_E2-I2"]), L.photometry(B4["Figure_E4-I4"]), L.photometry(B4s2["Fiugure 4_Suppl 2"])
2674	P5, P5g, P5e = L.photometry(B5["Figure 5_E2-I2"]), L.photometry(B5["Figure 5_E4-I4"]), L.photometry(B5s1["Figure 5 figure supplement 1"])
2675	P5m = L.photometry(B5s2["Figure 5 figure supplement 2"])
2676	print("blocks:", sorted({k[0] for k in P4}), sorted({k[0] for k in P5m}))
2677	
2678	
2679	def onset_claim(cid, blocks, beh, exp):
[... 350 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt",
 "offset": 3030,
 "limit": 330
}
```

```
3030	===== CELL 133 [markdown] tags=[]
3031	The cell below compares every F value printed in the legends of Figure 6 and its supplement 2 with the two design readings. It shows which design the paper's F values come from (used for the claims of absence below), and the panels whose deposited values do not give the printed statistics.
3032	
3033	===== CELL 134 [code] tags=['finding-fig6-printed-mismatch']
3034	# The F values printed in the legends of Figure 6C to 6H and Figure 6 supplement 2 (treatment 1 = saline or CNO,
3035	# treatment 2 = vehicle or drug, then the interaction), against the between-subjects ANOVA (A1) and the within-animal
3036	# ANOVA with saline and CNO rows paired (A2) on the deposited values.
3037	printed = {("6C", "Male"): (8.230, 4.926, 4.680), ("6C", "Female"): (5.632, 2.746, 4.320),
3038	           ("6D", "Male"): (12.622, 4.993, 12.622), ("6D", "Female"): (10.820, 3.075, 5.437),
3039	           ("6E", "Male"): (2.063, 0.759, 0.003), ("6E", "Female"): (0.144, 0.324, 0.227),
3040	           ("6F", "Male"): (37.118, 3.094, 2.697), ("6F", "Female"): (36.168, 0.860, 1.554),
3041	           ("6G", "Male"): (26.890, 0.124, 0.316), ("6G", "Female"): (13.991, 0.620, 0.071),
3042	           ("6H", "Male"): (3.702, 0.415, 0.270), ("6H", "Female"): (1.506, 0.274, 1.305),
3043	           ("S6-2A", "Male"): (1.266, 0.009, 0.126), ("S6-2A", "Female"): (1.292, 0.184, 0.165),
3044	           ("S6-2B", "Male"): (0.964, 0.037, 0.329), ("S6-2B", "Female"): (0.121, 0.017, 0.238),
3045	           ("S6-2C", "Male"): (0.272, 0.758, 0.017), ("S6-2C", "Female"): (0.026, 1.861, 1.904),
3046	           ("S6-2D", "Male"): (0.794, 3.562, 0.075), ("S6-2D", "Female"): (6.695e-4, 0.453, 0.089)}
3047	sheets6 = {"6C": (B6["Figure 6C"], "8-OH-DPAT"), "6D": (B6["Figure 6D"], "8-OH-DPAT"), "6E": (B6["Figure 6E"], "8-OH-DPAT"),
3048	           "6F": (B6["Figure 6F"], "MDL 100907"), "6G": (B6["Figure 6G"], "MDL 100907"), "6H": (B6["Figure 6H"], "MDL 100907"),
3049	           "S6-
[... 310 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/badb1354-d3e6-4d9f-ad8d-5d1204b2cea8/tool-results/bu9qmc5vr.txt",
 "offset": 3359,
 "limit": 240
}
```

```
3359	
3360	===== CELL 146 [markdown] tags=[]
3361	**Result: reproduced.** Under the paper's test (A1, which reproduces 52 of the 60 F values printed for Figure 6 and its supplement 2, against 2 for A2; cell `finding-fig6-printed-mismatch`) none of the 36 effects reaches p < 0.05 (the smallest is the MDL 100907 male centre-time treatment effect, F(1, 20) = 3.702, p = 0.0687, as printed). Under the within-animal variant (A2) that one effect gives p = 0.0443. The outcome rests on taking A1 as the paper's test. The Figure 6 supplement 2B female distance values do not give the printed F values (0.272, 0.007 and 0.059 against 0.121, 0.017 and 0.238); none is near significance either way.
3362	
3363	===== CELL 147 [markdown] tags=[]
3364	## Tested claims that rest on anomalous values
3365	
3366	The integrity cells above (tags `finding-...`) show deposited values that cannot be independent measurements of the animals they are filed under. The statistics on them still match the printed ones, so a claim tested on such a panel can meet its criterion; its outcome then says that the deposit gives the paper's numbers, not that independent data support the claim. The cell below names, for each tested claim, the panels it uses that hold such values, as the integrity cells found them.
3367	
3368	===== CELL 148 [code] tags=['integrity-by-claim']
3369	anom = {}   # panel -> what the integrity cells found there, and the cell
3370	ft = L.offon_sets(B2["Figure 2H"])[0]
3371	if int((np.asarray(ft[2]["off"]) == np.asarray(ft[3]["off"])).sum()):
3372	    anom["2H"] = "female mCherry and eNpHR3.0 columns share values (finding-fig2h-female-groups-shared)"
3373	ff = L.offon_sets(B2s1["Figure 2_Supple_2F"])[1]
3374	if int((np.asarray(ff[2]["off"]) == np.asarray(ff[3]["off"])).sum()):
3375	    anom["S2-1F"] = "female mCherry and eNpHR3.0 distances share values (finding-fig2h-female-groups-shared)"
3376	s22m = L.day_after(B2s2["Figure 2_figure supplement_2"])
3377	s22m = s22m[(s22m.sex == "Male")
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -o ".\{300\}0\.97[17].\{200\}" 10.7554-elife.67638.txt | head; echo ===; grep -o ".\{200\}0\.788.\{100\}" 10.7554-elife.67638.txt
```

```
nt: F (1, 20) = 4.570, p = 0.045, BF (incl) = 1.120; group: F (2, 20) = 2.884, p = 0.079, BF (incl) = 0.816; treatment × group: F (1, 20) = 10.778, p< 0.001, BF (incl) = 154.421. Post-hoc comparisons (Tukey): Gi_Saline vs Gi_CNO, p < 0.001; Gq_Saline vs Gq_CNO, p = 0.996; Dio_Saline vs Dio_CNO, p = 0.977. ( H ) Quantification of social preference ratio in the three-chamber test (two-way repeated measures ANOVA along with two-way Bayesian repeated measures ANOVA; male: treatment: F (1, 19) = 4.707, p 
nt: F (1, 20) = 4.570, p = 0.045, BF (incl) = 1.120; group: F (2, 20) = 2.884, p = 0.079, BF (incl) = 0.816; treatment × group: F (1, 20) = 10.778, p< 0.001, BF (incl) = 154.421. Post-hoc comparisons (Tukey): Gi_Saline vs Gi_CNO, p < 0.001; Gq_Saline vs Gq_CNO, p = 0.996; Dio_Saline vs Dio_CNO, p = 0.977. ( H ) Quantification of social preference ratio in the three-chamber test (two-way repeated measures ANOVA along with two-way Bayesian repeated measures ANOVA; male: treatment: F (1, 19) = 4.707, p 
===
= 0.040, BF (incl) = 0.987; treatment 1 × treatment 2: F (1,16) = 12.622, p = 0.003, BF (incl) = 10.906; post-hoc comparisons: Veh + Saline vs Veh + CNO, p < 0.001; Veh + Saline vs 8-OH-DPAT+CNO, p = 0.788; female: treatment 1: F (1, 20) = 10.820, p = 0.004, BF (incl) =6.321; treatment 2: F (1, 20) = 3.0
= 0.040, BF (incl) = 0.987; treatment 1 × treatment 2: F (1,16) = 12.622, p = 0.003, BF (incl) = 10.906; post-hoc comparisons: Veh + Saline vs Veh + CNO, p < 0.001; Veh + Saline vs 8-OH-DPAT+CNO, p = 0.788; female: treatment 1: F (1, 20) = 10.820, p = 0.004, BF (incl) =6.321; treatment 2: F (1, 20) = 3.0
 ) Male: N = 6 in each group. Treatment 1: F (1,20) = 0.794, p = 0.384, BF (incl) =0.502; treatment 2: F (1,20) = 3.562, p = 0.074, BF (incl) = 1.404; treatment 1 × treatment 2: F (1,20) = 0.075, p = 0.788, BF (incl) =0.477. Female: N = 6 in each group. Treatment 1: F (1,20) = 6.695e−4, p = 0.980, BF (in
 ) Male: N = 6 in each group. Treatment 1: F (1,20) = 0.794, p = 0
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -o "Post-hoc comparisons (Tukey)[^()]\{0,200\}" 10.7554-elife.67638.txt | sort -u | head -30; grep -o "post-hoc comparisons[^()]\{0,200\}" 10.7554-elife.67638.txt | sort -u | head -30
```

```
Post-hoc comparisons (Tukey): Gi_Saline vs Gi_CNO, p < 0.001; Gq_Saline vs Gq_CNO, p = 0.996; Dio_Saline vs Dio_CNO, p = 0.977. 
post-hoc comparisons 
post-hoc comparisons: Veh + Saline vs Veh + CNO, p < 0.001; Veh + Saline vs 8-OH-DPAT+CNO, p = 0.788; female: treatment 1: F 
post-hoc comparisons: Veh + Saline vs Veh + CNO, p < 0.001; Veh + Saline vs MDL 100907 + CNO, p < 0.001
post-hoc comparisons: Veh + Saline vs Veh + CNO, p < 0.001; Veh + Saline vs MDL 100907 + CNO, p < 0.001; female: treatment 1: F 
post-hoc comparisons: Veh + Saline vs Veh + CNO, p = 0.003; Veh + Saline vs MDL 100907 + CNO, p = 0.004; female: treatment 1: F 
post-hoc comparisons: Veh + Saline vs Veh + CNO, p = 0.004; Veh + Saline vs 8-OH-DPAT + CNO, p = 0.702
post-hoc comparisons: Veh + Saline vs Veh + CNO, p = 0.013; Veh + Saline vs 8-OH-DPAT+CNO, p = 0.967; female: treatment 1: F 
post-hoc comparisons: Veh + Saline vs Veh + CNO, p = 0.024; Veh + Saline vs 8-OH-DPAT+CNO, p = 0.957
post-hoc comparisons: Veh + Saline vs Veh + CNO, p = 0.047; Veh + Saline vs MDL 100907 + CNO, p = 0.191
post-hoc comparisons: Veh-after vs Veh-before/Met-before/Met-after, all p < 0.001; Veh-before vs Met-before vs Met-after, all p>0.05
```

**Agent calls Bash**

```bash
cd paper; grep -o ".\{0,120\}_Saline vs [A-Za-z]*_CNO[^()]\{0,120\}" 10.7554-elife.67638.txt | sort -u; grep -o ".\{0,200\}0\.785.\{0,50\}" 10.7554-elife.67638.txt | head -3
```

```
BF (incl) = 0.365; treatment × group: F (1, 19) = 2.990, p = 0.074, BF (incl) = 2.562; post-hoc comparisons (Tukey): Gi_Saline vs Gi_CNO, p = 0.046; Gq_Saline vs Gq_CNO, p = 1; Dio_Saline vs Dio_CNO, p = 1; female: treatment: F 
 BF (incl) = 0.384; treatment × group: F (1, 19) = 0.164, p = 0.850, BF (incl) = 0.300; post-hoc comparisons (Tukey): Gi_Saline vs Gi_CNO, p = 0.963; Gq_Saline vs Gq_CNO, p = 0.605; Dio_Saline vs Dio_CNO, p = 0.838; female: treatment: F 
 BF (incl) = 2.335; treatment × group: F (1, 20) = 2.242, p = 0.132, BF (incl) = 1.146; post-hoc comparisons (Tukey): Gi_Saline vs Gi_CNO, p = 0.959; Gq_Saline vs Gq_CNO, p = 0.726; Dio_Saline vs Dio_CNO, p = 0.711
 BF (incl) = 7.968; treatment × group: F (1, 19) = 2.765, p = 0.088, BF (incl) = 2.286; post-hoc comparisons (Tukey): Gi_Saline vs Gi_CNO, p = 0.122; Gq_Saline vs Gq_CNO, p = 0.998; Dio_Saline vs Dio_CNO, p = 1; female: treatment: F 
BF (incl) = 0.272; treatment × group: F (1, 20) = 8.923, p = 0.002, BF (incl) = 42.856; post-hoc comparisons (Tukey): Gi_Saline vs Gi_CNO, p < 0.001; Gq_Saline vs Gq_CNO, p = 0.307; Dio_Saline vs Dio_CNO, p = 0.892
BF (incl) = 0.777; treatment ×group: F (1, 19) = 8.433, p = 0.002, BF (incl) = 215.751; post-hoc comparisons (Tukey): Gi_Saline vs Gi_CNO, p = 0.002; Gq_Saline vs Gq_CNO, p = 1; Dio_Saline vs Dio_CNO, p = 0.991
BF (incl) = 15.063; treatment × group: F (1, 20) = 2.564, p = 0.102, BF (incl) = 1.396; post-hoc comparisons (Tukey): Gi_Saline vs Gi_CNO, p = 0.300; Gq_Saline vs Gq_CNO, p = 1; Dio_Saline vs Dio_CNO, p = 0.902
F (incl) = 0.816; treatment × group: F (1, 20) = 10.778, p< 0.001, BF (incl) = 154.421. Post-hoc comparisons (Tukey): Gi_Saline vs Gi_CNO, p < 0.001; Gq_Saline vs Gq_CNO, p = 0.996; Dio_Saline vs Dio_CNO, p = 0.977. 
dent samples t -test and Bayesian independent samples t -test; male: t (14) = 0.340, p = 0.739, BF +0 = 0.445 with median posterior δ = 0.104, 95% CI = [−0.673 to 0.930]; female: t (14) = −0.279, p = 0.785, BF +0 = 0.439 with medi
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "reading" li-2021.yaml | head -60
```

```
57:# with the readings it allows.
68:# Readings: (G1) eNpHR3.0 against mCherry control, which the panel titles and Methods support;
75:# paper does not say how one off and one on value are formed. Readings: (E1) times summed over
78:# those are used and the readings do not arise. Open field off and on are separate sessions
94:# Readings: (A1) a between-subjects two-way ANOVA, as the df state; (A2) a mixed ANOVA with
101:# duration of a behavior bout". Readings: (W1) 2 s before and 8 s after the event; (W2) pre and
106:# window lies is not given. Readings: (B1) the 10 s before each bout's pre phase; (B2) one 10 s
111:# (t(5) = 1.611, p = 0.084); readings (T1) one-tailed, which the numbers support, and (T2)
151:    Reproduced when, under one reading, both rates exceed their bounds in both sexes; partially
161:    2; Optogenetic studies). The paper defines no measure of a response, so the reading used here,
211:  criterion: Procedure IT per sex under readings G1 (against mCherry) and G2 (against ChR2).
212:    Reproduced when, under one reading, eNpHR3.0 animals allogroom less with p < 0.05 in both sexes
232:    readings. Reproduced when neither the light effect nor the group by light interaction reaches
274:  criterion: Procedure RM per sex under readings E1 to E3. Reproduced when, under one reading, in
378:  criterion: Procedure IT per sex, against mCherry control (reading G1) and against ChR2 (G2),
568:  criterion: Procedure IT per sex, eNpHR3.0 against mCherry control (reading G1; the legend's
569:    "CHR2 vs CTR" is read as G2 against ChR2 as a variant). Reproduced when, under one reading,
671:  criterion: Procedure RM per sex under readings E1 to E3. Reproduced when, under one reading, the
706:  criterion: Procedure RM per sex under readings E1 to E3. Reproduced when, under one reading, in
813:  criterion: Bounds, judged as bounds, per sex, under readings C1 (cells pooled across the 3
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1360,1380p li-2021.yaml; sed -n 1395,1440p li-2021.yaml; sed -n 1600,1618p li-2021.yaml
```

```
value: 4.912
    tolerance: 0.491
  - quantity: t, sniffing, females
    value: 2.151
    tolerance: 0.215
  criterion: Procedure FP aligned to the end of each bout, paired t-test per sex, under window
    readings W1 to W3, baseline readings B1 and B2, and tail readings T1 (one-tailed, which the printed numbers fit) and T2
    (two-tailed, as the legend states; under T2 the printed female sniffing value would be
    p = 0.084). Reproduced when, under one reading, all six tests show a fall with p < 0.05 and the
    t values are within tolerance; partially reproduced when the falls are significant for
    allogrooming and approaching but not for sniffing in one sex, or a t is outside tolerance.
- id: figs5-2-metergoline-blocks-sensor
  statement: Metergoline, a 5-HT receptor antagonist, abolishes the 5-HT sensor increase during
    allogrooming in both sexes; vehicle-treated voles show the increase.
  source: Results, ACC 5-HT release increased, paragraph 3; Figure 5 figure supplement 2
  quote: We found that treating voles with Met completely blocked the fluorescence changes of the
    5-HT sensor during allogrooming
  statistics:
  - about: males, time by group interaction
    test: two-way repeated measures ANOVA
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -o ".\{80\}7\.550.\{80\}" *.txt | head -2; grep -o ".\{80\}19\.792.\{40\}" *.txt | head -1; grep -o ".\{100\}0\.086,.\{40\}" *.txt | head -2
```

```
viors in the consolation test. ( A ) Time spent in allogrooming (male: t (6) = −19.792, p < 0.001, BF +0 = 21609.467; female:
```

**Agent calls Bash**

```bash
cd paper; grep -o "( C ) Time spent in chasing.\{0,200\}" *.txt | head -3; grep -o ".\{60\}= 0\.086.\{40\}" *.txt | head -3
```

```
( C ) Time spent in chasing (male: t (7) = −6.063, p < 0.001, BF +0 = 435.381; female: t (14) = −7.548, p < 0.001, BF +0 = 4796.167). ( D ) Chasing frequency (male: t (7) = −7.105, p < 0.001, BF +0 = 4796.167; female: t (14) = 
( C ) Time spent in chasing (male: t (7) = −6.063, p < 0.001, BF +0 = 435.381; female: t (14) = −7.548, p < 0.001, BF +0 = 4796.167). ( D ) Chasing frequency (male: t (7) = −7.105, p < 0.001, BF +0 = 4796.167; female: t (14) = 
( C ) Time spent in chasing (male: t (7) = −6.063, p < 0.001, BF +0 = 435.381; female: t (14) = −7.548, p < 0.001, BF +0 = 4796.167). ( D ) Chasing frequency (male: t (7) = −7.105, p < 0.001, BF +0 = 4796.167; female: t (14) = 
erry_Off vs mCherry_On, p = 0.532; eNPHR_Off vs eNPHR_On, p = 0.086; female: group: F (1, 14) = 0.276, p = 
erry_Off vs mCherry_On, p = 0.532; eNPHR_Off vs eNPHR_On, p = 0.086; female: group: F (1, 14) = 0.276, p =
```

**Agent**

# Verifier report, round 2: Li et al. 2021 (eLife 10:e67638), Dryad 8931zcrq7 v124618

The claims file has 47 claims. The attempt record gives 37 reproduced, 2 partially reproduced, 1 not reproduced and 7 blocked (data_missing). Cell 151 agrees.

## 1. Outcomes and assumptions

I agree with all 47 stated outcomes. Each one matches the printed outputs of its claim cell (cells 20 to 145) and the criterion in the claims file.

Four outcomes carry `assumed: true`. Each assumption is stated, and each is reasonable:
- **fig2e and fig3h.** Both rest on the pooled-covariance Tukey test. That form gives the printed post hoc p values 0.033/0.975 (cell 65) and 0.046/0.307 (cell 82). The unpooled alternatives (0.162 and 0.183) are stated.
- **figs5-2.** Calling this outcome partial is the author's own rule, and the record says so as a deviation. On substance I reach the same outcome (cell 129).
- **fig6eh.** This outcome is judged under reading A1. A1 reproduces 52 of 60 printed F values and A2 reproduces 2 (cell 134). The A2 result (p = 0.0443) is stated.

No other outcome needs the flag:
- figs5-1 (T1), fig1h (G1) and the photometry claims (W3) pass under the criterion's "under one reading".
- fig6fg is now judged under both A1 and A2 (cell 142).
- The other Tukey-based outcomes hold under the unpooled variant too (cells 29, 35, 62, 68, 79, 85, 88).

## 2. Conclusions, Summary, README and notes against the outputs

Most sentences are supported. These are not, or only in part:

- **Summary, cell 150:** "In Figure 3, five values (four with 5 or more significant digits) are each held by two different animals." Cell 11 lists 8 shared values. Three of them are in Figure 3 supplement 2C (1674.03, 1858.72, 3120.83), and the figs3-2 note relies on those three. Finding 5's statement also leaves out supplement 2C.
- **README:** "the male 24 h values of Figure 2 supplement 2 are another group's values". Cell 9 shows this only for allogrooming time. Cell 13 lists the frequency and chasing columns, and they are not shown to be copies.
- **README and Summary, cell 150:** "the male values of 6C and 6D … do not give the printed F values". In cell 134 the 6C male treatment 2 F matches (4.9265 against 4.926). The two 6C male mismatches are about 2% (8.398 against 8.230, 4.789 against 4.680). Finding 12 itself states this precisely.
- **Cell 80, and the record notes for fig3g:** "Dio (p = 0.991 and 0.971) … the printed values". The Figure 3G legend prints female Dio_Saline vs Dio_CNO p = 0.977. The Tukey deviation text also lists 0.977 among the printed p values that are reproduced. The outcome is unaffected.
- **Cell 137:** "Three interaction F values match (4.789, 4.319, 5.437 against 4.680, 4.320, 5.437)". 4.789 is within tolerance but is not the printed value, and cell 134 marks it as not reproduced.
- **Cell 48 and the figs1-5 notes:** −7.550 is called "the printed t". The legend prints −7.548. This is trivial.

The record states my round-1 reasons in my own words. Where it adds text to a reason, that text comes from my numbered problems (1, 3, 4, 5).

## 3. Round-1 points

**Resolved:**
- **Problem 1:** the `integrity-by-claim` cell (148) flags 15 of 40 claims, and each conclusion and note now says what reproduced means on those panels.
- **Problems 2 and 3:** cell 134, finding 12, and the question for the claims file.
- **Problem 4:** fig6fg is now judged under both readings; fig6eh is marked assumed, with the 52/60 reason.
- **Problem 5:** stated as a deviation and marked assumed.
- **Problem 7:** cell 10 now uses a kernel-density chance level (0.11 against 88 distance pairs; 14 to 15 against 73 centre-time pairs).
- **Parsing:** cell 13 lists each anomalous panel as read and as parsed. I checked the parsed values against the sheet listings and they agree.
- **Digests:** cell 3 shows 17 of 17 match Dryad's list.

**Unchanged and uncheckable:** the photometry windows and baseline.

**Remaining point that bears on a conclusion: fig2g.** The rule in cell 148 flags open-field panels only for repeated (OFF, ON) pairs, so Figure 2G is not flagged. Cell 6 shows that 2G equals the first block of Figure 2 supplement 1E. Cell 13 prints that block, and it holds 5 single values shared between different animals within the panel:

| Value | Animals |
|---|---|
| 27.76 | male mCherry 8 off, female ChR2 5 on |
| 19.5 | male mCherry 8 on, female ChR2 6 off |
| 13.83 | male mCherry 4 off, female mCherry 8 off |
| 9.07 | male mCherry 7 off, female ChR2 4 on |
| 10.31 | male mCherry 4 on, male ChR2 2 off |

Scaling cell 10's chance rate (about 14 coincidences in 31,125 pairs) to 2G's 2,016 pairs gives roughly 1 expected. Several 2G values also recur in 1K and 2H. fig2g should carry the same caveat as fig1k, and the count of flagged claims should be 16.

**Minor:** finding 12 is rated `minor`, but it changes the fig6cd outcome. That fits `major` better.

## 4. Critical findings

None of the findings gives `versions` or `fixed_in`; the dataset has one version.

1. **finding-fig2h-female-groups-shared.** Shown in cell 8: 6/8 OFF and 4/8 ON centre times, and 5/8 and 5/8 distances, are identical. The differences 1, −10, 1000, 2000 and 3000 appear. Other differences that the statement does not list (4, −300, and non-integer ones) also appear. Critical is right: one group's values are filed under another group's label, and nothing in the files shows it.
2. **finding-fig2-s2-male-24h-is-female-control.** Shown in cell 9: 7 of 7 are equal in order. Critical is right: another group's data are filed under these subjects.
3. **finding-open-field-values-recur.** Shown in cell 10: 43 of 188 distinct distances repeat; 0.11 coinciding pairs are expected against 88 found; 73 centre-time pairs are found against 14 to 15 expected; 17 (OFF, ON) pairs are shared, 8 of them outside 2H and its supplement; the named examples check out. Critical is right.
4. **finding-photometry-derived-values.** Shown in cell 12:
   - female approaching after-onset values are the sniffing values plus 1, 0, 2 and 1;
   - before-onset values for animals 1 and 2 are the sniffing ones divided by 10 and 100;
   - three Figure 4 selfgrooming after-onset values equal Figure 5's, a fourth with its sign flipped;
   - three before-onset values are also equal;
   - Figure 5 approaching animals 5 and 6 differ from animals 1 and 2 by −1.0 and 0.4.

   Critical is right.
5. **finding-fig3-values-shared.** Shown in cell 11 for 3I, where the shared values have 6 to 9 significant digits. Critical is right for 3I. Two caveats:
   - The 3G part is weak evidence: 7.389 has 4 digits and sits in two adjacent animals of the same group, and 6.7041 has 5 digits.
   - The statement leaves out the three supplement 2C values that cell 11 also shows.

## End of run

25 turns, 3 minutes, $2.35 at API prices, result: success.
