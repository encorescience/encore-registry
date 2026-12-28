# semenov-2025 · verifier-1 · run 51769298842

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -50 | xargs ls -la; ls docs paper; wc *.py *.y*ml *.json 2>/dev/null
```

```
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 10:25 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 10:25 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 25 10:39 ./.env
-rw-r--r-- 1 runner runner        0 Dec 25 10:39 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 25 10:39 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 25 10:39 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 25 10:39 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 25 10:39 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 25 10:39 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 25 10:39 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 10:25 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 10:25 ./.github
-rw-r--r-- 1 runner runner        0 Dec 25 10:39 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 10:25 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 10:25 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 25 10:39 ./.npmrc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 10:25 ./.profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 10:25 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 10:25 ./.vscode
-rw-r--r-- 1 runner runner        0 Dec 25 10:39 ./.yarnrc
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,520p semenov-2025.yaml
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/92f9d56c-cb4b-4138-a2e2-eb7db7086a89/tool-results/bwo23ngd4.txt

Preview (first 2KB):
# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), "Excitation and polarization of isolated
# neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical
# Science 6, 102660, doi:10.1016/j.xcrp.2025.102660, tested on DANDI:001030 to 001035, 001048 and
# 001271 to 001274.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (pilot-20). It replaces five files, one per dataset, read on
# 2026-10-22 (claims/semenov-2025/). Their ids are kept where the finding is the same; where those
# files used several ids for one finding, one of them was kept. The attempts, questions and
# transcripts made on those files were not read.
#
# TEXT READ. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with main
# text, figure legends and Methods, and the supplement (Figures S1 to S4 and Table S1), all in
# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. The pages of Figures S1 to
# S4 were looked at in the supplement PDF. There is no PDF of the main text, so the images of Figures 1
# to 6 were not seen, and values given only in them are not used (the bars and n of Figure 2D, the
# points of Figure 3B, the group means of Figures 4D and 4E, the ROI positions of Figure 5E). The text
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 521,1025p semenov-2025.yaml
```

```
<persisted-output>
Output too large (34.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/92f9d56c-cb4b-4138-a2e2-eb7db7086a89/tool-results/byduk7rqn.txt

Preview (first 2KB):
    required, as the single near-threshold AP drawn in Figure S1 comes at about 70 ms; the latencies are
    reported beside it. Reproduced when more than half of the neurons with APs (a standard choice) have
    one to three delayed APs at threshold.
- id: figs1-stronger-field-shorter-delay-sustained-firing
  statement: In Di-8-ANEPPS neurons, increasing the field strength reduced the delay to the first AP and
    induced sustained firing.
  source: Results, Sensitivity to unmodulated sine waves was not caused by FluoVolt dye; Figure S1
  quote: Increasing the electric field strength reduced the delay and induced sustained firing
  datasets: ['001272']
  depends_on:
  - figs1-aps-as-emission-decrease
  criterion: F1 to F3, under the readings O1 to O3 and O5. The paper reports no test. Reproduced when the
    Spearman correlation of first-AP latency with field is negative in more than half of the neurons
    with APs at three or more fields, and more than half of all neurons show sustained firing (O5) at
    some field. The correlation and the majorities are standard choices.
- id: figs1-culminates-in-sustained-depolarization
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat membrane.py
```

```
"""Loading and measures for Semenov et al. (2025), DANDI:001030 to 001035, 001048 and 001271 to 001274.

Where each parameter comes from. "F1 to F9" and "O1 to O12" are the items of the header of
claims/semenov-2025.yaml, which cite the paper. Anything else is marked in the docstrings as taken
from a passage of the paper, as an assumption, or as a standard choice.

Files are streamed: the small ones (under 4 MB) are fetched whole into memory, the strobe movies
(about 50 to 180 MB) are read by remfile and h5py, one per process, and reduced to a small image
and a few traces before the next is read. Nothing is written to disk.
"""
import datetime
import hashlib
import io
import re
import time
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import remfile
[... 554 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json
nb=json.load(open('reproduce_semenov_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- OUT\n'+''.join(o['text']))
        elif 'data' in o:
            d=o['data']; print('--- DATA',list(d)); print(''.join(d.get('text/plain','')) )
        else: print('--- ERR',o.get('ename'),o.get('evalue'))
E
python3 $TMPDIR/nb.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 60000 $TMPDIR/nb.txt
```

**Agent calls Bash**

```bash
tail -c +60001 $TMPDIR/nb.txt | head -c 90000
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/92f9d56c-cb4b-4138-a2e2-eb7db7086a89/tool-results/bxxg2qiu3.txt

Preview (first 2KB):
  2956  29578 218794 /tmp/claude-1001/nb.txt

##### [0] markdown
# Semenov et al. (2025): excitation of neurons by high-frequency sine waves

Reproduces findings of Semenov, Kim, Silkuniene and Pakhomov (2025), "Excitation and polarization of isolated neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical Science 6, 102660, [doi:10.1016/j.xcrp.2025.102660](https://doi.org/10.1016/j.xcrp.2025.102660).

Text. The claims file was written from the NIH author manuscript (PMC12320893) with its supplement. The paper links no code.

Data. The eleven dandisets listed for the paper, streamed from the DANDI archive:

| Dandiset | Version | Holds | Used for |
|---|---|---|---|
| 001032 | 0.240527.1432 | APs during 250-ms sine waves, part 1 | Figures 1 and 2 |
| 001033 | 0.240527.1432 | part 2 | Figures 1 and 2 |
| 001034 | 0.240527.1431 | part 3, a copy of part 1 | the check for copies only |
[... 20 more lines not kept]
```

```
<persisted-output>
Output too large (87.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/92f9d56c-cb4b-4138-a2e2-eb7db7086a89/tool-results/bmm54zarc.txt

Preview (first 2KB):
4 / 310 (n=1,2)
reading  w  a  a  b not_reproduced 94 / 91 (n=10,14)   73 / 104 (n=4,7)  194 / 222 (n=7,11) 234 / 278 (n=1,3)
reading  w  b  a  b not_reproduced 94 / 91 (n=10,14)   73 / 104 (n=4,7)  194 / 222 (n=7,11) 234 / 278 (n=1,3)
reading  w  a  b  a     reproduced 75 / 89 (n=28,27) 96 / 110 (n=13,11) 171 / 217 (n=15,12) 252 / 310 (n=3,2)
reading  w  b  b  a     reproduced 75 / 89 (n=28,27) 96 / 110 (n=13,11) 171 / 217 (n=15,12) 252 / 310 (n=3,2)
reading  w  a  a  a     reproduced 75 / 87 (n=28,27) 96 / 105 (n=13,12) 171 / 215 (n=15,12) 252 / 278 (n=3,3)
reading  w  b  a  a     reproduced 75 / 87 (n=28,27) 96 / 106 (n=13,12) 171 / 215 (n=15,12) 252 / 278 (n=3,3)
variant  a  a  b  b not_reproduced   95 / 76 (n=4,6)    71 / 88 (n=3,3)   153 / 217 (n=1,6) nan / 252 (n=0,1)
variant  a  a  a  b not_reproduced  97 / 94 (n=6,12)   73 / 104 (n=4,7)   205 / 225 (n=3,7) 234 / 238 (n=1,2)
variant  b  a  a  b not_reproduced nan / 180 (n=0,1)  nan / nan (n=0,0)   nan / 151 (n=0,2) nan / nan (n=0,0)
variant  w  a b0  b not_reproduced  92 / 90 (n=7,16)   72 / 104 (n=4,7)  210 / 220 (n=8,12) 234 / 310 (n=1,2)
variant  a  a  b  a     reproduced 74 / 76 (n=29,27)  88 / 94 (n=13,11) 117 / 151 (n=15,15) 246 / 258 (n=3,3)
variant  a  a  a  a     reproduced 75 / 82 (n=28,26) 93 / 101 (n=13,12) 152 / 173 (n=15,13) 252 / 266 (n=3,3)
variant  b  a  a  a not_reproduced 65 / 73 (n=13,13)    84 / 84 (n=6,6) 135 / 144 (n=10,10) 216 / 216 (n=2,2)
variant  w  a b0  a     reproduced 75 / 88 (n=29,27) 96 / 110 (n=13,11) 181 / 214 (n=16,13) 252 / 310 (n=3,2)

[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "semenov-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), "Excitation and polarization of isolated
2	# neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical
3	# Science 6, 102660, doi:10.1016/j.xcrp.2025.102660, tested on DANDI:001030 to 001035, 001048 and
4	# 001271 to 001274.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
6	# protocol as stated in docs/protocol.md (pilot-20). It replaces five files, one per dataset, read on
7	# 2026-10-22 (claims/semenov-2025/). Their ids are kept where the finding is the same; where those
8	# files used several ids for one finding, one of them was kept. The attempts, questions and
9	# transcripts made on those files were not read.
10	#
11	# TEXT READ. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with main
12	# text, figure legends and Methods, and the supplement (Figures S1 to S4 and Table S1), all in
13	# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. The pages of Figures S1 to
14	# S4 were looked at in the supplement PDF. There is no PDF of the main text, so the images of Figures 1
15	# to 6 were not seen, and values given only in them are not used (the bars and n of Figure 2D, the
16	# points of Figure 3B, the group means of Figures 4D and 4E, the ROI positions of Figure 5E). The text
17	# has no paragraph breaks, so sources name the section and the figure, and the place where needed.
18	#
19	# CODE. The paper says "This paper does not report original code" and links none, so nothing below is
20	# settled by code. Software named in it are Fiji ImageJ 1.53C or MetaMorph 7.7 (emission), Grapher 16
[... 1006 more lines not kept]
```

**Agent calls Bash**

```bash
cp $TMPDIR/nb.txt nb_view.txt; wc -L nb_view.txt; pwd
```

```
902 nb_view.txt
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/92f9d56c-cb4b-4138-a2e2-eb7db7086a89/tool-results/bxxg2qiu3.txt",
 "allow_large": true
}
```

```
1	  2956  29578 218794 /tmp/claude-1001/nb.txt
2	
3	##### [0] markdown
4	# Semenov et al. (2025): excitation of neurons by high-frequency sine waves
5	
6	Reproduces findings of Semenov, Kim, Silkuniene and Pakhomov (2025), "Excitation and polarization of isolated neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical Science 6, 102660, [doi:10.1016/j.xcrp.2025.102660](https://doi.org/10.1016/j.xcrp.2025.102660).
7	
8	Text. The claims file was written from the NIH author manuscript (PMC12320893) with its supplement. The paper links no code.
9	
10	Data. The eleven dandisets listed for the paper, streamed from the DANDI archive:
11	
12	| Dandiset | Version | Holds | Used for |
13	|---|---|---|---|
14	| 001032 | 0.240527.1432 | APs during 250-ms sine waves, part 1 | Figures 1 and 2 |
15	| 001033 | 0.240527.1432 | part 2 | Figures 1 and 2 |
16	| 001034 | 0.240527.1431 | part 3, a copy of part 1 | the check for copies only |
17	| 001035 | 0.240527.1432 | part 4 | Figures 1 and 2 |
18	| 001030 | 0.240520.1924 | 2-s sine waves, sodium gluconate | Figure 3C |
19	| 001031 | 0.240520.1924 | 100-kHz pulses, sodium gluconate | data check only |
20	| 001271 | 0.250805.1352 | tetrodotoxin and vehicle | Figure S2 |
[... 919 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/92f9d56c-cb4b-4138-a2e2-eb7db7086a89/tool-results/bmm54zarc.txt",
 "allow_large": true
}
```

```
1	4 / 310 (n=1,2)
2	reading  w  a  a  b not_reproduced 94 / 91 (n=10,14)   73 / 104 (n=4,7)  194 / 222 (n=7,11) 234 / 278 (n=1,3)
3	reading  w  b  a  b not_reproduced 94 / 91 (n=10,14)   73 / 104 (n=4,7)  194 / 222 (n=7,11) 234 / 278 (n=1,3)
4	reading  w  a  b  a     reproduced 75 / 89 (n=28,27) 96 / 110 (n=13,11) 171 / 217 (n=15,12) 252 / 310 (n=3,2)
5	reading  w  b  b  a     reproduced 75 / 89 (n=28,27) 96 / 110 (n=13,11) 171 / 217 (n=15,12) 252 / 310 (n=3,2)
6	reading  w  a  a  a     reproduced 75 / 87 (n=28,27) 96 / 105 (n=13,12) 171 / 215 (n=15,12) 252 / 278 (n=3,3)
7	reading  w  b  a  a     reproduced 75 / 87 (n=28,27) 96 / 106 (n=13,12) 171 / 215 (n=15,12) 252 / 278 (n=3,3)
8	variant  a  a  b  b not_reproduced   95 / 76 (n=4,6)    71 / 88 (n=3,3)   153 / 217 (n=1,6) nan / 252 (n=0,1)
9	variant  a  a  a  b not_reproduced  97 / 94 (n=6,12)   73 / 104 (n=4,7)   205 / 225 (n=3,7) 234 / 238 (n=1,2)
10	variant  b  a  a  b not_reproduced nan / 180 (n=0,1)  nan / nan (n=0,0)   nan / 151 (n=0,2) nan / nan (n=0,0)
11	variant  w  a b0  b not_reproduced  92 / 90 (n=7,16)   72 / 104 (n=4,7)  210 / 220 (n=8,12) 234 / 310 (n=1,2)
12	variant  a  a  b  a     reproduced 74 / 76 (n=29,27)  88 / 94 (n=13,11) 117 / 151 (n=15,15) 246 / 258 (n=3,3)
13	variant  a  a  a  a     reproduced 75 / 82 (n=28,26) 93 / 101 (n=13,12) 152 / 173 (n=15,13) 252 / 266 (n=3,3)
14	variant  b  a  a  a not_reproduced 65 / 73 (n=13,13)    84 / 84 (n=6,6) 135 / 144 (n=10,10) 216 / 216 (n=2,2)
15	variant  w  a b0  a     reproduced 75 / 88 (n=29,27) 96 / 110 (n=13,11) 181 / 214 (n=16,13) 252 / 310 (n=3,2)
16	
17	fig2d-5ap-above-1ap: not_reproduced under the adopted reading; outcomes over the readings: {'not_reproduced': 4, 'reproduced': 4} ; over the variants: {'not_reproduced': 5, 'reproduced': 3}
18	2 kHz pure: 5-AP threshold strictly higher in 26 of 27 neurons that reach 5 APs, equal in the rest
19	2 kHz modulated: 5-AP threshold strictly higher in 10 of 11 neurons that reach 5 APs, equal in the rest
20
[... 1140 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +150001 $TMPDIR/nb.txt | wc -c; tail -c +150001 $TMPDIR/nb.txt | cut -c1-2500 | head -c 29000
```

```
68794
for e in experiments for m in e['pulses'])}), cathode side, mean of stored images 40 to 60: {100 * (y[39:59].mean() - 1):+.1f}%, 100 to 120: {100 * (y[99:119].mean() - 1):+.1f}% against the median")
--- OUT
The recording was performed in a backward manner, starting after pulse application and proceeding in reverse to ensure repeated pulses did not alter the cell's response.
forward files (n=67), cathode side, mean of stored images 40 to 60: +4.3%, 100 to 120: -1.3% against the median
backward files (n=68), cathode side, mean of stored images 40 to 60: -0.6%, 100 to 120: +2.9% against the median


##### [93] markdown
### Images without a laser flash

In these images the camera records its own level only, about 208 counts. They are left out everywhere, as they would enter F0 and the fits as drops of the emission.

##### [94] code
traces = {d: [t for e in loaded for m, t in zip(e["pulses"] + e["sines"], e["traces"] + e["waves"]) if m["ds"] == d] for d in ("001273", "001274")}
fig, axes = plt.subplots(1, 2, figsize=(9, 2.6))
for ax, (d, mine) in zip(axes, traces.items()):
    first = np.array([t["unlit"][t["first"]] for t in mine])
    later = np.array([t["unlit"].sum() for t in mine]) - first
    level = np.concatenate([t["cell"][t["unlit"]] for t in mine])
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +178900 $TMPDIR/nb.txt | head -c 22000 | cut -c1-2500; rm -f nb_view.txt
```

```
# [108] code
def test(k):
    t95 = np.log(20) * k[:, :, 1]
    return ("reproduced" if np.nanmax(t95) < 3 else "not_reproduced"), {"longest, us": round(float(np.nanmax(t95)), 1), "below 3 us": f"{(t95 < 3).sum()}/{np.isfinite(t95).sum()}",
                                                                       "median, us": round(float(np.nanmedian(t95)), 1), "mean cathode": mse(t95[:, 0], 1), "mean anode": mse(t95[:, 1], 1)}


judge_fits("fig4-full-charge-within-3us", test)
print("Reading (b), the mean of the elongated parallel group, needs the labels and cannot be tested.")
--- OUT
              O8 O9 weights amplitude dark level        outcome  longest, us below 3 us  median, us mean cathode mean anode
reading   scaled  b    none      free            not_reproduced          7.4      29/34         1.8    1.7 ± 0.1  2.9 ± 0.5
reading   scaled  b    none     fixed            not_reproduced          7.4      29/34         1.8    1.7 ± 0.1  2.9 ± 0.5
reading   scaled  b  1/SEM2      free            not_reproduced          7.6      29/34         1.9    1.8 ± 0.1  2.9 ± 0.5
reading   scaled  b  1/SEM2     fixed            not_reproduced          7.6      29/34         1.9    1.8 ± 0.1  2.9 ± 0.5
reading   scaled  a    none      free            not_reproduced          8.0      27/34         1.9    1.9 ± 0.2  2.9 ± 0.5
reading   scaled  a    none     fixed            not_reproduced          8.0      27/34         1.9    1.9 ± 0.2  2.9 ± 0.5
reading   scaled  a  1/SEM2      free            not_reproduced         12.9      26/34         1.9    2.2 ± 0.3  3.0 ± 0.7
reading   scaled  a  1/SEM2     fixed            not_reproduced         12.9      26/34         1.9    2.2 ± 0.3  3.0 ± 0.7
reading unscaled  b    none      free            not_reproduced         59.9      21/34         1.7    5.3 ± 3.5 16.2 ± 6.1
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +200900 $TMPDIR/nb.txt | cut -c1-2500
```

```
b                       partially_reproduced 4.1 ± 0.7        13.7            30           18/18
reading   scaled  a 0.50   b                       partially_reproduced 3.7 ± 0.6        17.5            21           17/18
reading unscaled  b 0.50   b                       partially_reproduced 3.3 ± 0.8        13.7            24           18/18
reading unscaled  a 0.50   b                       partially_reproduced 3.4 ± 0.7        17.5            19           18/18
reading   scaled  b 0.25   b                       partially_reproduced 4.1 ± 0.7        13.7            30           18/18
reading   scaled  a 0.25   b                       partially_reproduced 3.6 ± 0.7        17.5            21           17/18
reading unscaled  b 0.25   b                       partially_reproduced 3.5 ± 0.8        13.7            26           18/18
reading unscaled  a 0.25   b                       partially_reproduced 3.3 ± 0.7        17.5            19           18/18
variant   scaled  b 0.75   a dark level subtracted partially_reproduced 9.9 ± 1.4        25.8            39           18/18
variant   scaled  b 0.75   a         paper's field partially_reproduced 4.9 ± 0.6        14.5            34           18/18
variant   scaled  b 0.75   a  ROIs follow the cell partially_reproduced 5.3 ± 0.7        13.7            39           18/18

fig6d-sine-less-than-pulse: partially_reproduced under the adopted reading; outcomes over the 24 readings: {'partially_reproduced': 24}
as described in the paper: plotted pulse 7.7 to 21.5, sine 0.9 to 13.1; no point outside the axes
camera's dark level subtracted: plotted pulse 13.8 to 40.3, sine 2.2 to 24.3; no point outside the axes

--- DATA ['image/png', 'text/plain']
<Figure size 640x272 with 2 Axes>

##### [119] markdown
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; python3 - <<'E'
import re
t=open('10.1016-j.xcrp.2025.102660.txt').read()
for p in ['background','dark','offset','debris','polarity|cathod','140 V/cm','257 V','16 ?× ?16|crop|binn','peak-to-peak','random(ly)? (shape|sequence)','three-electrode|orthogonal','independent samples|normal','20-60 s|interval between','tetrodotoxin','eight replic|replicate']:
    print('=====',p)
    for m in list(re.finditer(p,t))[:7]: print('  -',t[max(0,m.start()-230):m.end()+260].replace('\n',' '))
E
pdftotext -v 2>&1|head -1; python3 -c "import fitz" ; which pdftoppm
```

```
Exit code 1
===== background
  - eak electric field was 136 V/cm. Changes in fluorescence were measured in 20-μs steps and averaged across 12 sine wave stimulation sessions; solid blue and red lines connect the mean values of the 12 sessions, with the light gray background representing the SEM of the means. Note that the oscillations of the optical TMP in ROIs 1 and 2 are antiphasic, and their amplitudes in ROI 2 are paradoxically small. These high-frequency oscillations superimpose a gradual whole-cell depolarization that deve
  - th a filter setting of 12 × 12 pixels. The filtered POLARIZED image was multiplied by 1,000 and divided by the filtered CONTROL, yielding the “RATIO” image with depolarized regions brighter and hyperpolarized ones darker than the background. Subtraction of 1,000 from the RATIO yielded depolarized pixels only (image named “DEPOLARIZATION”). Next, subtracting RATIO from DEPOLARIZATION and adding 1,000 yielded hyperpolarized pixels only (image named “HYPERPOLARIZATION”). The “color align” function 
===== dark
  -  the dye by incubation in this solution for 15–30 min, rinsed, and left in the dye-free solution. In one set of experiments ( Figure S1 ), neurons were loaded with 5 μM Di-8-ANEPPS dye (Thermo Fisher Scientific) for 30 min in the dark. Fluorescence images were taken with a TRITC filter cube. Changing the cell membrane potential shifted the dye emission spectrum in such a way that depolarization resulted in the reduced signal, so the vertical scale in Figure S2 has been inverted to present 
  - ass filtered, with a filter setting of 12 × 12 pixels. The filtered POLARIZED image was multiplied by 1,000 and divided by the filtered CONTROL, yielding the “RATIO” image with depolarized regions brighter and hyperpolarized ones darker than the background. Subtraction of 1,000 from the RATIO yielded depolarized pixels only (image named “DEPOLARIZATION”). Next, subtracting RATIO from DEPOLARIZATION and adding 1,000 yielded hyperpolarized pixel
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/a.py <<'E'
import json,urllib.request,collections
V={"001030":"0.240520.1924","001032":"0.240527.1432","001033":"0.240527.1432","001034":"0.240527.1431","001035":"0.240527.1432","001271":"0.250805.1352","001272":"0.250805.1358","001273":"0.250805.1356","001274":"0.250805.1401"}
g=lambda u:json.load(urllib.request.urlopen(u,timeout=60))
B="https://api.dandiarchive.org/api/dandisets/"
for d,v in V.items():
    m=g(f"{B}{d}/versions/{v}/")
    print('\n##',d,m['name'],'|',m['description'][:1800])
    vs=g(f"{B}{d}/versions/")['results'];print('versions',[x['version'] for x in vs])
    u=f"{B}{d}/versions/{v}/assets/?page_size=1000&metadata=true";r=[]
    while u: p=g(u);r+=p['results'];u=p['next']
    print(len(r),'assets', collections.Counter(a['path'].split('/')[0] for a in r).most_common(30))
    a=r[0];print(a['path'],{k:a['metadata'].get(k) for k in('variableMeasured','measurementTechnique','wasAttributedTo','wasGeneratedBy')})
E
python3 $TMPDIR/a.py
```

```
## 001030 High-frequency (2 kHz) sine wave  stimulation of individual hippocampal neurons: the effect of electric field | 2 kHz stimulation of hippocampal neurons under different amplitudes (measured as one polarity, V; peak-to-peak would be two-fold larger). Sine wave amplitude was gradually increased during the initial 0.25 s, then stayed constant at the voltage indicated in session descriptions. Sine wave stimulation begins at 25 ms and lasts 2 s. For the employed electrode configuration, 1V translates into 36 V/cm. Neuron action potentials were visualized using the voltage-sensitive fluorescent dye, FluoVolt. The study was supported in part by NIH 15R21EY034803.
versions ['draft', '0.240520.1924']
17 assets [('sub-c6-1-25V', 1), ('sub-c6-1-0V', 1), ('sub-c5-1-0V', 1), ('sub-c5-1-5V', 1), ('sub-c5-2-0V', 1), ('sub-c7-1-25V', 1), ('sub-c7-1-7V', 1), ('sub-c7-1-45V', 1), ('sub-c7-1-0V', 1), ('sub-c6-1-45V', 1), ('sub-c8-1-5V', 1), ('sub-c8-1-0V', 1), ('sub-c7-2-3V', 1), ('sub-c8-1-25V', 1), ('sub-c7-2-0V', 1), ('sub-c8-2-0V', 1), ('sub-c8-1-75V', 1)]
sub-c6-1-25V/sub-c6-1-25V_ses-2kHz-stimulation-1-25V_image.nwb {'variableMeasured': [], 'measurementTechnique': [], 'wasAttributedTo': [{'age': {'value': 'P18D', 'unitText': 'ISO-8601 duration', 'schemaKey': 'PropertyValue', 'valueReference': {'value': 'dandi:BirthReference', 'schemaKey': 'PropertyValue'}}, 'sex': {'name': 'Unknown', 'schemaKey': 'SexType'}, 'species': {'name': 'Mus musculus - House mouse', 'schemaKey': 'SpeciesType', 'identifier': 'http://purl.obolibrary.org/obo/NCBITaxon_10090'}, 'schemaKey': 'Participant', 'identifier': 'c6_1,25V'}], 'wasGeneratedBy': [{'name': '2kHz_stimulation_1,25V', 'schemaKey': 'Session', 'startDate': '2024-03-21T22:23:46-04:00', 'identifier': '2kHz_stimulation_1,25V', 'description': '2 kHz stimulation of hippocampal neurons under 1.25V amplitude (measured as one polarity, V; peak-to-peak would be two-fold larger). Sine wave amplitude is gradually increased during the initial 0
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b.py <<'E'
import json,urllib.request,collections,re
V={"001030":"0.240520.1924","001031":"0.240520.1924","001032":"0.240527.1432","001033":"0.240527.1432","001035":"0.240527.1432","001271":"0.250805.1352","001272":"0.250805.1358","001273":"0.250805.1356","001274":"0.250805.1401"}
g=lambda u:json.load(urllib.request.urlopen(u,timeout=60))
B="https://api.dandiarchive.org/api/dandisets/"
D={}
for d,v in V.items():
    u=f"{B}{d}/versions/{v}/assets/?page_size=1000&metadata=true";r=[]
    while u: p=g(u);r+=p['results'];u=p['next']
    c=collections.Counter();by=collections.defaultdict(collections.Counter)
    for a in r:
        s=[x for x in a['metadata']['wasGeneratedBy'] if x['schemaKey']=='Session'][0]
        t=re.sub(r'Subject ID: \S+ ','',s['description'])
        for q in re.split(r'(?<=[a-z\)V])\s?\. (?=[A-Z])',t): 
            q=re.sub(r'(at|with|using|under) [\d.,]+ ?k?(Hz|V)','\\1 #',q); q=re.sub(r'[\d.,]+ ?V amplitude','#V amp',q); c[q]+=1
            if d in('001273','001274') and re.search('lectrode',q): by[s['startDate'][:10]][q]+=1
    print('\n##',d,len(r))
    for q,n in c.most_common(40): print(n,'|',q[:420])
    for k,z in sorted(by.items()): print('  ',k,dict(z))
    vd=g(f"{B}{d}/versions/draft/assets/?page_size=1"); print('draft assets',vd['count'])
E
python3 $TMPDIR/b.py
```

```
## 001030 17
17 | 2 kHz stimulation of hippocampal neurons under # amplitude (measured as one polarity, V; peak-to-peak would be two-fold larger)
17 | Sine wave amplitude is gradually increased during the initial 0.25 s, then stays constant at the indicated voltage
17 | Sine wave stimulation begins at 25 ms and lasts 2 s
17 | For the employed electrode configuration, 1V translates into 36 V/cm
17 | All experiments were performed in a low-conductance physiological solution containing (in mM): 140 NaGluconate, 5.4 KCl, 2 CaCl2, 1.5 MgCl2, 10 D-glucose, and 10 HEPES (pH 7.3, 290-300 mOsm/kg, 0.8 S/m).
draft assets 17

## 001031 10
10 | 100 kHz stimulation of hippocampal neurons under # amplitude (measured as one polarity, V; peak-to-peak would be two-fold larger)
10 | Rectangular bipolar pulses were applied continuously for 2 seconds, beginning at 25 ms, with a 50% duty cycle
10 | The pulse amplitude was constant at the indicated voltage
10 | For the employed electrode configuration, 1V translates into 36 V/cm
10 | Neuron action potentials were visualized using the voltage-sensitive fluorescent dye, FluoVolt
10 | All experiments were performed in a low-conductance physiological solution containing (in mM): 140 NaGluconate, 5.4 KCl, 2 CaCl2, 1.5 MgCl2, 10 D-glucose, and 10 HEPES (pH 7.3, 290-300 mOsm/kg, 0.8 S/m).
draft assets 10

## 001032 178
178 | Note: this is not the actual amplitude measured on the oscilloscope, which will be somewhat smaller (calibration factors are frequency-dependent and will be reported separately after the calibration is completed)
178 | For the employed electrode configuration, 1V translates into 36 V/cm at the location of neurons
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys,types
sys.path.insert(0,'
for m in('h5py','remfile','requests'):
    try: __import__(m)
    except ImportError: sys.modules[m]=types.ModuleType(m)
import numpy as np, membrane as M
rng=np.random.default_rng(0)
rate=3086.4;on=155;off=on+772;t=(np.arange(1200)-on)*1000/rate
def ap(t0,h=11,rise=1.5,dec=4): 
    x=t-t0; return h*np.where(x<0,np.exp(-(x/rise)**2),np.exp(-(x/dec)**2))
for sd in(0,.9):
  y=sum(ap(a) for a in(100,120,140,160))+rng.normal(0,sd,1200)
  for r in 'ab':
    a=M.find_aps(y,rate,on,off,r); print('sd',sd,r,len(a),a[:,1:].round(1).tolist())
# plateau w/ no AP, APs on plateau
pl=np.where((t>0)&(t<250),5*(1-np.exp(-np.clip(t,0,None)/5)),0)+rng.normal(0,.9,1200)
print('plateau only',[len(M.find_aps(pl,rate,on,off,r)) for r in'ab'])
# fits
k=np.arange(160);u=(k-20)*.05
f=np.where(k<20,0,np.where(k<=60,6*(1-np.exp(-u/.7)),0));top=6*(1-np.exp(-2/.7));f=np.where(k>60,top*np.exp(-(u-2)/.9),f)
print('fit',M.fit_kinetics(f+rng.normal(0,.0,(8,160))))
T=np.array([M.fit_kinetics(f+rng.normal(0,3,(8,160))) for _ in range(300)]);print('noisy mean',np.nanmean(T,0),'sd',np.nanstd(T,0))
# loess vs carrier; slope recovery
fd=M.sine_field(500,100,126)/1000;y=10*fd+1.5*np.sin(np.pi*np.arange(500)/500)
from scipy import stats
for s in(.75,.5,.25):
  z=y-M.loess(y,s);print('slope',s,stats.linregress(fd[1:],z[1:]).slope)
y2=y+rng.normal(0,1,500);z=y2-M.loess(y2);print('form b slope with noise',stats.linregress(M.per_cycle(fd),M.per_cycle(z))[:4:3])
# dark offset dilution
F=259.*(1+.257*.28*np.r_[np.zeros(20),np.ones(41)])+208;print('raw apparent %/kV/cm',100*(F[-1]/F[0]-1)/.257)
E
python3 $TMPDIR/t.py; rm -rf __pycache__
grep -o "Data are.\{0,10\}" paper/*.txt | head -2; python3 - <<'E'
t=open('paper/10.1016-j.xcrp.2025.102660.txt').read()
import re
i=t.find('Pulsed laser fluorescence microscopy The meth');print(t[i:i+6500])
i=t.find('Recording of the optical APs');print(t[i:i+4200])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_semenov_2025.ipynb'));d=os.environ['TMPDIR']
for i in(8,19,49,96,100,122):
    for j,o in enumerate(nb['cells'][i].get('outputs',[])):
        if 'image/png' in o.get('data',{}): open(f'{d}/c{i}.png','wb').write(base64.b64decode(o['data']['image/png']));print(i,j)
print(d)
E
python3 -c "import pypdf" ; python3 -c "import pypdfium2"; which gs mutool
```

```
Exit code 1
8 1
19 0
49 2
96 0
100 1
122 1
/tmp/claude-1001
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
```

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy h5py requests remfile pypdfium2 pillow 2>&1 | tail -3; export PYTHONDONTWRITEBYTECODE=1; $TMPDIR/v/bin/python $TMPDIR/t.py
$TMPDIR/v/bin/python - <<'E'
import pypdfium2 as p,os
d=p.PdfDocument('paper/10.1016-j.xcrp.2025.102660.supp.pdf');print(len(d))
d[3].render(scale=1.6).to_pil().save(os.environ['TMPDIR']+'/s3.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c96.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c19.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c8.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c122.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c49.png"
}
```

Result: no output.

**Agent**

## A. Outcomes

Counting from the claims file (44 claims), I reach an outcome on 36 and find 8 blocked. The notebook tests 35 and blocks 9; the difference is `fig3-extrapolated-threshold`.

| Claim | My outcome | Reason |
|---|---|---|
| ap-amplitude-duration | partially_reproduced | First-AP peak is 11.0% (within 11.3 ± 0.9). Durations are 20 to 23 ms to F0, or 4 to 5 ms at half height; neither is 8 ± 0.7 (cell 21). |
| fig1-pure-sine-excites-all | not_reproduced | 2 kHz: 28/29. 20 kHz: 15/17 (88%), below 90%, with two neurons silent up to 288 and 324 V/cm (cell 23). One more excited neuron would pass. |
| fig1-onset-delay | not_reproduced | Median latency at threshold is 62 ms, outside 90 to 220. The latency fall (38/38) and sustained firing (40/42) hold. 20 kHz alone gives 123 ms, 2 kHz 47 ms (cell 25). |
| fig1-max-rate-ceiling | not_reproduced | Median ceiling is 39 Hz, with 9/29 neurons in range. The slope part holds (32/32). O3 (a) gives 59 to 62 Hz and passes, so this rests on the adopted O3 (b) (cell 27). |
| fig1-more-and-longer-aps | reproduced | Count rises in 36/36, duration in 24/36; all readings agree (cell 29). |
| fig1-excitation-block | partially_reproduced | 3/7 under the adopted reading. O4 (a) with O3 (b) gives 4/7, so n is too small to be firm (cell 31). |
| fig1-20khz-needs-twice-the-field | not_reproduced | Ratios are 2.07, 2.40, 3.19 and 2.97, so three are out of tolerance. One group has n=1 and no p value. O7 (a) gives partially_reproduced (cell 35). |
| fig2d-5ap-above-1ap | not_reproduced | By the letter: at 2 kHz pure, 93.0 against 93.6 V/cm. These are different neurons (n=15 and 10). Within neurons, 5 APs need more field in 26/27 (cell 37). |
| fig2d-modulated-thresholds-higher | partially_reproduced | Only 20 kHz, 5 APs is significant (p=0.031, n=11 against 2); nothing goes significantly the other way (cell 39). |
| threshold-2khz-unmodulated | not_reproduced | 93.6 (bracketed) or 75.5 (all) V/cm against 57.7 ± 3.6, under all readings (cell 41). See B1. |
| fig2-modulated-locks-to-beats | partially_reproduced | 97% of APs fall near beat peaks (chance 50%) and the maximum is 7 APs. Sustained depolarization is flagged in 5/84 sessions (6%) (cell 43). |
| fig2c-pure-more-aps | reproduced | Pure waves gave more APs in 47/49 pairs, and a lower threshold in 14 neurons against 0 (cell 45). |
| fig3b-low-conductivity-halves-threshold | blocked: data_missing | No 250-ms NaGlu session exists. |
| fig3-extrapolated-threshold | not_reproduced | The criterion needs only the NaCl mean × 2/16.4. Cell 51 prints 11.4 (bracketed) and 9.2 (all) against 7 ± 0.7. See B2. |
| fig3-not-heating | blocked: other | No neuron was tested at 63 V/cm in both solutions, the block the criterion names. The arithmetic matches only with 2/π. |
| fig3c-sustained-firing-2s | partially_reproduced | Parts (i) and (ii) hold in 4/4 neurons. The block is seen in 2/4, which is not more than half (cell 49). |
| figs1-eight-neurons | not_reproduced | 3 neurons. The archive also lists 3 subjects in 65 files. |
| figs1-aps-as-emission-decrease | reproduced | Decreases outnumber increases in 3/3 neurons under every reading (cell 56). |
| figs1-near-threshold-delayed-aps | reproduced | 3/3 under the adopted reading, at least 2/3 under the others; n=3 (cell 58). |
| figs1-stronger-field-shorter-delay-sustained-firing | reproduced | Correlations are negative in 3/3 and all neurons show sustained firing. One correlation is only −0.24 (cell 60). |
| figs1-culminates-in-sustained-depolarization | partially_reproduced | 1/3 under O4 (b), 2/3 under O4 (a) (cell 62). |
| figs1-noisier-than-fluovolt | reproduced | Height/SD is 7.8 against 12.8. The SD alone goes the other way (0.55% against 0.89%) (cell 64). |
| figs1-effects-same-as-fluovolt | partially_reproduced | Two of the three claims it depends on are reproduced. |
| figs2-neurons-tested | reproduced | 6 TTX neurons and 12 inferred vehicle neurons (cell 70). |
| figs2-before-firing-then-depolarization | reproduced | 20/20 fire and 14/20 end in sustained depolarization (cell 72). |
| figs2-depolarization-reversible | not_reproduced | 9/12 (75%) in the Figure 1 and 3 data, which decide. 001271 gives 38/38. The failures are three sessions of two neurons (cell 74). |
| figs2-ttx-abolishes-aps | reproduced | 6/6 neurons, 278 APs before and 0 after (cell 76). |
| figs2-ttx-blocks-sustained-depolarization | reproduced | Absent after TTX in 6/6 neurons and 9/9 fields (cell 78). |
| figs2-vehicle-keeps-response | not_reproduced | 12/12 still fire, but depolarization is kept in 5/7. The two "lost" neurons fire more APs at that field, which looks like rundown (cell 80). |
| fig4-polarized-poles-face-electrodes | reproduced | 13/13 with a known direction, so at least 13/17 (cell 98). See B6. |
| fig4-orientation-time-constants | blocked: metadata_insufficient | There are no shape or alignment labels. |
| fig4-no-pole-difference | not_reproduced | Charging τ differs (p=0.029) under the adopted reading. 11 of 16 readings and the dark-level variant find no difference (cell 104). |
| fig4-discharging-slower | partially_reproduced | +0.58 us, p=9e-5, larger in 29/34. The parallel group cannot be told apart (cell 106). |
| fig4-pooled-time-constants | not_reproduced | 0/4 within SEM (0.57, 1.50, 0.96, 1.20 us), and at most 1/4 under any reading (cell 102). |
| fig4-full-charge-within-3us | not_reproduced | Longest is 7.4 us; 29/34 are below 3 us (cell 108). |
| fig5-carrier-antiphasic | blocked: metadata_insufficient | C7 is not named in the files. |
| fig5-whole-cell-depolarization | blocked: metadata_insufficient | Same. |
| fig5-sine-asymmetry-c7 | blocked: metadata_insufficient | Same. |
| figs3-sine-asymmetry-c8 | blocked: metadata_insufficient | C8 is not named in the files, but see B9. |
| fig5fg-no-migration | blocked: metadata_insufficient | The 16 ROIs are not in the dataset. |
| fig6b-pulse-sensitivity | not_reproduced | 13.7 ± 1.0 against 28 ± 2.5, with 8/18 ROIs in range. Subtracting the camera level gives 25.8 and 18/18, which would pass (cell 114). |
| fig6c-sine-sensitivity | partially_reproduced | p<0.0001 at both ROIs in 8/9 cells, but one ROI is at 0.9%. Subtracting the camera level would pass (cell 116). |
| fig6d-sine-less-than-pulse | partially_reproduced | Smaller in 18/18 and the ratio of 38% is in tolerance. The mean of 5.2 is not 11.8 ± 1.7 (cell 118). |
| threshold-depolarization-estimate | not_reproduced | 0.49% and 4.9 mV, against 0.68 ± 0.11% and 6.8 ± 1.1 mV (cell 120). |

**Blocked claims checked on the archive (API metadata only)**
- **Figures 3A and 3B:** all 250-ms sessions in 001032, 001033, 001035, 001271 and 001272 name NaCl. Only 001030 and 001031 (2-s stimuli) name NaGluconate. 001034 is titled part 3 but has the same number of files per subject as 001032, so the real part 3 may never have been deposited. Draft versions hold no extra files for the datasets I checked (001034 and 001048 were not checked).
- **Figure 4 orientation:** 001273 gives electrode position only ("Up and Bottom", "Right and Left", or "not specified"), with no shape labels. Four cells were imaged in both directions, so only an unlabelled comparison is possible.
- **Cells C7 and C8:** no labels or ROIs were found in the 001274 metadata.

## B. Problems

1. **[affects a conclusion] Nominal volts used as delivered field** (cell 15; `load_fast`).
   - The files say the real amplitude was smaller, by a frequency-dependent factor not given. The notebook mentions this once, and does not carry it into any threshold claim.
   - It inflates all V/cm values and can distort the 20 to 2 kHz ratio. A factor of about 0.76 would turn 75.5 into 57.7 V/cm.
   - 001273's own text shows the possible size, for a different electrode: 40 V nominal was 25 V measured, and 80 V was 62 V.
   - It bears on `threshold-2khz-unmodulated`, `fig1-20khz-needs-twice-the-field`, `fig3-extrapolated-threshold` and `threshold-depolarization-estimate`. These failures should be stated as conditional on nominal volts.

2. **[affects a conclusion] `fig3-extrapolated-threshold` is blocked but testable** (cells 1, 50, 51). The criterion defines the value as the NaCl mean × 2/16.4. The notebook computes it and then does not judge it.

3. **[affects a conclusion] Camera level left in F0** (`optical`, `DARK`; cells 114 to 120).
   - The level is about 208 counts, against a median of 467 in lit images of 001274, so dF/F0 is diluted by about 1.8. My synthetic check turns a true 28% per kV/cm into 15.5%.
   - The paper does not mention background subtraction, so the default is defensible. It is still an open detail that flips `fig6b`, `fig6c` and `fig4-no-pole-difference` to reproduced.
   - It is shown only as a "variant" and left out of the counts of readings. The conclusions should name it.

4. **[affects a conclusion] Bracketed thresholds leave tiny groups** (cells 33 to 39). O7 (b) gives n=1 and n=2 for modulated 20 kHz. `fig1-20khz` gets its outcome partly from an undefined p value, which the code counts as a failure. `fig2d-5ap-above-1ap` fails because the two means come from different neurons. Both change under O7 (a).

5. **[affects a conclusion] Outcomes that hang on one adopted reading.** These are `fig1-max-rate-ceiling` (O3), `fig1-excitation-block` and `figs1-culminates` (O4), and `fig4-no-pole-difference` (weights, amplitude, scaling, ROI). They follow the claims file's rule but should be reported as fragile.

6. **[affects a conclusion] Centroid choice in `poles`** (cell 98). The adopted centroid uses only pixels within 128 of the image centre. With the whole outline the result is 7/13, or 7/17 overall, which would fail. The restriction is reasonable, as outlines include second neurons, but the criterion does not give it. The files give no polarity, so "towards the cathode" is untested and the "cathode side" and "anode side" labels are inferred from the response.

7. **[does not affect a conclusion] Soma mask departs from the criterion** (`dff`; cells 7, 8, 17, 18). The claims file calls the Otsu mask best supported. The notebook adopts the whole 16 × 16 frame and relabels both O1 readings as variants, so "the readings agree" excludes O1.
   - The choice is justified: Otsu picks membrane strips and detects "APs" before the stimulus in 58% of sessions.
   - It should be declared as a deviation, because Otsu would change `fig1-max-rate-ceiling` and `figs2-before-firing-then-depolarization`.

8. **[does not affect a conclusion] 17 experiments, not 19** (cell 82). Only the lowest voltage per cell and direction is used, although the criterion says to use all. The 22 available sets were never run together. Two of the 17 are at 60 and 100 V, not the 40 V of the rest. The 40 V variant is shown only for the pooled time constants, which miss widely anyway.

9. **[does not affect a conclusion] C8 may be identifiable** (cell 121). In shape and pole layout, 6_20240523 (cell 96) resembles the cell in Figure S3A. 7_20240523 behaves like C7: sine ROI 2 is 93 to 94% smaller and both ROIs depolarize. The claims file requires labels from the dataset, so the block stands. Choosing C7 by its result would be circular. The Figure 5 legend also cites 12 sessions, while these cells have at most 5 per rate.

10. **[does not affect a conclusion] No bleaching correction for 001030 in `figs2-depolarization-reversible`** (cell 74). F2 requires it. Without it, 001030 contributes 0/0 sessions, although c7 and c8 show the block in cell 49. Adding both as passes gives 11/14 (79%), still below 90%.

11. **[does not affect a conclusion] O4 (b) flags sessions with no depolarization** (`finish`; cell 43). Four of the five flagged modulated sessions have a mean dF below F0. When the recording is too short after the stimulus, the code silently uses O4 (a) instead. The fifth session keeps the outcome partial.

12. **[does not affect a conclusion] Vehicle change is inferred from pauses** (`change_time`). The rule is stated. It is weak for 13_20240731 (167 s) and ambiguous for 14_20240801 (320 and 327 s).

13. **[does not affect a conclusion] Unscaled fits hit the author's 20-us limit** (`fit_kinetics`; cell 102). This happens in 5 to 9 of 68 values, so those means reflect the limit. The adopted fits have none.

14. **[does not affect a conclusion] Labelling.** The 5-SD row in cell 76 is called a "reading", but the criterion calls it a variant. The 1-ms smoothing in `find_aps` is a stated assumption and is supported by the TTX control (0% false APs, against 35% without it).

**Claims file against the paper:** I found no misreading that changes an outcome.

**Helper checks on synthetic data:**
- `find_aps` found 4 of 4 APs, and none on a bare plateau.
- `fit_kinetics` recovered 0.70 and 0.90 us.
- `loess` with the sine regression recovered a slope of 10.0 for a true 10.
- There is no train/test split, so leakage does not arise.

## C. Could not check

- **Delivered field:** it needs the oscilloscope calibration by frequency, which is not in the files' text. A table showing which calibration factor would bring each threshold claim into tolerance would show how much depends on it.
- **Pixel-level steps:** I did not download data, so copies, relabelled neurons, unlit images and reversed files rest on the printed outputs. These look consistent.
- **Relabelled neurons:** results with the original subject names are not shown. By my count `fig1-pure-sine-excites-all` would still fail (16/18 at 20 kHz).
- **Reference region:** it stands in for the paper's debris ROI and is only drawn. Its trace during the pulse would show whether it really does not react.
- **Figure 4 with all 22 sets, and `fig4` claims at 40 V only:** adding these rows would settle B8.
- **C8:** full-size images of the nine cells beside Figure S3A would allow a match by shape.
- **Figures 1 to 6:** their images are not under `paper/`, so nothing read only from them could be compared.

## End of run

26 turns, 4 minutes, $2.28 at API prices, result: success.
