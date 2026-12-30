# robinson-2025 · verifier-2 · run 52651052012

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -not -path './.claude/*' | xargs ls -la; cat round-1-report.md; for f in $(find . -name '*.y*ml' -o -name 'README*' -not -path './.claude/*'); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (192.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/fe2f353b-0e8a-4708-9542-bf4d6458bc69/tool-results/b50xfqacb.txt

Preview (first 2KB):
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 01:01 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 01:01 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 30 02:34 ./.env
-rw-r--r-- 1 runner runner        0 Dec 30 02:34 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 30 02:34 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 30 02:34 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 30 02:34 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 30 02:34 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 30 02:34 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 30 02:34 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 01:01 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 01:01 ./.github
-rw-r--r-- 1 runner runner        0 Dec 30 02:34 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 01:01 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 01:01 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 30 02:34 ./.npmrc
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  find . -type f -size +0 -not -path './.claude/*' | xargs ls -la; cat round-1-report.md
```

```
-rw-r--r-- 1 runner runner   12731 Dec 30 02:13 ./README.md
-rw-r--r-- 1 runner runner   38028 Dec 30 02:13 ./hemifield.py
-rw-r--r-- 1 runner runner 5610258 Dec 30 02:34 ./paper/10.1126-sciadv.adq0889.supp-sciadv.adq0889_sm.pdf
-rw-r--r-- 1 runner runner   69581 Dec 30 02:34 ./paper/10.1126-sciadv.adq0889.txt
-rw-r--r-- 1 runner runner 1556415 Dec 30 02:13 ./reproduce_robinson_2025.ipynb
-rw-r--r-- 1 runner runner   96470 Dec 30 02:13 ./robinson-2025-01.yaml
-rw-r--r-- 1 runner runner   72511 Dec 30 02:13 ./robinson-2025.yaml
-rw-r--r-- 1 runner runner   13281 Dec 30 02:13 ./round-1-report.md
## A. Outcomes

I count 49 claims in the claims file: 39 reproduced, 10 partially reproduced, 0 not reproduced and 0 blocked. "Draw 0" is the draw the notebook says decides. "Halves a/b" are the two split-half readings in M6. Where readings of equal standing disagree at draw 0, I give "partially_reproduced" unless I say otherwise.

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-single-left-hemisphere | reproduced | Cell 16: 53.48% at 78 ms against 51.81% at 99 ms, all within limits. All 5 draws agree. |
| fig2b-single-right-hemisphere | reproduced | Cell 18: 55.11% at 78 ms against 52.55% at 104 ms. The 104 ms onset sits exactly on the limit; draw 3 is partial. |
| table1-single-peak-times | reproduced | Cell 20: 212 against 244 ms, and 154 against 249 ms, all within limits. Draw 1 is partial. |
| fig2-fig3-ipsilateral-above-chance | reproduced | Cell 22: all four combinations have sustained BF>10 in every draw. |
| fig2c-single-right-stronger-contra | reproduced | Cell 24: runs of 22 and 29 ms. Both rules hold in all draws. |
| fig2c-single-right-stronger-ipsi | reproduced (fragile) | Cell 26: rule a fails. Rule b, which the criterion adopts, passes with 31 points at BF>3. Draw 2 has none. |
[... 102 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Robinson et al. (2025) from OpenNeuro ds005087
2	
3	Tests the findings of [Robinson et al. (2025)](https://doi.org/10.1126/sciadv.adq0889) on [OpenNeuro ds005087](https://openneuro.org/datasets/ds005087/versions/1.0.1), snapshot 1.0.1, EEG of 20 adults who saw objects and words in the left and right visual fields.
4	
5	45 of 49 claims are reproduced, 2 partially reproduced and 2 not reproduced.
6	
7	| Claim | Outcome | |
8	|---|---|---|
9	| With single peripheral stimuli, decoding over the left hemisphere is higher and starts earlier for contralateral (right visual field, RVF) than for ipsilateral (left visual field, LVF) stimuli. (`fig2a-single-left-hemisphere`) | Reproduced | Rests on an assumption |
10	| With single peripheral stimuli, decoding over the right hemisphere is higher and starts earlier for contralateral (LVF) than for ipsilateral (RVF) stimuli. (`fig2b-single-right-hemisphere`) | Reproduced | Changes with the random draw |
11	| With single peripheral stimuli, decoding of each hemifield's stimuli peaks earlier in the contralateral than in the ipsilateral hemisphere. (`table1-single-peak-times`) | Reproduced | Changes with the random draw |
12	| Each hemisphere also holds information about ipsilateral stimuli, decoded above chance both when a stimulus is shown alone and when two are shown at once. (`fig2-fig3-ipsilateral-above-chance`) | Reproduced |  |
13	| With single peripheral stimuli, contralateral stimuli are decoded better over the right hemisphere than over the left. (`fig2c-single-right-stronger-contra`) | Reproduced |  |
14	| With single peripheral stimuli, ipsilateral stimuli are decoded better over the right hemisphere than over the left. (`fig2c-single-right-stronger-ipsi`) | Reproduced | Rests on an assumption, changes with the random draw |
15	| The right hemisphere advantage is not driven by faces, as nonface objects analyzed alone are also decoded better over the right hemisphere. (`figs6-nonface-objects-right-stronger`) | Reproduc
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cut -c1-6000 robinson-2025-01.yaml | head -c 48000
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/fe2f353b-0e8a-4708-9542-bf4d6458bc69/tool-results/bsezwfxuu.txt

Preview (first 2KB):
schema_version: 3
id: robinson-2025-01
datasets:
- archive: openneuro
  id: ds005087
  version: 1.0.1
  doi: 10.18112/openneuro.ds005087.v1.0.1
  relation: primary
paper: doi:10.1126/sciadv.adq0889
date: 2026-12-29
entry: robinson-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +48001 robinson-2025-01.yaml
```

```
<persisted-output>
Output too large (47.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/fe2f353b-0e8a-4708-9542-bf4d6458bc69/tool-results/b8kulv0cn.txt

Preview (first 2KB):
me; the pooled Steiger test matches the printed values to two decimals.
  - The triplet data come from the paper's GitHub repository, as OSF 9us3y holds the stimuli and the preprint
    only (claims file, header).
- claim: fig8b-contra-reflects-behavior
  outcome: reproduced
  notebook: reproduce_robinson_2025.ipynb
  output: claim:fig8b-contra-reflects-behavior
  notes: Contralateral correlations are positive and sustained for both tasks, with longest runs of BF
    > 10 of 331 ms (image) and 239 ms (concept) from 88 ms, and peaks of 0.112 at 131 ms and 0.057 at
    136 ms. All 20 participants have positive mean correlations at 100 to 300 ms for both tasks. All draws,
    both readings of the halves and the RDMs of the 12-fold decoding agree.
  deviations:
  - Decoding starts from the authors' preprocessed continuous files in the dataset (derivatives/eeglab),
    as run_preprocessing.m does when they exist, with the CSD weights of the deposited montage (derivatives/CSD_montage.mat).
    The notebook compares three stretches of 40 s of each file with the raw recording, the interpolated
    channels with the 5 SD kurtosis rule, and the CSD epochs with the authors' own file (derivatives/cosmomvpa).
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/d.py <<'E'
import json
nb=json.load(open('reproduce_robinson_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback')
        if t: print('--- OUT', o['output_type'], o.get('name','')); print(''.join(t))
E
python3 -I $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; echo $TMPDIR
```

```
3048  54365 333526 /tmp/claude-1001/nb.txt
/tmp/claude-1001
```

**Agent calls Bash**

```bash
cd  head -c 48000 robinson-2025.yaml
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/fe2f353b-0e8a-4708-9542-bf4d6458bc69/tool-results/baio1i2l8.txt

Preview (first 2KB):
# Claims for Robinson, Grootswagers, Shatek, Behrmann & Carlson (2025), "Dynamics of visual object coding
# within and across the hemispheres: Objects in the periphery", Science Advances 11, eadq0889.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text with Methods, as served by PubMed Central (PMC11691691), and
# its supplement (PDF: Supplementary Text, Figs. S1 to S14, Table S1). The supplement is a PDF only, so
# claims that rest on it alone carry `inferred` and name the passage. The images of the main figures are
# not under paper/. Figures 2 to 6 and 8 were seen in the preprint PDF on the paper's OSF page (9us3y),
# which differs from the final paper in Figure 5D and has no Figure 8C, so the final 5D and 8C are known
# from their legends and the Results only.
#
# Code read: https://github.com/amandakrobinson/hemifield-eeg, commit
# bf4b5d6c71af2fc26306ce53baacc595896ba971 (2024-04-19), reached from the wiki of OSF 9us3y, which the data
# statement links. It holds the presentation script (runexperiment_hemiraptor.py), preprocessing, decoding,
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +48001 robinson-2025.yaml
```

```
0.001, p_relation: '<', n: 630 stimulus pairs}
  expected:
  - {quantity: Spearman r concept model and image task, value: 0.30, tolerance: 0.03}
  - {quantity: Spearman r concept model and concept task, value: 0.59, tolerance: 0.059}
  data: elsewhere
  where: OSF 9us3y, as the paper gives it; the triplet data are in the repository its wiki links, GitHub
    amandakrobinson/hemifield-eeg at commit bf4b5d6c71af2fc26306ce53baacc595896ba971, behavioural_experiments/
  criterion: Behavioral RDMs as in M7 (header). The concept model is 0 for pairs of the same category (four images and
    two words each) and 1 otherwise (Figure 7B; plot_Fig7_behaviour_peripheral.m). Spearman correlation
    over the 630 unique pairs. Reproduced when both values are within tolerance with p < 0.001.
- id: fig7-tasks-correlated
  statement: Dissimilarities from the image task and the concept task are correlated with each other (0.61).
  source: Results, Behavioral relevance of neural representations, paragraph 2; Table S1
  quote: The two behavioral RDMs were significantly correlated ( r = 0.61, P < 0.001
  criterion: Behavioral RDMs as in M7 (header), Spearman correlation over the 630 unique pairs. Reproduced when the
    value is within tolerance with p < 0.001.
  statistics:
  - {test: Spearman correlation, statistic: r = 0.61, p: 0.001, p_relation: '<', n: 630 stimulus pairs}
  expected: {quantity: Spearman r image task and concept task, value: 0.61, tolerance: 0.061}
  data: elsewhere
[... 279 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/fe2f353b-0e8a-4708-9542-bf4d6458bc69/tool-results/bsezwfxuu.txt"
}
```

```
1	schema_version: 3
2	id: robinson-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds005087
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds005087.v1.0.1
8	  relation: primary
9	paper: doi:10.1126/sciadv.adq0889
10	date: 2026-12-29
11	entry: robinson-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 639 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/fe2f353b-0e8a-4708-9542-bf4d6458bc69/tool-results/b8kulv0cn.txt"
}
```

```
1	me; the pooled Steiger test matches the printed values to two decimals.
2	  - The triplet data come from the paper's GitHub repository, as OSF 9us3y holds the stimuli and the preprint
3	    only (claims file, header).
4	- claim: fig8b-contra-reflects-behavior
5	  outcome: reproduced
6	  notebook: reproduce_robinson_2025.ipynb
7	  output: claim:fig8b-contra-reflects-behavior
8	  notes: Contralateral correlations are positive and sustained for both tasks, with longest runs of BF
9	    > 10 of 331 ms (image) and 239 ms (concept) from 88 ms, and peaks of 0.112 at 131 ms and 0.057 at
10	    136 ms. All 20 participants have positive mean correlations at 100 to 300 ms for both tasks. All draws,
11	    both readings of the halves and the RDMs of the 12-fold decoding agree.
12	  deviations:
13	  - Decoding starts from the authors' preprocessed continuous files in the dataset (derivatives/eeglab),
14	    as run_preprocessing.m does when they exist, with the CSD weights of the deposited montage (derivatives/CSD_montage.mat).
15	    The notebook compares three stretches of 40 s of each file with the raw recording, the interpolated
16	    channels with the 5 SD kurtosis rule, and the CSD epochs with the authors' own file (derivatives/cosmomvpa).
17	  - Split halves use a draw of 48 word repeats with the seed of fig5b-shared-representations (plus 1 for
18	    the second reading of the halves), shared by all claims on split halves.
19	  - The triplet data come from the paper's GitHub repository, as OSF 9us3y holds the stimuli and the preprint
20	    only (claims file, header).
[... 709 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/fe2f353b-0e8a-4708-9542-bf4d6458bc69/tool-results/baio1i2l8.txt"
}
```

```
1	# Claims for Robinson, Grootswagers, Shatek, Behrmann & Carlson (2025), "Dynamics of visual object coding
2	# within and across the hemispheres: Objects in the periphery", Science Advances 11, eadq0889.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, full text with Methods, as served by PubMed Central (PMC11691691), and
8	# its supplement (PDF: Supplementary Text, Figs. S1 to S14, Table S1). The supplement is a PDF only, so
9	# claims that rest on it alone carry `inferred` and name the passage. The images of the main figures are
10	# not under paper/. Figures 2 to 6 and 8 were seen in the preprint PDF on the paper's OSF page (9us3y),
11	# which differs from the final paper in Figure 5D and has no Figure 8C, so the final 5D and 8C are known
12	# from their legends and the Results only.
13	#
14	# Code read: https://github.com/amandakrobinson/hemifield-eeg, commit
15	# bf4b5d6c71af2fc26306ce53baacc595896ba971 (2024-04-19), reached from the wiki of OSF 9us3y, which the data
16	# statement links. It holds the presentation script (runexperiment_hemiraptor.py), preprocessing, decoding,
17	# split-half decoding, statistics, RSA and plotting code in MATLAB, the behavioral triplet data and derived
18	# results. The files under results/ come from the dataset and were NOT opened. The code predates the
19	# published revision. It has nothing for the delay analysis of the final Figure 5D, for the commonality
20	# analysis of Figure 8C, for the larger and frontal clusters of Figures S3 to S5, or for the comparison of
[... 582 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n '^##### \[' nb.txt | awk -F: 'NR%1==0' | tr '\n' ' '; split -C 60000 -d nb.txt nbp_; ls -la nbp_*
```

```
1:##### [0] markdown 74:##### [1] code 156:##### [2] markdown 160:##### [3] code 221:##### [4] code 313:##### [5] code 374:##### [6] markdown 378:##### [7] code 391:##### [8] code 401:##### [9] code 447:##### [10] markdown 451:##### [11] code 525:##### [12] code 553:##### [13] code 604:##### [14] markdown 606:##### [15] markdown 614:##### [16] code 630:##### [17] markdown 632:##### [18] markdown 640:##### [19] code 656:##### [20] markdown 658:##### [21] markdown 666:##### [22] code 691:##### [23] markdown 693:##### [24] markdown 701:##### [25] code 740:##### [26] markdown 742:##### [27] markdown 750:##### [28] code 764:##### [29] markdown 766:##### [30] markdown 774:##### [31] code 788:##### [32] markdown 790:##### [33] markdown 798:##### [34] code 818:##### [35] markdown 820:##### [36] markdown 828:##### [37] code 891:##### [38] markdown 893:##### [39] markdown 895:##### [40] markdown 903:##### [41] code 919:##### [42] markdown 921:##### [43] markdown 929:##### [44] code 945:##### [45] markdown 947:##### [46] markdown 955:##### [47] code 980:##### [48] markdown 982:##### [49] markdown 990:##### [50] code 1004:##### [51] markdown 1006:##### [52] markdown 1014:##### [53] code 1029:##### [54] markdown 1031:##### [55] markdown 1039:##### [56] code 1063:##### [57] markdown 1065:##### [58] markdown 1067:##### [59] code 1070:##### [60] markdown 1078:##### [61] code 1092:##### [62] markdown 1094:##### [63] markdown 1102:##### [64] code 1116:##### [65] markdown 1118:##### [66] markdown 1126:##### [67] code 1150:##### [68] markdown 1152:##### [69] markdown 1160:##### [70] code 1177:##### [71] markdown 1179:##### [72] markdown 1185:##### [73] code 1223:##### [74] markdown 1225:##### [75] markdown 1236:##### [76] code 1275:##### [77] code 1327:##### [78] markdown 1335:##### [79] code 1358:##### [80] markdown 1360:##### [81] markdown 1368:##### [82] code 1392:##### [83] markdown 1394:##### [84] markdown 1402:##### [85] code 1445:##### [86] markdown 1447:##### [87] markdown 1455
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nbp_00"
}
```

```
1	##### [0] markdown
2	# Reproducing Robinson et al. (2025) from OpenNeuro ds005087
3	
4	Paper. Robinson AK, Grootswagers T, Shatek SM, Behrmann M, Carlson TA (2025). Dynamics of visual object coding within and across the hemispheres: Objects in the periphery. Science Advances 11, eadq0889. [doi:10.1126/sciadv.adq0889](https://doi.org/10.1126/sciadv.adq0889). The claims were written from the version of record (PMC11691691) and its supplement.
5	
6	Dataset. [OpenNeuro ds005087](https://openneuro.org/datasets/ds005087/versions/1.0.1), snapshot 1.0.1, [doi:10.18112/openneuro.ds005087.v1.0.1](https://doi.org/10.18112/openneuro.ds005087.v1.0.1). The paper cites the dataset without a version. Snapshot 1.0.1 (2025-01-23) is the most recent one, and its change log gives only updated publication details over 1.0.0. The next cell prints the checksum of each file read.
7	
8	What is used. The raw recordings are 63 channels against Cz at 1000 Hz. The dataset also holds the authors' continuous data after interpolation, average reference and filtering (`derivatives/eeglab`), and the matrices of their current source density transform (`derivatives/CSD_montage.mat`). The authors' script starts from these files when they exist, and so does this notebook; it compares each with its raw recording, and the current source density epochs with the authors' own (`derivatives/cosmomvpa`). The triplet judgments of Figures 7 and 8 are not in the dataset and come from the paper's repository, [amandakrobinson/hemifield-eeg](https://github.com/amandakrobinson/hemifield-eeg) at commit `bf4b5d6`. Its derived EEG results were not opened.
9	
10	Random draws. The decodings are costly and shared by many claims, so most claims do not have a draw of their own. Each family of draws takes the seed of one claim, and the data check prints the seeds.
11	
12	| Draw | Seed of | Used by |
13	|---|---|---|
14	| Word trials, 12-fold decoding | `fig2a-single-left-hemisphere` | every claim of Figures 2 to 4, S6 to S9
[... 737 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nbp_01"
}
```

```
1	OUT["2c-c"], _ = test_effect(lambda A: A[:, 0, 0, 1] - A[:, 0, 1, 0], name="RH LVF minus LH RVF")
2	--- OUT stream stdout
3	RH LVF minus LH RVF, draw 0: BF>10 at 62 and BF>3 at 92 of 799 points in the stated direction, first BF>3 at 98 ms, runs of 10 or more with BF>10 [(109, 22), (224, 29)], longest 29; BF<1/3 at 586; largest mean difference 0.0233 at 214 ms, largest BF 358
4	RH LVF minus LH RVF, draw 1: BF>10 at 78 and BF>3 at 137 of 799 points in the stated direction, first BF>3 at 99 ms, runs of 10 or more with BF>10 [(107, 25), (223, 14), (241, 12), (274, 12)], longest 25; BF<1/3 at 576; largest mean difference 0.0240 at 214 ms, largest BF 775
5	RH LVF minus LH RVF, draw 2: BF>10 at 38 and BF>3 at 75 of 799 points in the stated direction, first BF>3 at 100 ms, runs of 10 or more with BF>10 [(225, 28)], longest 28; BF<1/3 at 592; largest mean difference 0.0210 at 227 ms, largest BF 248
6	RH LVF minus LH RVF, draw 3: BF>10 at 71 and BF>3 at 121 of 799 points in the stated direction, first BF>3 at 100 ms, runs of 10 or more with BF>10 [(102, 32), (223, 30)], longest 32; BF<1/3 at 533; largest mean difference 0.0249 at 214 ms, largest BF 597
7	RH LVF minus LH RVF, draw 4: BF>10 at 89 and BF>3 at 159 of 799 points in the stated direction, first BF>3 at 96 ms, runs of 10 or more with BF>10 [(110, 21), (221, 33)], longest 33; BF<1/3 at 468; largest mean difference 0.0239 at 215 ms, largest BF 1.65e+03
8	RH LVF minus LH RVF, even draw: BF>10 at 65 and BF>3 at 92 of 799 points in the stated direction, first BF>3 at 98 ms, runs of 10 or more with BF>10 [(101, 33), (224, 15), (241, 12)], longest 33; BF<1/3 at 596; largest mean difference 0.0224 at 213 ms, largest BF 581
9	RH LVF minus LH RVF, all 96 word repeats: BF>10 at 66 and BF>3 at 96 of 799 points in the stated direction, first BF>3 at 99 ms, runs of 10 or more with BF>10 [(102, 31), (224, 29)], longest 31; BF<1/3 at 561; largest mean difference 0.0222 at 214 ms, largest BF 372
10	participants with a positive mean
[... 529 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nbp_02"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nbp_03"
}
```

```
1	            m, bf = both[c].mean(0), np.stack([H.bayes(both[c][:, i], "outside") for i in range(900)])
2	            q["mean", c], q["rel", c] = m, (bf > 3) & (m > 0)
3	            for s in "ab": q["delay", "all", c, s] = H.delay_difference(both[c], s)
4	        for nm, sel in (("24 objects", OBJ), ("20 nonface", H.pairs_within(H.NONFACE))):
5	            x = H.hemisphere_rsa(D, d, r, sel)[0].mean(1)
6	            for c in range(2):
7	                for s in "ab": q["delay", nm, c, s] = H.delay_difference(x[c], s)
8	        RSA[r, d] = q
9	        del cross, both, x
10	    x = H.hemisphere_rsa(D, 0, r, words="halfall")[0].mean(1)      # variant, all 96 repeats of each word (code)
11	    q = {}
12	    for c in range(2):
13	        q["mean", c] = x[c].mean(0)
14	        q["rel", c] = (np.stack([H.bayes(x[c][:, i], "outside") for i in range(900)]) > 3) & (q["mean", c] > 0)
15	        for s in "ab": q["delay", "all", c, s] = H.delay_difference(x[c], s)
16	    x = H.hemisphere_rsa(D, 0, r, OBJ, words="halfall")[0].mean(1)
17	    for c in range(2):
18	        for s in "ab": q["delay", "24 objects", c, s] = H.delay_difference(x[c], s)
19	    RSA[r, "all 96"] = q
20	fig, ax = plt.subplots(1, 2, figsize=(11, 5))
[... 508 more lines not kept]
```

```
1	halves b draw 1 within ipsi above across: BF>10 at 1 and BF>3 at 6 of 799 points in the stated direction, first BF>3 at 57 ms, runs of 10 or more with BF>10 [], longest 1; BF<1/3 at 734; largest mean difference 0.0364 at 609 ms, largest BF 11.9
2	   below across: BF>10 at 0 and BF>3 at 8 of 799 points in the stated direction, first BF>3 at 77 ms, runs of 10 or more with BF>10 [], longest 0; BF<1/3 at 734; largest mean difference -0.0352 at 83 ms, largest BF 9.77
3	   either direction: BF>3 14, BF>10 1, BF<1/3 734
4	halves b draw 2 within ipsi above across: BF>10 at 1 and BF>3 at 6 of 799 points in the stated direction, first BF>3 at 226 ms, runs of 10 or more with BF>10 [], longest 1; BF<1/3 at 747; largest mean difference 0.0275 at 227 ms, largest BF 16.2
5	   below across: BF>10 at 0 and BF>3 at 2 of 799 points in the stated direction, first BF>3 at 24 ms, runs of 10 or more with BF>10 [], longest 0; BF<1/3 at 747; largest mean difference -0.0276 at 779 ms, largest BF 8.54
6	   either direction: BF>3 8, BF>10 1, BF<1/3 747
7	halves b draw 3 within ipsi above across: BF>10 at 1 and BF>3 at 6 of 799 points in the stated direction, first BF>3 at 57 ms, runs of 10 or more with BF>10 [], longest 1; BF<1/3 at 744; largest mean difference 0.0321 at 538 ms, largest BF 17
8	   below across: BF>10 at 2 and BF>3 at 4 of 799 points in the stated direction, first BF>3 at 488 ms, runs of 10 or more with BF>10 [], longest 2; BF<1/3 at 744; largest mean difference -0.0346 at 776 ms, largest BF 93.7
9	   either direction: BF>3 10, BF>10 3, BF<1/3 744
10	halves b draw 4 within ipsi above across: BF>10 at 12 and BF>3 at 26 of 799 points in the stated direction, first BF>3 at 53 ms, runs of 10 or more with BF>10 [], longest 4; BF<1/3 at 645; largest mean difference 0.0411 at 57 ms, largest BF 74.1
11	   below across: BF>10 at 0 and BF>3 at 1 of 799 points in the stated direction, first BF>3 at 775 ms, runs of 10 or more with BF>10 [], longest 0; BF<1/3 at 645; largest mean differen
[... 470 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nbp_04"
}
```

```
1	        a.append((e["sustained"], pi < pc)); b.append((e["pointwise"], pi < pc))
2	    def g2(x):
3	        n = sum(all(q) for q in x)
4	        return "reproduced" if n == 2 else "partial" if n == 1 or all(q[0] for q in x) else "not"
5	    return g2(a), g2(b)
6	OUT["s13"] = both_readings(s13)
7	--- OUT stream stdout
8	halves a draw 0 LH contra image minus concept: BF>10 at 61 and BF>3 at 119 of 799 points in the stated direction, first BF>3 at 94 ms, runs of 10 or more with BF>10 [(110, 25)], longest 25; BF<1/3 at 503; largest mean difference 0.0500 at 189 ms, largest BF 447
9	   peak gap contra 0.0500, ipsi 0.0273
10	halves a draw 0 RH contra image minus concept: BF>10 at 78 and BF>3 at 153 of 799 points in the stated direction, first BF>3 at 40 ms, runs of 10 or more with BF>10 [(93, 51)], longest 51; BF<1/3 at 459; largest mean difference 0.0947 at 122 ms, largest BF 7.26e+03
11	   peak gap contra 0.0947, ipsi 0.0239
12	halves a draw 1 LH contra image minus concept: BF>10 at 38 and BF>3 at 74 of 799 points in the stated direction, first BF>3 at 22 ms, runs of 10 or more with BF>10 [(118, 15)], longest 15; BF<1/3 at 574; largest mean difference 0.0427 at 187 ms, largest BF 96.7
13	   peak gap contra 0.0427, ipsi 0.0300
14	halves a draw 1 RH contra image minus concept: BF>10 at 95 and BF>3 at 193 of 799 points in the stated direction, first BF>3 at 83 ms, runs of 10 or more with BF>10 [(91, 59)], longest 59; BF<1/3 at 386; largest mean difference 0.0906 at 126 ms, largest BF 4.8e+03
15	   peak gap contra 0.0906, ipsi 0.0246
16	halves a draw 2 LH contra image minus concept: BF>10 at 70 and BF>3 at 138 of 799 points in the stated direction, first BF>3 at 93 ms, runs of 10 or more with BF>10 [(118, 17), (273, 13)], longest 17; BF<1/3 at 496; largest mean difference 0.0543 at 167 ms, largest BF 417
17	   peak gap contra 0.0543, ipsi 0.0225
18	halves a draw 2 RH contra image minus concept: BF>10 at 79 and BF>3 at 148 of 799 points in the stated direction, first BF>3 
[... 502 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nbp_05"
}
```

```
1	print("all 96 repeats:", frontal(0, D["frontal_all"][:, None], "all 96"))
2	--- OUT stream stdout
3	draw 0 single LVF LH ipsi   frontal: peak 50.49% (posterior 51.81), BF>10 at 2 points, first 410, sustained onset None (posterior 99), longest run 1
4	draw 0 single RVF LH contra frontal: peak 50.79% (posterior 53.48), BF>10 at 20 points, first 95, sustained onset None (posterior 78), longest run 7
5	draw 0 single LVF RH contra frontal: peak 50.87% (posterior 55.11), BF>10 at 0 points, first None, sustained onset None (posterior 78), longest run 0
6	draw 0 single RVF RH ipsi   frontal: peak 50.84% (posterior 52.55), BF>10 at 20 points, first 165, sustained onset None (posterior 104), longest run 8
7	draw 0 dual   LVF LH ipsi   frontal: peak 50.46% (posterior 51.03), BF>10 at 0 points, first None, sustained onset None (posterior 117), longest run 0
8	draw 0 dual   RVF LH contra frontal: peak 50.94% (posterior 52.98), BF>10 at 9 points, first 230, sustained onset None (posterior 78), longest run 5
9	draw 0 dual   LVF RH contra frontal: peak 50.63% (posterior 54.62), BF>10 at 2 points, first 263, sustained onset None (posterior 77), longest run 2
10	draw 0 dual   RVF RH ipsi   frontal: peak 50.52% (posterior 51.26), BF>10 at 0 points, first None, sustained onset None (posterior 87), longest run 0
11	draw 1 single LVF LH ipsi   frontal: peak 50.50% (posterior 51.67), BF>10 at 0 points, first None, sustained onset None (posterior 103), longest run 0
12	draw 1 single RVF LH contra frontal: peak 50.69% (posterior 53.50), BF>10 at 6 points, first 95, sustained onset None (posterior 81), longest run 4
13	draw 1 single LVF RH contra frontal: peak 51.11% (posterior 55.09), BF>10 at 12 points, first 240, sustained onset None (posterior 78), longest run 9
14	draw 1 single RVF RH ipsi   frontal: peak 50.78% (posterior 52.72), BF>10 at 25 points, first 130, sustained onset None (posterior 90), longest run 4
15	draw 1 dual   LVF LH ipsi   frontal: peak 50.43% (posterior 51.05), BF>
[... 220 more lines not kept]
```

**Agent**

The main reading is done. Next I'm cross-checking the record against my round-1 text and the source passages behind the adopted assumptions.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/c.py <<'E'
import yaml,re,json,collections
R=yaml.safe_load(open('robinson-2025-01.yaml')); C=yaml.safe_load(open('robinson-2025.yaml'))
o=R['outcomes']; ids=[c['id'] for c in C['claims']]
print(len(ids), len(o), ids==[x['claim'] for x in o], collections.Counter(x['outcome'] for x in o))
print('assumed',sum(bool(x.get('assumed')) for x in o),'seed',[x['claim'] for x in o if x.get('seed_sensitive')], sum(bool(x.get('seed_sensitive')) for x in o))
print([ (x.get('severity')) for x in R['findings']])
rep=open('round-1-report.md').read(); T={}
for l in rep.splitlines():
    m=re.match(r'\| (\S+) \| (.+?) \| (.+) \|$',l)
    if m: T[m[1]]=(m[2],m[3])
rs=R['verifications'][0]['results']; print(len(rs),'disagree',[r['claim'] for r in rs if not r['agrees']])
for r in rs:
    a=T.get(r['claim']); 
    if a is None: print('missing',r['claim']);continue
    q=re.sub(r'^Fragile\. ','',r['reason'])
    if q!=a[1] or r['outcome'] not in a[0]: print('DIFF',r['claim'],a,'||',r['outcome'],r['reason'])
nb=json.load(open('reproduce_robinson_2025.ipynb')); md=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='markdown']
res=[m for m in md if m.startswith('**Result')]
print(len(res))
n=lambda s:re.sub(r'\s+',' ',s.replace('`','')).strip()
for x,m in zip(o,res):
    b=re.sub(r'^\*\*Result: (.+?)\.\*\* ','',m); 
    if n(b)!=n(x['notes']): print('NOTE DIFF',x['claim'],'\n ',n(b)[:3000],'\n ',n(x['notes'])[:3000])
readme=open('README.md').read(); f=lambda s:[l for l in s.splitlines() if l.startswith('| ') and '(`' in l]
print('tables equal',f(readme)==f(md[-1]))
E
python3 -I $TMPDIR/c.py
pdftotext -layout paper/*.pdf $TMPDIR/s.txt; grep -n -i -A14 "behavioural relevance\|S13\.\|S11\.\|Fig. S11\|fig. S13" $TMPDIR/s.txt | head -120
grep -n -o -i ".\{200\}sixfold cross.\{200\}" paper/*.txt; grep -n -o -i ".\{200\}48 repeats.\{250\}" paper/*.txt; grep -n -o ".\{150\}commonality.\{400\}" paper/*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "^def \|^class " hemifield.py; grep -n -A28 "def halves\|def claim_seed\|def commonality\|SEED_CLAIM\b\|cosmomvpa" hemifield.py | head -260; grep -n -i "minutes\|GB" hemifield.py README.md
```

```
60:def pairs_within(classes):
64:def claim_seed(claim, extra=0):
69:def list_files():
78:def fetch(url, tries=5, headers=None):
89:def read_file(files, name):
95:class Remote(io.RawIOBase):
128:def read_events(files, sub, ext="tsv"):
133:def class_index(code):
139:def read_continuous(files, sub):
150:def csd_matrix(files, lam=1e-5):
163:def epoch(cont, onsets, op, sel, tsel=TIMES):
175:def _decode(X, y, fold, nfold, pairs, seed):
332:def decode(X, y, fold, seed, pairs=PAIRS):
340:def draw_words(y, rng, fold=None, n=48):
359:def nearest(xyz, k=4):
369:def searchlight(X, y, seq, nb_idx, rng):
406:def halves(e, reading):
414:def decode_halves(X, y, seq, half, seed):
419:def participant(files, sub, loaded, op, rngs, seeds):
494:def kurtosis_rule(raw, limit=5):
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import importlib
for m in ('fitz','pypdf','PyPDF2','pdfminer','pdfplumber'):
    try: importlib.import_module(m); print(m)
    except Exception as e: pass"; python3 - <<'E'
import json
nb=json.load(open('reproduce_robinson_2025.ipynb'));print(nb['metadata'])
E
sed -n 183,197p paper/*.txt | cut -c1-2500; grep -n -o -i ".\{120\}48.\{0,20\}repe.\{200\}\|.\{100\}right hemisphere, but there was no left.\{100\}" paper/*.txt; grep -n -o "Highest correlations\|.\{100\}highest correlations.\{200\}" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1126-sciadv.adq0889.supp-sciadv.adq0889_sm.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  which mutool gs qpdf pdftohtml; cat > $TMPDIR/p.py <<'E'
import re,zlib,sys
b=open(sys.argv[1],'rb').read()
S=[]
for m in re.finditer(rb'stream\r?\n',b):
    e=b.find(b'endstream',m.end()); 
    try: S.append(zlib.decompressobj().decompress(b[m.end():e]))
    except Exception: pass
cm={}
maps=[]
for s in S:
    if b'beginbfchar' in s or b'beginbfrange' in s:
        d={}
        for blk in re.findall(rb'beginbfchar(.*?)endbfchar',s,re.S):
            for a,c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>',blk): d[int(a,16)]=bytes.fromhex(c.decode()).decode('utf-16-be','ignore')
        for blk in re.findall(rb'beginbfrange(.*?)endbfrange',s,re.S):
            for a,z,c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>',blk):
                for i in range(int(a,16),int(z,16)+1): d[i]=chr(int(c,16)+i-int(a,16))
        maps.append(d)
print(len(S),len(maps))
big={}
for d in maps: 
    for k,v in d.items(): big.setdefault(k,v)
for s in S:
    if b'BT' in s and (b'TJ' in s or b'Tj' in s):
        out=[]
        for t in re.finditer(rb'\[(.*?)\]\s*TJ|(\((?:\\.|[^()\\])*\)|<[0-9A-Fa-f]+>)\s*Tj|(T\*|Td|TD|Tm)\b',s,re.S):
            if t[3]: out.append(' ') ; continue
            x=t[1] or t[2]
            for q in re.finditer(rb'\((?:\\.|[^()\\])*\)|<([0-9A-Fa-f]+)>',x,re.S):
                if q[1]: h=q[1].decode(); out.append(''.join(big.get(int(h[i:i+4],16),'?') for i in range(0,len(h),4)))
                else: out.append(re.sub(rb'\\(.)',rb'\1',q[0][1:-1]).decode('latin1'))
        print(''.join(out)); print('=====')
E
python3 -I $TMPDIR/p.py paper/*.pdf > $TMPDIR/s.txt; wc $TMPDIR/s.txt; tr -s ' \n' ' ' < $TMPDIR/s.txt | cut -c1-14000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - <<'E'
import re
t=open('nb.txt').read(); s=[int(x) for x in re.findall(r'SHA256E-s(\d+)--',t)]; print(sum(s)/1e9, 3812/60)
c=re.search(r'E52\$,\'"#!@"A\'.{0,900}',open('s.txt').read(),re.S)
k={"'":'e','"':' ','*':'t','9':'h','6':'o',':':'s','+':'a',')':'n',',':'r','5':'i','&':'l','$':'u','%':'p','4':'c','3':'d','2':'g','(':'m','<':'b','7':'f','A':'w','C':'v','-':'y','G':',','0':'.','S':'k','?':'-','!':'1','@':'3','T':'q','U':'z','E':'F','#':'S'}
print(''.join(k.get(x,x) for x in c[0]))
E
```

```
23.502762392 63.53333333333333
Figure S13 we plot the correlations per hemisphere to show that the same trends
  apply for the left and right hemispheres . Specifically, for contralateral stimuli, the image task  reflected much larger variance in the neural signal than the conc
ept task in both hemispheres  for  contralateral stimuli, but this difference was reduced for ipsilatera
l stimuli .  wg/ombone.ptfrdeuar .hree participants in our sample were either left -handed or ambide/trous. Ron-right-handers are  known to vary on their hemispheric lateralization relative to right
 handers. ;ecoding results from  the right handers only MR ` 1KN reveal that the same trends apply as to the whole group MFigure 
 S1FN. 
=====
 Bg/ tpfr Bg/ tpr1v>r-pon3gd tnurn11 tn1arger.pmp1mge/r1dud tr1one/prmnt/
pmfDrnfrnrc e1mgderdcrmnt/pmr Sdfgmgde>rr 1 Su. _eft plot shows results in detecting the colour change target accor
ding to target position and
Shell cwd was reset to
```

**Agent**

# Verifier report, round 2: robinson-2025-01

Cell numbers are zero-based indices in the current notebook. The claims file and the record both hold 49 claims, in the same order. The record gives 45 reproduced, 2 partially reproduced, 2 not reproduced, 15 `assumed` and 16 `seed_sensitive`. The README and the Summary (cell 179) match those counts, and their tables are identical.

## 1. Outcomes and assumptions

**I agree with all 49 outcomes.** For the 41 I agreed with in round 1, the printed outcomes still support them. The 8 I disputed are acceptable now that the adopted reading is stated:

| Claim | Recorded | Agree | Assumption |
|---|---|---|---|
| `fig5b-highest-correlations-contra-earlier` | reproduced | yes | Top 1%. Stated and reasonable: it is the Figure S11 definition, and the legend uses the plural. |
| `fig5c-contra-times-earlier` | reproduced | yes | Odd/even halves. Both readings hold at draw 0 (cell 88). |
| `fig5d-single-delay-asymmetry` | not reproduced | yes, given the rule | Same halves. No delay has BF>10 in any draw (cell 92). |
| `figs10-objects-only-asymmetry` | not reproduced | yes, given the rule | Same halves (cell 98). |
| `fig8b-ipsi-concept-more-reliable` | reproduced | yes, very weak | Same halves. Holds in 3 of 5 draws at BF>3 and 4 of 5 at BF>10 (cell 143). |
| `figs13-image-task-right-advantage` | reproduced | yes | Contralateral stimuli. Reasonable, but its support is misdescribed (section 2, item 5). |
| `fig8c-concept-unique-contra-only` | reproduced | yes, weak | Group mean RDM. With labels permuted there are 6 points, the first at 42 ms, before the 78 ms contralateral onset. With cells permuted there are 63 (cell 157). |
| `fig8c-common-share-larger-ipsi` | reproduced | yes | Group mean RDM. 0.308 against 0.172, and the order holds in all draws (cell 163). |

**The halves rule.** It is reasonable. The Methods say "odd or even sequences (i.e., using sixfold cross-validation...)", and cell 76 shows six folds only under reading (a) for single stimuli. The record says the rule was set after the results were seen. It turns two claims against the paper and four in its favor (`fig5c`, `fig8b-ipsi-reflects-behavior`, `fig8b-ipsi-tasks-similar`, `fig8b-ipsi-concept-more-reliable`). The notebook mentions only the first effect.

**Other assumptions.** These are stated and reasonable:
- a simple random word draw (`fig2a`, `table1-dual-peak-times`, `table1-onsets`);
- the pointwise rule for `fig2c-ipsi` and `figs12`, which the criteria prescribe.

**Claims file.** I again found no misreading of the paper that changes a test.

## 2. Sentences checked against the outputs

The notes in the record equal the "Result" conclusions word for word, so each correction below applies in both places.

**Wrong or overstated**

1. **README:** "It takes about 45 minutes". Cell 4 prints 3812 s, or 64 minutes, for the decoding pass alone. "About 24 GB" fits the listed files (23.5 GB).
2. **Cell 150:** "the concept task never has BF > 10 in favor of the left. All draws and both readings of the halves agree." Under the code's halves, cell 149 prints 12, 11, 2, 3 and 5 contralateral points with BF>10 in favor of the left. None forms a run of 10, so the outcome stands. It should say "no sustained run".
3. **Cell 164:** "The reverse order comes from noise." This is too strong. In draw 4, per participant with labels permuted, the order stays reversed after subtraction (0.054 against 0.065), as the same conclusion later says.
4. **Finding 6:** "the common share over all time points is not larger there unless the R2 expected from noise is subtracted". This is false for draws 1 to 3, where the unsubtracted per-participant share is already larger (0.103/0.072, 0.081/0.058, 0.056/0.047; cell 163). It holds for draw 0 only.
5. **Record, `figs13-image-task-right-advantage`, deviations:** "the Supplementary Text on Figure S13 states its image task result 'for contralateral stimuli'". That passage compares the two tasks, not the two hemispheres. The response to round 1 admits this, but the deviation does not.
6. **README, "Checks made on the data":** "the authors' preprocessed files match the raw recordings on every channel that was not interpolated". Only three stretches of 40 s were compared. "The current source density epochs match the authors' own" rests on four channels at two times (cell 4). The Summary states the first limit but not the second.
7. **Cell 57:** "ipsilateral onsets of 86 to 90 ms". Draw 1 also has 84 ms, and it breaks both parts of the rule (cell 56).

**The list of outcomes that "change with the random draw" is inconsistent (Summary, README, `seed_sensitive`)**

- Three claims are listed only because they change under a reading that was not adopted: `fig5b-single-more-reliable-than-dual`, `fig5b-highest-correlations-contra-earlier` and `fig8c-common-variance-both`.
- By that standard five more belong on it:
  - `fig5d-single-delay-asymmetry` (cell 92)
  - `figs10-objects-only-asymmetry` (cell 98)
  - `fig8b-ipsi-reflects-behavior` (cell 134)
  - `fig8b-ipsi-tasks-similar` (cell 140)
  - `fig8c-common-share-larger-ipsi` (cell 163)
- The count of 16 is therefore not supported by one rule. Either add these five or drop the three.

**Stale numbers, apparently from an earlier run**

| Conclusion cell | Text | Printed |
|---|---|---|
| 71 | 435 | 434 (cell 70) |
| 80 | 12371 | 12374 (cell 79) |
| 83 | 7611, 3681, 39442, 7921 | 7612, 3679, 39441, 7922 (cell 82) |
| 86 | 66.7% | 66.8% (cell 85) |
| 102 | 64.0% | 63.9% (cell 101) |
| 158 | 61 ipsilateral points | 62 (cell 157) |
| 161 | 352 | 351 (cell 160) |

None changes an outcome.

**Omissions worth a clause**
- `fig2b`, `fig3b` and `table1-onsets` are partial with the symmetric interval (cells 19, 44, 56).
- In `figs14`, draws 1 and 4 put the dual right-hemisphere ipsilateral onset before the contralateral one (77 against 80 ms, 71 against 80 ms; cell 176). The criterion does not use it.

I found no other unsupported sentence.

**My round-1 reasons.** All 49 are reproduced in my own words. "Fragile" was moved from my outcome column into the reason. The 8 disagreements are recorded as such.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Word-trial choice | Resolved. Distances from Table 1 are printed (cell 11), and the discrepancy is in the README, Summary and finding 4. |
| 2. Dependence on the draw | Mostly resolved. The four minority outcomes are named. The list's rule is inconsistent (section 2). |
| 3. Seed statement | Resolved (cells 0, 4, 151). |
| 4. Noise floor | Resolved by the subtracted variant (cell 163), apart from the two wordings in section 2, items 3 and 4. |
| 5. Rule for disagreeing halves | Resolved (cell 75, table in cell 76). |
| 6. CSD channel order | Resolved (cell 4: all orders agree, lowest correlation 0.99999969). |
| 7. Participant order | Resolved (cells 3, 176). |
| 8. Missing all-96 variants | Resolved (cells 37, 170, 173). |
| 9. Mislabelled check | Resolved (cell 126). |
| 10. Short raw-data check | Resolved. Three stretches were compared, and the kurtosis rule matches in 20 of 20 (cell 4). |

From round-1 section C, folds per half, searchlight neighbors and the quoted code lines are now printed. I still cannot check the quoted code against the repository, or Figures 5D and 8C against their images.

**What remains that bears on a conclusion**
- `fig5d` and `figs10` rest entirely on the halves rule. The code's halves with all 96 repeats give 13 to 15 and 17 to 39 ms (cell 92), close to the printed 14 to 38 ms. The record says so and asks the authors.
- `fig4-interference-after-150ms`, `table1-dual-peak-times` and `table1-onsets-contra-before-ipsi` are "reproduced" at draw 0 against most other draws. This is disclosed.
- The list of draw-dependent outcomes needs one consistent rule.
- The sentences in section 2, items 1 to 7, and the stale numbers need correcting. None changes an outcome.

## 4. Critical findings

**No finding is rated `critical`.** Findings 1 to 3 are rated `minor`. Findings 4 to 11 concern the paper and carry no severity. No finding gives `versions` or `fixed_in`. Nothing in the printed outputs suggests a finding that should be critical: the recordings have 20 distinct checksums, and the clocks, derivatives and CSD epochs agree (cells 3, 4).

I also checked the three rated findings, and `minor` is right for each:
- **Finding 1 (blank `istarget`):** shown in cell 7, with 203 to 224 blank rows per participant, matching the targets in the CSV files.
- **Finding 2 (`duration` of 100):** shown in cell 8 for all 20 participants.
- **Finding 3 (italic codes):** cell 9 shows the 12 `_it` names, the missing mention of italics and the bare condition description. It does not print the sidecar's `sequencenumber` entry, so the last part of the finding is not shown there. The mirrored pairs themselves are in cell 3. That the twin codes are the same stimulus comes from the paper, not the output.

## End of run

25 turns, 4 minutes, $3.04 at API prices, result: success.
