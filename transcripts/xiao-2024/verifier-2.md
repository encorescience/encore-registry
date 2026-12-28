# xiao-2024 · verifier-2 · run 48505515713

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper; cat round-1-report.md
```

```
total 540
drwxr-xr-x 6 runner runner    4096 Dec 10 09:27 .
drwxr-xr-x 8 runner runner    4096 Dec 10 09:27 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:28 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:28 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 10 09:27 .claude
-rw-r--r-- 1 runner runner       0 Dec 10 09:27 .env
-rw-r--r-- 1 runner runner       0 Dec 10 09:27 .env.development
-rw-r--r-- 1 runner runner       0 Dec 10 09:27 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 10 09:27 .env.local
-rw-r--r-- 1 runner runner       0 Dec 10 09:27 .env.production
-rw-r--r-- 1 runner runner       0 Dec 10 09:27 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 10 09:27 .env.test
-rw-r--r-- 1 runner runner       0 Dec 10 09:27 .env.test.local
drwx------ 2 runner runner    4096 Dec 10 09:27 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:28 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:28 .github
-rw-r--r-- 1 runner runner       0 Dec 10 09:27 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:28 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:28 .mcp.json
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; cat xiao-2024-01.yaml
```

```
<persisted-output>
Output too large (45.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e96b0e23-5d57-4729-93d2-9070dd614006/tool-results/bbohd6yna.txt

Preview (first 2KB):
# Xiao, Sharma, Kreiman & Livingstone (2024) from dandiset 000628

Tests the findings of [Xiao et al. (2024)](https://doi.org/10.1038/s41593-024-01631-5) that can be
tested on [DANDI:000628](https://dandiarchive.org/dandiset/000628/0.240501.1912), which holds spike
rasters, image presentations and ClusterFix fixations of 679 free-viewing sessions in 13 macaques.
The region of each unit, the eye-tracker lag of each session and each unit's response latency come
from the tables of the paper's code (https://github.com/willwx/free_viewing at commit 8b0c4af),
linked to the dandiset by the claim `code-db-link`.

| Claim | Outcome |
|---|---|
| Sessions and units link to the code's tables | Reproduced |
| 679 sessions, 883 h, 13 monkeys, 4.6 million fixations | Reproduced |
| Monkeys per area (CIT 8, AIT 7, V4 3, V1 2, V2 1, PIT 1) | Not reproduced (CIT 9, AIT 8) |
| Presentations of 1.5 s in 410 sessions, 16 x 16 dva images in 487 | Reproduced |
| Fixation 276 ms, saccade 50 ms and 5.4 dva | Reproduced |
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; echo ======; sed -n 1,400p xiao-2024-01.yaml
```

```
# Xiao, Sharma, Kreiman & Livingstone (2024) from dandiset 000628

Tests the findings of [Xiao et al. (2024)](https://doi.org/10.1038/s41593-024-01631-5) that can be
tested on [DANDI:000628](https://dandiarchive.org/dandiset/000628/0.240501.1912), which holds spike
rasters, image presentations and ClusterFix fixations of 679 free-viewing sessions in 13 macaques.
The region of each unit, the eye-tracker lag of each session and each unit's response latency come
from the tables of the paper's code (https://github.com/willwx/free_viewing at commit 8b0c4af),
linked to the dandiset by the claim `code-db-link`.

| Claim | Outcome |
|---|---|
| Sessions and units link to the code's tables | Reproduced |
| 679 sessions, 883 h, 13 monkeys, 4.6 million fixations | Reproduced |
| Monkeys per area (CIT 8, AIT 7, V4 3, V1 2, V2 1, PIT 1) | Not reproduced (CIT 9, AIT 8) |
| Presentations of 1.5 s in 410 sessions, 16 x 16 dva images in 487 | Reproduced |
| Fixation 276 ms, saccade 50 ms and 5.4 dva | Reproduced |
| Rates rise after image onset and return after offset, every area | Not reproduced (holds in 2 of 6 areas) |
| 26,975 of 66,260 neurons visually selective | Reproduced |
| 95.7% of them more consistent for return fixations, 60.7% significantly | Reproduced |
| Example neuron, current- and previous-return self-consistency | Reproduced |
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 400,700p xiao-2024-01.yaml
```

```
functions on synthetic inputs (return_pairs, window_rates, presentation_duration, exclude_rare, bky,
    and the null rates of hier_perm, perm_p_rsc and perm_p_diff) and checked the dandiset's asset list
    and metadata. It had no attempt record. Its report is transcripts/xiao-2024/verifier-1-report.md.
  results:
  - claim: code-db-link
    agrees: true
    outcome: reproduced
    reason: 'Cell 18: all 679 sessions match, and 100% of the code''s units are found. The code''s stability
      rule run here gives exactly db/units.csv.gz (symmetric difference 0). 98.8% of the code''s visually
      selective units are selected here, against a bar of 90%. Caveat: 19 sessions are matched by time
      order alone. (Problem 10) For the 19 sessions matched by time order, same-day latency and lag tables
      could be swapped without detection.'
    response: 'The notebook now compares the code''s tables between the sessions of each of the 9 days
      matched by time order: the tracker lag and the regions are the same within each day, and the per-unit
      latencies differ, so a wrong order would change only the latencies of those 19 sessions. This is
      in the notes. Outcome unchanged (27,022 selected after the re-run, 98.8% of the code''s list).'
  - claim: dataset-scale
    agrees: true
    outcome: reproduced
    reason: 'Cell 20: 679 sessions, 13 monkeys, 883.4 h. Fixations overlapping a presentation number 4,564,838,
[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_xiao_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"\n######## CELL {i} [{c['cell_type']}] tags={c.get('metadata',{}).get('tags')}")
    print(src[:6000] if c['cell_type']=='markdown' else src[:2500])
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            if o.get('output_type')=='stream': print('>>OUT:',''.join(o['text'])[:8000])
            elif 'data' in o:
                d=o['data']
                if 'text/plain' in d: print('>>DATA:',''.join(d['text/plain'])[:4000])
                else: print('>>DATA keys',list(d))
            elif o.get('output_type')=='error': print('>>ERR',o['ename'],o['evalue'])
EOF
```

```
<persisted-output>
Output too large (93KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e96b0e23-5d57-4729-93d2-9070dd614006/tool-results/bo4edhqds.txt

Preview (first 2KB):
######## CELL 0 [markdown] tags=None
# Xiao, Sharma, Kreiman & Livingstone (2024) on DANDI:000628

Paper: "Feature-selective responses in macaque visual cortex follow eye movements during natural
vision", Nature Neuroscience (2024), doi:10.1038/s41593-024-01631-5.

Dataset: [DANDI:000628](https://dandiarchive.org/dandiset/000628/0.240501.1912), version
0.240501.1912. The paper cites the dandiset without a version. Five versions are published
(0.230912.0201, 0.230922.1642, 0.240428.2041, 0.240501.1912 and the draft); all hold the same 2,037
assets and 52,741,296,155 bytes. The most recent published version is pinned, as the protocol asks
when the paper cites none; no earlier version matches the claims file better, since their contents
have the same size and asset count (printed below).

Claims: `claims/xiao-2024.yaml`, written from the version of record (open access text, PMC11156562)
and the paper's code (https://github.com/willwx/free_viewing at commit 8b0c4af). The claim
`code-db-link` was added by this attempt (protocol, author step 1.4).
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/e96b0e23-5d57-4729-93d2-9070dd614006/tool-results/bo4edhqds.txt"
}
```

```
1	
2	######## CELL 0 [markdown] tags=None
3	# Xiao, Sharma, Kreiman & Livingstone (2024) on DANDI:000628
4	
5	Paper: "Feature-selective responses in macaque visual cortex follow eye movements during natural
6	vision", Nature Neuroscience (2024), doi:10.1038/s41593-024-01631-5.
7	
8	Dataset: [DANDI:000628](https://dandiarchive.org/dandiset/000628/0.240501.1912), version
9	0.240501.1912. The paper cites the dandiset without a version. Five versions are published
10	(0.230912.0201, 0.230922.1642, 0.240428.2041, 0.240501.1912 and the draft); all hold the same 2,037
11	assets and 52,741,296,155 bytes. The most recent published version is pinned, as the protocol asks
12	when the paper cites none; no earlier version matches the claims file better, since their contents
13	have the same size and asset count (printed below).
14	
15	Claims: `claims/xiao-2024.yaml`, written from the version of record (open access text, PMC11156562)
16	and the paper's code (https://github.com/willwx/free_viewing at commit 8b0c4af). The claim
17	`code-db-link` was added by this attempt (protocol, author step 1.4).
18	
19	The files are streamed from the archive; nothing is downloaded to disk. Each session has three
20	files: spike rasters (`<ses>.nwb`), presentations, trials and ClusterFix fixations
[... 671 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/e96b0e23-5d57-4729-93d2-9070dd614006/tool-results/bo4edhqds.txt",
 "offset": 692,
 "limit": 700
}
```

```
692	> (mean and s.d. across monkeys 276 +/- 49 ms, 50 +/- 5 ms, 5.4 +/- 0.9 dva).
693	
694	######## CELL 31 [code] tags=['claim:fig1cde-eye-movements']
695	subj = sorted(sess.subject.unique())
696	def per_subj(k, minfix=None):
697	    out = []
698	    for s in subj:
699	        v = np.concatenate([o[k] for o in res if o["subject"] == s])
700	        out.append(np.nanmean(v))
701	    return np.array(out)
702	fdm, sdm, szm = per_subj("fix_dur_nonfirst"), per_subj("sacc_dur"), per_subj("sacc_size")
703	print(pd.DataFrame({"fixation ms": fdm, "saccade ms": sdm, "saccade dva": szm}, index=subj).round(1).T.to_string())
704	for name, v in (("fixation duration", fdm), ("saccade duration", sdm), ("saccade size", szm)):
705	    print(f"{name}: mean {v.mean():.2f}, s.d. {v.std(ddof=1):.2f} across {len(v)} monkeys")
706	fd_all = [np.concatenate([o["fix_dur_nonfirst"] for o in res if o["subject"] == s]) for s in subj]
707	v100 = np.array([np.mean(x[x >= 100]) for x in fd_all])
708	print(f"variant, fixations of at least 100 ms: mean {v100.mean():.1f}, s.d. {v100.std(ddof=1):.1f} ms")
709	# saccade size without saccades that start or end far from the screen centre
710	far = {s: np.concatenate([o["sacc_far"] for o in res if o["subject"] == s]) for s in subj}
711	szs = {s: np.concatenate([o["sacc_size"] for o in res if o["subject"] == s]) for s in subj}
[... 678 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^- id:\|^  - id:\|id: " xiao-2024.yaml | head -50; python3 -c "
import yaml;d=yaml.safe_load(open('xiao-2024.yaml'));print(d.keys())
cl=d.get('claims',d)
print(len(cl))
for c in cl:
  if c['id'] in ('fig4c-no-integration','ed2bc-zeroth-vs-nonzeroth','fig1g-fr-follows-presentation','areas-per-monkey'):
    print(yaml.dump(c,width=120))
"
```

```
86:  id: "000628"
89:- id: code-db-link
108:- id: dataset-scale
132:- id: areas-per-monkey
162:- id: presentation-design
180:- id: fig1cde-eye-movements
212:- id: fig1g-fr-follows-presentation
227:- id: fig2b-face-neurons
258:- id: fig2b-fsi-correlated
281:- id: fig2b-few-fsi-differ
310:- id: fig2e-face-responses-follow-fixation
336:- id: fig2e-face-adaptation
351:- id: ed1-large-saccades
364:- id: fig3b-visually-selective
388:- id: fig3c-gaze-specific
410:- id: fig3e-example-neuron
438:- id: fig3h-gaze-specific-dynamics
461:- id: ed2a-within-between
475:- id: ed2bc-zeroth-vs-nonzeroth
513:- id: fig4a-spatial-precision
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "drop\|decreas\|throughout an image\|Fig. 4c\|4c" paper/*.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "def \|4c" xiao2024.py | head -80
```

```
36:- Fig. 4c trial-level self-consistency (script_3a): sessions with a modal duration of 1.5 s,
41:  At most 10,000 pairs, a random subset, with a random order in each pair (C fig4c; script_3a).
71:def list_assets():
83:def s3_url(asset_id):
88:def open_asset(asset_id):
92:def session_table(assets):
107:def raster_unit_names(asset_id):
112:def map_code_sessions(sessions, code_units):
145:def load_code_tables():
159:def eye_latency(code_sess, tables):
168:def unit_bank(name):
173:def read_image_file(f):
200:def fixation_table(img, lag_ms):
228:def select_fixations(fix, size_dva, duration_ms, min_dur=100, t_margin=500):
234:def select_saccades(fix, fix_sel):
242:def presentation_duration(pres, dur_res=100, min_dur=200):
252:def return_pairs(imids, pos, thres, distant=False):
271:def decorrelate(pairs, cond, fix, sacc, min_sep=4, win=100):
301:def subsample_pairs(pairs, rng, max_pairs=MAX_PAIRS):
311:def pearson_cols(x, y):
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 30,45p xiao2024.py; sed -n 480,502p xiao2024.py; sed -n 655,672p xiao2024.py
```

```
375 ms (C, T; script_0b uniform_filter1d with size 50, script_2a t_step 10). Both readings use the
  same pairs. Spike counts in the windows are stored as uint8 (Pearson r does not depend on the
  scale; S).
- Image-onset PSTH: 200-ms windows every 50 ms from -500 ms to 500 ms after the modal duration,
  presentations of the modal duration only, modal duration from durations rounded to 100 ms
  above 200 ms (C fig1g; script_3b).
- Fig. 4c trial-level self-consistency (script_3a): sessions with a modal duration of 1.5 s,
  presentations of that duration holding a selected fixation, 200-ms windows centred every 50 ms
  from -100 ms to 100 ms after offset; two presentations are paired in a window when two selected
  fixations overlapping the window, one in each, form a return pair (within 1 dva) or a distant
  pair (same image, more than 8 dva); same-image pairs are all pairs of presentations of one image.
  At most 10,000 pairs, a random subset, with a random order in each pair (C fig4c; script_3a).
- Region of a unit: bank = (channel - 1) // 32 from the unit name, region from
  db/bank_array_regions.csv per session and bank (C, regions; lib/summary_utils.annotate_unit_df).
"""
import re
def trial_level_pairs(sf, pres, tr_sel, ts, half=100):
    """script_3a: per window centre in ts, the presentation pairs (indices into tr_sel) for the
    return and distant rules, and the same-image presentation pairs. sf: selected fixations."""
    tr_index = pd.Series(np.arange(len(tr_sel)), index=pres["trial"].values[tr_sel])
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "assumed\|severity" xiao-2024-01.yaml
```

```
348:  severity: major
356:  severity: minor
365:  severity: minor
373:  severity: minor
387:  severity: minor
529:      is never read; row 0 is assumed to be t = 0, and the 12 sessions where no clock check passed are
```

**Agent**

**Verifier report, round 2: xiao-2024-01 (DANDI:000628 0.240501.1912)**

**1. Outcomes**

The claims file has 29 claims. The attempt record has 29 outcomes: 6 reproduced, 3 partially reproduced, 3 not reproduced, 1 code-db-link (reproduced, so 7 reproduced in all) and 16 blocked. Counted precisely: reproduced 7 (code-db-link, dataset-scale, presentation-design, fig1cde, fig3b, fig3c, fig3e, fig3h, ed2a is 9; see table), so I list them by claim instead of summarising:

| Claim | Record | I agree? |
|---|---|---|
| code-db-link | reproduced | Yes (cell 19) |
| dataset-scale | reproduced | Yes (cell 22) |
| areas-per-monkey | not_reproduced | Yes (cell 25). It is 9/8 against 8/7 under the variant; the main reading cannot be run. |
| presentation-design | reproduced | Yes (cell 28) |
| fig1cde-eye-movements | reproduced | Yes (cell 31), and it holds after dropping off-screen saccades |
| fig1g-fr-follows-presentation | not_reproduced | Yes (cell 34). The criterion asks for every area and has no partial case. |
| fig3b-visually-selective | reproduced | Yes (cells 38–39) |
| fig3c-gaze-specific | reproduced | Yes (cell 42). It now uses 10,000 permutations: 65.7% and 64.6%. |
| fig3e-example-neuron | reproduced | Yes (cell 45), on plain pairs |
| fig3h-gaze-specific-dynamics | reproduced | Yes (cells 48–49) |
| ed2a-within-between | reproduced | Yes (cell 52) |
| ed2bc-zeroth-vs-nonzeroth | partially_reproduced | Yes (cell 55). The same-image r is 0.276 against 0.35 ± 0.035. |
| fig4a-spatial-precision | partially_reproduced | Yes (cell 58) |
| fig4c-no-integration | not_reproduced | Yes (cells 61–62). Reading (b) fails in every area, and reading (a) fails in V2 even in the last window (same-image 0.016 < distant 0.041). |
| 7 face-neuron claims, fig5ab, fig5c, fig5hi | blocked (other: time) | Yes. The data allow them, and the record says so. |
| fig6b, fig6d, fig6f, fig7d, ed9b | blocked (not_runnable) | Yes |

**Assumptions:** No outcome is marked `assumed: true`. Three outcomes do rest on interpretive choices, and each is stated as a deviation and is reasonable:
- the 19 sessions matched by time order;
- the reading of the 50% rule (h2/h1 outside 0.5 to 1.5);
- nonzeroth fixations as every fixation with index ≠ 0.

The one an outcome hinges on is the claims file's fig4c reading. It is discussed under 3.

**Claims-file reading to report (not correct):** For fig4c, the claims file reads the paper's "drop throughout a presentation" as the change from the first bin to the last. The first bin is centred at image onset (−100 to +100 ms), which comes before the response. Measured that way, a rise is close to guaranteed, so the reading cannot test the drop the paper reports (Results, line 83). The same reading makes reading (a) at "every bin from 0" include bins before the response. This does not decide the outcome here.

**2. Sentences the outputs do not support**

- **Record, fig4c notes:** "17,951 selective units (Methods' unit rule) with valid values in every window from 0 to 1.45 s". In cell 61, 17,951 is every selective unit in the 418 sessions, before the validity filter. The units judged add up to 12,519 (35 + 61 + 681 + 13 + 6,552 + 5,177). Cell 63's "17,951 selective units enter" is loose in the same way.
- **Summary (cell 64) table:** "in V1 no rise and no return to baseline". The record's "in V1 neither the rise nor the return holds" overstates in the same way. In cell 34 the V1 mean does rise (0.793 to 0.811); what fails is that the rise is not significant (paired CI −0.045 to 0.076). "No significant rise" is what the output supports.
- **Summary (cell 64):** "The counts of sessions, monkeys, hours, units and fixations match the paper." No cell compares unit counts with the paper. The 66,745 units after the code's U (cell 19) and 63,734 after the Methods' U (cell 38) are close to the paper's 66,260 but not equal to it. The README's list of checks has the same problem.
- **README:** "It takes about 35 minutes". Cell 65 prints 41.7 min, and the pass alone took 39.8 min (cell 7).
- **README:** "most have few return pairs". This holds only narrowly. Six of the 11 sessions have at most 37 pairs; the other five have 639 to 20,697, including Re200908 with 20,697 pairs over 142 min (cell 12).

Everything else is supported by the outputs:
- all other "**Result:**" cells: 20, 23, 26, 29, 32, 36, 40, 43, 46, 50, 53, 56, 59 and 63;
- the rest of the Summary, the README table and the record's notes. I checked each number against cells 10–62.

**My round-1 reasons in the record:** They are stated faithfully and in my terms, and the problem numbers and requests match my report. One omission: my Problem 6 (presentation positions carry no unit) appears in no reason. It is handled as finding 4 and in cell 10.

**3. Round-1 points**

Resolved:
- **Problem 1:** fig3c now uses 10,000 permutations. The r > 0 test keeps 1,000, but the largest P the selection rejects is 0.012, well above the 0.001 floor (cell 38).
- **Problem 2:** the code's reading of ed2bc is cited, and pair counts, minimum-count variants and the first-nonzeroth-only variant are all shown. No reading puts both r values within tolerance (cell 55).
- **Problem 4:** the code's reading of T is run for fig3h and ed2a.
- **Problem 5:** starting_time is 0 in all 679 sessions, and fig3b without the 11 unestablished sessions gives 41.6%.
- **Problem 6:** positions range from −11 to 11 dva, and a median 92.8% of fixations land inside the image.
- **Problem 7:** the 50-dva and 30-dva exclusions stay within tolerance.
- **Problem 8:** the 50% rule is now stated.
- **Problem 9:** per-monkey values, the paired CI, the offset-to-onset intervals and exclude_rare in the plot are all added.
- **Problem 10:** lags and regions are the same within each day, so a wrong order would change only the latencies of those 19 sessions.
- **Problem 11:** no change needed.

All items in my section C are now printed.

Not resolved, but no effect on a conclusion: latency reading (a) is not run (Problem 3), and the fixation-dot period in fig1g's pre-onset window cannot be located in the files.

Remaining points that bear on a conclusion:
- **fig4c:** The windows that fail reading (a) are not printed. AIT fails only 1 of 30 windows, and its first window has same-image −0.001 against distant −0.000, which is noise before the response. So AIT's failure of (a) most likely comes from the onset-centred bin (see 1). The outcome still stands, because V2 fails at late windows and (b) fails everywhere. The record should say which windows fail.
- **Clock checks:** Re200908, a large session (142 min, 20,697 current-return pairs), fails both the image-onset and the fixation-onset checks, and it was not investigated. Its exclusion was tested only for fig3b. fig1g, fig3h, fig4a and fig4c still include it. Its effect is probably small, but a clock problem in a session this size is the kind of thing a data finding would need to rule out.
- **ed2bc:** The r values depend heavily on the minimum number of zeroth pairs (0.29 to 0.68). The unit set behind the paper's r is unknown, so "partially reproduced" is fair but fragile in both directions.

**4. Critical findings**

No finding in the attempt record is rated `critical`.

For completeness:
- Finding 1 (major) is shown in cell 14, and major fits it: every per-area analysis is blocked without the code's tables.
- Finding 2 (minor) is shown in cell 16. The tables do not reveal a swap, but cell 19 shows only the latencies of the 19 sessions could be affected, so minor fits.
- Finding 3 (minor) is shown in cell 17: 877 saccades over 100 dva, up to 15,497, and in Pa210217 x reaches 12,093 dva. The values are evidently not gaze positions, so minor fits.
- Finding 4 (minor) points to `finding-no-regions` (cell 14). That cell shows the missing unit and the empty template; the position ranges and the 92.8% are in cell 10. Minor fits.
- Finding 5 (code_mismatch) has no severity and no cell, which is appropriate for a paper/code discrepancy.
- Finding 6 (minor) is shown in cell 15 (rate 0.001; 107 years if read as Hz), and cell 10 shows the same in all 679 sessions. The value is evidently wrong and easy to work around, so minor fits.

None of the findings gives `versions` or `fixed_in`.

## End of run

13 turns, 2 minutes, $1.21 at API prices, result: success.
