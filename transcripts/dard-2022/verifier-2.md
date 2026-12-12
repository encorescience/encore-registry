# dard-2022 · verifier-2 · run 48689277838

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; cat round-1-report.md
```

```
total 704
drwxr-xr-x 6 runner runner    4096 Dec 11 02:50 .
drwxr-xr-x 8 runner runner    4096 Dec 11 02:50 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 01:18 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 01:18 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 11 02:50 .claude
-rw-r--r-- 1 runner runner       0 Dec 11 02:50 .env
-rw-r--r-- 1 runner runner       0 Dec 11 02:50 .env.development
-rw-r--r-- 1 runner runner       0 Dec 11 02:50 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 11 02:50 .env.local
-rw-r--r-- 1 runner runner       0 Dec 11 02:50 .env.production
-rw-r--r-- 1 runner runner       0 Dec 11 02:50 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 11 02:50 .env.test
-rw-r--r-- 1 runner runner       0 Dec 11 02:50 .env.test.local
drwx------ 2 runner runner    4096 Dec 11 02:50 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 01:18 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 01:18 .github
-rw-r--r-- 1 runner runner       0 Dec 11 02:50 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 01:18 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 01:18 .mcp.json
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; head -50 dard-2022.yaml; echo ----; head -50 dard-2022-02.yaml
```

```
# Dard et al. (2022) from dandiset 000219

Tests the findings of [Dard et al. (2022)](https://doi.org/10.7554/elife.78116) that can be
tested on [DANDI:000219](https://dandiarchive.org/dandiset/000219/0.260826.1155), which holds
the 62 two-photon imaging sessions of CA1 in 35 mouse pups (P5 to P12): binary activity rasters,
cell types, raw fluorescence traces and annotated movements. The electrophysiology and
histology of the paper are not in it. The paper's rate and LIF models are run from its code.

| Claim | Outcome |
|---|---|
| The dandiset holds the 62 sessions and 33,412 cells of Supplementary file 1 | Reproduced |
| The fraction of transients in SCEs falls linearly with age (55% to 33%) | Reproduced |
| Transient frequency has a local minimum near P10 | Reproduced |
| No effect of age on the number of cells per field (KW = 11.45) | Reproduced |
| Activity is stable over the recording (0.08 transients/min) | Partially reproduced |
| P5-6 pups spend 74% of their time in active sleep | Reproduced |
| eSW rate, theta peak and bilateral eSW synchrony (three claims) | Blocked: data missing |
| Ipsilateral and contralateral limb movements both raise CA1 activity | Blocked: metadata insufficient |
| Movements raise activity before P9 and lower it after (Figure 2A) | Reproduced (assumption) |
| Post-movement activity per age (Figure 2B) | Reproduced |
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 50,400p dard-2022-02.yaml
```

```
output: claim:session-table-link
  measured:
  - 62
  - 35
  - 33412
  notes: >-
    All 62 sessions of Supplementary file 1 are in the dandiset under the same SubjectID and
    SessionID, with the same ages, from 35 subjects; no file is outside the table. All 62 cell
    counts match exactly (raster columns, or ROIs for the three axon sessions), 33,412 in all. No
    cell is labelled noise in the files, so readings (a) and (b) give the same counts. Every
    session that the table marks for a movement panel has behavioural epochs.
- claim: fig1b-sce-fraction-decreases
  outcome: reproduced
  notebook: reproduce_dard_2022.ipynb
  output: claim:fig1b-sce-fraction-decreases
  measured:
  - 55.0
  - 55.1
  - 33.4
  - 0.78
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 400,700p dard-2022-02.yaml
```

```
puts zero lag half a frame to the right; that axis is shown as a variant (see findings).
- claim: fig5s1a-movement-durations-lognormal
  outcome: reproduced
  notebook: reproduce_dard_2022.ipynb
  output: claim:fig5s1a-movement-durations-lognormal
  measured:
  - -0.372
  - 0.636
  - -0.047
  - 0.857
  notes: >-
    Under reading (a), all 53 sessions with a raster and movement annotation (33 at P5-8 with 5267
    movements, 20 at P9-12 with 1904), the weighted fit gives mu -0.372 and sigma 0.636 at P5-8 and
    mu -0.047 and sigma 0.857 at P9-12, all within tolerance. Under reading (b), sessions marked 5C,
    P5-8 is within (-0.330, 0.651) and P9-12 is not (0.244, 1.105).
  deviations:
  - The histogram has 49 bins, from np.linspace(0, 15, 50) in the code, where the claims file says 50.
- claim: fig5b-model-strong-inhibition-undershoot
  outcome: reproduced
  notebook: reproduce_dard_2022_models.ipynb
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 700,900p dard-2022-02.yaml
```

```
against 0.025); the bin-by-bin reading meets the criterion in both directions and cannot tell
      them apart. The notebook now prints the rise over the pre-onset median (P10 +0.012, P12
      +0.012, P11 -0.011) and two robustness variants: low-median-F cells left out (0 to 31 per
      group, no value changes by more than 0.003) and z-scored DF/F (pooled P10-12 0.338 against a
      surrogate median of 0.245). Both give the same outcome.
  - claim: fig2s1b-twitches-complex-no-difference
    agrees: true
    outcome: not_reproduced
    reason: >-
      nb1 cell 38: after Bonferroni, 2 of 8 age groups differ (reading a) and 3 of 8 (reading b).
      The test is the claims file's assumption, since the paper names none. The criterion's variant
      (twitch-only against complex-only PMTHs) was not run (problem 7).
    response: >-
      No change of outcome. The variant is now run: the twitch-only and complex-only PMTHs cross the
      same surrogate lines in the same direction in 6 of 8 groups, and differ at P6 and P9.
  - claim: fig2s1c-rem-and-wake-movements
    agrees: true
    outcome: reproduced
    reason: >-
      nb2 cell 8: both REM and wake movements cross the 95th line, and both are above the surrogate
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dump.py <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"===== CELL {i} [{c['cell_type']}] =====")
    print(src if c['cell_type']=='markdown' or len(src)<3000 else src[:3000]+'\n...[src trunc]')
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--\n'+''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d and 'image/png' not in d: print('--OUT--\n'+''.join(d['text/plain']))
            elif 'image/png' in d: print('--OUT-- [image]')
        elif o.get('output_type')=='error': print('--ERR--', o.get('ename'), o.get('evalue'))
EOF
for n in reproduce_dard_2022 reproduce_dard_2022_dff reproduce_dard_2022_models; do python3 $TMPDIR/dump.py $n.ipynb > $TMPDIR/$n.txt; wc -l $TMPDIR/$n.txt; done
```

```
1342 /tmp/claude-1001/reproduce_dard_2022.txt
448 /tmp/claude-1001/reproduce_dard_2022_dff.txt
267 /tmp/claude-1001/reproduce_dard_2022_models.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_dard_2022.txt",
 "limit": 450
}
```

```
1	===== CELL 0 [markdown] =====
2	# Dard et al. (2022) on DANDI:000219: activity, SCEs, movement and cell types
3	
4	Paper: Dard, Leprince, Denis, Rao Balappa, Suchkov, Boyce, Lopez, Giorgi-Kurz, Szwagier,
5	Dumont, Rouault, Minlebaev, Baude, Cossart and Picardo (2022), "The rapid developmental rise
6	of somatic inhibition disengages hippocampal dynamics from self-motion", eLife 11:e78116,
7	doi:10.7554/elife.78116.
8	
9	Dataset: DANDI:000219, version 0.260826.1155 (doi:10.48324/dandi.000219/0.260826.1155),
10	streamed from the archive's bucket, with the assets listed by the version's published manifest
11	(the REST API was failing during this run; see `dard.list_assets`). The paper cites the dandiset without a version, and 0.260826.1155 is the only
12	published version (the other is the draft), so it is the one pinned.
13	
14	Claims file: `claims/dard-2022.yaml`, written from the version of record (PMC9363116) with
15	Supplementary files 1 and 2. This notebook tests the claims on the binary activity rasters;
16	`reproduce_dard_2022_dff.ipynb` tests the DF/F claims, and `reproduce_dard_2022_models.ipynb`
17	the model claims.
18	
19	| Claim | Here |
20	|---|---|
[... 430 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_dard_2022.txt",
 "offset": 450,
 "limit": 450
}
```

```
450	===== CELL 26 [markdown] =====
451	**Result: reproduced.** The two sessions with a hypnogram (one P5 pup, the sessions marked 1S 1B) spend 78.4% and 73.4% of the scored time in active sleep, 75.9% on average, within 74 +- 6. The state epochs do not overlap (their sum equals their union, 1966.4 s and 1905.1 s). They run from 3.7 s to 1970.3 s and from 2.8 s to 1908.2 s, past the end of the imaging (1585.9 s and 1586.4 s); within the imaging span active sleep takes 76.3% and 74.8% of the time, also within tolerance. The legend's four sessions from two pups are not in the dandiset: only these two files hold EMG.
452	===== CELL 27 [markdown] =====
453	## PMTH claims
454	
455	Shared procedure (claims fig1s1f, fig2a, fig3a, fig3b): per session the median over
456	movements of the number of active cells per frame, divided by the number of cells, x100;
457	group median of session medians on a common grid; 500 surrogates per session. Movements are
458	all behavioural epochs except the sleep labels, merged where they overlap; those whose 20 s
459	window crosses a pause of the imaging are left out.
460	===== CELL 28 [code] =====
461	def lines_summary(res, t1=2.0):
462	    L = dard.surrogate_lines(res["sgroup"], res["surrs"], res["centres"])
463	    cr = dard.crossings(res["group"], res["centres"], L, 0.0, t1)
464	    return L, cr
465	
466	def describe(res, name, t1=2.0):
467	    L, cr = lines_summary(res, t1)
468	    c = res["centres"]
469	    post = (c >= 0) & (c <= 10)
[... 430 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_dard_2022.txt",
 "offset": 899,
 "limit": 450
}
```

```
899	for rd in "ab":
900	    t = ratios(sel_2s1, rd, tw).dropna(); c = ratios(sel_2s1, rd, cx).dropna()
901	    rows = []
902	    for age in sorted(set(t.age) | set(c.age)):
903	        a, b = t[t.age == age].ratio, c[c.age == age].ratio
904	        if len(a) and len(b):
905	            p = stats.mannwhitneyu(a, b).pvalue
906	            rows.append({"age": age, "twitches": len(a), "complex": len(b), "median_tw": round(a.median(), 1),
907	                         "median_cx": round(b.median(), 1), "p": p})
908	    r = pd.DataFrame(rows); r["p_bonf"] = np.minimum(r.p * len(r), 1)
909	    print(f"reading {rd}:"); print(r.round(4).to_string(index=False))
910	    print(f"   groups with corrected p < 0.05: {int((r.p_bonf < 0.05).sum())} of {len(r)}")
911	print("variant: twitch-only and complex-only PMTHs per age group (as fig2a), crossings within 0-2 s, (above 95th, below 5th)")
912	rng = np.random.default_rng(dard.seed("fig2s1b-twitches-complex-no-difference"))
913	rows = []
914	for age, g in table[table["2S1A"]].groupby("age"):
915	    ss = [byid[(r.subject, r.session)] for r in g.itertuples()]
916	    for name, f in [("twitches", tw), ("complex", cx)]:
917	        if not any(len(dard.window_ok(s, f(s), 10.0)) for s in ss):
918	            rows.append({"age": age, "type": name, "sessions": 0}); continue
[... 425 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_dard_2022_dff.txt"
}
```

```
1	===== CELL 0 [markdown] =====
2	# Dard et al. (2022) on DANDI:000219: DF/F claims
3	
4	Paper: Dard et al. (2022), eLife 11:e78116, doi:10.7554/elife.78116. Dataset: DANDI:000219,
5	version 0.260826.1155, the only published version (the paper cites none), streamed from the archive's bucket
6	(assets listed by the version's published manifest; see `dard.list_assets`). Claims
7	file: `claims/dard-2022.yaml`, written from the version of record with Supplementary files
8	1 and 2. The data checks are in `reproduce_dard_2022.ipynb`; this notebook repeats the
9	counts for the sessions it loads.
10	
11	The files hold no DF/F series (claims fig2s1a, fig3s1e, fig4d, reading a), so DF/F is
12	computed from the raw traces as cicada_psth_analysis.py does (reading b):
13	(F - median F) / median F per cell. Because some cells have a median F near zero, each DF/F
14	claim is also shown with those cells left out and with each cell's DF/F divided by its
15	standard deviation (the z-score option of the same code), as robustness variants.
16	
17	| Claim | Here |
18	|---|---|
19	| fig2s1a-dff-pmth-switch | tested |
20	| fig2s1c-rem-and-wake-movements | tested |
[... 429 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_dard_2022_models.txt"
}
```

```
1	===== CELL 0 [markdown] =====
2	# Dard et al. (2022): the rate and LIF models
3	
4	Paper: Dard et al. (2022), eLife 11:e78116, doi:10.7554/elife.78116. Claims file:
5	`claims/dard-2022.yaml`, written from the version of record with Supplementary files 1 and 2.
6	The two model claims are `data: elsewhere`: they run the paper's model code,
7	somatic-inhibition at commit 98b243e4bd38be6bc9addbe86bc750942cb89e21 (archived at Software
8	Heritage), and use no data from DANDI:000219.
9	
10	Both models are run as the criteria say, with each claim's seed in place of the code's 12345.
11	The LIF model is a C++ extension that includes `libconfig.h++`. It is built here: libconfig
12	1.7.3 is compiled from its release tarball, checked by SHA-256, and the extension is
13	compiled as the code's setup.py does (`dard.build_lif`). This needs a C++ compiler and
14	cmake, which the runner has.
15	
16	| Claim | Here |
17	|---|---|
18	| fig5b-model-strong-inhibition-undershoot | tested, rate and LIF models |
19	| fig5c-model-correlogram-undershoot | tested, rate and LIF models |
20	===== CELL 1 [code] =====
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:" dard-2022.yaml; grep -c "^- claim:" dard-2022-02.yaml; python3 - <<'EOF'
import yaml
c=yaml.safe_load(open('dard-2022.yaml'))
for cl in c['claims']:
    if cl['id'] in ('fig2a-pmth-switch-at-p9','fig2s1a-dff-pmth-switch','fig2s1b-twitches-complex-no-difference','fig1s1f-limb-movements-both-sides','fig5c-crosscorrelogram-asymmetry','fig5c-model-correlogram-undershoot','fig5b-model-strong-inhibition-undershoot','fig2d-immobility-cells-sigmoid','fig1b-sce-fraction-decreases','fig2b-post-movement-activity'):
        print('#####',cl['id']); print(yaml.safe_dump({k:v for k,v in cl.items() if k not in('statement','quote','id')},width=110,sort_keys=False))
EOF
```

```
28
28
##### fig1b-sce-fraction-decreases
source: Results, Progressive evolution of CA1 neuronal dynamics, paragraph 2; Figure 1B
statistics:
- test: linear regression
  statistic: r2 = 0.78
  p: 0.0001
  p_relation: <
  n: 32 pups
expected:
- quantity: median fraction of transients in SCEs, P5
  value: 55
  tolerance: 5.5
  unit: '%'
- quantity: median fraction of transients in SCEs, P6
  value: 55
  tolerance: 5.5
  unit: '%'
- quantity: median fraction of transients in SCEs, P12
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "SUPP2_COLUMNS" -A6 dard.py | head -30; grep -n "def crosscorr_session" -A40 dard.py | grep -n -i "lag\|linspace\|arange" ; grep -n -i "legend\|asterisk" paper/10.7554-elife.78116.txt | grep -i "supplement 1\|surrogate\|median" | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml,collections
a=yaml.safe_load(open('dard-2022-02.yaml'))
print(len(a['outcomes']),collections.Counter(o['outcome'] for o in a['outcomes']))
print([ (o['claim']) for o in a['outcomes'] if o.get('assumed')])
print([(i+1,f.get('severity'),f['kind']) for i,f in enumerate(a['findings'])])
"
```

```
28 Counter({'reproduced': 16, 'blocked': 7, 'partially_reproduced': 3, 'not_reproduced': 2})
['fig2a-pmth-switch-at-p9', 'fig2s1a-dff-pmth-switch', 'fig2s1b-twitches-complex-no-difference']
[(1, 'major', 'metadata_insufficient'), (2, 'major', 'metadata_insufficient'), (3, 'major', 'data_missing'), (4, 'minor', 'format_error'), (5, 'minor', 'metadata_error'), (6, 'minor', 'metadata_error'), (7, None, 'code_mismatch'), (8, None, 'methods_unavailable'), (9, None, 'methods_unavailable'), (10, None, 'methods_unavailable'), (11, None, 'paper_inconsistency'), (12, None, 'other'), (13, None, 'code_mismatch')]
```

**Agent**

## 1. Outcomes

The attempt record has 28 outcomes for the claims file's 28 claims: 16 reproduced, 3 partially reproduced, 2 not reproduced and 7 blocked. Three outcomes are marked `assumed: true`: fig2a, fig2s1a and fig2s1b.

I agree with every outcome except the pair fig2a / fig2s1a. Specific points:

- **fig1s1f, blocked (metadata_insufficient).** I now agree with this; in round 1 I had it as partially reproduced. The two limb assignments give opposite orderings (nb1 cell 31), and nothing in the files or the paper says which hemisphere was imaged.
- **fig2a reproduced (assumed) and fig2s1a not reproduced (assumed).** The record applies two different readings to sister claims, and I do not agree with that.
  - fig2a is judged bin by bin. fig2s1a is judged by the window mean.
  - The claims file defines fig2s1a "As fig2a", and fig2a's criterion implies a bin-by-bin test: it adds "any bin in 0 to 10 s" as a variant of the 0 to 2 s window.
  - Under bin by bin, fig2s1a is reproduced by the letter. In nb2 cell 7, `any_above` is true for each of P5–8 and `any_below` is true for each of P10–12, under all five seeds.
  - Under the window mean, fig2a is not reproduced. P10 (1.30) and P12 (1.89) lie within the 5th to 95th lines (nb1 cell 35).
  - Each assumption is stated, and each is reasonable taken alone. Together they are not. One reading should be applied to both claims.
  - The 2S1A legend marks only bins that "exceed" the surrogate median (paper text, line 67). So the paper gives no test for a decrease in DF/F. The claims file's "falls below it" is its own extension of the legend. That is worth a note, but I do not count it as a misreading.
- **fig2s1b, not reproduced (assumed).** The assumption is the claims file's own test, and it is stated. I agree.
- **fig5c-crosscorrelogram, reproduced.** I agree, with one caveat. Reading (a) is defined "for T = 1, 2 and 5 s", and at T = 1 s it fails (P5-8 0.115 against half of P9-12's, 0.106; nb1 cell 59). The record says so openly. If reading (a) is taken to require every T, the outcome is partially reproduced.
- **fig5b-model and fig5c-model, reproduced (fig5c-model seed-sensitive).** I agree. The fig5c-model seed check runs 800 s where the code runs 5,000 s; this is stated as a deviation. In the LIF model at the claim's seed, the strong-J_EI correlogram also goes negative at negative lags (−0.032). The criterion does not test that.

## 2. Sentences the printed outputs do not support

- **fig1b (nb1 cell 14, and the record's notes and `measured`).** The conclusion says "55.1% at P6 and 33.4% at P12 … r2 0.780, p 2.2e-11 … P12 at 34.9% under one". Cell 13 prints P6 54.8, P12 33.5, r2 0.786, p 1.5e-11, and 34.8 under seed +3000. The record's "r2 0.773 to 0.780" does not match the printed range of 0.780 to 0.786. The outcome is unaffected.
- **fig2d (nb1 cell 47, and the record's notes and finding 7).** These say "V50 9.019 and r2 0.540" and, without silent cells, "at-or-above V50 9.020". Cell 46 prints 9.022 / 0.54 and 9.014 / 0.583.
- **nb1 cell 69, Summary.** It says "movement onsets raise activity at P5-8 in all 33 sessions". Cell 7 prints only that |true| > |shifted| in 33 of 33, with a median of +0.838. It does not show that each session's contrast is positive.
- **nb2 cell 18, Summary.** It says "bin by bin every group is both above and below". In cell 7, P8 is never below (`any_below False`), and cell 8 itself says "every group except P8".
- **nb2 cell 8.** It says "as DF/F starts from a pre-onset level below that median". At P12 the pre-onset median is 0.036, above the surrogate median of 0.031 (cell 7).
- **Everything else matches the outputs.** I checked the rest of the conclusions, the three summaries, the README and the record's notes. This includes the hypnogram overlap and span, the movement counts, the Bonferroni pairs, fig2c, fig3a/b, fig3s1e, fig4d, fig5s1a, both model claims, and the README's outcome table.
- **My round-1 reasons are in my own words** in `verifications`, merged per claim with the related problems. One response says "the record had said 1977". It was my round-1 report that gave 1,977 as the count of flagged cells without onsets; the correct count is 997 (nb1 cell 46).

## 3. Round-1 points

**Resolved:**
- 1: the lag axis now uses frame lags; the synthetic check in nb1 cell 58 gives 0.000 s.
- 2: fig2d is now shown with and without silent cells under both comparisons (cell 46), and the comparison question has been passed to a reader.
- 5: both DF/F robustness variants are run.
- 6: movement counts are printed. The P5 gap (1,394 merged against 1,519) stays unexplained and does not bear on any conclusion.
- 7, 8, 10 and 13: resolved.
- 11: the record says CICADA does the same; I took the cited lines as given and did not check them.
- 12: `SUPP2_COLUMNS` no longer duplicates the column.
- 9 and all the section C items: resolved.

**Still bearing on a conclusion:**
- **Points 3 and 4.** The direction-specific numbers are now printed. They show a mean rise at P10 and P12 in both active cells and DF/F, and a fall only at P11, which is a single session. The two claims still rest on opposite readings of the same test (see section 1).
- **fig5c reading (a) at T = 1 s** (see section 1).
- **fig1b and fig2d numbers.** The stated values do not match the outputs. No outcome changes.

## 4. Critical findings

No finding in the attempt record's `findings` is rated `critical`. Findings 1–3 are `major`, findings 4–6 are `minor`, and findings 7–13 are about the paper and carry no severity.

None of them should be critical:
- No recording was deposited twice: the highest correlation between sessions is 0.144 (nb1 cell 5).
- Behaviour and imaging share a clock: true onsets beat onsets shifted by 60 s in 33 of 33 P5-8 sessions (cell 7).
- Ages and cell counts match Supplementary file 1 for all 62 sessions (cell 9).

I agree with the ratings given.

## End of run

15 turns, 2 minutes, $1.65 at API prices, result: success.
