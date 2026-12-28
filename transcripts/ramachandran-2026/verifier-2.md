# ramachandran-2026 · verifier-2 · run 49229674862

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; cat round-1-report.md
```

```
total 380
drwxr-xr-x 6 runner runner    4096 Dec 14 07:04 .
drwxr-xr-x 8 runner runner    4096 Dec 14 07:04 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 06:38 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 06:38 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 14 07:04 .claude
-rw-r--r-- 1 runner runner       0 Dec 14 07:04 .env
-rw-r--r-- 1 runner runner       0 Dec 14 07:04 .env.development
-rw-r--r-- 1 runner runner       0 Dec 14 07:04 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 14 07:04 .env.local
-rw-r--r-- 1 runner runner       0 Dec 14 07:04 .env.production
-rw-r--r-- 1 runner runner       0 Dec 14 07:04 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 14 07:04 .env.test
-rw-r--r-- 1 runner runner       0 Dec 14 07:04 .env.test.local
drwx------ 2 runner runner    4096 Dec 14 07:04 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 06:38 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 06:38 .github
-rw-r--r-- 1 runner runner       0 Dec 14 07:04 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 06:38 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 06:38 .mcp.json
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -50 ramachandran-2026.yaml; echo ----; head -50 ramachandran-2026-02.yaml; cat README.md
```

```
# Claims for Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026),
# "High pressure transcranial focused ultrasound stimulation induces parameter-dependent
# cell-type specific effects", Microsystems & Nanoengineering, doi:10.1038/s41378-026-01391-1.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-09, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read. The version of record, open access, as served by Europe PMC (PMC13402670, JATS
# flattened to text): Abstract, Introduction, Results, figure legends, Discussion, Conclusion,
# Materials and methods. The supplement (41378_2026_1391_MOESM1_ESM.pdf, from the publisher)
# was read as extracted text; its pages 4, 5 and 7 (Supplementary Figures 2, 3 and 5) were also
# looked at as images, to see what the panels plot. No PDF of the main article was supplied,
# so Figures 1 to 7 were read only from their legends and the Results. The paper links no
# analysis code (it names "custom code" in MATLAB with the FieldTrip toolbox), so no code was
# read.
#
# Data the paper used, as it reports them (Materials and methods). Ten adult male Wistar rats
# (about 300 g), each chronically implanted with a 32-channel flexible nanoelectronic thread
# (NET) electrode in S1 (hemisphere not stated; ML -2.5 mm, AP -2 mm, depth 1 mm; 8 groups of 4
# contacts over 1 mm of shank), recorded under 2% isoflurane at least a week after surgery.
# tFUS from an H276 128-element random array (f0 1.5 MHz), 67 ms ultrasound duration, a
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 50,2000p ramachandran-2026-02.yaml
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/dce02228-a32d-4ac5-8594-99d27653485d/tool-results/b4nzpxmef.txt

Preview (first 2KB):
    4.94 and 1.35 for BH589, BH625, BH627, BH633 and BH643; F1 (the whole recording) 1.41, 1.37, 3.95, 4.33
    and 3.75; 67 ms baseline windows 1.23 to 1.54. Above 3 in 1 of 5 under F2 and 3 of 5 under F1; above 10 in
    none.
  deviations:
  - Reading F1 is computed on the whole recording cut at the end to the largest length at most its own for
    which the FFT is fast, which drops well under 0.01% of its samples.
- claim: fig1n-artifact-linear
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_ramachandran_2026.ipynb
  output: finding-net-artifact
  notes: No rigid-electrode traces are in the dandiset. As a variant on the flexible NET recordings of the
    1500 Hz, 30% DC pressure series of all 5 subjects (first 50 trials), the trial-averaged peak-to-peak in 0
    to 67 ms rises with pressure in BH627, BH633 and BH643 (Pearson r 0.84 over 4 pressures, 0.91 and 0.89
    over 5); in BH589 r is 0.82 over 3 pressures with no ratio to baseline above 1 (0.85 to 0.98), and in
    BH625 0.45 over 4. The 1500 Hz amplitude gives r 0.79, 0.88, 0.60, 0.39 and 0.07 in BH627, BH633, BH643,
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/dce02228-a32d-4ac5-8594-99d27653485d/tool-results/b4nzpxmef.txt",
 "offset": 30
}
```

```
30	  outcome: blocked
31	  blocked_by: data_missing
32	  notes: A simulation result, not deposited (see fig2i-peak-displacement).
33	- claim: fig2m-relative-displacement
34	  outcome: blocked
35	  blocked_by: data_missing
36	  notes: A simulation result, not deposited (see fig2i-peak-displacement).
37	- claim: fig2no-arf-scales-with-pressure
38	  outcome: blocked
39	  blocked_by: data_missing
40	  notes: A simulation result, not deposited (see fig2i-peak-displacement).
41	- claim: figs2-arf-spike-rate-correlation
42	  outcome: blocked
43	  blocked_by: data_missing
44	  notes: Depends on fig4a-rsu-time-locked-pressure, which needs the RSU/FSU classification (see
45	    fig7a-cell-type-sorting). The ARF values would come from the paper's text.
46	- claim: fig4-cell-type-pattern
47	  outcome: blocked
48	  blocked_by: data_missing
49	  notes: Depends on fig7a-cell-type-sorting; the units carry no waveforms. With all units pooled (no cell
[... 580 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_ramachandran_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"===== CELL {i} [{c['cell_type']}] id={c.get('id')} tags={c.get('metadata',{}).get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--'); print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT(data)--'); print(''.join(d['text/plain']))
            else: print('--OUT--', list(d.keys()))
        elif o.get('output_type')=='error': print('--ERR--', o['ename'], o['evalue'])
EOF
wc -l $TMPDIR/nb.txt; grep -n "===== CELL" $TMPDIR/nb.txt
```

```
1155 /tmp/claude-1001/nb.txt
1:===== CELL 0 [markdown] id=454b3f0b tags=None
29:===== CELL 1 [code] id=eb87e5cd tags=None
51:===== CELL 2 [markdown] id=e39c0eda tags=None
62:===== CELL 3 [code] id=9151835f tags=None
81:===== CELL 4 [code] id=d4172c0c tags=['sanity']
142:===== CELL 5 [code] id=423e1afe tags=['sanity']
209:===== CELL 6 [markdown] id=3384537a tags=None
216:===== CELL 7 [code] id=901c3a7c tags=['finding-no-waveforms']
227:===== CELL 8 [code] id=cd1de1a7 tags=['finding-no-trials']
237:===== CELL 9 [code] id=e0f3bcd4 tags=['finding-raw-no-units']
244:===== CELL 10 [code] id=aa19ad6c tags=['finding-identifier-units']
295:===== CELL 11 [code] id=3e30dbfa tags=['finding-device-label']
319:===== CELL 12 [code] id=4999057a tags=['finding-duplicate-file']
342:===== CELL 13 [code] id=7e363ba1 tags=['finding-trial-counts']
365:===== CELL 14 [markdown] id=f00d3f16 tags=None
375:===== CELL 15 [code] id=3103738e tags=['clock-check']
547:===== CELL 16 [code] id=01255e98 tags=['sanity']
575:===== CELL 17 [code] id=f1367209 tags=None
599:===== CELL 18 [markdown] id=7a8a3d97 tags=None
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 600
}
```

```
File content (26161 tokens) exceeds maximum allowed tokens (25000). Use offset and limit parameters to read specific portions of the file, or search for specific content instead of reading the whole file.
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 400
}
```

```
1	===== CELL 0 [markdown] id=454b3f0b tags=None
2	# Ramachandran et al. (2026) on dandiset 001363
3	
4	Paper: Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026), "High pressure
5	transcranial focused ultrasound stimulation induces parameter-dependent cell-type specific effects",
6	Microsystems & Nanoengineering, doi:10.1038/s41378-026-01391-1. The claims file
7	(`claims/ramachandran-2026.yaml`) was written from the version of record (Europe PMC, PMC13402670) and its
8	supplement (41378_2026_1391_MOESM1_ESM.pdf).
9	
10	Dataset: [DANDI:001363](https://dandiarchive.org/dandiset/001363/0.260826.1943), version 0.260826.1943
11	(doi:10.48324/dandi.001363/0.260826.1943). The paper cites the dandiset without a version. This is the only
12	published version, and the most recent one; the draft has the same 268 assets and was last modified at the
13	time of publication, so pinning it loses nothing.
14	
15	This is a repeat attempt, made blind to the earlier one. Files are streamed from the archive; nothing is
16	written to disk.
17	
18	| Claim | Tested here |
19	|---|---|
20	| fig1-flexible-no-artifact, fig1m-vibration-peak, fig1n-artifact-linear | Blocked: the rigid-electrode recordings are not in the dandiset. The flexible half of the first two is reported. |
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 400,
 "limit": 400
}
```

```
400	perfile = pd.DataFrame(rows)
401	units_df = pd.concat(unit_rows, ignore_index=True)
402	print("trial start to stop (s):", perfile.trial_len.round(3).value_counts().to_dict())
403	print("units without a baseline spike:", int(perfile.no_baseline.sum()))
404	print("interval between trial starts: %.3f to %.3f s (description: every 2 s with 10%% jitter)" % (perfile.iti_min.min(), perfile.iti_max.max()))
405	print("files with fewer than 500 trials:", int((perfile.trials < 500).sum()), "| with more than 500:", int((perfile.trials > 500).sum()),
406	      "| largest change of a unit's time-locked response with all trials (T2) in those: %.2f points" % perfile.t2_change.max())
407	print(perfile.drop(columns=["series", "path", "t2_change"]).round(2).to_string())
408	--OUT--
409	loaded 129 files in 50 s
410	
411	--OUT--
412	trial start to stop (s): {2.2: 129}
413	units without a baseline spike: 0
414	interval between trial starts: 0.836 to 4.545 s (description: every 2 s with 10% jitter)
415	files with fewer than 500 trials: 13 | with more than 500: 2 | largest change of a unit's time-locked response with all trials (T2) in those: 0.96 points
416	    subject        date    identifier   sham     prf    dc     kpa  trials  trial_len  iti_min  iti_max  units  no_baseline  tl_mean  dl_mean  tl_mean_moved  dl_mean_moved  vs_tl  vs_base  spikes_tl
417	0     BH670  2025-05-05  1500_200_10V  False  1500.0  30.0   100.0     500        2.2     1.80     2.20     32            0   106.16    97.42          99.33         105.69   0.01     0.01       8277
418	1     BH670  2025-05-05  1500_200_30V  False  1500.0  30.0   700.0     500        2.2     1.80     2.20     34            0   120.25   213.92          91.99          85.50   0.34     0.01       7895
419	2     BH670  2025-05-05  1500_200_40V  False  1500.0  30.0  1000.0     500        2.2     1.80     2.20     28            0   214.76   238.97          85.57          79.28   0.66     0.02      11964
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 800,
 "limit": 360
}
```

```
800	series' own subjects, and S2, all shams. Responses are over the first 500 trials (T1).
801	
802	===== CELL 24 [code] id=a49fc264 tags=None
803	order = {"pressure_1500Hz": "kpa", "pressure_30Hz": "kpa", "dc_1300kPa": "dc", "dc_100kPa": "dc", "prf_1300kPa": "prf", "prf_100kPa": "prf"}
804	sham_units = units_df[units_df.sham]
805	for s, col in order.items():
806	    sub = units_df[units_df.series.str.contains(s)]
807	    g = sub.groupby(col).agg(files=("path", "nunique"), units=("unit", "size"), subjects=("subject", "nunique"), time_locked_mean=("time_locked", "mean"),
808	                             time_locked_median=("time_locked", "median"), delayed_mean=("delayed", "mean"), delayed_median=("delayed", "median"))
809	    print(f"== {s} (all units)")
810	    print(g.round(1).to_string())
811	    for name, sh in (("S1", sham_units[sham_units.subject.isin(sub.subject.unique())]), ("S2", sham_units)):
812	        groups_tl = [x.time_locked.dropna().values for _, x in sub.groupby(col)] + [sh.time_locked.dropna().values]
813	        groups_dl = [x.delayed.dropna().values for _, x in sub.groupby(col)] + [sh.delayed.dropna().values]
814	        print(f"   {name} sham: {len(sh)} units of {sh.subject.nunique()} subjects ({','.join(sorted(sh.subject.unique()))}), time-locked mean "
815	              f"{sh.time_locked.mean():.1f}, delayed mean {sh.delayed.mean():.1f}; Kruskal-Wallis with it: time-locked p = %.2g, delayed p = %.2g"
816	              % (stats.kruskal(*groups_tl).pvalue, stats.kruskal(*groups_dl).pvalue))
817	
818	--OUT--
819	== pressure_1500Hz (all units)
[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:" ramachandran-2026.yaml; grep -n "^- id:" ramachandran-2026.yaml | head -40; grep -c "^- claim:" ramachandran-2026-02.yaml; grep -n "def raw_windows" -A25 nettfus.py; grep -n "def series_of" -A30 nettfus.py; grep -n "def whole_spectrum" -A15 nettfus.py
```

```
34
93:- id: fig1-flexible-no-artifact
113:- id: fig1m-vibration-peak
127:- id: fig1n-artifact-linear
139:- id: figs1c-snr-over-weeks
153:- id: fig2i-peak-displacement
182:- id: fig2jl-average-displacement
210:- id: fig2m-relative-displacement
224:- id: fig2no-arf-scales-with-pressure
249:- id: figs2-arf-spike-rate-correlation
274:- id: fig4-cell-type-pattern
290:- id: fig4a-rsu-time-locked-pressure
320:- id: figs3a-rsu-nonlinear-pressure
335:- id: fig4efh-30hz-high-pressures-only
353:- id: fig4ae-prf-dc-factor-time-locked
369:- id: fig4bf-prf-dc-not-factor-delayed
387:- id: disc-30hz-delayed-dominant
405:- id: fig4dh-fsu-delayed-pressure
430:- id: fig5-dc-1300-factor
459:- id: fig5-dc-1300-60-highest
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "assumed" ramachandran-2026-02.yaml; sed -n 93,140p ramachandran-2026.yaml
```

```
- id: fig1-flexible-no-artifact
  statement: At about 1400 kPa, multi-unit activity recorded with a rigid electrode shows severe
    artifacts that prevent waveform extraction, whereas with the flexible NET electrode at about
    1300 kPa (same input voltage) the artifact is absent and clear neural waveforms can be
    extracted.
  source: Results, Vibrational artifact in rigid vs. flexible electrodes, paragraph 1; Figure 1G
    to 1L
  quote: At an estimated pressure level of 1400 kPa, recordings of multi-unit activity (MUA)
    exhibited severe artifacts, preventing reliable waveforms extraction ... we observed complete
    elimination of the artifact from the MUA ... and restoration of the ability to extract clear
    neural waveforms
  criterion: The paper shows example traces only and gives no measure. Judged with the spectral
    measure of fig1m-vibration-peak; in addition the mean MUA (bandpassed trace) of the 0 to 67
    ms window is compared with that of the baseline window, as the peak-to-peak amplitude of the
    trial-averaged trace. Reproduced when the rigid 1400 kPa recording has a 1500 Hz peak and a
    trial-averaged peak-to-peak amplitude in 0 to 67 ms at least twice its baseline value, and
    the flexible 1300 kPa, 1500 Hz PRF recording has neither, and sorted units exist in the
    flexible recording. The factor of two is a standard choice named here (the paper gives no
    threshold); the ratios are reported. Not testable if the rigid recordings are not in the
    dataset; the flexible half is then reported alone.
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "bandpass\|filter" $TMPDIR/nb.txt nettfus.py | head
```

```
(Bash completed with no output)
```

**Agent**

**Verifier report, round 2: Ramachandran et al. (2026), DANDI:001363 version 0.260826.1943**

**1. Outcomes and assumptions**

The claims file has 34 claims and the attempt record has 34 outcomes. All 34 are `blocked` (data_missing), and I agree with each one, for the same reasons as in round 1:
- **No rigid-electrode recordings:** this blocks fig1, fig1m and fig1n.
- **No weekly recordings:** this blocks figs1c.
- **Simulation output not deposited:** this blocks the four fig2 claims.
- **No waveforms:** cell 7 shows 213 units tables whose only column is `spike_times`, and no file with both units and raw traces. This blocks fig7a.
- **Through fig7a:** the 22 per-cell-type claims depend on fig7a, and figs2 depends on it through fig4a.
- **No temperature recordings:** this blocks figs5 and figs5d.

No outcome carries `assumed: true`. Cells 2 and 23 call two things assumptions: how `series_of` assigns the 1500 Hz, 30% DC, 100 kPa files, and the voltage-to-pressure mapping. Both feed only the descriptive all-unit tables and decide no outcome, and both are reasonable.

**2. Statements against the printed outputs**

I checked every sentence of the cell 29 Result, the Summary (cell 34), the README and the record's notes. Most match the outputs exactly. These do not:
- **Finding 9 (about the paper):** it says "2 of 5 a 1500 Hz amplitude ratio above 3". Cell 27 gives 1 of 5 under F2 and 3 of 5 under F1. The "2 of 5" is my round-1 figure from the 20 s approximation, which is now stale.
- **Summary, cell 34:** "Two of these files (BH677 and BH696 at 50 V) also hold 16 units". BH677 is not one of the three 30 Hz files ("these"). Cell 22 also prints only paths (`sub-BH677_ses-20250903T144329`, `sub-BH696_ses-20250915T200828`), not identifiers. So the labels `BH677_30_300_50v` and `BH696_30_300_50v` in finding 12 and the Summary are not shown by any output.
- **README:** "a search for duplicate recordings (raw traces compared sample by sample …)". Cell 12 compares one hard-coded pair, on three 1 s stretches plus shape, identifier, start time and trial times. No output shows a search over the 55 raw files.
- **README:** "It takes about 20 minutes". Cell 33 prints 11.9 min.
- **disc-sham-no-response note:** "the 5 others have p of 0.19 to 0.69". In cell 25, the other five sham recordings have delayed p of 0.31 to 0.69. The value 0.19 is BH670's time-locked p, so the range mixes the two windows.
- **Finding 1:** "22 of the paper's 34 claims are blocked by it". Counting fig7a itself and figs2 (through fig4a), 24 are blocked by the missing waveforms.
- **Cell 14 markdown:** "The 15 files with fewer than 500 trials". Cell 15 prints 13. This is not a conclusion cell, but it is wrong.

The verification entries give my round-1 reasons in my own words, almost word for word. Their cell numbers refer to the round-1 notebook: the flexible-half cell 24 is now cell 27, and the fig1n variant cell 27 is now cell 31.

**3. Round-1 points**

All seven points are resolved:
1. **Rigid-labelled units may be artifact:** resolved. Cells 19 to 22 add pulse-phase locking, shared spikes, the shortest inter-spike interval (at least 1.27 ms, a detector dead time) and units per file.
2. **Series assignment:** resolved. Cells 5 and 24 show 1500_200_10V in the pressure series only, 1500_300_10V in the 100 kPa DC and PRF series only, 90% DC left out, and the sham under both readings, S1 and S2.
3. **Raw-trace clock:** resolved. Cell 4 prints starting_time 0 s, conversion 1 and offset 0 for every raw-trace file, `raw_windows` now reads them, and cell 18 limits the alignment check to BH627, BH633 and BH643.
4. **Reading F1:** resolved. It is now computed on the whole recording.
5. **Trial counts:** resolved. Responses use the first 500 trials (T1), and cell 15 prints the change under all trials (T2), at most 0.96 points.
6. **Subject selection in the fig1n variant:** resolved. Cell 31 runs on all five raw-trace subjects.
7. **Identifier parsing:** no change was asked for.

The three "Not checked" items are also addressed. Cell 22 covers inter-spike intervals and coincident spikes, cell 4 the clock attributes, and cell 25 the sham alone.

What remains that bears on a conclusion:
- **Flexible-half measure differs from the criterion.** The fig1 criterion measures the peak-to-peak of the trial-averaged *bandpassed* trace. Cells 27 and 31 use the deposited traces with no filter, and no output shows whether those traces were already bandpassed. In BH627 and BH633 the multi-unit crossings rise from 0.36 to 25.1 and from 0.68 to 45.2 per channel per second in 0 to 67 ms. The deflection may therefore be partly an evoked response, not vibration artifact. This affects "would fail the criterion in 3 of 5 subjects" in the fig1 notes and the paper-directed finding 9. The deviation is not recorded. It does not change any blocked outcome.
- **The stale and incorrect sentences listed in section 2.**

**4. Critical findings**

Only finding 6 (duplicate recording) is rated `critical`.

- **What the outputs show:** cell 12 (`finding-duplicate-file`) shows that `sub-BH643_ecephys.nwb` and `sub-BH643_ses-20241220T195303_ecephys.nwb` have:
  - the same identifier, BH643_4500_67_50V;
  - the same start time;
  - the same shape, (24889344, 32);
  - identical samples in three 1 s stretches;
  - identical trial start times.
- **One overstatement:** "sample-identical traces" claims more than the three stretches checked. The evidence for one recording deposited twice is still strong.
- **Versions:** the finding gives no `versions` or `fixed_in`.
- **Rating:** `critical` is correct. One recording deposited as two is the defining example, and nothing in the file list marks the second file as a copy, so a per-file analysis would count it twice.

Two other findings may deserve `critical`. By the same definitions, finding 12 (`finding-shared-spikes`, rated major) partly fits "a spike train that holds another unit's spikes":
- Cell 22 shows 16 units whose trains are identical to another unit's.
- It also shows 25 units that each share more than 90% of their spikes with up to 12 other units in the same file.
- Nothing in the units tables shows either.

I would rate at least that part critical. Finding 5 (device label) may also be data filed under the wrong label, but the outputs cannot settle which label is right, so `major` is defensible.

## End of run

13 turns, 2 minutes, $1.17 at API prices, result: success.
