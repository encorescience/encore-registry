# schoppik-2017 · verifier-1 · run 52076790146

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '/dev/null' | head -80; wc -c *
```

```
Exit code 1
.:
total 2792
drwxr-xr-x 6 runner runner     4096 Dec 27 08:04 .
drwxr-xr-x 8 runner runner     4096 Dec 27 08:04 ..
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 07:44 .bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 07:44 .bashrc
drwxr-xr-x 5 runner runner     4096 Dec 27 08:04 .claude
-rw-r--r-- 1 runner runner        0 Dec 27 08:03 .env
-rw-r--r-- 1 runner runner        0 Dec 27 08:03 .env.development
-rw-r--r-- 1 runner runner        0 Dec 27 08:03 .env.development.local
-rw-r--r-- 1 runner runner        0 Dec 27 08:03 .env.local
-rw-r--r-- 1 runner runner        0 Dec 27 08:03 .env.production
-rw-r--r-- 1 runner runner        0 Dec 27 08:03 .env.production.local
-rw-r--r-- 1 runner runner        0 Dec 27 08:03 .env.test
-rw-r--r-- 1 runner runner        0 Dec 27 08:03 .env.test.local
drwx------ 2 runner runner     4096 Dec 27 08:04 .git
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 07:44 .gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 07:44 .github
-rw-r--r-- 1 runner runner        0 Dec 27 08:03 .gitmodules
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; cat schoppik-2017.yaml
```

```
<persisted-output>
Output too large (44.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/31bdd334-ee18-4f2e-a7be-dabbe7fdb910/tool-results/bppw38xhi.txt

Preview (first 2KB):
total 100
drwxr-xr-x 2 runner runner  4096 Dec 27 08:03 .
drwxr-xr-x 6 runner runner  4096 Dec 27 08:04 ..
-rw-r--r-- 1 runner runner 93581 Dec 27 08:03 10.1523-jneurosci.1711-17.2017.txt
# Claims for Schoppik et al. (2017), Journal of Neuroscience, doi:10.1523/jneurosci.1711-17.2017.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the full text in PubMed Central as served by Europe PMC (PMC5700419, open access
# JATS, flattened to paper/10.1523-jneurosci.1711-17.2017.txt): main text, Methods and figure
# legends. The supplement is six movies (Figures 2-1, 2-2, 7-1, 7-2, 9-1, 9-2); their legends are
# in the text and were read, the movies were not seen. No PDF was supplied, so the figures were
# not seen, only their legends and the Results sentences that cite them.
#
# Code: the paper links none. It names "custom MATLAB scripts" for the behavior and LabView
# software for the eye tracking, and gives no address for either, or for the model.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat schoppik.py
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/31bdd334-ee18-4f2e-a7be-dabbe7fdb910/tool-results/bl8ze2b7k.txt

Preview (first 2KB):
"""Loading and measures for Schoppik et al. (2017), doi:10.1523/jneurosci.1711-17.2017.

Data: Zenodo record 3372782 (doi:10.5281/zenodo.3372782), read in place over HTTP. The four
tar.gz archives cannot be opened at a chosen member, so each is streamed once from start to end
with parallel range requests, decompressed on the fly, and reduced to what the analysis uses.
Nothing is written to disk. The MD5 of each archive is computed on the way and compared with the
record's.

Where the parameters come from ("Methods" is the paper's; "claims file" is claims/schoppik-2017.yaml):

- STEP_NOSE_UP, STEP_NOSE_DOWN: "the first three steps away from the horizontal meridian" (Methods,
  Behavior), found in the table's own velocity (data check) and used by the deposited
  makeLesionFigure.m as steps 1:3 and 13:15.
- Tilt velocity: differentiated position, 4-pole Butterworth low-pass at 3 Hz (Methods, Behavior).
  Filter run forwards and backwards (`filtfilt`), as the deposited markNewSteps.m does.
- Peak window 0.375 to 1.0 s after step onset (Methods, Behavior).
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json
nb=json.load(open('reproduce_schoppik_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT\n'+''.join(o['text']))
        elif 'data' in o:
            print('--DATA',list(o['data']), ''.join(o['data'].get('text/plain',''))[:6000])
        else: print('--ERR',o)
E
python3 $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 50000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/31bdd334-ee18-4f2e-a7be-dabbe7fdb910/tool-results/b1zlb6uv7.txt

Preview (first 2KB):
  1954  18049 136939 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Schoppik et al. (2017) from Zenodo record 3372782

Paper: Schoppik D et al. (2017). Gaze-Stabilizing Central Vestibular Neurons Project Asymmetrically to
Extraocular Motoneuron Pools. *Journal of Neuroscience*.
[doi:10.1523/jneurosci.1711-17.2017](https://doi.org/10.1523/jneurosci.1711-17.2017). The claims
file was written from the full text in PubMed Central (PMC5700419), main text, Methods and legends;
the figures and movies were not seen.

Dataset: [Zenodo record 3372782](https://doi.org/10.5281/zenodo.3372782). The paper cites no version.
This record is the only version of its concept (3372781), so it is the one pinned. It holds four
archives (anatomy, behavior, chr2, lesion), the authors' MATLAB code and a README. All files are read
over HTTP and nothing is saved. The MD5 of each is checked below. The code is part of the record. It is
used for the lists of fish in each figure, for the model's rate function (`ratefn.mat`) and as a
[... 26 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "schoppik-2017.yaml",
 "limit": 420
}
```

```
1	# Claims for Schoppik et al. (2017), Journal of Neuroscience, doi:10.1523/jneurosci.1711-17.2017.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
3	# 2026-12-27, protocol as stated in docs/protocol.md.
4	#
5	# Text read: the full text in PubMed Central as served by Europe PMC (PMC5700419, open access
6	# JATS, flattened to paper/10.1523-jneurosci.1711-17.2017.txt): main text, Methods and figure
7	# legends. The supplement is six movies (Figures 2-1, 2-2, 7-1, 7-2, 9-1, 9-2); their legends are
8	# in the text and were read, the movies were not seen. No PDF was supplied, so the figures were
9	# not seen, only their legends and the Results sentences that cite them.
10	#
11	# Code: the paper links none. It names "custom MATLAB scripts" for the behavior and LabView
12	# software for the eye tracking, and gives no address for either, or for the model.
13	#
14	# Data the paper used. Larval zebrafish, 2 to 11 days post fertilization (dpf).
15	# - Anatomy (Figs 1 to 4). Confocal stacks of Tg(-6.7FRhcrtR:gal4VP16) fish on Tg(isl1:GFP); 27
16	#   singly labeled, traced vestibular neurons (5 to 7 dpf); 20 electroporated wild-type fish with
17	#   singly labeled neurons; one fish with two neurons traced at 5 and 11 dpf; synaptophysin puncta.
18	# - Tilts and lesions (Fig 5). Torsional angle of the left eye at 200 Hz, in the dark, with
19	#   platform velocity and acceleration. 10 cycles of 10 degree steps, 0 to -60, -60 to 60 and back
20	#   to 0 degrees (positive is nose-down), peak velocity 35 degrees/s, 5 s between steps. Laser
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "schoppik-2017.yaml",
 "offset": 421
}
```

```
421	    peak over the first 2 s, as for torsion.
422	- id: fig7c-panneuronal-eyes-down
423	  statement: With channelrhodopsin in all neurons, light on the region of the vestibular nucleus also
424	    rotates the eyes downward, in all 6 fish.
425	  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
426	    4; Figure 7C
427	  quote: In all fish tested ( n = 6), we evoked downward eye rotations in the torsional plane
428	    corresponding to nose-up tilts
429	  criterion: Each fish's average response to the 100 ms flash (Figure 7C legend), peak over the first 2 s
430	    (Methods). The legend and Movie 7-2 say that one fish's trace has a downward lobe where the
431	    tracker failed on a nasal movement, before the torsional response shows. So LIGHT-SIGN (a) and (b)
432	    are both run, and for that fish the sign is also taken after the lobe. Reproduced when all 6 fish
433	    are eyes-down, allowing that one fish to be judged after its lobe; partially reproduced when 4 or
434	    5 are.
435	- id: text-panneuronal-smaller
436	  statement: The downward rotation evoked by activating all neurons is smaller than that evoked by
437	    activating the labeled vestibular neurons alone.
438	  source: Discussion, paragraph 2; Figure 7B and 7C
439	  quote: it could explain the smaller downward eye movement we saw after collective activation of all
440	    neurons
[... 223 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "schoppik.py"
}
```

```
1	"""Loading and measures for Schoppik et al. (2017), doi:10.1523/jneurosci.1711-17.2017.
2	
3	Data: Zenodo record 3372782 (doi:10.5281/zenodo.3372782), read in place over HTTP. The four
4	tar.gz archives cannot be opened at a chosen member, so each is streamed once from start to end
5	with parallel range requests, decompressed on the fly, and reduced to what the analysis uses.
6	Nothing is written to disk. The MD5 of each archive is computed on the way and compared with the
7	record's.
8	
9	Where the parameters come from ("Methods" is the paper's; "claims file" is claims/schoppik-2017.yaml):
10	
11	- STEP_NOSE_UP, STEP_NOSE_DOWN: "the first three steps away from the horizontal meridian" (Methods,
12	  Behavior), found in the table's own velocity (data check) and used by the deposited
13	  makeLesionFigure.m as steps 1:3 and 13:15.
14	- Tilt velocity: differentiated position, 4-pole Butterworth low-pass at 3 Hz (Methods, Behavior).
15	  Filter run forwards and backwards (`filtfilt`), as the deposited markNewSteps.m does.
16	- Peak window 0.375 to 1.0 s after step onset (Methods, Behavior).
17	- Fish of each figure: the lists in the deposited makeLesionFigure.m, makeChR2lesionsFig.m,
18	  makeBlueLightRespFigure.m and makeChR2paperfigs.m (Code.zip of the record).
19	- Light response: peak over the first 2 s; medians of 200 ms after and before (Methods, Optical
20	  activation and analysis).
[... 679 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p $TMPDIR/nb.txt | cut -c1-600 | head -c 29000
```

```
##### [0] markdown
# Reproducing Schoppik et al. (2017) from Zenodo record 3372782

Paper: Schoppik D et al. (2017). Gaze-Stabilizing Central Vestibular Neurons Project Asymmetrically to
Extraocular Motoneuron Pools. *Journal of Neuroscience*.
[doi:10.1523/jneurosci.1711-17.2017](https://doi.org/10.1523/jneurosci.1711-17.2017). The claims
file was written from the full text in PubMed Central (PMC5700419), main text, Methods and legends;
the figures and movies were not seen.

Dataset: [Zenodo record 3372782](https://doi.org/10.5281/zenodo.3372782). The paper cites no version.
This record is the only version of its concept (3372781), so it is the one pinned. It holds four
archives (anatomy, behavior, chr2, lesion), the authors' MATLAB code and a README. All files are read
over HTTP and nothing is saved. The MD5 of each is checked below. The code is part of the record. It is
used for the lists of fish in each figure, for the model's rate function (`ratefn.mat`) and as a
variant of the analysis.

The model and nothing else draws random numbers. Seeds are the CRC32 of `schoppik-2017/<claim>`.

| Claim | Status |
|---|---|
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^##### ' $TMPDIR/nb.txt | tr '\n' ' '; sed -n 415,760p $TMPDIR/nb.txt | cut -c1-900 | head -c 29500
```

```
2:##### [0] markdown 55:##### [1] code 78:##### [2] markdown 83:##### [3] code 156:##### [4] markdown 161:##### [5] code 221:##### [6] code 242:##### [7] code 269:##### [8] markdown 282:##### [9] code 310:##### [10] code 348:##### [11] code 370:##### [12] markdown 377:##### [13] code 402:##### [14] code 431:##### [15] markdown 448:##### [16] markdown 451:##### [17] code 532:##### [18] markdown 541:##### [19] markdown 549:##### [20] code 580:##### [21] markdown 590:##### [22] code 651:##### [23] markdown 654:##### [24] code 669:##### [25] markdown 676:##### [26] markdown 681:##### [27] code 707:##### [28] markdown 718:##### [29] code 745:##### [30] markdown 751:##### [31] code 809:##### [32] markdown 815:##### [33] code 846:##### [34] markdown 852:##### [35] code 892:##### [36] markdown 898:##### [37] code 922:##### [38] markdown 928:##### [39] code 957:##### [40] markdown 963:##### [41] code 993:##### [42] markdown 1003:##### [43] code 1064:##### [44] markdown 1074:##### [45] code 1087:##### [46] markdown 1093:##### [47] code 1150:##### [48] markdown 1156:##### [49] code 1198:##### [50] markdown 1203:##### [51] code 1233:##### [52] markdown 1239:##### [53] code 1271:##### [54] markdown 1281:##### [55] code 1321:##### [56] markdown 1327:##### [57] code 1357:##### [58] markdown 1363:##### [59] code 1383:##### [60] markdown 1395:##### [61] code 1420:##### [62] code 1451:##### [63] markdown 1458:##### [64] code 1493:##### [65] markdown 1503:##### [66] code 1540:##### [67] markdown 1543:##### [68] code 1559:##### [69] markdown 1564:##### [70] markdown 1567:##### [71] code 1580:##### [72] markdown 1585:##### [73] markdown 1588:##### [74] code 1597:##### [75] markdown 1609:##### [76] code 1635:##### [77] markdown 1641:##### [78] code 1680:##### [79] markdown 1686:##### [80] code 1726:##### [81] markdown 1732:##### [82] code 1764:##### [83] markdown 1771:##### [84] code 1838:##### [85] markdown 1848:##### [86] code high = [f for f in light["fish"] if f["ID"] in (20, 38, 40,
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 415,760p $TMPDIR/nb.txt | cut -c1-900 | tail -c +29500|head -c 29500
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -n 761,1100p $TMPDIR/nb.txt | cut -c1-900 | head -c 29500
```

```
print("\nPer fish, Methods reading, steps (a), pool (a):")
print(pd.DataFrame({"fish": tdb.Directory[pre].values, "before": a, "after": b, "decrease %": 100 * (1 - b / a)}).round(3).to_string(index=False))
stored = [np.median(np.array([rec[i]["gain"][[0, 1, 2, 12, 13, 14]] for i in ids]), 1) for ids in (pre, post)]
cut = 100 * (1 - stored[1] / stored[0])
print(f"\nFrom the gains stored in the files: {np.median(cut):.1f} +/- {s.mad(cut):.1f} %, p = {s.signed_rank(stored[0] - stored[1]):.2g}")
fig, ax = plt.subplots(figsize=(4, 3))
ax.plot([0, 1], [a, b], color="0.6"); ax.plot([0, 1], [np.median(a), np.median(b)], "k", lw=2)
ax.set_xticks([0, 1], ["before", "after"]); ax.set_ylabel("gain"); ax.set_title(f"14 fish, gain {min(b):.3f} to {max(a):.2f}"); plt.show()
--OUT
            method steps pool  decrease %  MAD  over fish %        p  p nose-up  p nose-down
           Methods     a    a        96.5  1.4         96.3 0.000122   0.000122     0.000122
           Methods     a    b        95.7  1.1         96.3 0.000122   0.000122     0.000122
           Methods     b    a        94.3  1.9         94.9 0.000122   0.000122     0.000122
           Methods     b    b        92.9  2.2         93.4 0.000122   0.000122     0.000122
    table velocity     a    a        96.3  1.6         96.1 0.000122   0.000122     0.000122
    table velocity     a    b        95.4  1.3         96.1 0.000122   0.000122     0.000122
    table velocity     b    a        94.5  1.8         94.5 0.000122   0.000122     0.000122
    table velocity     b    b        92.6  1.8         93.2 0.000122   0.000122     0.000122
              code     a    a          95    3         95.4 0.000122   0.000122     0.000122
              code     a    b        94.2  3.5         94.2 0.000122   0.000122     0.000122
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 761,1100p $TMPDIR/nb.txt | cut -c1-900 | tail -c +29500|head -c 29500
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -n 1101,1500p $TMPDIR/nb.txt | cut -c1-900 | head -c 29500
```

```
sig = pos7a[pos7a.p_signed_rank < 0.05]
print(sig[SHOW].sort_values(["pulses", "fish"]).round(3).to_string(index=False))
for name in ("peak", "peak_trials", "peak_200ms", "d"):
    up = sig[sig[name] < 0]
    print(f"  {name}: eyes-down in {len(sig) - len(up)} of {len(sig)} significant responses; not in", list(zip(up.fish, up.pulses)))
print("Fish with a significant response at some duration:", sorted(sig.fish.unique()), "; at 25 trials or more; rank sum test:", sorted(pos7a[pos7a.p_rank_sum < 0.05].fish.unique()))
--OUT
(a) 100 ms flash, fish with at least 25 trials:
 fish  pulses  n  peak  peak_pos  peak_trials     d  p_signed_rank  p_rank_sum  speed  t_peak
    3   10000 39 2.436     2.436        2.806 1.042            0.0       0.000 12.411    0.16
    4   10000 56 4.240     4.240        5.293 1.129            0.0       0.000 23.880    0.18
    5   10000 72 4.647     4.647        4.753 2.311            0.0       0.000 25.962    0.18
    7   10000 82 7.595     7.595        8.994 3.290            0.0       0.000 44.571    0.18
    9   10000 35 0.930     0.930        3.232 0.297            0.0       0.019  3.611    1.98
   10   10000 49 1.168     1.168        1.297 0.751            0.0       0.000 -8.922    0.12
   11   10000 79 4.350     4.350        4.343 1.052            0.0       0.000 24.578    0.20
   13   10000 39 1.796     1.796        3.171 0.615            0.0       0.000  9.597    0.14
Fish without 25 trials at 100 ms: [14, 15]
 fish  pulses  n  peak  peak_pos  peak_trials     d  p_signed_rank  p_rank_sum  speed  t_peak
   15   10000 24 6.465     6.465        6.112 3.058            0.0         0.0 34.526    0.18
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1101,1500p $TMPDIR/nb.txt | cut -c1-900 | tail -c +29500|head -c 29500
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -n 1501,1960p $TMPDIR/nb.txt | cut -c1-900 | head -c 29500
```

```
the middle third as the gap, which is used here on the deposited images.

##### [66] code
wide = {}
for i, r in box.iterrows():
    roi = anat["mips"][int(r.image)][int(r.ypos):int(r.ypos + r.ysize), int(r.xpos):int(r.xpos + r.xsize)].astype(float)
    k = len(roi)
    wide[i] = (roi[:k // 3].mean() + roi[2 * k // 3:].mean()) / 2 / roi[k // 3:2 * k // 3].mean()
for fixed in (True, False):
    x = as_drawn(fixed)
    print("Types and brightness", "as in the code" if fixed else "as in the table", "; n =", len(x))
    for name in ("peak", "peak_trials", "d", "peak_200ms"):
        rho, p = stats.spearmanr(x.mlf, x[name])
        rho2, p2 = stats.spearmanr([wide[{120: 123, 123: 120}.get(i, i) if fixed else i] for i in x.index], x[name])
        rho3, p3 = stats.spearmanr(x[x.type == 2].mlf, x[x.type == 2][name])
        print(f"  {name:12s} rho = {rho:.3f}, p = {p:.3f} | gap over the full width: {rho2:.3f}, {p2:.3f} | 12 or 13 sparse fish only: {rho3:.2f}, {p3:.2f}")
x = as_drawn(True)
print("Leaving one fish out, measure d: rho", *(round(v, 2) for v in np.quantile([stats.spearmanr(x.drop(i).mlf, x.drop(i).d)[0] for i in x.index], [0, 1])))
print("Brightness ratio, sparse fish:", x[x.type == 2].mlf.min().round(2), "to", x[x.type == 2].mlf.max().round(2), "; empty fish:", x[x.type == 0].mlf.min().round(2), "to", x[x.type == 0].mlf.max().round(2))
fig, ax = plt.subplots(figsize=(4.5, 3.2))
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1501,1960p $TMPDIR/nb.txt | cut -c1-900 | tail -c +29500|head -c 29500
```

```
eproduced
      cosine   tau 1.5 ms smaller  (a) presynaptic  whole run, 1 ms      0.6331   0.5616   True 0.2887 0.7118    29 0.0000 reproduced
      cosine   tau 1.5 ms smaller  (a) presynaptic      step, 10 ms      0.9164   0.8879   True 0.7816 0.9336    29 0.0000 reproduced
      cosine   tau 1.5 ms smaller  (a) presynaptic whole run, 10 ms      0.9429   0.9206   True 0.8400 0.9544    29 0.0000 reproduced
      cosine   tau 1.5 ms smaller (b) postsynaptic       step, 1 ms      0.5294   0.4792   True 0.2199 0.6298    29 0.0000 reproduced
      cosine   tau 1.5 ms smaller (b) postsynaptic  whole run, 1 ms      0.6331   0.5755   True 0.3030 0.7190    29 0.0000 reproduced
      cosine   tau 1.5 ms smaller (b) postsynaptic      step, 10 ms      0.9164   0.9119   True 0.8203 0.9515    29 0.0000 reproduced
      cosine   tau 1.5 ms smaller (b) postsynaptic whole run, 10 ms      0.9429   0.9373   True 0.8727 0.9646    29 0.0000 reproduced
      recorded tau 1.5 s  larger   (a) presynaptic       step, 1 ms      0.1889   0.2854  False 0.2458 0.2988    28 0.0005  partially
      recorded tau 1.5 s  larger   (a) presynaptic  whole run, 1 ms      0.0304   0.1574  False 0.1277 0.1680    28 0.0005  partially
      recorded tau 1.5 s  larger   (a) presynaptic      step, 10 ms      0.2724   0.3319  False 0.3015 0.3409    27 0.0000  partially
      recorded tau 1.5 s  larger   (a) presynaptic whole run, 10 ms      0.0335   0.1747  False 0.1460 0.1841    25 0.0005  partially
      recorded tau 1.5 s  larger  (b) postsynaptic       step, 1 ms      0.1889   0.1719   True 0.1470 0.1794    28 0.0137 reproduced
      recorded tau 1.5 s  larger  (b) postsynaptic  whole run, 1 ms      0.0304   0.0272   True 0.0215 0.0291    29 0.0068 reproduced
      recorded tau 1.5 s  larger  (b) postsynaptic      step, 10 ms      0.2724   0.2700   True 0.2517 0.2755    25 0.0068 reproduced
      recorded tau 1.5 s  larger  (b) postsynaptic whole run, 10 ms      0.0335   0.0334   True 0.0277 0.0353    2
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/im.py <<'E'
import json,base64,os
nb=json.load(open('reproduce_schoppik_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    for j,o in enumerate(c.get('outputs',[])):
        d=o.get('data',{}).get('image/png')
        if d:
            p=f"{os.environ['TMPDIR']}/i{i}_{j}.png"; open(p,'wb').write(base64.b64decode(d)); print(p)
E
python3 $TMPDIR/im.py; curl -s https://zenodo.org/api/records/3372782 | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d['metadata']['title'],d['metadata'].get('version'),d['metadata'].get('description'),d['metadata'].get('related_identifiers'))
for f in d['files']:print(f['key'],f['size'],f['checksum'])"
P=paper/*.txt
grep -n -i -E "torsion|butterworth|375|gain|first three|1\.8|95%|tau|time constant|1\.5|at least 25|200 ms|MLF was|summed|rejected|median abso|ratio|decrease in|\.45|nVII|n = 5|asymptot|saccade" $P | cut -c1-1800
```

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i -E "fsspec|h5py|imagecodecs|numba|isal|tifffile|scipy|pandas|numpy"
```

Result: the fetched text is not kept.

```
(Bash completed with no output)
```

**Agent**

I've read the notebook, helper module and claims file in full. Next I'm looking at the figures, the paper's Methods and the archive's file list.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/i43_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/i11_1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
P=paper/10.1523-jneurosci.1711-17.2017.txt; wc -l $P; grep -n -E "^(Behavior|Lesions|Anatomy|Model|Optical|Experimental|Materials|Results|Discussion|Fish)" $P | cut -c1-100; python3 - <<'E'
t=open('paper/10.1523-jneurosci.1711-17.2017.txt').read()
i=t.find('Materials and Methods'); j=t.find('Results',i+100)
print(i,j); print(t[i:i+27000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://zenodo.org/api/records/3372782 | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d['metadata'].get('version'),d['metadata'].get('notes'),d['metadata'].get('related_identifiers'),d['conceptrecid'])
for f in d['files']:print(f['key'],f['size'],f['checksum'])"; curl -s "https://zenodo.org/api/records/3372782/files/anatomy.tar.gz/container" | head -c 300; python3 -c "import numpy,scipy,numba" ; ls docs 2>&1
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
P=paper/10.1523-jneurosci.1711-17.2017.txt; grep -n -i -E "positive|eyes-down|eyes down|downward|eyes-up|nose-up" $P | cut -c1-1500 | head -60; echo =====; grep -n -i -E "sign |convention|eyes-down|eyes-up|counter" $TMPDIR/nb.txt schoppik.py | cut -c1-250; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy 2>&1 | tail -2
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1523-jneurosci.1711-17.2017.txt').read()
i=t.find('## Experimental design'); print(t[i:i+1800])
i=t.find('Labeled vestibular neurons are collectively necessary'); print(t[i:i+9000])
E
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1523-jneurosci.1711-17.2017.txt').read()
i=t.find('collectively activated'); print(t[i:i+11000])
E
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1523-jneurosci.1711-17.2017.txt').read()
i=t.find('A simple model shows'); print(t[i:i+15000])
E
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/pip -q install pandas numba fsspec h5py imagecodecs tifffile isal matplotlib aiohttp 2>&1 | tail -2
grep -n -E '"traces"|_trace_paths|\.traces|shift=|intensit.*sum|maximum' $TMPDIR/nb.txt schoppik.py | cut -c1-200
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, schoppik as s
from scipy import stats
# gain synthetic
t=s.T_STEP
def rec(sign,noise,g=0.3,seed=0):
    r=np.random.default_rng(seed); ph=np.tile(np.arange(1,25),10)
    v=np.where((t>.4)&(t<.9),35*g*np.sin(np.pi*(t-.4)/.5),0); p=np.cumsum(v)*.005
    return dict(stepPhase=ph,posSteps=sign*p[None]+noise*np.cumsum(r.normal(size=(240,t.size)),1)*.05,rejected=np.zeros(240),table=np.ones((24,t.size)),eyeOffset=np.zeros(240),respsig=np.ones(240))
print('gain true .3', s.step_gains(rec(1,0))[:2], 'opposite', s.step_gains(rec(-1,0))[:2])
print('zero response, noise 1,4', np.median(s.step_gains(rec(1,1,0))), np.median(s.step_gains(rec(1,4,0))))
# light response
tt=-0.2+np.arange(261)*.02
x=np.random.default_rng(1).normal(0,.2,(40,261))+3*np.exp(-np.clip(tt-.06,0,None)/1)*(tt>.06)
r=s.light_response(x,tt); r2=s.light_response(x,tt,.06); print({k:round(r[k],3) for k in('peak','d','p_signed_rank')},{k:round(r2[k],3) for k in('peak','d')})
# model threshold reading
from scipy.stats import spearmanr
vel=s.raised_cosine(); rate=vel*2; pos=vel>0
def sim(size,k,rng,real):
    n=len(rate); sp=s._refractory((rng.random((size,n))<rate*1e-3).astype(np.uint8),2)
    tr=s._convolve(sp,np.exp(-1/1.5),10); sub=np.argsort(rng.random((80,size)),1)[:,:k]
    q=np.quantile(tr[sub].sum(1),.95) if real else np.quantile(tr.mean(0)*k,.95)
    o=s._refractory(s._pool(tr,sub,max(1.8,q)),2); return 1000*o[:,pos].sum()/80/pos.sum(), q, s._r2(rate[pos],o.sum(0)[pos].astype(float))
for real in (0,1):
    rng=np.random.default_rng(0)
    g=np.array([[np.mean([sim(z,k,rng,real) for _ in range(8)],0) for k in s.INPUTS] for z in s.SIZES])
    o=g[...,0]; m=o.mean(0); print('actual summed q95' if real else 'helper q95','out',m[::4].round(1),'peak',s.INPUTS[m.argmax()],'rho,p',[round(float(v),3) for v in spearmanr(s.INPUTS,m)],'rise',(m[14]-m[0]).round(1),(m[-1]-m[14]).round(1))
    print('  q95',g[-1,::4,1].round(2)); print('  indep: max over sizes',np.ptp(o,0).max().round(1),'min over inputs',np.ptp(o,1).min().round(1),'medians',np.median(np.ptp(o,0)).round(1),np.median(np.ptp(o,1)).round(1)); e=s.encodes_better(g[...,2]); print('  ',e)
E
$TMPDIR/v/bin/python $TMPDIR/t.py
```

**Agent calls Bash**

```bash
grep -n -i -E "eyes-down|positive" $TMPDIR/nb.txt | cut -c1-220; ls -la $TMPDIR/*.png; grep -n "traces\"\]\|\"traces\"" $TMPDIR/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/i66_1.png"
}
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
/tmp/claude-1001/nb.txt:109:anatomy: 637 files, 364 .jpg, 148 .tif, 34 .traces, 30 .xls, 29 .lsm, 26 .zip, 2 .csv
/tmp/claude-1001/nb.txt:120:/analysis MIPs has all the maximum intensity projections of traced cells that were used to make the calls as to where they projected.
/tmp/claude-1001/nb.txt:349:# The two-photon stacks of lesion.tar.gz: one channel each, shown as maximum projections of fish before ablation.
schoppik.py:281:    if base.endswith(".traces"):
schoppik.py:282:        store.setdefault("traces", {})[name] = _trace_paths(tar.extractfile(member).read())
schoppik.py:317:def _trace_paths(data):
schoppik.py:490:def light_response(trials, t, shift=0.0):
gain true .3 [0.30563042 0.30563042] opposite [0.30563042 0.30563042]
zero response, noise 1,4 0.026966929968959732 0.10786771987583893
{'peak': 2.895, 'd': 2.672, 'p_signed_rank': 0.0} {'peak': 2.9, 'd': 2.716}
helper q95 out [ 1.4 21.8 57.3 82.5 78.1 74.9 69.8 64.6] peak 14 rho,p [0.439, 0.017] rise 77.5 -14.4
  q95 [0.26 0.79 1.32 1.85 2.39 2.9  3.41 3.96]
  indep: max over sizes 29.2 min over inputs 70.2 medians 23.9 85.2
   {'r2_30': np.float64(0.15543737349368966), 'r2_180': np.float64(0.530416130823765), 'rho': np.float64(1.0), 'p': np.float64(0.0), 'wins': 29, 'verdict': 'reproduced'}
actual summed q95 out [ 1.4 21.8 48.6 49.3 49.8 48.3 46.3 47.1] peak 17 rho,p [0.308, 0.104] rise 47.9 -2.2
  q95 [0.56 1.29 1.97 2.51 3.08 3.62 4.13 4.68]
  indep: max over sizes 2.8 min over inputs 48.3 medians 0.6 48.5
   {'r2_30': np.float64(0.1408976128711428), 'r2_180': np.float64(0.45258633106037266), 'rho': np.float64(1.0), 'p': np.float64(0.0), 'wins': 29, 'verdict': 'reproduced'}
```

```
36:| fig7a-activation-eyes-down | tested |
41:| fig7c-panneuronal-eyes-down | tested |
150:Columns of behavDB - Sheet1.csv: ['ID', 'Use', 'Directory', 'Filename', 'Manipulation (0 is none or baseline; 1 is post; 2 is 24hrs post)', 'Genotype', 'Age', 'Notes on Genotype', 'Acc', 'Vel', 'Step', 'ISI', 'Starti
257:print("Fish with a positive difference at shift 0:", sum(displacement(i) > 0 for i in s.VN_PRE), "of", len(s.VN_PRE))
265:Fish with a positive difference at shift 0: 17 of 17
546:> Of 27 singly labeled vestibular neurons, 23 have a collateral to nIV (nose-up/eyes-down type) and
904:    print(f"   change {rise.round(0).tolist()} %, median {np.median(rise):.1f} +/- {s.mad(rise):.1f} (positive is a larger range), unsigned {np.median(np.abs(rise)):.1f}; p = {s.signed_rank(a - b):.3f}; any 5 of 6 fi
913:   change [-11.0, 220.0, 70.0, -24.0, -66.0, 85.0] %, median 29.5 +/- 54.5 (positive is a larger range), unsigned 68.1; p = 0.688; any 5 of 6 fish 0.312 to 1.000
915:   change [-9.0, 231.0, 73.0, -24.0, -68.0, 82.0] %, median 32.4 +/- 53.0 (positive is a larger range), unsigned 70.4; p = 0.688; any 5 of 6 fish 0.312 to 1.000
1067:Traces are the authors' accepted trials, aligned to the trial start, in degrees, eyes-down positive.
1070:(a) the largest deviation of either sign, (b) the largest eyes-down one (`peak_pos`). `d` is the
1088:### fig7a-activation-eyes-down
1105:    print(f"  {name}: eyes-down in {len(sig) - len(up)} of {len(sig)} significant responses; not in", list(zip(up.fish, up.pulses)))
1143:  peak: eyes-down in 18 of 19 significant responses; not in [(10, 1000)]
1144:  peak_trials: eyes-down in 18 of 19 significant responses; not in [(10, 1000)]
1145:  peak_200ms: eyes-down in 19 of 19 significant responses; not in []
1146:  d: eyes-down in 19 of 19 significant responses; not in []
1290:print("Displacement (um; vertical up positive):")
1299:Displacement (um; vertical up positive):
1322:### fig7c-panneuronal-eyes-down
[... 9 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, schoppik as s
from scipy.stats import spearmanr
scale,seed=float(sys.argv[1]),int(sys.argv[2])
vel=s.raised_cosine(); rate=vel*scale; pos=vel>0; n=len(rate); rng=np.random.default_rng(seed)
def sim(size,k):
    sp=s._refractory((rng.random((size,n))<rate*1e-3).astype(np.uint8),2)
    tr=s._convolve(sp,np.exp(-1/1.5),10); sub=np.argsort(rng.random((80,size)),1)[:,:k]
    q=np.quantile(tr[sub].sum(1),.95); o=s._refractory(s._pool(tr,sub,max(1.8,q)),2)
    return 1000*o[:,pos].sum()/80/pos.sum()
o=np.array([[np.mean([sim(z,k) for _ in range(20)]) for k in s.INPUTS] for z in s.SIZES]); m=o.mean(0)
r=spearmanr(s.INPUTS,m)
print(f"scale {scale} seed {seed} rho {r[0]:.3f} p {r[1]:.3f} rise {m[14]-m[0]:.1f} {m[-1]-m[14]:.1f} peak {s.INPUTS[m.argmax()]} out {m[::4].round(1)} indep {np.ptp(o,0).max():.1f}<{np.ptp(o,1).min():.1f}")
E
for a in "2 1" "2 2" "2 3" "1 1"; do timeout 170 $TMPDIR/v/bin/python $TMPDIR/t2.py $a & done; wait
```

```
scale 1.0 seed 1 rho 0.974 p 0.000 rise 42.8 4.9 peak 30 out [ 0.4  6.1 17.9 33.8 47.5 46.6 47.8 48. ] indep 1.9<47.5
scale 2.0 seed 1 rho 0.307 p 0.105 rise 47.8 -1.9 peak 17 out [ 1.5 21.9 48.5 49.2 49.8 48.1 46.2 47.4] indep 1.3<48.4
scale 2.0 seed 2 rho 0.311 p 0.100 rise 47.8 -1.9 peak 17 out [ 1.5 22.  48.5 49.2 49.8 48.2 46.3 47.4] indep 1.2<48.2
scale 2.0 seed 3 rho 0.321 p 0.089 rise 47.7 -1.8 peak 17 out [ 1.5 22.  48.5 49.1 49.8 48.2 46.1 47.4] indep 1.6<48.6
```

**Agent calls Bash**

```bash
grep -c '^- id:' schoppik-2017.yaml; grep -c '| tested |' $TMPDIR/nb.txt; grep -c '| blocked' $TMPDIR/nb.txt
```

```
32
24
8
```

**Agent**

# Verifier report, round 1: Schoppik et al. 2017

The claims file has 32 claims. The notebook tests 24 and blocks 8.

- **Tested (24):** I judge 23 reproduced and 1 not reproduced.
- **Blocked (8):** I agree with all 8, but text-sparse-fish-niv-collaterals could be partly tested.
- **Weakest reproduced claims:** fig8c-output-saturates-with-inputs, fig7d-mlf-predicts-response, text-no-vertical-component and text-basal-activity-keeps-advantage.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1-labeled-population | blocked (metadata_insufficient) | Stacks of the line exist (cell 11), but they have one channel and no facial-nucleus border in the Kaede-only fish. No count is deposited. |
| fig1-axons-reach-niii-and-niv | blocked (data_missing) | The two-colour KillerRed/isl1 stacks are absent. Midline crossing and the ascending bundle are visible in cell 11; branch endings on motoneurons are not testable. |
| fig2-majority-project-to-niv | reproduced | Cell 20: 27 cells, 23 with and 4 without a nIV collateral. This re-reads the authors' own class column. |
| text-ascending-only | not_reproduced (low confidence) | Cell 22 finds 0 cells with a caudal run over 50 µm, against 2 expected. The two cells over 30 µm (10, 18) are not consistent across ages. |
| fig3-niv-collateral-stable | reproduced | Cell 27: cells 10, 18 and 19 keep their class at 5 and 11 dpf. Cells 18 and 19 are the with/without pair. |
| text-electroporated-niv | blocked (data_missing) | Cell 10 finds no matching file or table entry. |
| fig4-presynaptic-puncta | blocked (data_missing) | Same search; no synaptophysin or retrograde-fill files. |
| fig5b-vestibular-ablation-gain | reproduced | Main reading 96.5 ± 1.4%, within 94.5 ± 3.5. p = 1.2e-4 overall and for each direction (cell 31). |
| text-postlesion-up-down-equal | reproduced | 0.0142 and 0.0133, both within tolerance; rank sum p = 0.80 (cell 33). |
| fig5c-facial-lesion-gain | reproduced (weak) | p = 0.44 with 6 fish (cell 35). One fish changes by −265%, and power is very low. |
| fig5c-facial-lesion-range | reproduced (weak) | p = 0.69 with 6 fish (cell 37). Same power limit. |
| fig5d-nitroreductase-ablation | reproduced | 0.082 against 0.481, p = 0.008; p < 0.05 in all 16 readings (cell 39). |
| fig5d-killerred-ablation | reproduced | 0.047 against 0.295, p = 0.008; it holds with shared siblings too (cell 41). |
| text-saccades-spared | blocked (data_missing) | Only scattered notes; no video of a fish with a vestibular laser lesion (cell 10). |
| fig7a-activation-eyes-down | reproduced | All 8 fish with at least 25 trials at 100 ms have a positive peak (cell 47). Fish 15 (24 trials) agrees; fish 14 has no 100 ms data. Depends on the sign (B1). |
| fig7a-scales-with-duration | reproduced | Spearman p = 0.037 (peak) and rho = 1.0 (peak_trials). The fastest fish reaches 44.6 deg/s against 45 (cell 49). |
| fig7a-controls-no-response | reproduced | 0 of 3 fish respond at 100 ms, and 0 of 11 fish-duration pairs overall (cell 51). |
| fig7b-ablation-abolishes | reproduced | (1) p = 0.002, a 95% decrease; (2) p = 1.0 (cell 53). |
| text-no-vertical-component | reproduced (very weak) | All four vertical measures have p ≥ 0.31 with n = 6 (cell 55). See B5. |
| fig7c-panneuronal-eyes-down | reproduced | 6 of 6 fish positive; the fish with the lobe (−2.59 deg) still peaks at +4.05 (cell 57). Depends on B1. |
| text-panneuronal-smaller | reproduced | 1.33 against 4.46 deg, p = 0.0017. Reading (b) is also lower, p = 0.14 to 0.18 (cell 59). |
| text-sparse-fish-niv-collaterals | blocked (metadata_insufficient) | The counts 27 and 12 match, but only with the code's type changes (cells 62, 71). Collateral status is recorded for fish 126 only. See B6. |
| fig7d-sparse-activation | reproduced | Signed rank: 9 of 12 downward, tolerance 10 ± 1. Size 0.095 (peak) or 0.082 (d), inside 0.23 ± 0.16 (cell 64). |
| fig7d-mlf-predicts-response | reproduced (marginal) | Measure d gives rho = 0.406, p = 0.036; the lower limit is 0.405. The peak reading gives rho = 0.11 (cell 66). |
| fig8c-output-independent-of-population | reproduced | Largest range over sizes 26.8, below the smallest range over inputs, 73.5. Holds in all readings (cell 78). |
| fig8c-output-saturates-with-inputs | reproduced (low confidence) | The main reading meets the letter of the rule: rho = 0.495, p = 0.006, 82.0 > −13.9 (cell 80). Readings disagree; see B2. |
| fig8b-small-population-temporal-structure | reproduced | 29 of 29 input numbers in the main reading, at both bin widths (cell 82). Some other readings are partial. |
| fig8d-larger-population-encodes-better | reproduced | All 36 reading rows pass; R² is 0.153 for 30 neurons and 0.523 for 180 (cell 84). |
| text-basal-activity-keeps-advantage | reproduced (fragile) | Main reading, step window, 1 ms: 0.380 falls to 0.371 and the ordering holds (cell 86). See B7. |
| fig9-early-laser-ablation-swim-bladder | blocked (data_missing) | No counts or images at 144 hpf. |
| text-early-nitroreductase-swim-bladder | blocked (data_missing) | Same. |
| text-late-ablation-swim-bladder-normal | reproduced | I see a bladder in all 17 laser-lesioned, 5 nfsb and 5 KillerRed fish in the cell 43 images. |

Outcomes for the model claims rest on the claims file's preferred combination, tau 1.5 ms with the larger threshold. They should be marked as resting on an assumption.

## B. Problems

1. **[affects a conclusion] The eyes-down sign is assumed and never checked (cells 44, 47, 57, 64).**
   - Cell 7 shows that nose-down tilts give *positive* eye displacement in 17 of 17 fish. A compensatory response to nose-down should be eyes-up.
   - Unless `posSteps` and the light traces (`rawdata`, `resp`) use opposite signs, a positive light response would be eyes-up.
   - The notebook does not mention this conflict. It bears on fig7a-activation, fig7c, fig7d-sparse and the direction in fig7b.
   - The Figure 7A legend supports "positive is eyes-down" for the plot, not for the stored arrays.

2. **[affects a conclusion] The model threshold is not the one the claims file states (`simulate`).**
   - The claims file asks for the 95th percentile of the summed input. The helper uses the population-mean trace times the number of inputs, as in `modelpSam2.m`. This gives a lower threshold.
   - The docstring discloses this, but the literal reading was not run.
   - I ran it with the helper's functions, the cosine profile, 2 spikes/degree, 20 runs per cell and three seeds. Output rises to about 49 by 10 inputs, then stays flat.
   - Spearman rho is 0.31 to 0.32 with p = 0.09 to 0.11, so fig8c-output-saturates **fails its rule**, although the curve looks more asymptotic than the notebook's.
   - At 1 spike/degree it passes (rho = 0.97).
   - fig8c-output-independent still passes. fig8d also passed in an 8-run check.

3. **[affects a conclusion] The main-reading curve in fig8c-output-saturates is not asymptotic (cell 80).** Output peaks at 14 inputs (86.1) and falls to 69.6 at 30. The rule passes because a decline counts as a "slower rise". The notebook's other readings range from "not" (tau 1.5 s, larger) to "partially" (tau 1.5 ms, smaller).

4. **[affects a conclusion] fig7d-mlf rests on a substitution and a narrow margin (`mlf_ratio`, cells 65, 66).**
   - The Methods use an image that *sums* slices. The notebook uses the deposited maximum projections, as the README calls them, and does not say this is a departure.
   - With the table's types and the full-width gap, d gives rho = 0.22, p = 0.26.
   - `peak_200ms` (rho = 0.458) is not a size reading in the claims file and should not support the verdict.

5. **[affects a conclusion] text-no-vertical-component has little power and uses other fish (cell 55, `eye_track`).**
   - None of the six videos is from the ten Figure 7A fish. Genotypes and flash durations are not printed.
   - Six fish can reach p < 0.05 only if all move the same way.
   - The two trackers disagree in sign for the strongest responder, fish 108 (box −2.6 µm, iris +8.4 µm).
   - `eye_track` was not validated on a known displacement.

6. **[affects a conclusion] text-sparse-fish-niv-collaterals was blocked without examining the images (cells 71, 72).** The README says the analysis MIPs "were used to make the calls as to where they projected". Cell 61 already loads a MIP for every fish in the table. They were neither shown nor assessed.

7. **[affects a conclusion] text-basal-activity depends on the window and bin.** In the main model with presynaptic basal activity, R² falls only for the step window at 1 ms. It rises in the other three combinations, which are "partially".

8. **[affects a conclusion] text-ascending-only uses the author's own geometry and thresholds (cell 22).**
   - The 30, 50 and 75 µm limits and the 8 and 40 µm bands have no source.
   - The method was not tested on a trace with a known descending branch.
   - The 34 `.traces` files are parsed by the helper but never used. They could show untransferred branches.

9. **[does not affect a conclusion] The longest-flash reading of fig7d-sparse was not run.** The claims file asks for it. Cell 64 only prints that fish 51, 52, 56 and 57 have a 250 ms flash.

10. **[does not affect a conclusion] Trial-start alignment is unproven for four of the twelve sparse fish (115, 117, 124, 126).** Cell 18 says their group's responses are too small to show it. Light also starts about 0.06 s into the "after" window, and the `shift` argument is never used. This dilutes d slightly, which matters for the 0.406 against 0.405 margin in fig7d-mlf.

11. **[does not affect a conclusion] The facial group has 6 fish, not 5, and most have small ranges.** Cell 37 shows five of six with a pre-lesion range under 10 degrees, the paper's exclusion limit for lesioned fish. The notebook does not comment on this.

12. **[does not affect a conclusion] `step_gains` ignores direction.** It takes the absolute eye position. In my synthetic test, an eye moving the wrong way got the same gain (0.306) as a correct one, and pure noise gave a positive gain. This inflates post-lesion gains, so it works against fig5b.

13. **[does not affect a conclusion] The 25-trial rule is not met in fig7b.** Only 1 of 10 fish before and 0 of 10 after have 25 accepted trials. Cell 53 prints this without discussing it.

14. **[does not affect a conclusion] The fig7a Spearman p = 0.037 is a t approximation on 5 points.** The exact value is 0.083 for `peak`. `peak_trials` passes exactly (0.017). The 45 deg/s match is one fish, not the median (18.2).

15. **[does not affect a conclusion] The geometric check in cell 20 does not separate the two classes.** Cells without a collateral also pass within 0.6 to 11.1 µm of a nIV soma. The notebook does not say so, and fig2 rests on the authors' labels alone.

16. **[does not affect a conclusion] The bladder contrast ratio has no uninflated control (cell 43).** The verdict rests on looking at the images, taken shortly before the post-ablation recordings.

17. **[does not affect a conclusion] One KillerRed sibling (recording 29) has no note of light exposure.** Cell 8 does say "nine of the ten".

I found no misreading of the paper in the claims file that changes an outcome.

## C. What I could not check

- **Archive contents.** Zenodo's API lists only the four archives, `Code.zip` and the README; sizes and MD5s match the helper. I relied on cell 10 for what is absent inside. A full folder listing would help.
- **Eye-angle sign.** Needed: raw torsion for one fish with both tilt and light recordings, or video frames beside the trace, plus the deposited code lines that set the sign.
- **Deposited code.** Fish lists, the absolute-value step, the threshold and the MLF box layout are attributed to it, but only a few lines are printed. Printing the cited lines would settle this.
- **Threshold with the recorded profile.** I had no `ratefn.mat`, so B2 uses the cosine profile. Needed: the grid with the percentile taken over each neuron's summed input.
- **MLF brightness from summed slices.** Needed: sum projections from raw stacks, if deposited for these fish.
- **Collaterals in the 12 sparse fish.** Needed: their MIPs displayed.
- **Descending axons.** Needed: plots of all 27 traces and the paths in the `.traces` files.
- **Vertical movement.** Needed: genotype and flash duration per video, and a synthetic-shift test of `eye_track`.

## End of run

32 turns, 4 minutes, $1.90 at API prices, result: success.
