# mccallum-2017 · author-revise-1 · run 51976509914

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/mccallum-2017/verifier-1-report.md; ls -R entries/mccallum-2017 paper questions | head -80; git log --oneline | head
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/61f535d9-cbdc-4997-9447-6746d885ed82/tool-results/by6r7sdum.txt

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
Sat Dec 26 16:54:01 UTC 2026
## A. Outcomes

I used the leading readings (T1, S1, R1, W1) where the claims file names them, and I note where other readings disagree. `docs/protocol.md` was not supplied, so I could not apply its rule for disagreeing readings. If that rule requires agreement, the claims marked † need another look. Of the 30 claims in the claims file, 16 were tested and 14 are blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig3c-two-groups | not_reproduced | No day is within both limits under T1/T2 × S1/S2 or any of five seeds. T1 S1 false-positive overlap is 0.86–0.91 for Group 1, against a limit of 0.0377 (cell 11). See B2 for the likely cause. |
| fig3d-group1-falls † | reproduced | Leading reading: −6.00 spikes/s, p = 3.3e-5, n = 11 (cell 17). All four T2 readings fall with p = 0.061–0.10 (partial), but T2 is mis-set (B1). |
| fig3d-group1-recovers † | reproduced | +4.40, p = 9.7e-5, n = 9 (cell 19). 12 of 16 readings reproduce. The four partial ones are all T2 with W2. |
| fig3d-group1-returns-to-baseline | not_reproduced | The criterion is judged on the leading reading only: −0.93 [−1.74, −0.11], p = 0.030 (cell 21). This is fragile: 13 of 16 readings give p ≥ 0.05, and so do thresholds of 4.5–6 SD. |
| fig3d-group2-rises | reproduced | +5.65, p = 5.0e-4. All 8 readings agree (cell 23). |
| fig3d-group2-recovers | reproduced | −3.99, p = 4.9e-4. All 16 readings agree (cell 25). |
| fig3d-group2-above-baseline † | partially_reproduced | +0.71, p = 0.063 (cell 27). Readings split 2 reproduced, 10 partial, 4 not reproduced. |
| fig3-hypoxia-repeatable-days | reproduced | Group 1 falls and Group 2 rises on all three days in every reading. Under T1, 11 of 11 events do both (cell 29). |
| table1-refractory-below-017 † | not_reproduced | T1 has 2 of 6 values below 0.17, with Group 1 at 0.45, 0.71 and 0.70 (cell 31). T2 has 5 of 6 (partial), but that rests on B1. |
| table2-group1-more-undetected | reproduced | Group 1 exceeds Group 2 on 3 of 
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 25000 docs/protocol.md | tail -c 23000
```

```
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25001 docs/protocol.md
```

```
nts.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
ls; ls attempts* claims* 2>/dev/null| grep -i mccallum; find . -name "*mccallum*" -not -path "./.git/*"; cat questions/mccallum-2017.yaml; cat entries/mccallum-2017/cnt_sort.py entries/mccallum-2017/cnt_rhd.py entries/mccallum-2017/entry.yaml entries/mccallum-2017/README.md
```

```
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
protocol.lock
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/mccallum-2017.yaml
```

```
<persisted-output>
Output too large (41.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/61f535d9-cbdc-4997-9447-6746d885ed82/tool-results/bghmmmgsb.txt

Preview (first 2KB):
# Claims for McCallum, Sui, Qiu, Marmerstein, Zheng, Eggers, Hu, Dai & Durand (2017), Scientific
# Reports, on SPARC dataset 48 (same title, version 1, doi:10.26275/t4ng-2zm6).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record as open-access JATS from Europe PMC (PMC5601469), with main
# text, Methods, legends and Tables 1 and 2, and the text of the Supplementary Information PDF
# (Supplementary Figures 1 to 7), both in paper/10.1038-s41598-017-10639-w.txt. No PDF or image
# was supplied, and attempts to fetch the figures from the publisher, PMC and Europe PMC were
# refused, so NO FIGURE WAS SEEN. What only an image holds is therefore missing here: the table
# inside Figure 3d (firing rate of each group before, at the end of and after hypoxia, with
# standard deviations), and the plotted values of Figures 2a, 4, 5 and 8. No expected value
# below stands for them.
#
# Code: the paper links no code of its own. Its MATLAB clustering algorithm (fuzzy c-means) is
# described in the Methods and not published there. It names the public package UltraMegaSort2000
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/mccallum-2017-01.yaml; ls transcripts/mccallum-2017 executed/mccallum-2017; cat papers/datasets/mccallum-2017.yaml; git status --short|head
```

```
<persisted-output>
Output too large (33.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/61f535d9-cbdc-4997-9447-6746d885ed82/tool-results/bizd5y6dd.txt

Preview (first 2KB):
schema_version: 3
id: mccallum-2017-01
datasets:
- archive: sparc
  id: '48'
  version: '1'
  doi: 10.26275/t4ng-2zm6
  relation: primary
paper: doi:10.1038/s41598-017-10639-w
date: 2026-12-26
entry: mccallum-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- OUT:'); print(''.join(t)[:6000])
E
python3 $TMPDIR/dump.py executed/mccallum-2017/reproduce_mccallum_2017.ipynb > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 48000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/61f535d9-cbdc-4997-9447-6746d885ed82/tool-results/ba82hfohc.txt

Preview (first 2KB):
  1833  17013 117978 /tmp/claude-1001/nb.txt

##### [0] markdown id=c000 tags=None
# Reproducing McCallum et al. (2017) from SPARC dataset 48

**Paper.** McCallum GA, Sui X, Qiu C, Marmerstein J, Zheng Y, Eggers TE, Hu C, Dai L, Durand DM (2017).
Chronic interfacing with the autonomic nervous system using carbon nanotube (CNT) yarn electrodes.
*Scientific Reports*. [doi:10.1038/s41598-017-10639-w](https://doi.org/10.1038/s41598-017-10639-w). The claims file
was written from the open-access version of record (Europe PMC, PMC5601469) and the text of its Supplementary
Information. No figure was seen.

**Dataset.** [SPARC:48](https://sparc.science/datasets/48), version 1,
[doi:10.26275/t4ng-2zm6](https://doi.org/10.26275/t4ng-2zm6). The paper cites no archive. Version 1 is the only
published version, so there is no later one to compare with. Files are read from the archive's public bucket at the
object versions that the manifest of version 1 lists. The SHA-256 of each file read is printed below.

[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (68.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/61f535d9-cbdc-4997-9447-6746d885ed82/tool-results/bsgs1clcp.txt

Preview (first 2KB):
22  2.50  5.94 0.00047           reproduced
T1 S1          R2 W2  8    4.25      8.50  4.25  2.33  6.17  0.0012           reproduced
T1 S2          R1 W1  9    4.04      8.09  4.04  2.48  5.61 0.00033           reproduced
T1 S2 R1 trailing W1  9    4.00      7.84  3.84  2.06  5.62  0.0011           reproduced
T1 S2          R1 W2  8    4.15      8.32  4.17  2.72  5.61 0.00025           reproduced
T1 S2 R1 trailing W2  8    4.05      8.25  4.20  2.65  5.75 0.00037           reproduced
T1 S2          R2 W1  9    4.20      8.00  3.80  1.97  5.63  0.0014           reproduced
T1 S2          R2 W2  8    4.35      8.45  4.10  2.06  6.14  0.0021           reproduced
T2 S1          R1 W1  9    4.83      7.12  2.29  0.79  3.79  0.0077           reproduced
T2 S1 R1 trailing W1  9    5.10      7.15  2.05  0.70  3.40  0.0081           reproduced
T2 S1          R1 W2  8    4.84      6.32  1.48 -0.19  3.16   0.074 partially_reproduced
T2 S1 R1 trailing W2  8    5.04      6.42  1.37 -0.38  3.12    0.11 partially_reproduced
T2 S1          R2 W1  9    4.87      7.02  2.16  0.48  3.84   0.018           reproduced
T2 S1          R2 W2  8    4.90      6.55  1.65 -0.29  3.59   0.084 partially_reproduced
T2 S2          R1 W1  9    4.75      7.13  2.37  0.84  3.90  0.0072           reproduced
T2 S2 R1 trailing W1  9    5.03      7.15  2.12  0.80  3.44   0.006           reproduced
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/mccallum-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for McCallum, Sui, Qiu, Marmerstein, Zheng, Eggers, Hu, Dai & Durand (2017), Scientific
2	# Reports, on SPARC dataset 48 (same title, version 1, doi:10.26275/t4ng-2zm6).
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
5	#
6	# Text read: the version of record as open-access JATS from Europe PMC (PMC5601469), with main
7	# text, Methods, legends and Tables 1 and 2, and the text of the Supplementary Information PDF
8	# (Supplementary Figures 1 to 7), both in paper/10.1038-s41598-017-10639-w.txt. No PDF or image
9	# was supplied, and attempts to fetch the figures from the publisher, PMC and Europe PMC were
10	# refused, so NO FIGURE WAS SEEN. What only an image holds is therefore missing here: the table
11	# inside Figure 3d (firing rate of each group before, at the end of and after hypoxia, with
12	# standard deviations), and the plotted values of Figures 2a, 4, 5 and 8. No expected value
13	# below stands for them.
14	#
15	# Code: the paper links no code of its own. Its MATLAB clustering algorithm (fuzzy c-means) is
16	# described in the Methods and not published there. It names the public package UltraMegaSort2000
17	# (UMS2000; Hill et al., reference 41) and the functions of it that gave Tables 1 and 2. The
18	# copy at github.com/danamics/UMS2K, commit 07e99b11e12a874d044e1367e548baeeb63e507b, was read
19	# for what those functions compute and for the package defaults. The paper does not say which
20	# version or parameters it used. The package's default correlation bin (2 ms) and maximum lag
[... 593 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/mccallum-2017-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: mccallum-2017-01
3	datasets:
4	- archive: sparc
5	  id: '48'
6	  version: '1'
7	  doi: 10.26275/t4ng-2zm6
8	  relation: primary
9	paper: doi:10.1038/s41598-017-10639-w
10	date: 2026-12-26
11	entry: mccallum-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 488 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; ls $TMPDIR
```

```
/tmp/claude-1001
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
dump.py
nb.txt
plugin-tool-staging
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 1000,
 "allow_large": true
}
```

```
1	
2	##### [0] markdown id=c000 tags=None
3	# Reproducing McCallum et al. (2017) from SPARC dataset 48
4	
5	**Paper.** McCallum GA, Sui X, Qiu C, Marmerstein J, Zheng Y, Eggers TE, Hu C, Dai L, Durand DM (2017).
6	Chronic interfacing with the autonomic nervous system using carbon nanotube (CNT) yarn electrodes.
7	*Scientific Reports*. [doi:10.1038/s41598-017-10639-w](https://doi.org/10.1038/s41598-017-10639-w). The claims file
8	was written from the open-access version of record (Europe PMC, PMC5601469) and the text of its Supplementary
9	Information. No figure was seen.
10	
11	**Dataset.** [SPARC:48](https://sparc.science/datasets/48), version 1,
12	[doi:10.26275/t4ng-2zm6](https://doi.org/10.26275/t4ng-2zm6). The paper cites no archive. Version 1 is the only
13	published version, so there is no later one to compare with. Files are read from the archive's public bucket at the
14	object versions that the manifest of version 1 lists. The SHA-256 of each file read is printed below.
15	
16	**What the dataset holds.** Seven Intan recordings of the glossopharyngeal nerve of one rat (GN060716), 7, 10 and 16
17	days after implant, with the trigger that marks each hypoxia event, and the authors' MATLAB script that averages and
18	filters them. There are no spike times, no sorting code, no blood oxygen values, and nothing from the vagus or
19	sciatic nerves, the impedance series, the bench tests or the histology.
20	
[... 980 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1001,
 "allow_large": true
}
```

```
1001	T3 S2 R1 trailing W1  9       2.67      3.22  0.55 -0.15  1.25  0.11 partially_reproduced
1002	T3 S2          R1 W2  8       2.35      2.06 -0.29 -0.74  0.15  0.17       not_reproduced
1003	T3 S2 R1 trailing W2  8       2.42      2.09 -0.33 -0.94  0.28  0.24       not_reproduced
1004	T3 S2          R2 W1  9       2.67      3.07  0.40 -0.07  0.87 0.084 partially_reproduced
1005	T3 S2          R2 W2  8       2.33      2.05 -0.27 -0.73  0.18   0.2       not_reproduced
1006	
1007	Readings of the claims file (T1 and T2, centred window): {'partially_reproduced': 10, 'not_reproduced': 4, 'reproduced': 2}
1008	Variants (T3, or a window that ends at the time point): {'partially_reproduced': 8, 'not_reproduced': 8, 'reproduced': 4}
1009	
1010	--- OUT:
1011	Leading reading (T1, S1, R1, W1): diff 0.71 [-0.05, 1.47] spikes/s, p = 0.063, n = 9, partially_reproduced
1012	  under five seeds: p [0.063, 0.063, 0.063, 0.063, 0.063] ['partially_reproduced']
1013	  change per event: [nan, nan, 2.2, -0.5, 0.5, -0.6, 0.6, 2.1, 1.3, 0.2, 0.7]
1014	  mean change by day: {7: 2.17, 10: -0.01, 16: 1.06}
1015	
1016	--- OUT:
1017	  by threshold (SD: diff, p): 3.0: 0.41, 0.52; 3.5: 0.97, 0.03; 3.9: 0.71, 0.063; 4.5: 0.73, 0.061; 5.0: 0.61, 0.095; 6.0: 0.49, 0.086; 7.0: 0.12, 0.5
1018	  remaining difference 0.71 against a rise of 5.65 spikes/s during hypoxia (13%)
1019	
1020	
[... 814 more lines not kept]
```

**Agent**

The report's main point is a porting error in `ss_undetected`. I'll check it against the UMS2000 source, along with the other ported functions the report leans on.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/ums; cd $TMPDIR/ums; B=https://raw.githubusercontent.com/danamics/UMS2K/07e99b11e12a874d044e1367e548baeeb63e507b
curl -s "https://api.github.com/repos/danamics/UMS2K/git/trees/07e99b11e12a874d044e1367e548baeeb63e507b?recursive=1" | grep '"path"' | grep -iE "undetected|detect|align|plot_features|overlap|rpv|default|censored"
cd - >/dev/null
grep -n -i "centred\|PC1\|Supplementary Fig.*6\|supplementary fig.*7\|splitmerge\|threshold\|principal\|local max\|distinct" paper/*.txt | cut -c1-900
ls executed/mccallum-2017/.venv/bin | head -5; ls executed/mccallum-2017 -la; git check-ignore executed
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/ums; B=https://raw.githubusercontent.com/danamics/UMS2K/07e99b11e12a874d044e1367e548baeeb63e507b
for f in graphics/plots/plot_detection_criterion.m graphics/plots/plot_features.m quality_measures/undetected.m quality_measures/ss_undetected.m quality_measures/gaussian_overlap.m quality_measures/ss_gaussian_overlap.m quality_measures/ss_rpv_contamination.m quality_measures/rpv_contamination.m ss_align.m ss_detect.m ss_default_params.m; do curl -sfO $B/$f || echo fail $f; done; wc -l *
cat undetected.m ss_undetected.m gaussian_overlap.m rpv_contamination.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/ums; cat ss_detect.m ss_align.m; grep -v '^ *%' plot_features.m | head -150; ls graphics 2>/dev/null; grep -n "shadow\|refractory\|align" ss_default_params.m; sed -n 495,640p paper/*.txt
```

```
fail graphics/plots/plot_detection_criterion.m
fail ss_align.m
fail ss_detect.m
fail ss_default_params.m
   86 gaussian_overlap.m
  657 plot_features.m
   81 rpv_contamination.m
   41 ss_gaussian_overlap.m
   41 ss_rpv_contamination.m
   49 ss_undetected.m
  131 undetected.m
 1086 total
function [p,mu,stdev,n,x] = undetected(w,threshes,criteria_func)
% UltraMegaSort2000 by Hill DN, Mehta SB, & Kleinfeld D  - 07/12/201
%
% undetected - estimate fraction of events that did not reach threshold
%
% Usage:
%     [p,mu,stdev,n,x] = undetected(waveforms,threshes,criteria_func)
%
[... 340 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

Confirmed: `undetected.m` uses `thresh_val>=m`, so the port is wrong. Next I need `ss_detect` (shadow), `ss_align`, and how `plot_features` projects the waveforms.

**Agent calls Bash**

```bash
cd $TMPDIR/ums; curl -s "https://api.github.com/repos/danamics/UMS2K/git/trees/07e99b11e12a874d044e1367e548baeeb63e507b?recursive=1" | grep '"path"' | grep -E "ss_|pcasvd|mode_guesser|svd" 
B=https://raw.githubusercontent.com/danamics/UMS2K/07e99b11e12a874d044e1367e548baeeb63e507b
curl -s "https://api.github.com/repos/danamics/UMS2K/git/trees/07e99b11e12a874d044e1367e548baeeb63e507b?recursive=1" | grep '"path"' | grep -E "ss_detect|ss_align|ss_default|mode_guesser|pcasvd|plot_detection" | sed 's/.*"path": "\(.*\)".*/\1/' | while read f; do curl -sfO $B/$f; done
grep -v '^ *%' ss_detect.m; grep -v '^ *%' ss_align.m; cat mode_guesser.m pcasvd.m | grep -v '^ *%'; grep -n "shadow\|refractory\|align\|thresh\|cross_time" ss_default_params.m; grep -n "pca\|proj\|\.v\b" plot_features.m; sed -n 400,560p plot_features.m; grep -rn "" /dev/null; nproc; free -g|head -2
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/ums; B=https://raw.githubusercontent.com/danamics/UMS2K/07e99b11e12a874d044e1367e548baeeb63e507b
for f in ss_detect.m ss_align.m ss_default_params.m helpers/mode_guesser.m helpers/pcasvd.m quality_measures/ss_gaussian_overlap.m; do curl -s -o $(basename $f) -w "$f %{http_code}\n" $B/$f; done
grep -v '^ *%' ss_detect.m; grep -v '^ *%' ss_align.m; cat mode_guesser.m pcasvd.m | grep -v '^ *%'; grep -n "shadow\|refractory\|align\|thresh\|cross_time" ss_default_params.m
```

```
ss_detect.m 503
ss_align.m 503
ss_default_params.m 503
helpers/mode_guesser.m 503
helpers/pcasvd.m 200
quality_measures/ss_gaussian_overlap.m 200

<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
 "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html>
  <head>
    <title>503 Backend.max_conn reached</title>
  </head>
  <body>
    <h1>Error 503 Backend.max_conn reached</h1>
    <p>Backend.max_conn reached</p>
    <h3>Error 54113</h3>
    <p>Details: cache-hhr-khhr2060054-HHR 1798304094 601283845</p>
    <hr>
[... 43 more lines not kept]
```

**Agent**

GitHub returned a temporary 503, so I'll retry with a pause between requests.

**Agent calls Bash**

```bash
cd $TMPDIR/ums; B=https://raw.githubusercontent.com/danamics/UMS2K/07e99b11e12a874d044e1367e548baeeb63e507b
for f in ss_detect.m ss_align.m ss_default_params.m helpers/mode_guesser.m; do curl -s --retry 6 --retry-delay 5 -o $(basename $f) -w "$f %{http_code}\n" $B/$f; sleep 2; done
grep -v '^ *%' ss_detect.m; grep -v '^ *%' ss_align.m; grep -v '^ *%' mode_guesser.m; grep -n "shadow\|refractory\|align\|thresh\|cross_time" ss_default_params.m
```

```
ss_detect.m 503
ss_align.m 200
ss_default_params.m 200
helpers/mode_guesser.m 200

<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
 "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html>
  <head>
    <title>503 Backend.max_conn reached</title>
  </head>
  <body>
    <h1>Error 503 Backend.max_conn reached</h1>
    <p>Backend.max_conn reached</p>
    <h3>Error 54113</h3>
    <p>Details: cache-hhr-khhr2060054-HHR 1798304129 602383179</p>
    <hr>
    <p>Varnish cache server</p>
  </body>
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
p='entries/mccallum-2017/cnt_sort.py'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''def detect(x, thr):
    """Samples of the local maxima above thr with a whole window around them."""
    i = np.flatnonzero((x[1:-1] > x[:-2]) & (x[1:-1] >= x[2:]) & (x[1:-1] > thr)) + 1
    return i[(i >= HALF) & (i < x.size - HALF)]
''','''def detect(x, thr, dead=0, keep="first"):
    """Samples of the local maxima above thr with a whole window around them. The paper's rule has no
    dead time (dead=0). With one (in samples), a variant, a maximum closer than that to the last one
    kept is dropped (keep="first", the shadow of ss_detect), or the lower of the two is ("taller")."""
    i = np.flatnonzero((x[1:-1] > x[:-2]) & (x[1:-1] >= x[2:]) & (x[1:-1] > thr)) + 1
    i = i[(i >= HALF) & (i < x.size - HALF)]
    if dead:
        kept = []
        for k in i.tolist():
            if not kept or k - kept[-1] > dead:
                kept.append(k)
            elif keep == "taller" and x[k] > x[kept[-1]]:
                kept[-1] = k
        i = np.array(kept, int)
    return i
''')
r('''def sort_unit(traces, fs, thr, seed):''','''def sort_unit(traces, fs, thr, seed, dead=0, keep="first"):''')
r('''    idx = [detect(x, thr) for x in traces]''','''    idx = [detect(x, thr, dead, keep) for x in traces]''')
r('''"score": score[:, :5], "comp": comp[:5],
''','''"score": score[:, :5], "comp": comp[:5],
            "offset": comp[:5] @ w.mean(0),  # score + offset: projection of the uncentred waveforms
''')
r('''    init = np.sqrt(np.mean((m - crit[crit <= m]) ** 2))''','''    init = np.sqrt(np.mean((m - crit[crit >= m]) ** 2))  # undetected.m: thresh_val >= m''')
r('''    a two-Gaussian mixture started at the clusters.''','''    a two-Gaussian mixture started at the clusters.''')
r('''    par = [(x[lab == g].mean(0), np.cov(x[lab == g].T)) for g in (1, 2)]
    pi, last = np.array([0.5, 0.5]), -np.inf
''','''    par = [(x[lab == g].mean(0), np.cov(x[lab == g].T)) for g in (1, 2)]
    pi, last = np.array([0.5, 0.5]), -np.inf
    if info is not None:   # overlap at the starting clusters, before any fitting
        lp = np.array([np.log(p) + _logpdf(x, *q) for p, q in zip(pi, par)])
        post = np.exp(lp - np.logaddexp(*lp))
        info["start"] = [(post[1, lab == 1].mean(), post[1, lab == 1].sum() / (lab == 2).sum()),
                         (post[0, lab == 2].mean(), post[0, lab == 2].sum() / (lab == 1).sum())]
        info["start_par"] = par
''')
r('def gaussian_overlap(s, max_iter=100, tol=1e-6):','def gaussian_overlap(s, max_iter=100, tol=1e-6, info=None):')
r('''Returns {group: (fp, fn)}, dimensions, iterations."""''','''Returns {group: (fp, fn)}, dimensions, iterations.
    A dict given as `info` receives the fitted weights, means, covariances and memberships."""''')
r('''    n1, n2 = np.count_nonzero(lab == 1)''','''        pi, par = pi[::-1], par[::-1]
    if info is not None:
        info.update(weights=pi, par=par, share=[[post[c, lab == g].mean() for c in (0, 1)] for g in (1, 2)])
    n1, n2 = np.count_nonzero(lab == 1)''')
open(p,'w').write(s)
E
python3 $TMPDIR/patch.py; git diff --stat
grep -n "start\"\] = " -A3 entries/mccallum-2017/cnt_sort.py
cd $TMPDIR/ums; for k in 1 2 3; do curl -sf -o ss_detect.m https://raw.githubusercontent.com/danamics/UMS2K/07e99b11e12a874d044e1367e548baeeb63e507b/ss_detect.m && break; sleep 8; done; grep -v '^ *%' ss_detect.m | grep -n -B4 -A8 shadow
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/patch2.py <<'E'
p='entries/mccallum-2017/cnt_sort.py'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''        post = np.exp(lp - np.logaddexp(*lp))
        info["start"] = [(post[1, lab == 1].mean(), post[1, lab == 1].sum() / (lab == 2).sum()),
                         (post[0, lab == 2].mean(), post[0, lab == 2].sum() / (lab == 1).sum())]
        info["start_par"] = par
''','''        info["start"] = _confusion(np.exp(lp - np.logaddexp(*lp)), lab)
''')
i=s.index("    n1, n2 = np.count_nonzero(lab == 1)"); j=s.index("def l_ratio")
s=s[:i]+"    return _confusion(post, lab), nd, it\n\n\n"+s[j:]
r('def gaussian_overlap(','''def _confusion(post, lab):
    """{group: (false positives, false negatives)} from the memberships, as gaussian_overlap.m."""
    n1, n2 = np.count_nonzero(lab == 1), np.count_nonzero(lab == 2)
    a, b = post[1, lab == 1].sum(), post[0, lab == 2].sum()
    return {1: (a / n1, b / n1), 2: (b / n2, a / n2)}


def gaussian_overlap(''')
open(p,'w').write(s)
E
python3 $TMPDIR/patch2.py; git diff entries | head -120
cat > $TMPDIR/exp.py <<'E'
import sys,time; sys.path.insert(0,'entries/mccallum-2017')
import json,numpy as np
from scipy import stats
import cnt_sort as cs
t0=time.time()
rng=np.random.default_rng(1)
def fake(true,n):
    mu=1-0.3*stats.norm.ppf(true); g=rng.normal(mu,.3,int(n/(1-true)*1.6)); g=g[g>1][:n]
    return {"w":g[:,None],"label":np.ones(len(g),int),"thr":1.0}
for tr in (.02,.05,.1,.16,.25,.37,.45):
    v=[cs.undetected(fake(tr,3000),1) for _ in range(20)]; print(tr,np.mean(v).round(3),np.std(v).round(3))
nb=json.load(open('entries/mccallum-2017/reproduce_mccallum_2017.ipynb'))
c={x['id']:''.join(x['source']) for x in nb['cells']}
import matplotlib; matplotlib.use('Agg')
G=globals()
exec(c['c001'],G); 
exec('\n'.join(c['c003'].split('\n')[10:14]).join(['EVENTS_=None\n','']) if 0 else c['c003'],G)
exec(c['c009'],G)
print(SCAN.pivot(index='k',columns='day',values='undetected').round(3).to_string())
print(time.time()-t0)
import pickle
E
time executed/mccallum-2017/.venv/bin/python $TMPDIR/exp.py
```

```
diff --git a/entries/mccallum-2017/cnt_sort.py b/entries/mccallum-2017/cnt_sort.py
index 288b37a2..35133693 100644
--- a/entries/mccallum-2017/cnt_sort.py
+++ b/entries/mccallum-2017/cnt_sort.py
@@ -52,10 +52,21 @@ def trigger_runs(adc, fs, bounce=BOUNCE_S):
     return np.array(out)
 
 
-def detect(x, thr):
-    """Samples of the local maxima above thr with a whole window around them."""
+def detect(x, thr, dead=0, keep="first"):
+    """Samples of the local maxima above thr with a whole window around them. The paper's rule has no
+    dead time (dead=0). With one (in samples), a variant, a maximum closer than that to the last one
+    kept is dropped (keep="first", the shadow of ss_detect), or the lower of the two is ("taller")."""
     i = np.flatnonzero((x[1:-1] > x[:-2]) & (x[1:-1] >= x[2:]) & (x[1:-1] > thr)) + 1
-    return i[(i >= HALF) & (i < x.size - HALF)]
+    i = i[(i >= HALF) & (i < x.size - HALF)]
+    if dead:
+        kept = []
+        for k in i.tolist():
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/exp2.py <<'E'
import sys,json; sys.path.insert(0,'entries/mccallum-2017')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/mccallum-2017/reproduce_mccallum_2017.ipynb'))
c={x['id']:''.join(x['source']) for x in nb['cells']}
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(c['c001']); exec(c['c003'])
SD={d:np.mean([r["x"].std() for r in rs]) for d,rs in DAYS.items()}
K={'T1':{7:3.9,10:3.9,16:3.9},'T2':{7:5.1,10:7.1,16:6.8},'5':{7:5,10:5,16:5}}
seed=cs.seed_of('fig3c-two-groups')
for d in DAYS:
    x=[r['x'] for r in DAYS[d]]
    s=cs.sort_unit(x,FS,3.9*SD[d],seed); t=cs.unwrapped(s); L=s['label']; h=s['height']
    o=np.argsort(t); dt=np.diff(t[o])*1e3
    print('\nday',d,'all intervals <3ms hist .25ms:',np.histogram(dt,np.arange(0,3.01,.25))[0], 'expected per bin poisson',round(len(t)**2/s['dur'].sum()*.00025,1))
    pair=np.stack([L[o][:-1],L[o][1:]],1)
    for a in(1,2):
        for b in(1,2):
            m=(pair==[a,b]).all(1); print('  first',a,'then',b,np.histogram(dt[m],np.arange(0,3.01,.25))[0], 'median height ratio 2nd/1st', np.round(np.median((h[o][1:]/h[o][:-1])[m&(dt<2.5)]),2) if (m&(dt<2.5)).any() else None)
    tail=s['score'][:,1]*np.sign(s['comp'][1][30] or 1); 
    tl=s['score'][:,1]<-20
    print('  tail n',tl.sum(),'mean wf every 4',s['w'][tl].mean(0)[::4].round(1)); 
    ot=np.sort(t); tt=t[tl]; j=np.searchsorted(ot,tt); prev=tt-np.where(j>0,ot[np.maximum(j-1,0)],-9); nxt=np.where(j+1<len(ot),ot[np.minimum(j+1,len(ot)-1)],9e9)-tt
    print('  tail with neighbour within 2.5ms before/after',(prev<.0025).mean().round(3),(nxt<.0025).mean().round(3),' all',np.mean(np.diff(ot)<.0025).round(3))
    for T in K:
        for dead,keep in((0,'first'),(15,'first'),(15,'taller'),(30,'taller')):
            q=cs.sort_unit(x,FS,K[T][d]*SD[d],seed,dead,keep); info={}; ov=cs.gaussian_overlap(q,info=info)
            r1,r2=cs.rpv_contamination(q,1),cs.rpv_contamination(q,2)
            print(f"  {T} dead {dead} {keep}: n {len(q['t'])} rpv {r1[0]:.3f}({r1[1]}) {r2[0]:.3f}({r2[1]}) ov",{g:tuple(round(float(v),3) for v in x_) for g,x_ in ov[0].items()},'start',{g:tuple(round(float(v),3) for v in x_) for g,x_ in info['start'].items()},'w',np.round(info['weights'],2),'mu1',[p[0][:2].round(1).tolist() for p in info['par']],'sd',[np.sqrt(np.diag(p[1]))[:3].round(1).tolist() for p in info['par']])
E
executed/mccallum-2017/.venv/bin/python $TMPDIR/exp2.py
```

```
Sat Dec 26 16:57:19 UTC 2026

day 7 all intervals <3ms hist .25ms: [ 0  0  0  0  0 11 29 12 14 23 20 15] expected per bin poisson 18.5
  first 1 then 1 [ 0  0  0  0  0  7  7  2  5 14 14  9] median height ratio 2nd/1st 1.03
  first 1 then 2 [ 0  0  0  0  0  2 12  5  2  1  3  4] median height ratio 2nd/1st 2.03
  first 2 then 1 [0 0 0 0 0 2 7 3 5 6 3 2] median height ratio 2nd/1st 0.67
  first 2 then 2 [0 0 0 0 0 0 3 2 2 2 0 0] median height ratio 2nd/1st 0.89
  tail n 15 mean wf every 4 [ -3.   -4.5  -4.9  -3.7  -1.3   2.2   6.1   8.9   8.9   5.1  -1.5  -8.2
 -11.8 -10.5  -4.9   2.2]
  tail with neighbour within 2.5ms before/after 0.067 0.533  all 0.017
  T1 dead 0 first: n 5203 rpv 0.447(35) 0.172(9) ov {1: (0.897, 0.032), 2: (0.039, 1.098)} start {1: (0.133, 0.059), 2: (0.072, 0.162)} w [0.07 0.93] mu1 [[7.9, 3.3], [-0.6, -0.3]] sd [[12.5, 12.9, 15.0], [13.3, 4.8, 3.6]]
  T1 dead 15 first: n 5203 rpv 0.447(35) 0.172(9) ov {1: (0.897, 0.032), 2: (0.039, 1.098)} start {1: (0.133, 0.059), 2: (0.072, 0.162)} w [0.07 0.93] mu1 [[7.9, 3.3], [-0.6, -0.3]] sd [[12.5, 12.9, 15.0], [13.3, 4.8, 3.6]]
  T1 dead 15 taller: n 5203 rpv 0.447(35) 0.172(9) ov {1: (0.897, 0.032), 2: (0.039, 1.098)} start {1: (0.133, 0.059), 2: (0.072, 0.162)} w [0.07 0.93] mu1 [[7.9, 3.3], [-0.6, -0.3]] sd [[12.5, 12.9, 15.0], [13.3, 4.8, 3.6]]
  T1 dead 30 taller: n 5190 rpv 0.346(27) 0.173(9) ov {1: (0.897, 0.033), 2: (0.041, 1.1)} start {1: (0.126, 0.06), 2: (0.074, 0.154)} w [0.08 0.92] mu1 [[7.4, 1.6], [-0.6, -0.1]] sd [[12.3, 12.5, 13.9], [13.3, 4.8, 3.6]]
  T2 dead 0 first: n 4666 rpv 0.266(18) 0.156(6) ov {1: (0.901, 0.034), 2: (0.045, 1.195)} start {1: (0.114, 0.052), 2: (0.069, 0.151)} w [0.08 0.92] mu1 [[5.9, 3.1], [-0.5, -0.3]] sd [[10.9, 11.2, 11.8], [12.3, 4.7, 3.6]]
  T2 dead 15 first: n 4666 rpv 0.266(18) 0.156(6) ov {1: (0.901, 0.034), 2: (0.045, 1.195)} start {1: (0.114, 0.052), 2: (0.069, 0.151)} w [0.08 0.92] mu1 [[5.9, 3.1], [-0.5, -0.3]] sd [[10.9, 11.2, 11.8], [12.3, 4.7, 3.6]
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nbpatch.py <<'E'
import json
P='entries/mccallum-2017/reproduce_mccallum_2017.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def get(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=get(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
def add(after,i,kind,src,tags=None):
    c={'cell_type':kind,'id':i,'metadata':({'tags':tags} if tags else {}),'source':src.splitlines(keepends=True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    k=[x['id'] for x in nb['cells']].index(after); nb['cells'].insert(k+1,c); C[i]=c
rep('c006','''g = rng.normal(1.3, 0.3, 200000); g = g[g > 1][:5000]
cutoff = {"w": g[:, None], "label": np.ones(len(g), int), "thr": 1.0}
print("undetected, Gaussian cut at threshold: estimate %.3f, true %.3f" % (cs.undetected(cutoff, 1), stats.norm.cdf(1, 1.3, 0.3)))
''','''print("undetected, Gaussians cut at threshold, 3000 spikes, 20 draws each (true fraction: mean estimate, SD):")
def cut(true, n=3000):
    g = rng.normal(1 - 0.3 * stats.norm.ppf(true), 0.3, int(2 * n / (1 - true))); g = g[g > 1][:n]
    return {"w": g[:, None], "label": np.ones(len(g), int), "thr": 1.0}
for true in (0.02, 0.05, 0.1, 0.16, 0.25, 0.37, 0.45):
    v = [cs.undetected(cut(true), 1) for _ in range(20)]; print(f"  {true:.2f}: {np.mean(v):.3f}, {np.std(v):.3f}")
''')
rep('c009','''    print(f"day {d}: SD {SD[d]:.2f} uV;''','''    near = q.assign(off=(q.undetected - TABLE2[d]["undetected"]).abs()).nsmallest(4, "off")
    print(f"day {d}: closest to {TABLE2[d]['undetected']}:", ", ".join(f"{k} SD ({u:.3f})" for k, u in zip(near.k, near.undetected)))
    print(f"day {d}: SD {SD[d]:.2f} uV;''')
rep('c009','''@lru_cache(maxsize=None)
def sorting(T, S, seed):
    """Sorted spikes per day: a list of units, each with the recordings it covers."""
    out = {}''','''RING = 35   # samples (1.75 ms), the dead time of a variant; see the check for repeat detections

@lru_cache(maxsize=None)
def sorting(T, S, seed):
    """Sorted spikes per day: a list of units, each with the recordings it covers. T is a threshold, or
    (threshold, dead time in samples, which of two close maxima is kept)."""
    T, dead, keep = T if isinstance(T, tuple) else (T, 0, "first")
    out = {}''')
rep('c009','factor(T, d) * SD[d], seed))]\n','factor(T, d) * SD[d], seed, dead, keep))]\n')
rep('c009','factor(T, d) * SD[d], seed))\n                      for','factor(T, d) * SD[d], seed, dead, keep))\n                      for')
add('c012','c070','code','''# Are some detections a second peak of the same spike? Intervals between all detections of a day (T1), whatever their group.
edges = np.arange(0, 3.01, 0.25)
print("ms bins from", edges[:-1].tolist())
for d, [(idx, s)] in sorting("T1", "S1", cs.seed_of(CLAIM)).items():
    t = cs.unwrapped(s); o = np.argsort(t); L, h, dt = s["label"][o], s["height"][o], np.diff(t[o]) * 1e3
    print(f"day {d}: all pairs {np.histogram(dt, edges)[0].tolist()}; {len(t) ** 2 / s['dur'].sum() * 0.25e-3:.0f} per bin expected of independent spikes")
    for a, b in product((1, 2), (1, 2)):
        m = (L[:-1] == a) & (L[1:] == b); close = m & (dt >= 1.25) & (dt <= 1.75)
        print(f"    Group {a} then Group {b}: {np.histogram(dt[m], edges)[0].tolist()}; median height of the second over the first at 1.25 to 1.75 ms {np.median((h[1:] / h[:-1])[close]) if close.any() else np.nan:.2f}")
    tail = s["score"][:, 1] < -20; tt = t[tail]; srt = t[o]; j = np.searchsorted(srt, tt)
    after = np.r_[srt, np.inf][j + 1] - tt
    print(f"    spikes with PC2 below -20 uV: {tail.sum()}, followed by another detection within 1.75 ms {np.mean(after <= 1.7501e-3):.2f} (all spikes {np.mean(dt <= 1.7501):.3f}); "
          f"mean waveform at -1.5, -0.5, 0, 0.5, 1, 1.5 ms: {s['w'][tail].mean(0)[[0, 20, 30, 40, 50, 60]].round(1).tolist()}")
# What the band-pass filter alone does to one brief deflection.
pulse = np.zeros(4001); pulse[2000] = 1; y = cs.bandpass(pulse, FS); k = cs.detect(y, 0.02 * y.max())
print("filtered single-sample pulse, local maxima (ms from the main one: height relative to it):", {round(float((i - 2000) / FS * 1e3), 2): round(float(y[i] / y.max()), 2) for i in k})
''',['claim:fig3c-two-groups'])
add('c070','c071','code','''# What the mixture fit converged to, the overlap at the clusters before any fit, and the result with a dead time.
VARIANTS = {"no dead time": lambda T: T, "0.75 ms, first kept (ss_detect)": lambda T: (T, 15, "first"), "1.75 ms, taller kept": lambda T: (T, RING, "taller")}
for T in ("T1", "T2"):
    for name, v in VARIANTS.items():
        rows = []
        for d, [(idx, s)] in sorting(v(T), "S1", cs.seed_of(CLAIM)).items():
            info = {}; ov = cs.gaussian_overlap(s, info=info)[0]
            for g in (1, 2):
                m, c = info["par"][g - 1]
                rows.append({"day": d, "group": g, "spikes": int((s["label"] == g).sum()), "fp": ov[g][0], "fn": ov[g][1], "fp_start": info["start"][g][0], "fn_start": info["start"][g][1],
                             "weight": info["weights"][g - 1], "mean_pc1": m[0], "mean_pc2": m[1], **{f"sd{k + 1}": np.sqrt(c[k, k]) for k in range(len(m))}})
        t = pd.DataFrame(rows); ok = [int(d) for d, q in t.groupby("day") if ((q.fp <= LIMIT_FP) & (q.fn <= LIMIT_FN)).all()]
        at = [int(d) for d, q in t.groupby("day") if ((q.fp_start <= LIMIT_FP) & (q.fn_start <= LIMIT_FN)).all()]
        print(f"\\n{T}, {name}: days within the limits {ok}, and at the starting clusters {at}"); print(t.round(3).to_string(index=False))
''',['claim:fig3c-two-groups'])
rep('c014','''    print("  by threshold''','''    ring = paired(rates(("T1", RING, "taller"), "S1", "R1", "W1", cs.seed_of(claim)), a, b)
    print("  with a dead time of 1.75 ms (variant): diff %.2f [%.2f, %.2f], p = %.2g, %s" % (*[ring[k] for k in ("diff", "lo95", "hi95", "p")], judge(ring)))
    print("  by threshold''')
rep('c039','''print("\\nUnder five seeds''','''print("\\nWith a dead time (variants). The last column takes the dead time used, in place of the package's 0.75 ms, out of the 2.5 ms:")
for T in ("T1", "T2"):
    for name, v in list(VARIANTS.items())[1:]:
        t = fractions(v(T), CLAIM, ("n", "rpv", "rpv_n")); n, res = judge_t1(t)
        dead = v(T)[1] / FS; t["rpv_own_dead_time"] = [cs.rpv_contamination(s, g, dead)[0] for d, [(idx, s)] in sorting(v(T), "S1", cs.seed_of(CLAIM)).items() for g in (1, 2)]
        print(f"\\n{T}, {name}: {n} of 6 below 0.17, {res}; with its own dead time {int((t.rpv_own_dead_time < 0.17).sum())} of 6"); print(t.drop(columns="T").round(4).to_string(index=False))
print("\\nUnder five seeds''')
s=open('entries/mccallum-2017/cnt_sort.py').read()
if 'shadow=SHADOW' not in s:
    s=s.replace('def rpv_contamination(s, g):','def rpv_contamination(s, g, shadow=SHADOW):').replace('(2 * (REFRACTORY - SHADOW) * len(t))','(2 * (REFRACTORY - shadow) * len(t))')
    open('entries/mccallum-2017/cnt_sort.py','w').write(s)
rep('c045','''print("\\nUnder five seeds''','''for T in ("T1", "T2"):
    t = fractions((T, RING, "taller"), CLAIM, ("n", "censored", "fn_overlap")); a, b = judge_c(t)
    print(f"\\n{T} with a dead time of 1.75 ms (variant): censored {a} of 6, overlap {b} of 6"); print(t.drop(columns="T").round(4).to_string(index=False))
    fn = []
    for d, [(idx, s)] in sorting(T, "S1", cs.seed_of(CLAIM)).items():
        info = {}; cs.gaussian_overlap(s, info=info); fn += [info["start"][g][1] for g in (1, 2)]
    print(f"{T}, overlap at the clusters before the mixture is fitted (variant): {np.round(fn, 3).tolist()}, within the limit {sum(x <= 0.0430 for x in fn)} of 6")
print("\\nUnder five seeds''')
rep('c048','''    if reading == "a":   # components per day, signs aligned to day 7
        ref, P = u[7]["comp"], {}
        for d, s in u.items():
            P[d] = s["score"][:, :2] * np.sign((s["comp"][:2] * ref[:2]).sum(1))''','''    if reading[0] == "a":   # components per day, signs aligned to day 7; "a0" projects the waveforms without centring them
        ref, P = u[7]["comp"], {}
        for d, s in u.items():
            P[d] = (s["score"][:, :2] + (s["offset"][:2] if reading == "a0" else 0)) * np.sign((s["comp"][:2] * ref[:2]).sum(1))
        if reading == "a0" and P[7][:, 0].mean() < 0:
            P = {d: p * [-1, 1] for d, p in P.items()}   # first component drawn positive, as in the paper; distances do not change''')
rep('c048','fig, ax = plt.subplots(2, 3, figsize=(13, 7), sharex=True, sharey=True)','fig, ax = plt.subplots(3, 3, figsize=(13, 10.5), sharex="row", sharey=True)\nRD = ("a0", "a", "b")')
rep('c048','product(("T1", "T2", "T3"), "ab")','product(("T1", "T2", "T3"), RD)')
s=get('c048').replace('"ab".index(rd)','RD.index(rd)').replace('xlim=(-60, 60), ylim=(-60, 60))','xlim=(-20, 120) if rd == "a0" else (-60, 60), ylim=(-60, 60))')
s=s.replace('int((np.abs(P[d]) > 60).any(1).sum())','int(((P[d][:, 0] < (-20 if rd == "a0" else -60)) | (P[d][:, 0] > (120 if rd == "a0" else 60)) | (np.abs(P[d][:, 1]) > 60)).sum())')
s=s.replace('seeds (T1; a, b)','seeds (T1; a0, a, b)').replace('for rd in "ab")','for rd in RD)')
s+='''
for rd in RD:
    print(f"T1 with a dead time of 1.75 ms (variant), reading ({rd}): holds for {int(judge_pc(centroids(('T1', RING, 'taller'), rd)[2]).holds.sum())} of 6")
'''
put('c048',s)
s=get('c051')+'''
# The shape of the day-10 curve, and a test that does not take neighbouring bins as independent: the slope of each 20 s block.
def shape(T, d):
    lag, c, f = cross(T, d); return "; ".join(f"{a} to {b} ms {c[(lag * 1e3 >= a) & (lag * 1e3 <= b) & (np.abs(lag) > 1e-9)].mean():.1f}" for a, b in ((-100, -60), (-58, -20), (-18, -2), (2, 18), (20, 58), (60, 100)))
def by_block(T, d, length=20.0):
    s = sorting(T, "S1", cs.seed_of(CLAIM))[d][0][1]; t = cs.unwrapped(s); a, b = np.sort(t[s["label"] == 1]), t[s["label"] == 2]
    slopes = []
    for k in range(int(t.max() // length)):
        q = b[(b >= k * length) & (b < (k + 1) * length)]
        lag, c = cs.xcorr(a, q); keep = np.abs(lag) > 1e-9   # each block's share of the curve
        slopes.append(stats.linregress(lag[keep], c[keep]).slope)
    slopes = np.array(slopes); return slopes.sum(), np.mean(slopes > 0), stats.ttest_1samp(slopes, 0).pvalue, len(slopes)
for T in ("T1", "T2", ("T1", RING, "taller")):
    for d in (7, 10, 16):
        print(f"{T} day {d}: mean rate (Hz) at lags of", shape(T, d)); a, b, p, n = by_block(T, d)
        print(f"      sum of the slopes of {n} blocks {a:.1f}, {b:.0%} positive, t-test over blocks p = {p:.2g}; regression p = {cross(T, d)[2].pvalue:.2g}")
'''
put('c051',s)
rep('c054','''plt.tight_layout(); plt.show()''','''for T in ("T1", "T2"):
    for name, v in list(VARIANTS.items())[1:]:
        s = sorting(v(T), "S1", cs.seed_of(CLAIM))[10][0][1]; q = {g: cs.rpv_contamination(s, g) for g in (1, 2)}
        print(f"{T}, dead time {name} (variant): violations {q[1][1]} and {q[2][1]}; estimated fraction {q[1][0]:.4f} and {q[2][0]:.4f}")
plt.tight_layout(); plt.show()''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
git show HEAD:entries/mccallum-2017/reproduce_mccallum_2017.ipynb | head -c 300; git show HEAD:entries/mccallum-2017/reproduce_mccallum_2017.ipynb | tail -c 50 | xxd | tail -2
python3 $TMPDIR/nbpatch.py && git diff --stat
cat > $TMPDIR/dev.py <<'E'
import sys,json,time; sys.path.insert(0,'entries/mccallum-2017')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/mccallum-2017/reproduce_mccallum_2017.ipynb'))
import io,contextlib
ids=sys.argv[1].split(',')
c={x['id']:''.join(x['source']) for x in nb['cells']}
G={}
quiet={'c001','c003','c014'}
for i in ['c001','c003','c009']+ids:
    t=time.time(); print('\n=====',i)
    with (contextlib.redirect_stdout(io.StringIO()) if i in quiet else contextlib.nullcontext()): exec(c[i],G)
    print('time',round(time.time()-t,1))
E
Y=executed/mccallum-2017/.venv/bin/python
OPENBLAS_NUM_THREADS=1 $Y $TMPDIR/dev.py c006,c011,c070,c071 > $TMPDIR/a.txt 2>&1 &
OPENBLAS_NUM_THREADS=1 $Y $TMPDIR/dev.py c011,c071,c039,c042,c045,c048,c051,c054 > $TMPDIR/b.txt 2>&1 &
wait; tail -c 14000 $TMPDIR/a.txt
```

**Agent calls Bash**

```bash
sed -n '/===== c039/,$p' $TMPDIR/b.txt | head -c 28000
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c000",
   "metadata": {},
   "source": [
    "# Reproducing McCallum et al. (2017) from SPARC dataset 48\n",
    "\n",
    "**Paper.** McCallum GA, Sui X, Qiu C, Marmerstein J, Zheng Y, Eggers TE, Hu C, Dai L, Durand DM (2017).\n",
    "Chronic00000020: 6f72 6d61 745f 6d69 6e6f 7222 3a20 350a  ormat_minor": 5.
00000030: 7d0a                                     }.
 entries/mccallum-2017/cnt_sort.py                  |  50 ++++++--
 .../mccallum-2017/reproduce_mccallum_2017.ipynb    | 134 ++++++++++++++++++---
 2 files changed, 156 insertions(+), 28 deletions(-)
642      0.0491   0.1470     6       12        23
  10  [4]      2    3027    15.7742 30.5347      0.0516      0.9085   0.2072     6       12        23
  10  [5]      1    2691    10.2249 21.3831      0.8630      0.0408   0.1796     6       11        20
  10  [5]      2    2681    15.9235 30.7131      0.0410      0.8663   0.1967     6       11        20
  16  [6]      1    3492     8.7503 16.5196      0.9319      0.0079   0.1523     6       22        29
[... 138 more lines not kept]
```

```
===== c039
Paper, Table 1: Group 1 0.1143, 0, 0; Group 2 0, 0.1646, 0 on days 7, 10, 16

threshold T1: 2 of 6 below 0.17, not_reproduced
 day  group    n    rpv  rpv_n
   7      1 2864 0.4468     35
   7      2 2339 0.1723      9
  10      1 5867 0.7100     96
  10      2 5713 0.1014     13
  16      1 5970 0.7020     96
  16      2 4916 0.0539      5

threshold T2: 5 of 6 below 0.17, partially_reproduced
 day  group    n    rpv  rpv_n
   7      1 2660 0.2664     18
   7      2 2006 0.1561      6
  10      1 4412 0.1177      9
  10      2 2802 0.0324      1
  16      1 4964 0.0423      4
  16      2 2907 0.1234      4
[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
Y=executed/mccallum-2017/.venv/bin/python; export OPENBLAS_NUM_THREADS=1
$Y $TMPDIR/dev.py c014,c018,c021,c024 > $TMPDIR/r1.txt 2>&1 &
$Y $TMPDIR/dev.py c014,c027,c030,c033 > $TMPDIR/r2.txt 2>&1 &
$Y $TMPDIR/dev.py c006,c036,c057,c060 > $TMPDIR/r3.txt 2>&1 &
wait
grep -n "^T1\|^T2\|^Read\|^Lead\|^Vari\|dead\|=====\|by thr\|Error" $TMPDIR/r1.txt $TMPDIR/r2.txt | sed 's/.*r\([12]\).txt/r\1/' | grep -v "trailing"
sed -n '/===== c006/,$p' $TMPDIR/r3.txt | head -90; sed -n '/closest/p' $TMPDIR/r3.txt; grep -c . $TMPDIR/r3.txt; date -u
```

```
r1:2:===== c001
r1:5:===== c003
r1:8:===== c009
r1:16:Undetected fraction of Group 1 and spikes per day, by threshold (SD):
r1:34:===== c014
r1:37:===== c018
r1:39:T1 S1          R1 - 11       9.93    3.93 -6.00 -7.89 -4.12 3.3e-05           reproduced
r1:41:T1 S1          R2 - 11       9.96    4.04 -5.93 -7.84 -4.02 4.1e-05           reproduced
r1:42:T1 S2          R1 - 11       9.96    3.93 -6.04 -7.95 -4.12 3.6e-05           reproduced
r1:44:T1 S2          R2 - 11      10.00    4.04 -5.96 -7.91 -4.02 4.5e-05           reproduced
r1:45:T2 S1          R1 - 11       6.48    5.00 -1.48 -3.74  0.78    0.18 partially_reproduced
r1:47:T2 S1          R2 - 11       6.40    5.07 -1.33 -3.65  1.00    0.23 partially_reproduced
r1:48:T2 S2          R1 - 11       6.41    4.80 -1.61 -3.75  0.53    0.12 partially_reproduced
r1:50:T2 S2          R2 - 11       6.33    4.85 -1.47 -3.66  0.71    0.16 partially_reproduced
r1:58:Readings of the claims file (T1 and T2, centred window): {'reproduced': 4, 'partially_reproduced': 4}
r1:59:Variants (T3, or a window that ends at the time point): {'reproduced': 8, 'partially_reproduced': 2}
r1:60:Leading reading (T1, S1, R1, W1): diff -6.00 [-7.89, -4.12] spikes/s, p = 3.3e-05, n = 11, reproduced
r1:64:  with a dead time of 1.75 ms (variant): diff -5.87 [-7.77, -3.97], p = 4.3e-05, reproduced
r1:65:  by threshold (SD: diff, p): 3.0: -3.65, 0.02; 3.5: -6.18, 4.7e-05; 3.9: -6.00, 3.3e-05; 4.5: -5.22, 1.9e-05; 5.0: -4.13, 0.00037; 6.0: -1.82, 0.029; 7.0: 1.25, 0.16
r1:68:===== c021
[... 201 more lines not kept]
```

**Agent**

All numbers are in hand. Before writing the record, I'll check the format for `verifications`.

**Agent calls Bash**

```bash
grep -ln "^verifications" attempts/*.yaml | head -3; f=$(grep -ln "^verifications" attempts/*.yaml | tail -1); echo $f; awk '/^verifications/{p=1} p' $f | head -60; python3 - <<'E'
import json,glob,yaml
for f in glob.glob('schemas/*attempt*'):
    print(f); s=open(f).read(); d=json.loads(s) if f.endswith('json') else yaml.safe_load(s)
    def find(o,k):
        if isinstance(o,dict):
            if k in o: print(json.dumps(o[k],indent=1)[:5000]); return True
            return any(find(v,k) for v in o.values())
        if isinstance(o,list): return any(find(v,k) for v in o)
    find(d,'verifications')
E
grep -n "round\b\|#/\$defs/verif" schemas/*attempt* | head; ls docs/agents; cat docs/agents/author-revise-1.md 2>/dev/null | head -40
```

```
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/alasfour-2024-01.yaml
attempts/zynudheen-2026-01.yaml
verifications:
- date: '2026-12-12'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
    transcripts/zynudheen-2026/verifier-1-report.md.
  results:
  - claim: methods-units-bees
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 140 units flagged included_in_analysis in the 43 Table S2 bees. Over all 45
      bees it is 146 units, also within 140 +- 14 and 43 +- 4.3.
    response: No change.
[... 171 more lines not kept]
```

**Agent**

Now the prose: conclusions, summary, README and record.

**Agent calls Bash**

```bash
cat > $TMPDIR/prose.py <<'E'
import json,re,subprocess
P='entries/mccallum-2017/reproduce_mccallum_2017.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def get(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=get(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
HAND="The paper's own values may come from clusters separated by hand in UMS2000 (C2), so this result does not show that those clusters fail."
rep('c007','''The ported quality measures behave as they should on made-up spikes: no overlap for separate clusters, one half for a cluster labelled at
random, 0.175 for a true undetected fraction of 0.159, and 0.76 for a Poisson train with no dead time (the formula subtracts a dead time, so 0.71 is expected).''',
'''On made-up spikes the ported measures give the known answers: no overlap for separate clusters, one half for a cluster labelled at
random, and 0.76 for a Poisson train with no dead time (the formula subtracts a dead time, so 0.71 is expected). The undetected fraction is within 0.02 of the truth on average, for true
fractions from 0.02 to 0.45, with a spread between draws of up to about 0.04. A first version of this port started its search from the values below the mode, where undetected.m takes those at or above it, and
underestimated large fractions. It was corrected after the first verification round, and T2 below was set again.''')
rep('c008','Other choices: a day','''The undetected fraction jumps between neighbouring thresholds, so T2 is not sharply determined. The output lists the four closest thresholds for each day. On day 7, 6.7 SD matches as well as 5.1, and the lower one is used.

The paper's detection rule has no dead time, and none is applied in any reading. UMS2000 has one of 0.75 ms (ss_detect). Variants with a dead time show whether one spike is counted twice.

Other choices: a day''')
put('c013','''**Result: not reproduced, on an assumption about the clusters.** On no day are both groups within the limits, under either threshold and either unit of clustering, and under all five seeds.
In the leading reading one group on each day has a false positive fraction of 0.86 to 0.91, against at most 0.0343 in the paper.

*Why the fraction is so high.* The mixture fit does not end at the two groups. With T1, one component takes 91% to 94% of the spikes and the other becomes a broad one for the remaining 6% to 9%. That inflates the fractions near 0.9. At the fcm clusters
themselves, before any fitting, the overlap is smaller (0.06 to 0.22 for false positives and 0.06 to 0.23 for false negatives with T1) and still above the limits for both groups on every day.
The amplitudes at 3.9 SD form one continuous distribution, with about as many spikes at the midpoint between the groups as at the group means, or more, and
fuzzy c-means cuts it into a smaller and a larger half. The two halves are separated about as well as the halves of a single Gaussian cloud of the same
covariance (d' of 2.87, 2.71 and 2.56 against 2.63, 2.64 and 2.64).

*Repeat detections.* There are too many pairs of detections 1.25 to 1.75 ms apart, most clearly on day 10 (416 in two bins where independent spikes would give 38 in each). Most of the day-10 pairs are a small Group 1 spike followed by a
Group 2 spike about twice as high. The small cloud at low values of the second component on day 10 is made of such first peaks: 86% of its 457 spikes are followed by another detection within 1.75 ms. They may be an early peak of the larger spike or a separate small one. The filter
alone does not explain them, as a filtered pulse has side peaks only at 2.25 ms and at 11% of its height. The 0.75 ms dead time of UMS2000 removes almost none of them. A dead time of 1.75 ms, keeping the taller peak, removes them, and still no day is within the limits.

This holds for the fcm clusters (C1). '''+HAND+'\n')
rep('c019','''With the
higher threshold T2 it still falls, by 1.60 to 1.78 spikes/s, but not significantly (p = 0.061 to 0.10).''','''With the
higher threshold T2 it still falls, by 1.33 to 1.61 spikes/s, but not significantly (p = 0.12 to 0.23), which would be partially reproduced. A dead time of 1.75 ms changes little (-5.87, p = 4.3e-05).''')
s=get('c022'); i=s.index('It rises significantly in 12'); put('c022',s[:i]+'''It rises significantly in 11 of the 16 readings of the claims file. In the other 5, all with T2 (the four with the later recovery window W2, and one with W1), it rises by 0.82 to
1.58 with p = 0.071 to 0.32, which would be partially reproduced. With a dead time of 1.75 ms the rise is 4.39 (p = 6.7e-05).
''')
rep('c025','and at 4.5 and 5 SD p is 0.10 and 0.51.','and at 4.5 and 5 SD p is 0.10 and 0.51. With a dead time of 1.75 ms p is 0.048.')
rep('c028','(p at most 0.0011), and so do both variants.','(p at most 0.0021), and so do the variants with T3, a trailing window or a dead time.')
rep('c037','and in 7 or 8 of 11 under T2.','and in 5 to 7 of 11 under T2, where the mean fall of Group 1 is small on days 10 and 16 (0.10 to 0.50 spikes/s).')
rep('c040','''so the paper's values fit a
higher threshold than the UMS2000 default, or clusters made by hand. With T1 the fractions rest on 5 to 96 violations.''','''so the paper's values fit a
higher threshold than the UMS2000 default, or clusters made by hand. With T1 the fractions rest on 5 to 96 violations.

Repeat detections explain part of the Group 1 violations and not the outcome. The 0.75 ms dead time of UMS2000 changes at most 3 of them. With 1.75 ms, Group 1 has 20, 33 and 42 violations in place of 35, 96 and 96, its fractions are 0.26, 0.24 and 0.30, and 3 of 6 are below 0.17, which is still not
reproduced. Taking that longer dead time out of the 2.5 ms, as the formula intends, gives 0.60, 0.57 and 0.71 and 2 of 6. '''+HAND)
rep('c043','(0.031, 0.044 and 0.00065 against less than 1e-7)','(0.033, 0.052 and 0.00032 against 0.0001 or less)')
rep('c043','It follows in part from the definition of Group 1 as the group of smaller amplitude.','It follows in part from the definition of Group 1 as the group of smaller amplitude. On day 16 the Group 1 value is very small beside the 0.1472 of the paper. The result is for the fcm clusters, and the paper\'s values may come from clusters separated by hand.')
rep('c046','(0.0025 to 0.0059, limit 0.0073)','(0.0024 to 0.0059, limit 0.0073)')
rep('c046','''This is the
overlap found in the first claim.''','''This is the
overlap found in the first claim. The two that pass do so because of where the fit ends: at the clusters before the fit none of the six is within the limit (0.043 to 0.227), which leaves 6 of 12 and the same outcome. A dead time of 1.75 ms gives 8 of 12 with T1 and 7 of 12 with T2. '''+HAND)
rep('c047','Reading (a) has components for each day, with signs aligned to day 7. Reading (b) has components from the spikes of all days.','''Reading (a) has components for each day, with signs aligned to day 7. Reading (b) has components from the spikes of all days. The scores of reading (a) can be computed in two ways, and both are run. In (a0) the waveforms are projected on the day's
components as they are, and in (a) after subtracting the day's mean waveform. The paper's plots are of the first kind: it made them with plot_features (Methods), which multiplies the uncentred waveforms by the components, and the first component runs from 0 to 120 and from 0 to 80 on the
axes of Supplementary Figures 6a and 7a. Centred scores would lie on both sides of 0.''')
put('c049','''**Result: partially reproduced, on assumptions about the components and the clusters.** With components for each day and uncentred scores (a0), as the paper's plots appear to be made, the criterion holds for 4 of the 6 group and day pairs with T1 and 3 of 6 with T2. With common
components (b) it holds for 3 of 6 under both. Only with each day's scores centred on that day (a) does it hold for 6 of 6, and there it passes almost by construction, as centring puts the two halves on opposite sides of 0 every day. Reading (a0) is adopted.

Under (a0) and (b) with T1 and T2, Group 2 of day 16 lies nearer to Group 1 of an earlier day than to itself on the other days, because the spikes are smaller on day 16. Within each day the larger spikes stay at larger values of the first component. The groups touch and are not separate clouds, as the first claim shows.
The result is for the fcm clusters, and the paper's may be clusters separated by hand.

An earlier version of this notebook adopted (a) and called the claim reproduced. The first verification round pointed out the centring and the axes of the paper's figures.
''')
s=get('c052'); i=s.index('With T2 the slope'); put('c052',s[:i]+'''With T2 the slope on day 10 is 1.9 (p = 0.74) and would not be reproduced. By threshold it is significant at 3.5 and 4.5 SD and not at 3, 5, 6 or 7.

The support is weak. The day-10 curve is not a steady rise: with T1 it goes from 17.0 Hz at -100 to -60 ms up to 23.3 at -58 to -20 ms, down to 15.9 just after zero lag, and is 22.8 and then 21.0 Hz at positive lags. The averages below and above zero lag are 20.0 and 21.0 Hz. The regression is the claims file's, as the paper gives no test, and it
takes neighbouring bins as independent. A test over 20 s blocks of the recordings, which does not, also finds a positive slope with T1 (p = 6.4e-05, 70% of 44 blocks) and none with T2 (p = 0.58). On each day the
cross-correlation with T1 is lower within 10 ms of zero lag than at 20 to 50 ms, so the spikes of the two groups avoid each other, as those of one unit would. The result is for the fcm clusters, and the paper's may be clusters separated by hand.
''')
rep('c055','and 10 against 1 with T2','and 9 against 1 with T2')
s=get('c055').rstrip('\n'); put('c055',s+''' Repeat detections do not explain the order: with a dead time of 0.75 ms the counts with T1 are 93 and 13, and with 1.75 ms 33 and 7.
'''+HAND+'\n')
rep('c058','95.4% to 98.2%','95.3% to 98.2%')
rep('c068','| fig4a-pc-stable | Reproduced (assumption) | 6 of 6 (3 of 6 in common components) |','| fig4a-pc-stable | Partially reproduced (assumption) | 4 of 6 group and day pairs (3 of 6 in common components) |')
rep('c068','The amplitudes are continuous, and the quality measures of the paper\'s Tables 1 and 2 are not recovered with the fcm clusters.','The amplitudes are continuous, and the refractory and overlap measures of the paper\'s Tables 1 and 2 are not recovered with the fcm clusters. A dead time in the detection does not change this. The paper may have used clusters separated by hand for Figure 4 and Tables 1 and 2, and those cannot be tested.')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
R='entries/mccallum-2017/README.md'; s=open(R).read()
a='| fig4a-pc-stable | Reproduced (assumption) | 6 of 6 (3 of 6 in common components) |'; assert a in s
s=s.replace(a,'| fig4a-pc-stable | Partially reproduced (assumption) | 4 of 6 group and day pairs (3 of 6 in common components) |')
a='calls "user-specified" and does not give.'; assert a in s
s=s.replace(a,a+' The claims on Figure 4 and Tables 1 and 2 also rest on\nthe fuzzy c-means clusters, while the paper may have used clusters separated by hand.')
a='and the ported quality measures on made-up spikes.'; assert a in s
s=s.replace(a,'whether spikes are detected twice, and the ported quality measures on made-up spikes.')
open(R,'w').write(s)
E
python3 $TMPDIR/prose.py && grep -n "| methods-five" entries/mccallum-2017/README.md
(time timeout 3000 python tools/entry.py all entries/mccallum-2017) 2>&1 | tail -25; date -u
```

```
24:| methods-five-components | Not reproduced | 96.5% to 98.2% with T1 |
Installed kernelspec registry-mccallum-2017 in executed/mccallum-2017/.venv/share/jupyter/kernels/registry-mccallum-2017
0 error(s)
pass  reproduce_mccallum_2017.ipynb  (189 s)

real	3m23.799s
user	9m3.175s
sys	0m12.539s
Sat Dec 26 17:06:41 UTC 2026
```

**Agent**

The clean run passes. I'll check the executed copy against the text and look at the changed figures.

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/mccallum-2017/reproduce_mccallum_2017.ipynb > $TMPDIR/nb2.txt
grep -n "Error\|Traceback\|Warning" $TMPDIR/nb2.txt | head
awk '/^##### /{p=/id=c0(06|09|27|42|70)/} p' $TMPDIR/nb2.txt | grep -v "^ *\(for\|print\|rows\|def\)" | grep -E "^T[12] S.*R1 trailing|  0\.|closest|threshold|all pairs|followed|pulse|undet" | head -40
python3 - <<'E'
import json,base64,os
nb=json.load(open('executed/mccallum-2017/reproduce_mccallum_2017.ipynb'))
for c in nb['cells']:
    if c.get('id') in('c048','c051','c054'):
        for o in c['outputs']:
            if 'image/png' in o.get('data',{}): open(os.environ['TMPDIR']+f"/{c['id']}.png",'wb').write(base64.b64decode(o['data']['image/png']))
        
E
diff <(sed -n '/id=c011/,/id=c012/p' $TMPDIR/nb2.txt | grep "T1 S1" -A8 | tail -8) /dev/null | head -9
wc -c executed/mccallum-2017/*.ipynb; ls executed/mccallum-2017
```

```
v = [cs.undetected(cut(true), 1) for _ in range(20)]; print(f"  {true:.2f}: {np.mean(v):.3f}, {np.std(v):.3f}")
undetected, Gaussians cut at threshold, 3000 spikes, 20 draws each (true fraction: mean estimate, SD):
  0.02: 0.021, 0.004
  0.05: 0.053, 0.007
  0.10: 0.103, 0.012
  0.16: 0.163, 0.018
  0.25: 0.249, 0.021
  0.37: 0.360, 0.036
  0.45: 0.465, 0.042
TABLE2 = {7: dict(undetected=0.1208, censored=(0.0058, 0.0066)), 10: dict(undetected=0.1713, censored=(0.0041, 0.0039)),
          16: dict(undetected=0.1472, censored=(0.0033, 0.0035))}   # Table 2 of the paper, Group 1; both groups
        out.append({"day": d, "k": k, "undetected": cs.undetected(s, 1), "spikes": len(s["t"])})
    K2[d] = float(q.k.iloc[(q.undetected - TABLE2[d]["undetected"]).abs().argmin()])
    near = q.assign(off=(q.undetected - TABLE2[d]["undetected"]).abs()).nsmallest(4, "off")
    """Sorted spikes per day: a list of units, each with the recordings it covers. T is a threshold, or
    (threshold, dead time in samples, which of two close maxima is kept)."""
        else:  # each recording alone; T1 from its own SD, T2 and T3 the day's threshold
day 7: closest to 0.1208: 5.1 SD (0.121), 6.7 SD (0.121), 5.3 SD (0.126), 2.5 SD (0.114)
day 10: closest to 0.1713: 7.1 SD (0.174), 6.9 SD (0.165), 6.5 SD (0.163), 6.7 SD (0.182)
day 16: closest to 0.1472: 6.8 SD (0.149), 6.5 SD (0.137), 6.7 SD (0.160), 6.6 SD (0.127)
[... 32 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c048.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c051.png"
}
```

Result: no output.

**Agent**

The figures agree with the text, and the uncentred day-7 and day-16 ranges look close to the paper's axes. I'll print those ranges so the choice can be checked, then re-run while I write the record.

**Agent calls Bash**

```bash
cat > $TMPDIR/p3.py <<'E'
import json
P='entries/mccallum-2017/reproduce_mccallum_2017.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
s=''.join(C['c048']['source'])
s+='''P = centroids("T1", "a0")[1]
print("Range of the first component, uncentred (T1):", {d: (round(float(p[:, 0].min())), round(float(p[:, 0].max()))) for d, p in P.items()}, "; 1st to 99th percentile:",
      {d: tuple(np.percentile(p[:, 0], [1, 99]).round().astype(int).tolist()) for d, p in P.items()}, "; axes of the paper's plots: day 7, 0 to 120; day 16, 0 to 80")
'''
C['c048']['source']=s.splitlines(keepends=True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/p3.py
(python tools/entry.py all entries/mccallum-2017 > $TMPDIR/run.txt 2>&1) &
cat > $TMPDIR/rec.py <<'E'
import yaml
F='attempts/mccallum-2017-01.yaml'
r=yaml.safe_load(open(F)); O={o['claim']:o for o in r['outcomes']}
def rep(c,a,b):
    n=O[c]['notes']; assert n.count(a)==1,(c,a,n.count(a)); O[c]['notes']=n.replace(a,b)
C1='The result is for the fcm clusters and does not show that clusters separated by hand would fail. '
Q=' Question for the paper\'s authors.'
DEAD='Variants with a dead time in the detection, which the paper does not mention, are shown and decide nothing. They are 0.75 ms (the shadow of ss_detect in UMS2000) and 1.75 ms (chosen here from the excess of close pairs of detections).'
def before_q(c,t): rep(c,Q,' '+t.strip()+Q)
before_q('fig3c-two-groups','''With T1 the mixture fit ends with one component holding 91% to 94% of the spikes and a broad one for the rest, which inflates the fractions near 0.9. At the fcm clusters before any fit the overlap is 0.06 to 0.23 with T1, still above the limits for both groups on every day. Pairs of detections 1.25 to 1.75 ms apart are too many, most clearly on day 10, but no day passes with a dead time of 0.75 or 1.75 ms either. '''+C1)
O['fig3c-two-groups']['deviations'].append(DEAD)
rep('fig3d-group1-falls','by 1.60 to 1.78 with p = 0.061 to 0.10','by 1.33 to 1.61 with p = 0.12 to 0.23')
before_q('fig3d-group1-falls','With a dead time of 1.75 ms the difference is -5.87 (p = 4.3e-05).')
rep('fig3d-group1-recovers','12 of 16 readings are significant; T2 with W2 (4 readings, 8 events) gives a rise of 1.47 to 1.65 with p = 0.074 to 0.11, which would be partially reproduced.','11 of 16 readings are significant; five with T2 (all four with W2, and one with W1) give a rise of 0.82 to 1.58 with p = 0.071 to 0.32, which would be partially reproduced. With a dead time of 1.75 ms the difference is 4.39 (p = 6.7e-05).')
before_q('fig3d-group1-returns-to-baseline','With a dead time of 1.75 ms p is 0.048.')
rep('fig3d-group2-rises','(p at most 0.0011)','(p at most 0.0021)')
rep('fig3-hypoxia-repeatable-days','and in 7 or 8 with T2','and in 5 to 7 with T2, where the mean fall of Group 1 on days 10 and 16 is only 0.10 to 0.50')
before_q('table1-refractory-below-017','A dead time of 0.75 ms changes at most 3 violations. One of 1.75 ms leaves 20, 33 and 42 of 35, 96 and 96 violations in Group 1 and fractions of 0.26, 0.24 and 0.30, with 3 of 6 below 0.17 (not reproduced). '+C1)
O['table1-refractory-below-017']['deviations'].append(DEAD)
rep('table2-group1-more-undetected','is 0.0314, 0.0444 and 0.000647 for Group 1 and below 1e-7 for Group 2','is 0.0331, 0.052 and 0.00032 for Group 1 and 0.0001 or less for Group 2')
before_q('table2-group1-more-undetected','The paper\'s fractions may come from clusters separated by hand.')
rep('table2-few-censored-overlapping','0.0025 to 0.0054 with T2','0.0024 to 0.0054 with T2')
before_q('table2-few-censored-overlapping','At the clusters before the mixture is fitted no overlap fraction is within the limit (6 of 12 together, the same outcome). With a dead time of 1.75 ms it is 8 of 12 with T1 and 7 of 12 with T2. '+C1)
a=O['fig4a-pc-stable']; a['outcome']='partially_reproduced'
n=a['notes']; q=n[n.index(Q):]
a['notes']='''With components for each day and uncentred scores (a0) the criterion holds for 4 of 6 group and day pairs under T1 and 3 of 6 under T2. With components common to all days (b) it holds for 3 of 6 under both. With each day's scores centred on that day (a) it holds for 6 of 6, which would be reproduced, but almost by construction, as centring puts the two groups on opposite sides of 0 every day. Under (a0) and (b) Group 2 of day 16 lies nearer to Group 1 of an earlier day than to itself, as the spikes are smaller on day 16. The statement also says that the groups are separate, which fig3c-two-groups does not find. Same under five seeds. The paper's plots may be of clusters separated by hand.'''+q.replace('for all days together?','for all days together, and were the waveforms centred?')
i=[k for k,d in enumerate(a['deviations']) if d.startswith('Assumption on the components')][0]
a['deviations'][i]='''Assumption on the components. Reading (a), components for each day, is adopted with the waveforms projected as they are, without centring. The paper calculated the quality metrics "for each day" (Methods) and shows each day in a figure of its own, whose legend says it uses that day's data. It made the plots with plot_features of UMS2000 (Methods), which multiplies uncentred waveforms by the components, and the first component runs from 0 to 120 and from 0 to 80 on the axes of Supplementary Figures 6a and 7a. Centred scores and components common to all days are shown beside it.'''
f=O['fig4b-crosscorrelation-trend']
rep('fig4b-crosscorrelation-trend','With T2 it is 2.3, p = 0.71','With T2 it is 1.9, p = 0.74')
rep('fig4b-crosscorrelation-trend','(45.6 to 87.8)','(45.9 to 87.8)')
before_q('fig4b-crosscorrelation-trend','The support is weak. The day-10 curve is no steady rise; with T1 it climbs to 23.3 Hz at -58 to -20 ms, dips around zero lag and is 22.8 and then 21.0 Hz at positive lags. A test over 20 s blocks, which does not take neighbouring bins as independent, agrees with the regression (p = 6.4e-05 with T1, 0.58 with T2). The paper\'s curve may be of clusters separated by hand.')
rep('fig4cd-refractory-day10','10 against 1 with T2','9 against 1 with T2'); rep('fig4cd-refractory-day10','0.120 against 0.029','0.118 against 0.032')
before_q('fig4cd-refractory-day10','With a dead time of 0.75 ms the counts with T1 are 93 and 13, and with 1.75 ms 33 and 7. '+C1)
O['fig4cd-refractory-day10']['deviations'].append(DEAD)
rep('methods-five-components','0.975, 0.961 and 0.955 with T2; for single recordings 0.965 to 0.982 and 0.954 to 0.979','0.976, 0.960 and 0.954 with T2; for single recordings 0.965 to 0.982 and 0.953 to 0.979')
g=[x for x in r['findings'] if 'principal components of Figure 4a' in x['statement']]; assert len(g)==1
g[0]['statement']='''The paper does not say whether the principal components of Figure 4a and Supplementary Figures 6a and 7a were computed for each day or for all days together, or whether the waveforms were centred. The axes, which start at 0 on the first component, suggest uncentred waveforms. The groups keep their places on all days only with components for each day and centred waveforms. Question for the authors. Which was it?'''
R=[]
def v(c,outcome,reason,response,agrees=True): R.append(dict(claim=c,agrees=agrees,outcome=outcome,reason=reason,response=response))
B1='(Problem 1) The port of undetected.m sets the starting SD from values at or below the mode where the original uses those at or above it, so the T2 thresholds are probably too high and all T2 results are unreliable.'
F1='The port is corrected and tested at seven known fractions from 0.02 to 0.45. T2 is now 5.1, 7.1 and 6.8 SD on days 7, 10 and 16 (it was 5.2, 6.9 and 6.5), so the corrected thresholds are not lower on the whole.'
B3='(Problem 3) Negative outcomes under C1 do not show that the paper\'s own clusters fail.'
F3='The conclusion now says so.'
v('fig3c-two-groups','not_reproduced','No day is within both limits under T1/T2 x S1/S2 or any of five seeds. T1 S1 false-positive overlap is 0.86-0.91 for Group 1, against a limit of 0.0377. (Problem 2) Possible repeat detections were never checked; they could draw one mixture component onto the tail, which would explain overlaps near 0.9. '+B3+' It asked for a histogram of intervals under 3 ms, the mean waveform of the tail events, a rerun with a 0.75 ms dead time, the fitted components and the overlap at the starting clusters.',
 'All of these are added. The verifier is right that one component goes to a broad minority of the spikes (6% to 9% with T1), and the conclusion says so. The overlap at the starting clusters (0.06 to 0.23) is still above the limits on every day. Close pairs of detections are in excess at 1.25 to 1.75 ms, so 0.75 ms removes almost none; a variant of 1.75 ms is added, and no day passes with either. '+F3+' Outcome unchanged.')
v('fig3d-group1-falls','reproduced','Leading reading: -6.00 spikes/s, p = 3.3e-5, n = 11. All four T2 readings fall with p = 0.061-0.10 (partial), but T2 is mis-set. '+B1,F1+' Under it the fall is 1.33 to 1.61 with p = 0.12 to 0.23, still partial. Outcome unchanged, on the assumption of T1.')
v('fig3d-group1-recovers','reproduced','+4.40, p = 9.7e-5, n = 9. 12 of 16 readings reproduce. The four partial ones are all T2 with W2.','With the corrected T2, 11 of 16 readings reproduce and five with T2 are partial. Outcome unchanged.')
v('fig3d-group1-returns-to-baseline','not_reproduced','The criterion is judged on the leading reading only: -0.93 [-1.74, -0.11], p = 0.030. This is fragile: 13 of 16 readings give p >= 0.05, and so do thresholds of 4.5-6 SD.','No change to the outcome. The conclusion already calls it fragile. A variant with a dead time of 1.75 ms is added (p = 0.048).')
v('fig3d-group2-rises','reproduced','+5.65, p = 5.0e-4. All 8 readings agree.','Rerun with the corrected T2; all 8 still agree.')
v('fig3d-group2-recovers','reproduced','-3.99, p = 4.9e-4. All 16 readings agree.','Rerun with the corrected T2; all 16 still agree.')
v('fig3d-group2-above-baseline','partially_reproduced','+0.71, p = 0.063. Readings split 2 reproduced, 10 partial, 4 not reproduced.','Rerun with the corrected T2; the split is the same.')
v('fig3-hypoxia-repeatable-days','reproduced','Group 1 falls and Group 2 rises on all three days in every reading. Under T1, 11 of 11 events do both.','Rerun with the corrected T2. All three days still hold; both groups change as stated in 5 to 7 of 11 events (7 or 8 before), and the conclusion says that the fall of Group 1 is then small on days 10 and 16.')
v('table1-refractory-below-017','not_reproduced','T1 has 2 of 6 values below 0.17, with Group 1 at 0.45, 0.71 and 0.70. T2 has 5 of 6 (partial), but that rests on problem 1. (Problem 2) Repeat detections could inflate Group 1 violations. '+B3,F1+' It still gives 5 of 6. With a dead time of 0.75 ms T1 gives 2 of 6, and with 1.75 ms, which removes about half of the Group 1 violations, 3 of 6, both not reproduced. '+F3+' Outcome unchanged.')
v('table2-group1-more-undetected','reproduced','Group 1 exceeds Group 2 on 3 of 3 days under T1. The day-16 value is only 0.0006, against 0.1472 in the paper. (Problem 1) The port and the original agree at low fractions, so the T1 result probably stands.','It stands with the corrected port, on 3 of 3 days (0.0331, 0.052 and 0.00032 against 0.0001 or less). The conclusion now notes how small the day-16 value is.')
v('table2-few-censored-overlapping','partially_reproduced','8 of 12 values are within limits under both T1 and T2: censored 6 of 6, overlap 2 of 6. '+B3,'Still 8 of 12 under both. The overlap at the starting clusters and with a dead time of 1.75 ms is added (6 of 12, and 8 and 7 of 12). '+F3)
v('fig4a-pc-stable','partially_reproduced','Reading (a) holds for 6 of 6 and reading (b) for 3 of 6, under both T1 and T2. Reading (a) is nearly automatic (Problem 4), as per-day centring places the two groups on opposite sides of zero every day. The axes of Supplementary Figures 6a and 7a run from 0 to 120 and 0 to 80 on PC1, and plot_features projects uncentred waveforms, so the paper\'s plots are probably per-day and uncentred. Neither the claims file nor the notebook includes that reading.',
 'Outcome changed from reproduced to partially reproduced. The uncentred reading is added and adopted, as the axes and plot_features support it. It holds for 4 of 6 pairs with T1 and 3 of 6 with T2, and as the verifier expected Group 2 of day 16 lies nearer to Group 1 of day 7 than to Group 2 of day 7. Uncentred scores are one way of computing reading (a) of the criterion, a detail the claims file leaves open and does not misread, so no question is put to a reader.',False)
v('fig4b-crosscorrelation-trend','reproduced','Reproduced, weakly. T1 day 10: slope +19.1, p = 0.0066. T2: slope +2.3, p = 0.71. Mean rates are 20.0 Hz below zero lag and 21.0 Hz above. (Problem 5) The day-10 correlogram is not a steady upward trend, and the regression treats neighbouring bins as independent. The claims file prescribes this test, so the outcome stands, but the support is weak.',
 'The conclusion now says that the support is weak and describes the shape of the curve. A test over 20 s blocks is added, which gives p = 6.4e-05 with T1 and 0.58 with T2. With the corrected T2 the slope is 1.9 (p = 0.74). Outcome unchanged.')
v('fig4cd-refractory-day10','not_reproduced','Group 1 exceeds Group 2 by count and by fraction under T1 (96 vs 13; 0.71 vs 0.10) and T2 (10 vs 1; 0.12 vs 0.03). (Problem 2) The failure may partly reflect detection. '+B3,'Rerun with a dead time. The T1 counts are 93 and 13 with 0.75 ms and 33 and 7 with 1.75 ms, so Group 1 still exceeds Group 2. '+F3+' Outcome unchanged.')
v('methods-five-components','not_reproduced','Five components hold 95.4-98.2% under T1/T2 and S1/S2. None exceeds 99%.','With the corrected T2 the range is 95.3% to 98.2%. Outcome unchanged.')
v('snr-above-10db','partially_reproduced','Every glossopharyngeal group and recording exceeds 10 dB, the lowest at 10.1 dB (unfiltered, 10 log10). There are no vagus data, and the criterion makes that case partial.','No change.')
why={'These need three subjects over 10 weeks. The archive has one rat on days 7-16.':['fig2c-snr-levels','fig2c-snr-stable'],
'There is no impedance series, and the impedances stored in the recordings are 0.':['fig2b-impedance-stable'],
'There are no bench data.':['fig2a-flexural-rigidity','suppfig1a-conductive-flexible','suppfig5-no-triboelectric-noise'],
'There are no vagus recordings.':['fig1f-vagus-16-weeks','fig5-vagus-gastric-bursts'],
'There are no histology images. The only jpg is the banner.':['fig6-7-no-inflammation','fig6-7-thin-encapsulation','disc-thinner-than-other-implants'],
'There are no stimulation data.':['fig8-threshold-slope','fig8-threshold-rise-week4','disc-stimulation-16-months']}
for t,cs in why.items():
    for c in cs: v(c,'blocked',t,'No change.')
assert [x['claim'] for x in R if x['claim'] not in O]==[] and {x['claim'] for x in R}==set(O)
order={c:i for i,c in enumerate(O)}; R.sort(key=lambda x:order[x['claim']])
r['verifications']=[dict(date='2026-12-26',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file. The verifier tested helper functions on synthetic inputs, compared the ports with the UMS2000 source, and checked the archive\'s file list for the blocked claims. It did not download the recordings or rerun the notebook, and says that docs/protocol.md was not supplied to it. Its report is transcripts/mccallum-2017/verifier-1-report.md.',results=R)]
yaml.safe_dump(r,open(F,'w'),sort_keys=False,width=110,allow_unicode=True)
E
python3 $TMPDIR/rec.py; git diff --stat; git diff attempts | grep "^-" | head -80; wait; tail -5 $TMPDIR/run.txt; python3 $TMPDIR/dump.py executed/mccallum-2017/reproduce_mccallum_2017.ipynb | grep "Range of the first"
```

```
attempts/mccallum-2017-01.yaml                     | 830 +++++++++++++--------
 entries/mccallum-2017/README.md                    |   7 +-
 entries/mccallum-2017/cnt_sort.py                  |  50 +-
 .../mccallum-2017/reproduce_mccallum_2017.ipynb    | 225 ++++--
 4 files changed, 734 insertions(+), 378 deletions(-)
--- a/attempts/mccallum-2017-01.yaml
-  notes: No day has both groups within the overlap limits (0.0377 for false positives, 0.0430 for false
-    negatives) under T1 or T2 and S1 or S2, or under any of five seeds. In the leading reading one group
-    on each day has a false positive fraction of 0.897, 0.864 and 0.915 (paper, at most 0.0343). The spike
-    amplitudes form one continuous distribution that fcm cuts in two; the halves are separated as well
-    as those of one Gaussian cloud of the same covariance (d' 2.87, 2.71 and 2.56 against 2.63, 2.64 and
-    2.64). L-Ratios are 0.09 to 0.24. The mixture fit was checked against scikit-learn while preparing
-    (not run in the notebook). Question for the paper's authors. Which spike threshold was used on each
-    day, and do Tables 1 and 2 and Figure 4 rest on the fcm clusters or on clusters separated by hand
-    in UMS2000?
-  - Assumption on the clusters. The measures are computed on the fuzzy c-means clusters (C1). The Methods
-    also say "Spikes were separated using the splitmerge_tool GUI" of UMS2000, a sorting by hand that
-    cannot be repeated from the paper.
-  - Taken from the authors' script in the dataset (files/code/run_Intan_postProcess.m, butt_band.m), as
-    the paper does not say. The nerve channel is the mean of amplifiers 0 to 7, the filter is a Butterworth
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p4.py <<'E'
import json,yaml,subprocess
P='entries/mccallum-2017/reproduce_mccallum_2017.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
s=''.join(C['c049']['source']); a='Reading (a0) is adopted.'; assert s.count(a)==1
s=s.replace(a,'Reading (a0) is adopted. With T1 its first component runs from 20 to 118 on day 7 and from 5 to 77 on day 16, which fits the axes of the paper\'s plots for those days (0 to 120 and 0 to 80).')
C['c049']['source']=s.splitlines(keepends=True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
F='attempts/mccallum-2017-01.yaml'
old=subprocess.check_output(['git','show','HEAD:'+F],text=True)
w=[w for w in range(70,130) if yaml.safe_dump(yaml.safe_load(old),sort_keys=False,width=w,allow_unicode=True)==old]; print('widths',w)
r=yaml.safe_load(open(F)); o={x['claim']:x for x in r['outcomes']}['fig4a-pc-stable']
k=[i for i,d in enumerate(o['deviations']) if d.startswith('Assumption on the components')][0]
a='Centred scores and components common'; assert a in o['deviations'][k]
o['deviations'][k]=o['deviations'][k].replace(a,'The uncentred scores here run from 20 to 118 on day 7 and from 5 to 77 on day 16 with T1, which fits those axes. '+a)
yaml.safe_dump(r,open(F,'w'),sort_keys=False,width=w[0] if w else 100,allow_unicode=True)
E
python3 $TMPDIR/p4.py
git diff --stat
python tools/entry.py all entries/mccallum-2017 2>&1 | tail -4
python tools/entry.py check entries/mccallum-2017; python tools/entry.py --help | head -30; ls tools | head -40
git diff | grep '^+' | grep -niE "—|\brather\b" ; python tools/entry.py check 2>&1 | tail -5; date -u; git status --short | head
```

```
widths [100]
 attempts/mccallum-2017-01.yaml                     | 345 ++++++++++++++++++---
 entries/mccallum-2017/README.md                    |   7 +-
 entries/mccallum-2017/cnt_sort.py                  |  50 ++-
 .../mccallum-2017/reproduce_mccallum_2017.ipynb    | 225 +++++++++++---
 4 files changed, 516 insertions(+), 111 deletions(-)
Installed kernelspec registry-mccallum-2017 in executed/mccallum-2017/.venv/share/jupyter/kernels/registry-mccallum-2017
0 error(s)
pass  reproduce_mccallum_2017.ipynb  (186 s)
0 error(s)
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
[... 76 more lines not kept]
```

**Agent**

I've answered the round-1 report. One outcome changed, `fig4a-pc-stable`, and the other 29 stay as they were. The entry was re-run from a clean environment (187 s) and passes its checks with 0 errors. The round is recorded under `verifications` with a result for all 30 claims. Nothing is committed.

## Outcome changed
**`fig4a-pc-stable`: reproduced → partially reproduced.** The verifier was right that centring each day's scores makes the test pass almost automatically. The paper's plotting function and figure axes point to uncentred scores, so I adopted those. The criterion then holds for 4 of 6 group and day pairs under T1 (the default threshold, 3.9 SD) and 3 of 6 under T2 (the threshold matched to the paper's Table 2).

## Corrected
- **Undetected-spike measure:** the port had the error the verifier described. It now recovers known fractions from 0.02 to 0.45.
- **T2 thresholds:** these are now 5.1, 7.1 and 6.8 SD, where they were 5.2, 6.9 and 6.5. They did not fall overall, as the verifier had expected, and no outcome changed because of it.

## Added
- **Repeat detections:** there are too many pairs of detections 1.25 to 1.75 ms apart, mostly on day 10. A dead time of 0.75 ms removes almost none of them. One of 1.75 ms removes roughly half of Group 1's refractory violations under T1. `fig3c`, `table1` and `fig4cd` still fail either way.
- **Overlap fit:** the values near 0.9 are inflated by a broad component holding 6 to 9% of the spikes under T1. Overlap before any fitting (0.06 to 0.23) is still above the limits on every day.
- **`fig4b`:** the text now calls the support weak and describes the curve's shape. A test over 20 s blocks agrees with the original regression.
- **Hand-separated clusters:** the conclusions on `fig3c`, Figure 4 and Tables 1 and 2 now say the paper may have used these. A negative result here does not show that those clusters fail.

## Not done
- **No reader question:** the verifier found no misreading in the claims file. The uncentred scores are a detail it leaves open.
- **Hand sorting:** it cannot be repeated from the paper, so those claims still rest on the automatic clusters.
- **Figure 3d rates:** they could not be compared, because that table exists only as an image.
- **Critical findings:** no finding is rated `critical`, so there are none for the verifier to review in round 2.

## End of run

34 turns, 21 minutes, $3.39 at API prices, result: success.
