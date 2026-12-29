# jernigan-2026 · author-revise-2 · run 52408723480

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/jernigan-2026 | head -80; ls transcripts/jernigan-2026 paper questions; cat transcripts/jernigan-2026/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ceb9adef-452a-455d-be9a-be78f4315582/tool-results/bcnhuuwi1.txt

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
Mon Dec 28 23:39:41 UTC 2026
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
[... 357 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ceb9adef-452a-455d-be9a-be78f4315582/tool-results/bcnhuuwi1.txt"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/jernigan-2026/author-revise-1-report.md questions/jernigan-2026.yaml; ls attempts | grep -i jern; ls executed | grep -i jern; ls claims summaries | grep -i jern; cat entries/jernigan-2026/entry.yaml entries/jernigan-2026/README.md; ls /home/runner/.cache /mnt 2>/dev/null; df -h . ; nproc; free -g
```

```
The round-1 revision of `jernigan-2026-02` is finished. The entry re-ran cleanly from a fresh environment (371 s), and its checks report 0 errors. The outcomes are now 11 reproduced, 10 partially reproduced, 9 not reproduced and 15 blocked. Nothing is committed.

## Outcomes changed
All five now match the verifier's outcome.

| Claim | Was | Now | Why |
|---|---|---|---|
| `data-s1-unit-link` | not reproduced | partial | 80% and 75% of the table's unit numbers exist in the files, which meets the letter of the criterion; most of them name a different unit |
| `figs5-tip-of-shank` | not reproduced | partial | with the tip at the deep end, set 1 holds (32 of 45 selective units in the last quarter of the shank); set 2 fails |
| `figs3a-silhouette-selective-broad` | not reproduced | partial | the spread across neuropils holds; the 24% share does not |
| `figs6b-scramble-lateral` | not reproduced | partial | the part on shapes holds; the similar proportion does not |
| `scramble-mantel-null` | reproduced | partial | the null holds, but there is no correlation for it to remove |

## Corrected or added
- **Face space:** my own substitute is replaced by the procedure of the paper's reference 31 ([Tumulty et al. 2023](https://doi.org/10.1016/j.cub.2023.11.032), read from [this copy](https://par.nsf.gov/servlets/purl/10535808)). I also ran 17 other face distance matrices. None changes an outcome, and the results are worded as conditional on the space.
- **Body labels:** they match the image names in all 17 set 1 files, and the images themselves in the three files checked. Body variation is above chance in 27 of 33 cells here, but in none using the preprint's Table S2 values.
- **Face-against-body test:** it favours faces even with no effect. Shuffled data give a median F near 3.2, against 3.75 in Table S2.
- **Unit link:** about half of deliberately mismatched units pass my acceptance rule, and the notes now say so. Leaving out the three doubtful wasp cells changes no outcome,
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/jernigan-2026; cat attempts/jernigan-2026-02.yaml | head -c 28000
```

```
total 880
drwxr-xr-x 3 runner runner   4096 Dec 28 23:13 .
drwxr-xr-x 3 runner runner   4096 Dec 28 23:39 ..
-rw-r--r-- 1 runner runner    320 Dec 28 23:13 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 28 23:07 .venv
-rw-r--r-- 1 runner runner 876684 Dec 28 23:13 reproduce_jernigan_2026.ipynb
-rw-r--r-- 1 runner runner    174 Dec 28 23:13 result.json
schema_version: 3
id: jernigan-2026-02
datasets:
- archive: dandi
  id: 000578
  version: 0.261027.1550
  doi: 10.48324/dandi.000578/0.261027.1550
  relation: primary
paper: doi:10.1016/j.cell.2026.10.052
date: '2026-12-11'
entry: jernigan-2026
provenance:
  kind: agent
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/jernigan-2026-02.yaml | head -c 29000
```

```
cells in place of 35.
- claim: fig5b-ftest-face-vs-body
  outcome: not_reproduced
  notebook: reproduce_jernigan_2026.ipynb
  output: claim:fig5b-ftest-face-vs-body
  measured: 1
  notes: 'After Benjamini-Hochberg one cell has significantly greater variance across faces; 9 are significant two-sided,
    8 of them with greater variance across bodies. Example unit 206 of wasp 4 has F = 0.81, padj = 0.87. The verdicts
    agree with the preprint Table S2 for 16 of 33 cells. The test favours faces with no effect at all, as a face mean
    averages 10 trials and a body mean 30: with each cell''s trials shuffled over images the median F is 3.13 to 3.19,
    p < 0.05 in 40 to 41% of cells, and a mean of 3.8 to 4.5 of 33 cells (5th to 95th percentile 0 to 12) stay significant
    after correction, over the five seeds. Table S2 has median F 3.75 and 11 significant cells.'
  deviations:
  - Units are the preprint table's (reading U(b)), linked to the dandiset by selectivity indices (one-to-one assignment
    on all indices, kept when the front wasp SI agrees within 0.05), as the dandiset's unit ids are not the paper's
    unit numbers (data-s1-unit-link).
  - Wasp 19 (sub-EXP2-4-18) is left out, as its stimulus onsets cannot be aligned; set 1 has 16 usable wasps.
- claim: face-cv-subsampled
  outcome: not_reproduced
  notebook: reproduce_jernigan_2026.ipynb
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 attempts/jernigan-2026-02.yaml | head -c 29000
```

```
outcome: partially_reproduced
    reason: By number, 80.0% / 74.9% of units are found, and 41.4% / 24.0% of those agree (cell 13). The criterion's
      "50 to 90% are matched or agree" is met on matching. The selectivity index (SI) link is a variant, not the criterion's
      link.
    response: Outcome changed from not_reproduced to partially_reproduced, as the criterion says 50 to 90% matched
      or agree. The notes say which part meets it. The weakness of the acceptance rule is now shown (matching to other
      sessions, runner-up units), and the claim that ids keep the table's order is removed.
  - claim: methods-unit-counts
    agrees: true
    outcome: partially_reproduced
    reason: Wasps are 17/3/7/4, 31 in all. Units are 785 and 311 for sets 1 and 2 (763 and 298 linked). Sets 3 and
      4 cannot be counted (cell 17).
    response: No change of outcome.
  - claim: fig1-example-units
    agrees: true
    outcome: reproduced
    reason: Under the six-category reading, all 3 units have p < 0.05 with front wasp highest. For unit 270, 0/5 Tukey
      pairs differ (reported, not judged).
    response: No change of outcome.
  - claim: fig2a-positive-si
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys,glob
nb=json.load(open(sys.argv[1]));lo,hi=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells']):
    if not lo<=i<hi: continue
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if t: print('--- out\n'+t)
E
python3 $TMPDIR/dump.py executed/jernigan-2026/*.ipynb 0 200 > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
2757  23253 173575 /tmp/claude-1001/nb.txt

##### 0 markdown 
# Jernigan et al. (2026), "Neural correlates of facial recognition in a social wasp", on dandiset 000578

Paper: doi:10.1016/j.cell.2026.10.052 (Cell). Claims: `claims/jernigan-2026.yaml`, written from the
accepted author manuscript (PubMed Central), its STAR Methods and figure legends, and five tables of the
bioRxiv preprint (doi:10.1101/2024.04.11.589095), read from its public copy in PubMed Central (PMC11042187).
The Cell supplement (Figures S1 to S12, Tables S1 to S3, Data S1 to S9) was not available.

Dataset: DANDI:000578, version 0.261027.1550 (doi:10.48324/dandi.000578/0.261027.1550). The paper cites
the dandiset without a version (its Key Resources Table links the draft). 0.261027.1550 is the only
published version and the most recent; its release note says it changed only the funding information,
and the draft has the same 93 assets. It holds 31 NWB files, one per wasp, each with the raw 64-channel
recording, two analog sync channels, the stimulus images, a stimulus table and the spike-sorted units.
The files are streamed; only the stimulus tables and spike times are read.

This is a repeat attempt, made blind to the earlier ones.

The claims on stimulus sets 1 and 2 are tested through the preprint's per-unit tables, which name the
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 58000 $TMPDIR/nb.txt | tail -c 29000
```

```
erence| 0.0024; of these, largest difference over all indices <= 0.1: 289

readings of S against the table (set 1, all units of a session; median largest difference):
  S(a): 0.0106, front wasp SI within 0.05: 98.5%
  S(b): 0.0239, front wasp SI within 0.05: 85.2%
  S(c): 0.0429, front wasp SI within 0.05: 63.4%

How much the acceptance rule alone shows: table units matched to the units of another session of the same set

--- out
  set 1: front wasp SI within 0.05 50.2%; all indices within 0.1 53.6%; median largest difference 0.092
  set 2: front wasp SI within 0.05 46.7%; all indices within 0.1 41.8%; median largest difference 0.124
  true sessions: runner-up unit's largest difference, median 0.052 (assigned unit 0.009); assigned unit at least twice as close as the runner-up for 87.7%
                        table_units  linked  linked_maxdiff_0.1  rank_corr_id_number  rank_corr_strict id_minus_number_of_linked
set wasp    date                                                                                                                
1   Wasp 1  07Dec2022            95      94                  95                0.948             0.948                 -177 to 0
    Wasp 11 07Mar2022            24      23                  23                0.995             0.997                 -210 to 0
    Wasp 12 12Apr2022            28      27                  28                0.892             0.892                  -57 to 0
    Wasp 13 15June2022           87      86                  87                0.939             0.939                  -97 to 0
    Wasp 14 20July2022           67      67                  67                1.000             1.000                  -21 to 0
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 87000 $TMPDIR/nb.txt | tail -c 29000
```

```
fo = tr.stim_cat.eq("face_only").to_numpy() & tr.stim_name.isin(set(tr.face[fw])).to_numpy()
    sel_t = fw | fo
    face = np.where(fw, tr.face, tr.stim_name)[sel_t]
    ctx = np.where(fw[sel_t], "body", "head")
    rr = r[sel_t]
    z = (rr - rr.mean()) / rr.std(ddof=1) if rr.std() > 0 else rr * 0
    d = pd.DataFrame({"unit": u.CellID, "face": face, "ctx": ctx, "r": rr, "z": z})
    rows_b.append(d)
    m = d.groupby(["face", "ctx"]).agg(r=("r", "mean"), za=("z", "mean")).reset_index()
    m["zb"] = (m.r - m.r.mean()) / m.r.std(ddof=1) if m.r.std() > 0 else 0
    rows_a.append(m.assign(unit=u.CellID))
A = pd.concat(rows_a)
Bt = pd.concat(rows_b)
print("values per unit (a):", A.groupby("unit").size().unique(), " trials (b):", len(Bt))
res4 = []
for name, d, y in (("(a) per unit, Z(a)", A, "za"), ("(a) per unit, Z(b)", A, "zb"), ("(b) per trial, Z(a)", Bt, "z")):
    fit = smf.ols(f"{y} ~ C(ctx) * C(face)", data=d).fit()
    import statsmodels.api as sm
    tab = sm.stats.anova_lm(fit, typ=1)
    res4.append({"reading": name, "n": len(d), "resid_df": int(fit.df_resid),
[... 478 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 116000 $TMPDIR/nb.txt | tail -c 29000
```

```
> strongest single-trial response to a colored wasp image and not a silhouette.

##### 63 code ['claim:fig4a-strongest-trial-colored']
rows = []
for k, d in CT.items():
    row = {"cell": k}
    for w in ("total", "peak_b", "peak_c"):
        a, b = d[d.cat == "front_wasp"][w], d[d.cat == "front_sil"][w]
        row[f"{w}_fw_max_wins"] = a.max() > b.max()
        row[f"{w}_tie"] = a.max() == b.max()
    row["mean_sil_gt_fw"] = d[d.cat == "front_sil"].total.mean() > d[d.cat == "front_wasp"].total.mean()
    rows.append(row)
f4a = pd.DataFrame(rows)
for w in ("total", "peak_b", "peak_c"):
    print(f"{w}: strongest trial a front wasp in {int(f4a[f'{w}_fw_max_wins'].sum())} of {len(f4a)} cells (ties {int(f4a[f'{w}_tie'].sum())}; with every tie counted as a win {int((f4a[f'{w}_fw_max_wins'] | f4a[f'{w}_tie']).sum())}); expected 30 +/- 3 of 35")
print("cells with mean silhouette rate above mean front wasp rate:", int(f4a.mean_sil_gt_fw.sum()), "of", len(f4a))
--- out
total: strongest trial a front wasp in 15 of 33 cells (ties 4; with every tie counted as a win 19); expected 30 +/- 3 of 35
--- out

[... 502 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 145000 $TMPDIR/nb.txt | tail -c 29000
```

**Agent calls Bash**

```bash
tail -c +145001 $TMPDIR/nb.txt
```

```
-cv-subsampled

> The higher face than body CV holds when faces are subsampled to 10 to match the number of bodies, in each
> of 5 random runs.

##### 84 code ['claim:face-cv-subsampled']
FM = {k: face_body(d) for k, d in CT.items()}


def subsample(rng, n):
    out = []
    for _ in range(n):
        fcv, bcv = [], []
        for k, (fm, bm) in FM.items():
            pick = rng.choice(len(fm), 10, replace=False)
            fcv.append(cv(fm.to_numpy()[pick])); bcv.append(cv(bm))
        t = stats.ttest_rel(fcv, bcv, nan_policy="omit")
        out.append((t.statistic, t.pvalue, int(np.isnan(fcv).sum())))
    return np.array(out)

[... 501 more lines not kept]
```

```
, p = {p:.5f}")
--- out
   window PCs  units  faces      R        p
0  peak_b   a     33     30  0.025  0.37880
1  peak_b   b     33     30  0.060  0.25065
2  peak_b   c     33     30  0.017  0.40025
3  peak_c   a     33     30 -0.032  0.63502
4  peak_c   b     33     30  0.004  0.46659
5  peak_c   c     33     30  0.030  0.34396
expected R 0.28 +/- 0.028, p < 0.05

--- out
seed +1000, P(b), all PCs: R = 0.025, p = 0.37904

--- out
seed +2000, P(b), all PCs: R = 0.025, p = 0.37920

--- out
seed +3000, P(b), all PCs: R = 0.025, p = 0.37930

[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/jernigan-2026/wasp.py; cat claims/jernigan-2026.yaml | grep -n "id: \(fig4d\|figs5\|wasp-cell\|figs4\|fig5d\)"
```

```
"""Loading and measures for Jernigan et al. (2026) on dandiset 000578.

Streams the NWB files of the pinned version with remfile and h5py, and reads
only the stimulus table and the units' spike times (the raw voltage traces and
the stimulus videos are not read).

Where the parameters come from:
- Total response window 0 to 1080 ms after onset: STAR Methods, "Stimulus
  category selectivity" and "Quantification and Statistical Analyses".
- Selectivity index (SI): STAR Methods, "Stimulus category selectivity". The
  handling of front wasp, front silhouette and scramble follows the readings
  S(a), S(b), S(c) of the claims file.
- Net rate: STAR Methods, "Quantification and Statistical Analyses" (mean rate
  in the 40 ms before onset over the session, subtracted per trial).
- Peak window: chosen by hand per unit in the paper and not given; the readings
  P(b) (0 to 600 ms) and P(c) (200 ms centred on the peak of the mean front wasp
  PSTH in 10 ms bins within 0 to 600 ms) of the claims file.
- 10 ms bins for counting spikes: a standard choice that cannot change a result,
  as every window used is a whole number of 10 ms bins.
"""
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 251,372p claims/jernigan-2026.yaml; sed -n 603,640p claims/jernigan-2026.yaml; sed -n 768,790p claims/jernigan-2026.yaml; grep -n -i "scramble" paper/*.txt | cut -c1-1500 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,200p tools/entry.py | head -120; grep -n "proposed" -r tools/*.py schemas | head -30; cat transcripts/jernigan-2026/verifier-2.md | head -5; grep -n "assumed" -r schemas | head; ls tools; grep -n "250 um\|250 µm\|depth\|tip of" paper/10*txt | cut -c1-900 | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 314,372p claims/jernigan-2026.yaml; sed -n 603,640p claims/jernigan-2026.yaml
```

```
- id: wasp-cell-count
  statement: 77 wasp cells (front wasp selective units in the lateral protocerebrum) were recorded
    across all stimulus sets, 35 with set 1, 8 with set 3 and 8 with set 4 (so 26 with set 2).
  source: Results, Neurons selective for forward-facing wasp images, paragraph 3; Results, Wasp
    cells selective to silhouettes, paragraph 1; STAR Methods, Wasp cell response to faces and
    facial features, and Wasp cell responses to color content on the face
  quote: We use the term “ wasp cells” to refer to front-facing wasp selective units that were
    localized to the lateral protocerebrum (n=77 wasp cells recorded across all stimulus sets).
  depends_on:
  - fig2g-localization-set1
  expected:
  - quantity: wasp cells, all sets
    value: 77
    tolerance: 7.7
  - quantity: wasp cells, set 1
    value: 35
    tolerance: 3.5
  - quantity: wasp cells, set 3
    value: 8
    tolerance: 0.8
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 768,795p claims/jernigan-2026.yaml; grep -o -i ".\{500\}quickly dropped.\{600\}" paper/*.txt; echo ----; grep -o -i ".\{600\}pixel.\{500\}" paper/*.txt; echo ---; grep -o -i ".\{300\}generalized additive.\{500\}" paper/*.txt; echo; echo ---; grep -o -i ".\{500\}Figure S5.\{300\}" paper/*.txt | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 415,475p tools/entry.py; sed -n 300,440p schemas/attempt.schema.json; ls -la executed/jernigan-2026/.venv/bin | head -20; cat questions/README.md | head -60
```

```
seen.add(number)
        # A verification round's review of a finding points at the finding by its number in the record.
        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
            for item in rnd.get("findings") or []:
                if item["finding"] > len(attempt.get("findings") or []):
                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
                                        f"has {len(attempt.get('findings') or [])} findings")
        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
        agreed = {}
        for rnd in (attempt.get("verifications") or [])[1:]:
            for r in rnd["results"]:
                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
        kinds = lookup(kinds_by_target, attempt) or {}
        for outcome in attempt.get("outcomes", []):
            # A claim on data in another archive names where they are, so it is never blocked for missing data,
            # and when it is tested the archive is an input. Only the latest attempt is held to this: the
            # claims file is shared, and an earlier attempt may predate the claim's `elsewhere`.
            if kinds.get(outcome.get("claim")) == "elsewhere" and path == mine[-1]:
                if outcome.get("blocked_by") == "data_missing":
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "scrambl" paper/10*txt | sed -n 1,60p | cut -c1-2500 | tail -c 14000; grep -n -i "head-only\|without body\|for one wasp cell" paper/10*txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 440,560p schemas/attempt.schema.json; grep -n "figs10\|pigment\|As above" -r transcripts/jernigan-2026/verifier-1-report.md; tail -60 attempts/jernigan-2026-02.yaml | cut -c1-200; python3 - <<'E'
import json
nb=json.load(open('entries/jernigan-2026/reproduce_jernigan_2026.ipynb'))
print(len(nb['cells']), nb['cells'][0].keys(), nb['nbformat_minor'])
E
grep -n "" .github/workflows/attempt.yml 2>/dev/null | head -3; git log --oneline 2>&1 | head -3
```

```
"type": "boolean"
                },
                "reason": {
                  "description": "The verifier's reason, in its own words.",
                  "type": "string"
                },
                "response": {
                  "description": "What the author changed or replied, kept apart from the verifier's reason.",
                  "type": "string"
                },
                "outcome": {
                  "description": "The outcome the verifier would give.",
                  "enum": [
                    "reproduced",
                    "partially_reproduced",
                    "not_reproduced",
                    "blocked"
                  ]
                }
              }
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t1.py <<'E'
import sys,time; sys.path.insert(0,'entries/jernigan-2026')
import wasp, numpy as np, pandas as pd, re
t=time.time()
for s in ("sub-EXP2-4-5","sub-EXP2-3-4"):
    with wasp.open_nwb(s) as f:
        st=f["intervals/stimulus_timing"]
        tr=pd.DataFrame({c:wasp._dec(st[c][:]) for c in st.keys()})
        print(tr.head(3).to_string())
        print(tr.groupby([c for c in ("stim_type","stim_cat") if c in tr]).stim_name.agg(["size","nunique",lambda x:list(x.unique()[:4])]).to_string())
        ic=f["acquisition/image_collection"]
        k=list(ic.keys()); print(len(k),k[:5],ic[k[0]].shape, ic[k[0]].chunks, time.time()-t)
        if s.endswith("4-5"):
            n=[x for x in k if "659" in x or "649" in x]; print(n)
            t1=time.time(); a=[ic[x][:] for x in n]; print(len(n),"images",time.time()-t1,[x.shape for x in a][:2])
E
executed/jernigan-2026/.venv/bin/python $TMPDIR/t1.py
```

```
PNG_file body face  id image_detail  orientation  start_time      stim_cat      stim_name      stim_type  stop_time  xPosition  yPosition
0            Polistes_dominula_Lases_02_sil.png   NA   NA   0          sil          NaN    28.66808  waspside_sil  waspside8_sil  EXP2_4_object   29.26808      576.0      540.0
1                                sil_body44.png   NA   NA   1       body44          NaN    30.46812           sil     sil_body44  EXP2_4_object   31.06812      576.0      540.0
2  Episyrphus_balteatus_male_-_flying_(aka).png   NA   NA   2          fly          NaN    32.26812     arthropod     arthropod7  EXP2_4_object   32.86812      576.0      540.0
                            size  nunique                                                                                                                        <lambda_0>
stim_type     stim_cat                                                                                                                                                     
EXP2_4_face   face           300      300                                            [face_2020_448_body41, face_648_side_body1, face_2020_460_body46, face_2019_61_body42]
              scramble       300      300                       [face_2020_462_body44_random, face_2020_460_body3_random, face_b_body43_random, face_2020_462_body2_random]
EXP2_4_object arthropod      256       16                                                                                  [arthropod7, arthropod8, arthropod2, arthropod9]
              car            256       16                                                                                                        [car13, car11, car6, car8]
              other          256       16                                                                                                  [other4, other7, other8, other9]
              shape          256       16                                                                                    [p
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys,time,hashlib,pickle,os; sys.path.insert(0,'entries/jernigan-2026')
import wasp, numpy as np
s,scr=sys.argv[1],int(sys.argv[2]); t=time.time()
out={}
with wasp.open_nwb(s) as f:
    ic=f["acquisition/image_collection"]
    n=[k for k in ic.keys() if k.startswith("face_") and "_body" in k and (scr or not k.endswith("random"))]
    for k in n:
        a=ic[k][:]
        v,c=np.unique(a.reshape(-1,3),axis=0,return_counts=True)
        out[k]=(hashlib.sha256(a.tobytes()).hexdigest(),np.sort((a.astype(int)*[65536,256,1]).sum(-1).ravel()) if scr else None,len(v))
pickle.dump(out,open(f"{os.environ['TMPDIR']}/{s}.pkl","wb")); print(s,len(out),round(time.time()-t,1))
E
PY=executed/jernigan-2026/.venv/bin/python
($PY $TMPDIR/t2.py sub-EXP2-4-5 1 & $PY $TMPDIR/t2.py sub-EXP2-4-3 0 & $PY $TMPDIR/t2.py sub-EXP2-4-10 0 & wait)
cat > $TMPDIR/t3.py <<'E'
import pickle,os,numpy as np
T=os.environ['TMPDIR']; a,b,c=[pickle.load(open(f"{T}/{s}.pkl","rb")) for s in ("sub-EXP2-4-5","sub-EXP2-4-3","sub-EXP2-4-10")]
for d in (b,c): print(len(d), sum(d[k][0]==a[k][0] for k in d if k in a), [k for k in d if k not in a],[k for k in a if k not in d and not k.endswith('random')])
fw=[k for k in a if not k.endswith("random")]; sc=[k for k in a if k.endswith("random")]
print(len(fw),len(sc), a[fw[0]][2], a[sc[0]][2])
def h(x): # coarse histogram 8 levels/channel
    r,g,bb=x>>16,(x>>8)&255,x&255
    return np.bincount((r//32)*64+(g//32)*8+bb//32,minlength=512)
H={k:h(a[k][1]) for k in a}
ok=0;tot=0;rk=[]
for s in sc:
    body=s[:-7].rsplit("_",1)[1]
    cand=[k for k in fw if k.endswith("_"+body)]
    d=sorted((np.abs(H[k]-H[s]).sum(),k) for k in cand)
    same=np.mean(a[s][1]==a[s[:-7]][1]) if s[:-7] in a else None
    if "659" in s: print(s,d[:3],"exact multiset:",[k for k in cand if np.array_equal(a[k][1],a[s][1])])
    else: tot+=1; ok+=d[0][1]==s[:-7]; rk.append([k for _,k in d].index(s[:-7])+1)
print("control: own face nearest",ok,"of",tot, np.bincount(rk)[:6], "exact", sum(np.array_equal(a[s][1],a[s[:-7]][1]) for s in sc if s[:-7] in a))
s=sc[0]; print(H[s][H[s]>50],H[s[:-7]][H[s[:-7]]>50])
E
$PY $TMPDIR/t3.py
```

```
sub-EXP2-4-10 300 79.5
sub-EXP2-4-5 600 124.4
sub-EXP2-4-3 297 147.4
297 297 [] ['face_2019_61_2019_VA1_edit_body49', 'face_2020_465_646_side_edit_body1', 'face_648_side_body49']
300 300 [] []
300 300 26300 5
face_659_side_edit_body1_random [(np.int64(73640), 'face_b_body1'), (np.int64(73864), 'face_649_side_edit_body1'), (np.int64(73886), 'face_2019_61_body1')] exact multiset: []
face_659_side_edit_body2_random [(np.int64(78210), 'face_b_body2'), (np.int64(78432), 'face_649_side_edit_body2'), (np.int64(78448), 'face_2019_61_body2')] exact multiset: []
face_659_side_edit_body3_random [(np.int64(85966), 'face_b_body3'), (np.int64(86190), 'face_649_side_edit_body3'), (np.int64(86212), 'face_2019_61_body3')] exact multiset: []
face_659_side_edit_body41_random [(np.int64(60578), 'face_b_body41'), (np.int64(60802), 'face_649_side_edit_body41'), (np.int64(60824), 'face_2019_61_body41')] exact multiset: []
face_659_side_edit_body42_random [(np.int64(76850), 'face_b_body42'), (np.int64(77072), 'face_649_side_edit_body42'), (np.int64(77088), 'face_2019_61_body42')] exact multiset: []
face_659_side_edit_body43_random [(np.int64(68472), 'face_b_body43'), (np.int64(68694), 'face_649_side_edit_body43'), (np.int64(68710), 'face_2019_61_body43')] exact multiset: []
face_659_side_edit_body44_random [(np.int64(77222), 'face_b_body44'), (np.int64(77446), 'face_649_side_edit_body44'), (np.int64(77468), 'face_2019_61_body44')] exact multiset: []
face_659_side_edit_body46_random [(np.int64(74182), 'face_b_body46'), (np.int64(74406), 'face_649_side_edit_body46'), (np.int64(74428), 'face_2019_61_body46')] exact multiset: []
face_659_side_edit_body48_random [(np.int64(45420), 'face_b_body48'), (np.int64(45644), 'face_649_side_edit_body48'), (np.int64(45668), 'face_2019_61_body48')] exact multiset: []
face_659_side_edit_body49_random [(np.int64(57558), 'face_b_body49'), (np.int64(57782), 'face_649_side_edit_body49'), (np.int64(57804), 'face_2019_61_body49')] exact multiset: []
control: own 
[... 4 more lines not kept]
```

**Agent**

Every scramble uses five flat colours and the photos are anti-aliased, so raw histograms don't compare. I'll map the photos onto the scrambles' palette, using the images already fetched.

**Agent calls Bash**

```bash
cat > $TMPDIR/t4.py <<'E'
import pickle,os,numpy as np
T=os.environ['TMPDIR']; a=pickle.load(open(f"{T}/sub-EXP2-4-5.pkl","rb"))
fw=[k for k in a if not k.endswith("random")]; sc=[k for k in a if k.endswith("random")]
pal=sorted({int(v) for s in sc for v in np.unique(a[s][1])}); print(len(pal),[(p>>16,(p>>8)&255,p&255) for p in pal])
P=np.array([[p>>16,(p>>8)&255,p&255] for p in pal])
def cnt(k):
    u,c=np.unique(a[k][1],return_counts=True)
    rgb=np.stack([u>>16,(u>>8)&255,u&255],1)
    j=((rgb[:,None]-P[None])**2).sum(-1).argmin(1)
    return np.bincount(j,c,minlength=len(P))
C={k:cnt(k) for k in a}
for f in ("face_649_side","face_648_side","face_b","face_659_side_edit","face_649_side_edit"):
    print(f, C.get(f+"_body1"), C.get(f+"_body1_random"))
bodies=sorted({k.rsplit("_",1)[1] for k in fw}); faces=sorted({k.rsplit("_",1)[0] for k in fw})
known=[f for f in faces if f+"_body1_random" in a]
hits=0;tot=0;ranks=[]; r659=[]
# distance over the ten bodies, after removing each colour's mean offset over the known faces of a body
I=np.array([[C[f"{f}_{b}"] for b in bodies] for f in faces],float)
S={f:np.array([C[f"{f}_{b}_random"] for b in bodies],float) for f in known+["face_659_side_edit"]}
ki=[faces.index(f) for f in known]
off=(np.array([S[f] for f in known])-I[ki]).mean(0)
def rank(x,o):
    d=np.abs(x-o-I).sum((1,2)); return [(faces[i],int(d[i])) for i in np.argsort(d)]
for f in known:
    o=(np.array([S[g] for g in known if g!=f])-I[[faces.index(g) for g in known if g!=f]]).mean(0)
    r=[x for x,_ in rank(S[f],o)].index(f)+1; ranks.append(r)
print("control ranks",np.bincount(ranks)); print(rank(S["face_659_side_edit"],off)[:5])
E
time executed/jernigan-2026/.venv/bin/python $TMPDIR/t4.py
```

```
5 [(0, 0, 0), (50, 46, 32), (121, 50, 26), (128, 128, 126), (198, 165, 0)]
face_649_side [ 14865.  16289.  11291. 118308.   2543.] [ 35042.   2122.   6027. 115817.   4288.]
face_648_side [ 14854.  16271.  11215. 118308.   2648.] [ 34991.   2128.   5961. 115810.   4406.]
face_b [ 15659.  16194.  11002. 118308.   2133.] [ 35623.   2131.   5857. 115795.   3890.]
face_659_side_edit None [ 35411.   2128.   6034. 115801.   3922.]
face_649_side_edit [ 15334.  16255.  11228. 118308.   2171.] None
control ranks [ 0 27  2]
[('face_649_side_edit', 2358), ('face_2020_448_edit', 5663), ('face_648_side_649_edit', 6052), ('face_649_side', 7538), ('face_b', 8856)]

real	0m3.416s
user	0m3.330s
sys	0m0.394s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_code.py <<'E'
import json,uuid
P='entries/jernigan-2026/reproduce_jernigan_2026.ipynb'
nb=json.load(open(P)); C=nb['cells']; assert len(C)==125
src=[''.join(c['source']) for c in C]
def rep(i,a,b,n=1):
    assert src[i].count(a)==n,(i,a,src[i].count(a)); src[i]=src[i].replace(a,b)
def app(i,t): src[i]=src[i].rstrip('\n')+'\n'+t.strip('\n')

app(43,'''
print("how the table's two wasp cells not found here fare in the link (index difference over all indices; front wasp SI):")
for cid in sorted(set(T1.CellID[T1.label == "Wasp_cell"]) - set(WC1.CellID)):
    r = U[U.CellID == cid].iloc[0]
    print(f"  {cid}: assigned dandiset id {int(r.dandi_id)}, largest difference {r.link_dist:.3f} (runner-up {r.second_dist:.3f}); "
          f"front wasp SI {r.si_a_front_wasp:.4f} here, {r.fw_table:.4f} in the table; linked {bool(r.linked)}; SI > 0.33 here {bool(r.si_a_front_wasp > 0.33)}")
''')
app(46,'''
print("\\nset 1 without wasp 3, four equal bins over each shank:")
d = UL[(UL.set == 1) & (UL.wasp != "Wasp 3")].copy()
d["quarter"] = np.minimum((d.depth / (d.subject.map(SHANK) / 4)).astype(int), 3) + 1
t, zero, deep = tip(d, "quarter")
print(t.to_string())
print(f"  most selective units in the end bin, tip at large depth: {deep}; tip at depth 0: {zero}")
print("width of the table's depth bins:", depths.groupby("depth_bin").depth.agg(["min", "max"]).to_dict("index"))
''')
rep(66,"cnt = 0\n","VAR_UP = {}\n")
rep(66,'    cnt += (p3 < 0.05) and (max(v, key=v.get) == "front_wasp")','    VAR_UP[k] = bool((p3 < 0.05) and (max(v, key=v.get) == "front_wasp"))')
rep(66,"highest: {cnt} of","highest: {sum(VAR_UP.values())} of")
rep(75,"print(cur.iloc[::3].round(3).to_string())","print(cur.round(3).to_string())")
rep(75,'''    first = a_.index[~b_][0] if (~b_).any() else np.nan
''','''    first = a_.index[~b_][0] if (~b_).any() else np.nan
    run_ = a_.index[b_ & ((~b_).cumsum() == 0)]
''')
rep(75,"later bins; first later bin not below both {first * 1000:.0f} ms\"",'''later bins, "
            f"without a break from {run_[0] * 1000:.0f} to {run_[-1] * 1000:.0f} ms" if len(run_) else "not below both in the bin after its peak")''')
rep(75,'''    return f"scramble peak''','''    return (f"scramble peak''')
rep(75,'print("observed means:", below_after_peak(obs))','''print("observed means:", below_after_peak(obs))
o_ = obs[(obs.index > obs.scramble.idxmax()) & (obs.scramble < obs.front_wasp) & (obs.scramble < obs.front_sil)]
print("observed means, bins after the peak with scramble below both (ms):", np.round(o_.index.to_numpy() * 1000).astype(int).tolist())''')
app(75,'''
# the criterion's two parts in one model: a spline per category, with the categories compared over all 27 bins
from patsy import build_design_matrices

mmi = smf.mixedlm("si ~ C(cat) * bs(t, df=6)", G, groups=G["cell"]).fit()
print("\\nspline per category, scramble minus the other category, averaged over the 27 bins:")
X_ = np.asarray(build_design_matrices([inter.model.data.design_info], grid)[0])
for nm, b_, V_ in (("(a) pooled", inter.params.to_numpy(), inter.cov_params().to_numpy()),
                   ("(b) cell as random intercept", mmi.fe_params.to_numpy(), mmi.cov_params().to_numpy()[:X_.shape[1], :X_.shape[1]])):
    for oth in ("front_wasp", "front_sil"):
        c_ = X_[(grid.cat == "scramble").to_numpy()].mean(0) - X_[(grid.cat == oth).to_numpy()].mean(0)
        est, se = c_ @ b_, np.sqrt(c_ @ V_ @ c_)
        print(f"  {nm}, against {oth}: {est:.3f}, p = {2 * stats.norm.sf(abs(est / se)):.2g}")
    g_ = grid[["t", "cat"]].assign(fit=X_ @ b_)
    print(f"  {nm}, smooths:", below_after_peak(g_.pivot(index="t", columns="cat", values="fit")))
cm = G.pivot_table(index="cell", columns="cat", values="si", observed=True)
for oth in ("front_wasp", "front_sil"):
    t_ = stats.ttest_rel(cm.scramble, cm[oth], nan_policy="omit")
    print(f"  cells as the unit (mean SI over bins), scramble minus {oth}: {(cm.scramble - cm[oth]).mean():.3f}, paired t = {t_.statistic:.2f}, p = {t_.pvalue:.2g}, "
          f"lower in {int((cm.scramble < cm[oth]).sum())} of {len(cm)}")
''')
rep(84,'def subsample(rng, n):\n    out = []','def subsample(rng, n, keys=None):\n    """t, p and cells left out, per draw of 10 faces (`keys`: a subset of the cells)."""\n    out = []')
rep(84,'for k, (fm, bm) in FM.items():','for fm, bm in (FM[k] for k in (keys or FM)):')
rep(84,'max p = {five[:, 1].max():.2g};','p = {np.round(five[:, 1], 3)}, p < 0.05 with body CV higher in {int(((five[:, 1] < 0.05) & (five[:, 0] < 0)).sum())}, with face CV higher in {int(((five[:, 1] < 0.05) & (five[:, 0] > 0)).sum())};')
rep(84,'''face CV higher: "
          f"{ok.mean():.1%} (draws''','''face CV higher: "
          f"{ok.mean():.1%}, body CV higher {((many[:, 1] < 0.05) & (many[:, 0] < 0)).mean():.1%} (draws''')
app(96,'''
print("\\nreference, no face preference at all: the three cells' trials shuffled over the faces, 1000 times per seed")


def met(x):
    """Criterion for faces x cells means: different top faces and every pairwise Spearman below 0.5."""
    rk = stats.rankdata(x, axis=0)
    return len(set(x.argmax(0))) == x.shape[1] and bool((np.corrcoef(rk.T)[np.triu_indices(x.shape[1], 1)] < 0.5).all())


for k_ in (0, 1000, 2000, 3000, 4000):
    rng = np.random.default_rng(seed("fig5d-idiosyncratic-preferences", k_))
    share = {}
    for w in ("peak_b", "peak_c"):
        tr3 = [CT[k][CT[k].cat == "front_wasp"] for k in w3.CellID[:3]]
        code = [pd.factorize(d.face, sort=True)[0] for d in tr3]
        val = [d[w].to_numpy() for d in tr3]
        share[w] = np.mean([met(np.stack([np.bincount(c, rng.permutation(v)) / np.bincount(c) for c, v in zip(code, val)], 1)) for _ in range(1000)])
    print(f"  seed +{k_}: criterion met in " + ", ".join(f"{v:.1%} ({w})" for w, v in share.items()))
''')
# scramble names: neural_matrix can rename a face
rep(102,'def neural_matrix(units, w, cat="front_wasp"):\n    """faces x units, mean z-scored rate per face (z over the unit\'s trials of `cat`)."""',
 'def neural_matrix(units, w, cat="front_wasp", rename=None):\n    """faces x units, mean z-scored rate per face (z over the unit\'s trials of `cat`; `rename` maps a face name)."""')
rep(102,'face = x.face.str.replace(r"_random$", "", regex=True)','face = x.face.str.replace(r"_random$", "", regex=True).replace(rename or {})')
rep(102,'readings="abc", k0=0):','readings="abc", k0=0, rename=None):')
rep(102,'M = neural_matrix(units, w, cat)','M = neural_matrix(units, w, cat, rename)')
app(108,'''
print("\\nvariant, the scrambles named face_659_side_edit taken as those of face_649_side_edit (cell finding-scramble-names), all 30 faces:")
print(mantel_runs(WC1, "scramble-mantel-null", cat="scramble", rename={"face_659_side_edit": "face_649_side_edit"}).to_string())
''')
rep(115,'''"30 wasp cells, link within 0.1": (WC1[WC1.link_dist <= 0.1], 0.28, 0.028),''','''"30 wasp cells, link within 0.1": (WC1[WC1.link_dist <= 0.1], 0.28, 0.028),
        "31 wasp cells, face CV near Table S2": (WC1[~WC1.CellID.isin(FAR)], 0.28, 0.028),''')
rep(115,'''        "wasp 3": (WC1[WC1.wasp == "Wasp 3"], 0.18, 0.018),''','''        "wasp 3": (WC1[WC1.wasp == "Wasp 3"], 0.18, 0.018),
        "wasp 3, link within 0.1": (WC1[(WC1.wasp == "Wasp 3") & (WC1.link_dist <= 0.1)], 0.18, 0.018),
        "wasp 3, face CV near Table S2": (WC1[(WC1.wasp == "Wasp 3") & ~WC1.CellID.isin(FAR)], 0.18, 0.018),''')
rep(115,'''"scrambles, 33 wasp cells": (WC1, 0.02, None),''','''"scrambles, 33 wasp cells": (WC1, 0.02, None),
        "scrambles, 30 wasp cells": (WC1[WC1.link_dist <= 0.1], 0.02, None),
        "scrambles, 31 wasp cells": (WC1[~WC1.CellID.isin(FAR)], 0.02, None),''')
app(115,'''
print("\\nwasp 3, the tests with p < 0.05:")
print(FSR["wasp 3"][FSR["wasp 3"].p < 0.05].round(4).to_string(index=False))
''')
app(78,'''
FAR = sorted(det.cell[det.face_cv_diff > 0.1])
print("wasp cells whose face CV is more than 0.1 off the table's:", FAR)
''')
rep(118,'for nm, keys in (("33 cells", list(CT)), ("30 cells", strict)):','near = [k for k in CT if k not in FAR]\nprint("left out for a face CV more than 0.1 off Table S2:", FAR)\nfor nm, keys in (("33 cells", list(CT)), ("30, link within 0.1", strict), ("31, face CV near Table S2", near)):')
rep(118,'    ts = []\n','''    row["fig4a cells with front wasp variance highest, Bartlett p < 0.05"] = sum(VAR_UP[k] for k in keys)
    ts = []
''')
rep(118,'''    for w in ("peak_b", "peak_c"):
        with warnings''','''    sb = [subsample(np.random.default_rng(seed("face-cv-subsampled", j_)), n_, keys) for j_, n_ in ((0, 5), (1, 1000))]
    row["face-cv-subsampled: t in five draws; share of 1000 with face CV higher, p < 0.05"] = f"{sb[0][:, 0].min():.2f} to {sb[0][:, 0].max():.2f}; {((sb[1][:, 1] < 0.05) & (sb[1][:, 0] > 0)).mean():.1%}"
    top3 = w1[w1.wasp == "Wasp 3"].sort_values("fw", ascending=False).CellID[:3]
    for w in ("peak_b", "peak_c"):
        m_ = np.stack([CT[k][CT[k].cat == "front_wasp"].groupby("face")[w].mean() for k in top3], 1)
        row[f"fig5d criterion met, {w}"] = f"{met(m_)} ({', '.join(k.split('_')[1] for k in top3)})"
        c_ = CR[(CR.window == w) & CR.cell.isin(keys)]
        row[f"lmm single cells significant after BH, {w}"] = int((wasp.bh(c_.p_F.fillna(1)) < 0.05).sum())
    for w in ("peak_b", "peak_c"):
        with warnings''')

def cell(kind,text,tags=None):
    c={"cell_type":kind,"id":uuid.uuid5(uuid.NAMESPACE_URL,text).hex[:8],"metadata":{"tags":tags} if tags else {},"source":text.strip('\n')}
    if kind=="code": c.update(execution_count=None,outputs=[])
    return c
for c,s in zip(C,src): c['source']=s
new_find=[cell("code",'''
for s in sorted(S):
    if S[s]["set"] == 2:
        t = LD[s]["trials"]
        t = t[t.stim_type == "EXP2_3"]
        print(s, "stim_cat: distinct stimuli", t.groupby("stim_cat").stim_name.nunique().to_dict())
t = LD["sub-EXP2-3-4"]["trials"]
for c in ("body", "antennaless", "face_sil", "antennaless_sil"):
    print(f"stim_cat {c}:", sorted(t.stim_name[t.stim_cat == c].unique()))
''',["finding-set2-categories"]),
cell("code",'''
print("seconds between onsets, median of each file, and the grey left after a 600 ms image, by stimulus set:")
g = sanity[sanity.onsets_increasing].groupby("set").isi_s_med.agg(["min", "max", "size"])
print(g.assign(grey_ms_min=(1000 * (g["min"] - 0.6)).round(), grey_ms_max=(1000 * (g["max"] - 0.6)).round()).to_string())
''',["finding-onset-spacing"]),
cell("code",'''
full = {"front_wasp": 300, "scramble": 300, "front_sil": 160, **{c: 256 for c in wasp.SET1_BASE}}
for l in L:
    if l["set"] == 1:
        n = l["trials"].cat.value_counts()
        short = {c: int(n.get(c, 0)) for c, m in full.items() if n.get(c, 0) != m}
        if short:
            print(S[l["subject"]]["wasp"], l["subject"], "trials", len(l["trials"]), "; categories short of the design:", short)
''',["finding-missing-trials"])]
scr=[cell("markdown",'''
### One face's scrambles carry another face's name

The scrambles were made to hold each image's colour proportions, so a scramble can be matched to a face by its colour
counts. On three bodies, each image's pixels are counted by the nearest of the five colours the scrambles use, and the
counts of each set of scrambles are compared with those of the 30 faces (sum of absolute differences, after taking off
each colour's mean difference between scrambles and images over the other faces). The 29 faces whose scrambles carry
their name show how well this identifies a face.
'''),cell("code",'''
for l in L:
    if l["set"] == 1:
        t = l["trials"]
        fw_f = set(t.face[t.cat == "front_wasp"])
        sc_f = t[t.cat == "scramble"].face.str.replace(r"_random$", "", regex=True)
        extra = set(sc_f) - fw_f
        print(f"{S[l['subject']]['wasp']}: faces without scrambles {sorted(fw_f - set(sc_f))}; scrambles of no front wasp face {sorted(extra)}, "
              f"images {t[t.cat == 'scramble'].stim_name[sc_f.isin(extra)].nunique()}")
ODD, FACE30 = "face_659_side_edit", sorted(face_img.index)
known = [f for f in FACE30 if f != "face_649_side_edit"]
three = ["body1", "body2", "body3"]
with wasp.open_nwb("sub-EXP2-4-5") as f:
    ic = f["acquisition/image_collection"]
    im_f = {(a, b): ic[f"{a}_{b}"][:].reshape(-1, 3).astype(int) for a in FACE30 for b in three}
    im_s = {(a, b): ic[f"{a}_{b}_random"][:].reshape(-1, 3).astype(int) for a in known + [ODD] for b in three}
five = np.unique(np.concatenate([np.unique(v, axis=0) for v in im_s.values()]), axis=0)
print("colours used by the scrambles:", five.tolist())


def colour_counts(x):
    u, n = np.unique(x, axis=0, return_counts=True)
    return np.bincount(((u[:, None] - five[None]) ** 2).sum(-1).argmin(1), n, minlength=len(five))


NF = np.array([[colour_counts(im_f[(a, b)]) for b in three] for a in FACE30])
NS = {a: np.array([colour_counts(im_s[(a, b)]) for b in three]) for a in known + [ODD]}


def nearest(a):
    """The 30 faces by their distance in colour counts from the scrambles named a."""
    off = np.mean([NS[g] - NF[FACE30.index(g)] for g in known if g != a], axis=0)
    d = np.abs(NS[a] - off - NF).sum((1, 2))
    return [(FACE30[i], int(d[i])) for i in np.argsort(d)]


ranks = [[f for f, _ in nearest(a)].index(a) + 1 for a in known]
print(f"control: the named face is the nearest for {ranks.count(1)} of {len(known)} sets of scrambles, and at worst ranks {max(ranks)}")
print(f"scrambles named {ODD}: nearest faces", nearest(ODD)[:3])
''',["finding-scramble-names"])]
C=C[:10]+new_find+C[10:108]+scr+C[108:]
nb['cells']=C
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp entries/jernigan-2026/reproduce_jernigan_2026.ipynb $TMPDIR/orig.ipynb
head -c 300 entries/jernigan-2026/reproduce_jernigan_2026.ipynb; tail -c 50 entries/jernigan-2026/reproduce_jernigan_2026.ipynb | od -c | tail -3
python3 $TMPDIR/edit_code.py && python3 - <<'E'
import json
nb=json.load(open('entries/jernigan-2026/reproduce_jernigan_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        compile(''.join(c['source']),str(i),'exec')
        print(i,c['metadata'].get('tags'),end=' ')
E
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "92a38576",
   "metadata": {},
   "source": [
    "# Jernigan et al. (2026), \"Neural correlates of facial recognition in a social wasp\", on dandiset 000578\n",
    "\n",
    "Paper: doi:10.1016/j.cell.2026.10.052 (Cell). Claims: `claims/jernig0000040   o   r   m   a   t   _   m   i   n   o   r   "   :       5  \n
0000060   }  \n
0000062
1 None 3 None 5 ['sanity'] 7 ['sanity'] 8 ['finding-wasp19-onsets'] 9 ['finding-set4-labelled-set3'] 10 ['finding-set2-categories'] 11 ['finding-onset-spacing'] 12 ['finding-missing-trials'] 14 ['sanity'] 16 ['claim:data-s1-unit-link'] 18 ['finding-unit-ids'] 19 ['sanity'] 21 ['finding-electrode-locations'] 24 ['claim:methods-unit-counts'] 27 ['sanity'] 29 ['claim:fig1-example-units'] 32 ['claim:fig2a-selective-units'] 34 ['claim:fig2a-other-categories-near-zero'] 37 ['claim:fig2b-body-context-unit'] 40 ['claim:figs4-body-context-population'] 43 ['claim:fig2g-localization-set1'] 46 ['claim:wasp-cell-count'] 49 ['claim:figs5-tip-of-shank'] 52 ['sanity'] 54 ['claim:fig3d-silhouette-si-correlation'] 57 ['claim:fig3e-scramble-si-correlation'] 60 ['claim:figs3a-silhouette-selective-broad'] 63 ['claim:figs6b-scramble-lateral'] 66 ['claim:fig4a-strongest-trial-colored'] 69 ['claim:fig4a-variance-wasp-higher'] 72 ['claim:fig4b-cv-wasp-vs-silhouette'] 75 ['claim:fig4c-scramble-not-size-color'] 78 ['claim:fig4d-scramble-si-declines'] 81 ['claim:fig5c-face-variation-exceeds-body'] 84 ['claim:fig5b-ftest-face-vs-body'] 87 ['claim:face-cv-subsampled'] 90 ['claim:si-positive-units-face-variation'] 93 ['finding-tables2-body-cv'] 96 ['claim:lmm-face-population'] 99 ['claim:fig5d-idiosyncratic-preferences'] 102 ['claim:fig5e-neural-face-dimensionality'] 105 ['facial-pattern-space'] 107 ['claim:fig5f-mantel-neural-face'] 109 ['claim:figs9-mantel-single-wasps'] 112 ['finding-scramble-names'] 113 ['claim:scramble-mantel-null'] 115 ['claim:mb-mantel-null'] 117 ['claim:lp-relaxed-cutoff-mantel'] 120
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev.py <<'E'
import json,sys,time,os,pickle
import matplotlib; matplotlib.use("Agg")
nb=json.load(open('entries/jernigan-2026/reproduce_jernigan_2026.ipynb'))
want=eval(sys.argv[1]); g={'__name__':'__main__'}
os.chdir('entries/jernigan-2026')
pk=os.environ['TMPDIR']+'/L.pkl'
for i in want:
    s=''.join(nb['cells'][i]['source'])
    t=time.time()
    print(f"\n#### {i}",flush=True)
    if i==3 and os.path.exists(pk):
        g['S'],g['T1'],g['T2'],g['L'],g['LD']=pickle.load(open(pk,'rb')); continue
    exec(compile(s,f"cell{i}",'exec'),g)
    if i==3: pickle.dump([g[k] for k in ('S','T1','T2','L','LD')],open(pk,'wb'),protocol=5)
    print(f"[{time.time()-t:.0f}s]",flush=True)
E
time executed/jernigan-2026/.venv/bin/python $TMPDIR/dev.py "[1,3,5,7,10,11,12,16,27,43,46,49,52,54,66,69,72,75,78]" 2>&1 | tee $TMPDIR/dev1.txt | awk '/^#### (10|11|12|46|49|69|78)$/{p=1} /^#### (16|52|72)$/{p=0} p'
```

```
#### 10
sub-EXP2-3-3 stim_cat: distinct stimuli {'antennaless': 12, 'antennaless_sil': 9, 'body': 12, 'car': 5, 'face_sil': 9, 'pattern': 12, 'random': 12, 'shape': 18, 'sil': 3, 'wasp': 12}
sub-EXP2-3-4 stim_cat: distinct stimuli {'antennaless': 12, 'antennaless_sil': 9, 'body': 12, 'car': 5, 'face_sil': 9, 'pattern': 12, 'random': 12, 'shape': 18, 'sil': 3, 'wasp': 12}
sub-EXP2-3-5 stim_cat: distinct stimuli {'antennaless': 12, 'antennaless_sil': 9, 'body': 12, 'car': 5, 'face_sil': 9, 'pattern': 12, 'random': 12, 'shape': 18, 'sil': 3, 'wasp': 12}
stim_cat body: ['waspbody1', 'waspbody1_sil', 'waspbody2', 'waspbody2_sil', 'waspbody3', 'waspbody3_sil', 'waspbody4', 'waspbody4_sil', 'waspbody5', 'waspbody5_sil', 'waspbody6', 'waspbody6_sil']
stim_cat antennaless: ['face_2020_446_body2_antennaless', 'face_2020_448_body3_antennaless', 'face_2020_458_body3_antennaless', 'face_2020_460_body3_antennaless', 'face_2020_461_body1_antennaless', 'face_2020_462_body2_antennaless', 'face_2020_463_body2_antennaless', 'face_2020_465_body2_antennaless', 'face_318_body1_antennaless', 'face_645_side_body3_antennaless', 'face_648_side_body1_antennaless', 'face_649_side_body1_antennaless']
stim_cat face_sil: ['face_sil_body1_face_b', 'face_sil_body1_face_r', 'face_sil_body1_face_y', 'face_sil_body2_face_b', 'face_sil_body2_face_r', 'face_sil_body2_face_y', 'face_sil_body3_face_b', 'face_sil_body3_face_r', 'face_sil_body3_face_y']
stim_cat antennaless_sil: ['face_sil_body1_antennaless_b', 'face_sil_body1_antennaless_r', 'face_sil_body1_antennaless_y', 'face_sil_body2_antennaless_b', 'face_sil_body2_antennaless_r', 'face_sil_body2_antennaless_y', 'face_sil_body3_antennaless_b', 'face_sil_body3_antennaless_r', 'face_sil_body3_antennaless_y']
[0s]

#### 11
seconds between onsets, median of each file, and the grey left after a 600 ms image, by stimulus set:
     min  max  size  grey_ms_min  grey_ms_max
set                                          
1    1.8  1.8    16       1200.0       12
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
PY=executed/jernigan-2026/.venv/bin/python
export OPENBLAS_NUM_THREADS=2
base="1,3,16,27,40,43,46,52"
( time $PY $TMPDIR/dev.py "[$base,49,54,66,69,72,75,78,81,87,90]" > $TMPDIR/a.txt 2>&1 ) 2> $TMPDIR/a.time &
( time $PY $TMPDIR/dev.py "[$base,99,105,112,113]" > $TMPDIR/b.txt 2>&1 ) 2> $TMPDIR/b.time &
wait
grep real $TMPDIR/?.time; grep "^\[" $TMPDIR/a.txt $TMPDIR/b.txt | tr '\n' ' '
awk '/^#### 78$/{p=1} p' $TMPDIR/a.txt | sed -n '/spline per category, scramble/,$p;/observed means/p'
awk '/^#### 99$/{p=1} p' $TMPDIR/b.txt
```

```
/tmp/claude-1001/a.time:real	0m9.545s
/tmp/claude-1001/b.time:real	1m32.017s
/tmp/claude-1001/a.txt:[1s] /tmp/claude-1001/a.txt:[0s] /tmp/claude-1001/a.txt:[0s] /tmp/claude-1001/a.txt:[1s] /tmp/claude-1001/a.txt:[0s] /tmp/claude-1001/a.txt:[0s] /tmp/claude-1001/a.txt:[0s] /tmp/claude-1001/a.txt:[0s] /tmp/claude-1001/a.txt:[0s] /tmp/claude-1001/a.txt:[0s] /tmp/claude-1001/a.txt:[0s] /tmp/claude-1001/a.txt:[0s] /tmp/claude-1001/a.txt:[0s] /tmp/claude-1001/b.txt:[1s] /tmp/claude-1001/b.txt:[0s] /tmp/claude-1001/b.txt:[0s] /tmp/claude-1001/b.txt:[1s] /tmp/claude-1001/b.txt:[0s] /tmp/claude-1001/b.txt:[0s] /tmp/claude-1001/b.txt:[0s] /tmp/claude-1001/b.txt:[2s] /tmp/claude-1001/b.txt:[24s] /tmp/claude-1001/b.txt:[56s] /tmp/claude-1001/b.txt:[7s] observed means: scramble peak 60 ms; below both in 16 of 25 later bins, without a break from 100 to 540 ms
observed means, bins after the peak with scramble below both (ms): [100, 140, 180, 220, 260, 300, 340, 380, 420, 460, 500, 540, 660, 780, 940, 1060]
spline per category, scramble minus the other category, averaged over the 27 bins:
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 13, in <module>
    exec(compile(s,f"cell{i}",'exec'),g)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell78", line 97, in <module>
AttributeError: 'PandasData' object has no attribute 'design_info'
#### 99
peak_b, three highest SI (3 cells): distinct top faces 3 of 3; pairwise Spearman median -0.15, max 0.29, all below 0.5: True
peak_b, all wasp 3 wasp cells (26 cells): distinct top faces 16 of 26; pairwise Spearman median 0.10, max 0.75, all below 0.5: False
   top faces of the three: {'14Mar2022_154': 'face_2019_75', '14Mar2022_341': 'face_2020_465_646_side_edit', '14Mar2022_331': 'face_648_side'}
peak_c, three highest SI (3 cells): distinct top faces 3 of 3; pairwise Spearman median -0.07, max 0.40, all below 0.5: True
peak_c, all wasp 3 wasp cells (26 cells): distinct top faces 16 of 26; pairwise Spearman median 0.0
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json
P='entries/jernigan-2026/reproduce_jernigan_2026.ipynb'
nb=json.load(open(P)); C=nb['cells']
def rep(tag,a,b):
    c=[c for c in C if tag in c['metadata'].get('tags',[]) and c['cell_type']=='code'][0]
    s=''.join(c['source']); assert s.count(a)==1,(tag,a,s.count(a)); c['source']=s.replace(a,b)
F='claim:fig4d-scramble-si-declines'
rep(F,'from patsy import build_design_matrices\n','import patsy\n')
rep(F,'X_ = np.asarray(build_design_matrices([inter.model.data.design_info], grid)[0])','''dm_ = patsy.dmatrix("C(cat) * bs(t, df=6)", G)
assert list(dm_.design_info.column_names) == list(inter.params.index) == list(mmi.fe_params.index)
X_ = np.asarray(patsy.build_design_matrices([dm_.design_info], grid)[0])''')
S='finding-scramble-names'
rep(S,'''five = np.unique(np.concatenate([np.unique(v, axis=0) for v in im_s.values()]), axis=0)''','''pack = np.array([65536, 256, 1])
unpack = lambda u: np.stack([u >> 16, (u >> 8) & 255, u & 255], 1)
five = unpack(np.unique(np.concatenate([np.unique(v @ pack) for v in im_s.values()])))''')
rep(S,'''    u, n = np.unique(x, axis=0, return_counts=True)
    return np.bincount(((u[:,''','''    u, n = np.unique(x @ pack, return_counts=True)
    return np.bincount(((unpack(u)[:,''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False)
E
python3 $TMPDIR/edit2.py
export OPENBLAS_NUM_THREADS=2
base="1,3,16,27,40,43,46,52"
( time timeout 300 $PY executed/jernigan-2026/.venv/bin/python $TMPDIR/dev.py "[$base,49,54,57,66,69,72,75,78,81,87,90,96,99,102,105,120,123]" > $TMPDIR/a.txt 2>&1 ) 2> $TMPDIR/a.time &
( time timeout 300 executed/jernigan-2026/.venv/bin/python $TMPDIR/dev.py "[$base,105,112]" > $TMPDIR/b.txt 2>&1 ) 2> $TMPDIR/b.time &
wait
grep real $TMPDIR/?.time; grep -h "^\[\|^####" $TMPDIR/a.txt | tr '\n' ' '
sed -n '/spline per category, scramble/,/^#### 90/p' $TMPDIR/a.txt
awk '/^#### 120$/{p=1} p' $TMPDIR/a.txt; tail -8 $TMPDIR/b.txt
```

```
/tmp/claude-1001/a.time:real	1m26.225s
/tmp/claude-1001/b.time:real	0m42.233s
#### 1 [1s] #### 3 #### 16 [0s] #### 27 [0s] #### 40 [1s] #### 43 [0s] #### 46 [0s] #### 52 [0s] #### 49 [0s] #### 54 [0s] #### 57 [0s] #### 66 [0s] #### 69 [0s] #### 72 [0s] #### 75 [0s] #### 78 [5s] #### 81 [0s] #### 87 [16s] #### 90 [1s] #### 96 [16s] #### 99 [2s] #### 102 [0s] #### 105 [18s] #### 120 [13s] #### 123 [10s] spline per category, scramble minus the other category, averaged over the 27 bins:
  (a) pooled, against front_wasp: -0.369, p = 9.4e-27
  (a) pooled, against front_sil: -0.181, p = 1.8e-07
  (a) pooled, smooths: scramble peak 60 ms; below both in 12 of 25 later bins, without a break from 100 to 540 ms
  (b) cell as random intercept, against front_wasp: -0.373, p = 5.2e-30
  (b) cell as random intercept, against front_sil: -0.179, p = 5.5e-08
  (b) cell as random intercept, smooths: scramble peak 60 ms; below both in 12 of 25 later bins, without a break from 100 to 540 ms
  cells as the unit (mean SI over bins), scramble minus front_wasp: -0.423, paired t = -8.78, p = 5e-10, lower in 32 of 33
  cells as the unit (mean SI over bins), scramble minus front_sil: -0.237, paired t = -4.59, p = 6.5e-05, lower in 28 of 33
[5s]

#### 81
cells 33 (faces [30], bodies [10]); face CV above body CV in 13; paired t = -1.852, df = 32, p = 0.0733 (expected 35 of 35; t 9.175 +/- 0.918)
cells also in the preprint Table S2: 33; face CV within 0.01 of the table: 26; body CV within 0.01: 0; F within 1%: 0
Table S2 cells not among the wasp cells here: ['05May2022_237', '14Mar2022_403']
wasp cells whose link is doubtful (largest difference above 0.1, or face CV off the table by more than 0.01):
             cell  link_dist  second_dist  face_cv  face_coefv
3   14Mar2022_156      0.033        0.092    0.640       0.624
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^- id: lmm-face-population/{p=1} /^- id: fig5d/{p=0} p' claims/jernigan-2026.yaml; awk '/^- id: (fig4b-cv|scramble-mantel|figs9)/{p=1} /^- id: (figs3a|mb-mantel|scramble-mantel)/{if($0!~/scramble-mantel/)p=0} p' claims/jernigan-2026.yaml | grep -A12 "criterion"
python3 - <<'E'
import json
P='entries/jernigan-2026/reproduce_jernigan_2026.ipynb'
nb=json.load(open(P))
c=[c for c in nb['cells'] if 'strict-link' in c['metadata'].get('tags',[])][0]
s=c['source']
a='''            row[f"lmm F, {w} (body random)"] = round(wald_F(smf.mixedlm(f"z_{w} ~ C(face)", P[P.cell.isin(keys)], groups="body").fit(reml=True))[0], 3)'''
assert s.count(a)==1
s=s.replace(a,'''            d_ = P[P.cell.isin(keys)]
            F_, k_ = wald_F(smf.mixedlm(f"z_{w} ~ C(face)", d_, groups="body").fit(reml=True))
        row[f"lmm F, p, {w} (body random)"] = f"{F_:.3f}, {stats.f.sf(F_, k_, len(d_) - 31):.2g}; within 2.568 +/- 0.257: {abs(F_ - 2.568) <= 0.257}"''')
c['source']=s; json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False)
E
OPENBLAS_NUM_THREADS=3 executed/jernigan-2026/.venv/bin/python $TMPDIR/dev.py "[1,3,16,27,40,43,46,52,57,66,69,72,75,78,81,87,90,96,99,105,123]" 2>&1 | grep "lmm F"; date -u
```

```
- id: lmm-face-population
  statement: Wasp cell population activity differs significantly among the 30 facial patterns,
    while no individual wasp cell does.
  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 1;
    STAR Methods, Wasp cell response to faces and facial features, paragraph 1
  quote: Wasp cell population activity significantly differentiated among facial patterns (linear
    mixed-effects model, z-score peak firing rate ~ face + (1| body) + (1|wasp ID), face ... F value=
    2.568, df=29, p=7.66×10 −6 , n=35 wasp cells , stimulus set 1). This was not the case at the
    individual wasp cell level
  statistics:
  - about: population
    test: linear mixed-effects model, z-score peak firing rate ~ face + (1|body) + (1|wasp ID)
    statistic: F = 2.568, df = 29
    p: 7.66e-6
    n: 35 set 1 wasp cells
  depends_on:
  - wasp-cell-count
  expected:
  - quantity: F, face, population model
    value: 2.568
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
OPENBLAS_NUM_THREADS=3 executed/jernigan-2026/.venv/bin/python $TMPDIR/dev.py "[1,3,16,27,40,43,46,49,52,54,57,66,69,72,75,78,81,87,90,96,99,105,123]" > $TMPDIR/c.txt 2>&1; tail -3 $TMPDIR/c.txt | cut -c1-300; grep "lmm F" $TMPDIR/c.txt
```

```
link 0.05 on the front wasp SI: set 1 lateral protocerebrum units with SI > 0 235, body CV above face CV 69; front silhouette selective 17.7% of 763 set 1 units; scramble selective in CB 63.9%
link 0.1 on every index: set 1 lateral protocerebrum units with SI > 0 228, body CV above face CV 68; front silhouette selective 16.8% of 749 set 1 units; scramble selective in CB 63.9%
[10s]
lmm F, p, peak_b (body random)                                                                                                  2.456, 2.2e-05; within 2.568 +/- 0.257: True                                                2.488, 1.6e-05; within 2.568 +/- 0.257: True                                               2.288, 9.8e-05; within 2.568 +/- 0.257: False
lmm F, p, peak_c (body random)                                                                                                 2.279, 0.00011; within 2.568 +/- 0.257: False                                               2.145, 0.00034; within 2.568 +/- 0.257: False                                               2.032, 0.00086; within 2.568 +/- 0.257: False
```

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'E'
import json
P='entries/jernigan-2026/reproduce_jernigan_2026.ipynb'
nb=json.load(open(P)); C=nb['cells']
for c in C: c['source']=''.join(c['source'])
def one(a,b):
    a=a.strip('\n'); b=b.strip('\n')
    h=[c for c in C if c['cell_type']=='markdown' and a in c['source']]
    assert len(h)==1 and h[0]['source'].count(a)==1,(len(h),a[:90])
    h[0]['source']=h[0]['source'].replace(a,b)
def whole(start,b):
    h=[c for c in C if c['cell_type']=='markdown' and c['source'].startswith(start)]
    assert len(h)==1,(len(h),start); h[0]['source']=b.strip('\n')

one('''selective, with true onsets and with onsets shifted by 0.9 s (half an inter-onset interval, which puts
the window in the grey period).''','''selective, in the 0 to 600 ms after onset and in the 600 ms before it, which lie in the grey period.''')
one('''(0.05 and 0.15 also shown); the counts of fig2g and wasp-cell-count are given under both, and the claims on
set 1 wasp cells are repeated under the stricter rule near the end (cell `strict-link`).''','''(0.05 and 0.15 also shown); the counts of fig2g and wasp-cell-count are given under both, and the claims on
set 1 wasp cells are repeated without the doubtful links near the end (cell `strict-link`).''')
one('''when matched to another session's units. The evidence''','''when matched to another session's units. Nor is the variant rule strict: 53.6% and 41.8% of those wrong matches have
every index within 0.1. The evidence''')
one('''within tolerance, near the 55 units implied. The Results say''','''within tolerance, near the 55 units implied. It is one of six other populations tried after the first result was seen,
so its fit is weaker evidence than a prediction would be. The Results say''')
one('''counted and set against the 26 the paper implies (reported, not judged); the pattern reading S(b) is shown.
Sets 3 and 4 cannot be counted.''','''counted and set against the 26 the paper implies (reported, not judged); the pattern reading S(b) is shown.
Sets 3 and 4 cannot be counted. The set 1 count rests on the link rule, an assumption: a table unit is taken as linked
when its assigned unit's front wasp SI is within 0.05, the tolerance the link claim's criterion gives.''')
one('''**Result: partially reproduced. 33 set 1 wasp cells, within 35 +/- 3.5 (30 under the variant link); all 33
carry the table's Wasp_cell label, and the two table wasp cells not found did not link. Set 2 has 38''','''**Result: partially reproduced, resting on the link rule. 33 set 1 wasp cells, within 35 +/- 3.5 (30 under the variant
link, which is outside); all 33 carry the table's Wasp_cell label. Of the two table wasp cells not found, 05May2022_237
links but has a front wasp SI of 0.3085 here (0.3314 in the table), below the threshold, and 14Mar2022_403 does not
link (0.2929 against 0.4457). Set 2 has 38''')
one('''against the
central brain, medulla and medial units. Both ends are shown.''','''against the
central brain, medulla and medial units. Taking the tip at large depth is an assumption, and both ends are shown. The
claims file calls the table's bins "about 250 um"; they are 200 um wide.''')
one('''**Result: partially reproduced: it holds in set 1 under reading (b) and fails in set 2. Mushroom''','''**Result: partially reproduced, resting on the assumption that the tip is at large depth: it holds in set 1 under
reading (b) and fails in set 2. Mushroom''')
one('''so the tip is at
large depth. In set 1 the last quarter of the shank holds 32 of the 45 selective units, more than any other;
26 of those 45 are wasp 3's.''','''which
supports it. In set 1 the last quarter of the shank holds 32 of the 45 selective units, more than any other, but because
of one animal: 25 of the 32 are wasp 3's, and without wasp 3 the last quarter has 7 and the second has 9.''')
one('''readings.** With depth 0 taken as the tip, as the claims file has it for reading (a), no bin holds in either set
(2 of 45 and 3 of 38 selective units there).''','''readings.** With depth 0 taken as the tip, as the claims file has it for reading (a), the claim holds in neither set
(2 of 45 and 3 of 38 selective units there) and would be not reproduced.''')
one('''-11.29), but |t| is outside 3.309 +/- 0.331. 24 or 25 of 33 per-cell F-tests are significant after
Benjamini-Hochberg.**''','''-11.29), but |t| is outside 3.309 +/- 0.331. 24 or 25 of 33 per-cell F-tests are significant after
Benjamini-Hochberg.** The per-stimulus readings, the headline t = -9.96 among them, are biased towards the claim: they
set single front wasp trials against silhouettes averaged over about 16 presentations, which raises the front wasp CV
relative to the silhouette CV. The per-trial readings (-5.41 and -5.54) do not have this bias and support the same outcome.''')
whole('**Result: partially reproduced, with regression splines in place of mgcv.','''
**Result: partially reproduced, the outcome recorded before the last verification; a change to reproduced is proposed.
Scramble SI is lower than front wasp and silhouette SI over the response (additive model, differences 0.39 and 0.20,
p < 1e-8, pooled and with cell as random effect), and category interacts with time (F = 8.9, p = 7e-17). After its peak
at 60 ms the scramble SI is below both others from 100 to 540 ms without a break, in the observed bin means and in the
6 df fit. Later it is below both in 4 more bins of the observed means and in none of the 6 df fit.** The number of bins after the peak in which it is
below both is 16 of 25 in the observed means, 14 of 25 with a penalised spline of mgcv's default kind, and 12 to 17
with splines of 4 to 16 degrees of freedom. The per-cell model agrees in 4 of 33 cells after Benjamini-Hochberg.

Proposed change, to be verified: **reproduced**, with regression splines in place of mgcv. The criterion asks that the
scramble SI be lower than both others with p < 0.05 and that the scramble smooth fall "below both after its first peak
bin". "Partially reproduced" was given because the smooth is not below both in every later bin, which neither the
criterion nor the paper asks ("quickly dropped lower than either the front wasps or their silhouettes, particularly
after the initial onset response"). Both parts hold in one model with a spline per category: averaged over the 27 bins
the scramble SI is lower by 0.37 and 0.18 (p < 1e-6, pooled and with cell as random intercept), and its smooth falls
below both in the first bin after its peak and stays there to 540 ms. With each cell's mean over bins as the unit it is
lower than the front wasp SI in 32 of 33 cells and than the silhouette SI in 28 (paired t -8.78 and -4.59, p < 1e-4).
''')
one('''to -2.50) and no draw has p < 0.05; none of 1000 draws gives a significantly higher face
CV, under any seed.**''','''to -2.50), so no draw has a higher face CV; none of 1000 draws gives a significantly higher face CV, under any
seed.** In 7 of the 25 draws p < 0.05 with the body CV higher, as in 29 to 32% of the 1000.''')
one('''Three of the 33 cells
(281, 343 and 394 of wasp 3) have a largest index difference above 0.1, and two (394 and 412) a face CV more
than 0.1 off the table's: these links are the doubtful ones.''','''Three of the 33 cells
(281, 343 and 394 of wasp 3) have a largest index difference above 0.1, and two (394 and 412) a face CV more
than 0.1 off the table's. The face CV was not used to link the units, so it is the better check: 281 and 343 agree with
the table within 0.01 and are probably right, while 412 has a runner-up almost as close (0.077 against 0.073). The
claims are repeated without either set near the end (cell `strict-link`).''')
one('''share a body label differ by 0.60 grey levels on average and others by 17.4 to 17.6; and the images are identical
across the three files.''','''share a body label differ by 0.60 grey levels on average and others by 17.4 to 17.6, and the images are identical
across the three files, in a sample of 3 of the 30 faces on the 10 bodies.''')
one('''significant after Benjamini-Hochberg under either window or p-value.** The P(b)''','''significant after Benjamini-Hochberg under either window or p-value.** It also rests on which cells are used: without
the two whose face CV is far from Table S2's (394 and 412) F is 2.288 under P(b), still significant (p = 9.8e-05) but
outside tolerance (cell `strict-link`). The P(b)''')
one('''16 distinct top faces, and some pairs correlate up to 0.75.**''','''16 distinct top faces, and some pairs correlate up to 0.75.** This is weak evidence for differing preferences. No
single cell's responses differ significantly among faces (lmm-face-population), no cell's face CV exceeds its label
shuffles (cell `finding-tables2-body-cv`), and with the three cells' trials shuffled over the faces, so that no cell
has a preference, the criterion is met in 87 to 90% of shuffles. Noise alone gives this result most of the time.''')
one('''draws is not shown.** One front wasp face (face_649_side_edit) has no scrambles and the scrambles of one face are
named face_659_side_edit, a face with no front wasp image.''','''draws is not shown.** With the scrambles named face_659_side_edit taken as those of face_649_side_edit, which their
colours match (above), all 30 faces are used and p >= 0.22.''')
one('''**Result: reproduced by the letter, as a claim of absence, and uninformative: 11''','''**Result: reproduced by the letter, as a claim of absence, conditional on the facial pattern space computed here, and
uninformative: 11''')
one('''with p < 0.05 in 3 of 108 tests, all with the brown
raster, P(b) and the first 3 neural PCs, but wasp 4 never does, and the claim needs both.''','''with p < 0.05 in 3 of 108 tests, all with the brown
raster, P(b) and the first 3 neural PCs (listed above), but wasp 4 never does, and the claim needs both. Without the
doubtful links wasp 3 has p < 0.05 in 4 tests (23 cells) or none (24 cells), with no R within tolerance in either.''')
whole('## The set 1 wasp cell claims under the stricter link','''
## The set 1 wasp cell claims without the doubtful links

The claims that rest on set 1 wasp cells, for the 33 cells used above and for two smaller sets: the 30 whose assigned
unit agrees with the table within 0.1 on every index, and the 31 whose face CV is within 0.1 of Table S2's, a value not
used to link them. The first rule is not strict (it passes 53.6% of set 1 units matched to the wrong session) and
probably drops two right cells (281 and 343) and keeps a doubtful one (412). The second drops 394 and 412. The Mantel
tests are in the table above. Unit 330, on which fig4a-variance-wasp-higher rests, is in every set.
''')
whole('**Result: no outcome above changes when the three doubtful links','''
**Result: among the claims repeated here, one depends on the doubtful links: lmm-face-population. Without cells 394 and
412 its F under P(b) is 2.288, outside 2.568 +/- 0.257, though still significant (p = 9.8e-05); with the 30 cells of the other
rule it is 2.488, within. The other claims repeated here, and the Mantel claims, keep their outcomes in both sets.** The counts do not:
under the rule of all indices within 0.1, fig2g has 42 selective units and 30 in the lateral protocerebrum, below
tolerance, so fig2g-localization-set1 would not be reproduced as recorded, and the set 1 part of wasp-cell-count would
fail too. Both are marked as resting on the link rule.
''')
one('| fig4d-scramble-si-declines | Partially reproduced |','| fig4d-scramble-si-declines | Partially reproduced (a change to reproduced is proposed) |')
one('| wasp-cell-count | Partially reproduced: set 1 only |','| wasp-cell-count | Partially reproduced: set 1 only (resting on the link rule) |')
one('| figs5-tip-of-shank | Partially reproduced: set 1 and not set 2 |','| figs5-tip-of-shank | Partially reproduced: set 1, because of one wasp, and not set 2 (resting on the tip being at large depth) |')
one('| lmm-face-population | Reproduced (resting on the peak window) |','| lmm-face-population | Reproduced (resting on the peak window, and on the link of two doubtful cells) |')
one('| fig5d-idiosyncratic-preferences | Reproduced |','| fig5d-idiosyncratic-preferences | Reproduced by the criterion, but weak evidence: trials shuffled over faces usually meet it |')
one('''the electrode locations are scattered along the shank and do not match the published neuropils;''','''the electrode locations are scattered along the shank and only partly match the published neuropils (38 to 93% of units);''')
one('''sets 3 and 4 have 800 ms of grey between images, not 1200 ms; two set 1 files lack a few trials; in wasp
4's file one face has no scrambles and one scramble face has no images.''','''sets 3 and 4 have 800 ms of grey between images, not 1200 ms; two set 1 files lack a few trials; in all 17
set 1 files the scrambles of one face (face_649_side_edit) are named after another (face_659_side_edit).''')
# result of the scramble names check, after its code cell
import uuid
i=[k for k,c in enumerate(C) if 'finding-scramble-names' in c['metadata'].get('tags',[])][0]
t='''**Result: the scrambles named face_659_side_edit are those of face_649_side_edit, by their colours.** In all 17 set 1
files face_649_side_edit has no scrambles, and ten scrambles, one per body, are named after face_659_side_edit, which has
no front wasp image. Their colour counts are nearest to face_649_side_edit's (distance 683, the next face 1695). The same
matching puts the right face first for 26 of the 29 sets of scrambles that carry their face's name, and second for the
other three.'''
C.insert(i+1,{"cell_type":"markdown","id":uuid.uuid5(uuid.NAMESPACE_URL,t).hex[:8],"metadata":{},"source":t})
for c in C: c['source']=c['source'].splitlines(keepends=True)
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
s=json.dumps(nb,ensure_ascii=False)
print(s.count('—'),s.count('rather'),s.lower().count('stricter'))
E
python3 $TMPDIR/text.py
python3 - <<'E'
import json,re
nb=json.load(open('entries/jernigan-2026/reproduce_jernigan_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if re.search('stricter|rather|—',s): print(i,c['cell_type'],re.findall('.*(?:stricter|rather|—).*',s))
E
python3 - <<'E'
import yaml
t=open('attempts/jernigan-2026-02.yaml').read(); d=yaml.safe_load(t)
for w in range(110,122):
    if yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==t: print('exact',w)
q=open('questions/jernigan-2026.yaml').read(); 
for w in range(90,122):
    if yaml.safe_dump(yaml.safe_load(q),sort_keys=False,width=w,allow_unicode=True)==q: print('q',w)
E
```

```
0 0 0
exact 112
q 100
```

**Agent**

Notebook text is in place. Now the README, the attempt record and the reader question, all before the single full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import json,yaml,re
P='entries/jernigan-2026/reproduce_jernigan_2026.ipynb'
nb=json.load(open(P))
for c in nb['cells']:
    s=''.join(c['source'])
    for a,b in (('The other claims repeated here, and the Mantel claims, keep their outcomes in both sets.','The other claims repeated here, and the Mantel claims on wasp cells, keep their outcomes in both sets.'),
                ('tolerance, so fig2g-localization-set1 would not be reproduced as recorded, and the set 1 part','tolerance, so the outcome of fig2g-localization-set1 would change, and the set 1 part')):
        if a in s: s=s.replace(a,b); print('ok')
    c['source']=s.splitlines(keepends=True)
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')

# README
R='entries/jernigan-2026/README.md'; r=open(R).read()
def rr(a,b):
    global r; assert r.count(a)==1,a; r=r.replace(a,b)
rr('| 77 wasp cells, 35 in set 1 | Partially reproduced (set 1 only) |','| 77 wasp cells, 35 in set 1 | Partially reproduced (set 1 only, resting on the link rule) |')
rr('| Partially reproduced (set 1, not set 2) |','| Partially reproduced (set 1, because of one wasp, and not set 2; resting on the tip being at large depth) |')
rr('| Scramble SI drops below front wasp and silhouette SI | Partially reproduced |','| Scramble SI drops below front wasp and silhouette SI | Partially reproduced (a change to reproduced is proposed, to be verified) |')
rr('| Reproduced (resting on the peak window) |','| Reproduced (resting on the peak window, and on the link of two doubtful cells) |')
rr('| Face preferences differ between cells of one wasp | Reproduced |','| Face preferences differ between cells of one wasp | Reproduced by the criterion, but weak evidence: trials shuffled over faces usually meet it |')
rr('names in every set 1 file and the images in the files of the three wasps with set 1 wasp cells.','names in every set 1 file and, in a sample of 3 of the 30 faces, the images in the files of the three wasps with set 1\nwasp cells.')
rr('scattered along the shank and disagree with the\npublished neuropils;','scattered along the shank and only partly match\nthe published neuropils (38 to 93% of units);')
rr("lack a few trials; one face's scrambles carry another face's name.","lack a few trials; in all set 1 files the scrambles of one face carry another face's name.")
rr('cannot be reproduced from the dandiset, whose body labels match its images; with those labels\nthe face over body result of Figure 5 reverses.','cannot be reproduced from the dandiset, whose body labels match its images; with those labels\nthe face over body result of Figure 5 is not found, and the direction flips (paired t = -1.85, p = 0.073).')
open(R,'w').write(r)

# questions
q=yaml.safe_load(open('questions/jernigan-2026.yaml'))
q['questions'][0]['question']+=' Reading (a) also calls the depth bins of the preprint tables "about 250 um each". Should this be 200 um?'
q['questions'][0]['why']+=(' The verifier raised it again in round 2. The tables\' bins are 200 um wide (0 to 187.5, 200 to 390, 400 to 587.5 and'
  ' 600 to 800 um, with a last one from 800 um in set 1), which cannot change the outcome, as the bins are read from the tables.')
open('questions/jernigan-2026.yaml','w').write(yaml.safe_dump(q,sort_keys=False,width=100,allow_unicode=True))

A='attempts/jernigan-2026-02.yaml'; d=yaml.safe_load(open(A)); O={o['claim']:o for o in d['outcomes']}
def n(cl,a,b):
    s=O[cl]['notes']; assert s.count(a)==1,(cl,a); O[cl]['notes']=s.replace(a,b)
def add(cl,t): O[cl]['notes']+=' '+t
n('data-s1-unit-link','with the stricter rule of all indices within 0.1, 754','with the variant rule of all indices within 0.1, 754')
n('data-s1-unit-link',"when matched to another session's units.","when matched to another session's units, and the variant rule is not strict either (53.6% and 41.8%).")
n('figs4-body-context-population','This is a variant, as','This is a variant, one of six other populations tried after the first result was seen, as')
n('wasp-cell-count','(30 under the variant link)','(30 under the variant link, outside)')
n('wasp-cell-count','and the two table wasp cells not found (05May2022_237, 14Mar2022_403) did not link.','and of the two table wasp cells not found, 05May2022_237 links but has a front wasp SI of 0.3085 here (0.3314 in the table), below 0.33, and 14Mar2022_403 does not link (0.2929 against 0.4457).')
D=O['wasp-cell-count']['deviations']
D.append("Assumed: the link rule (front wasp SI within 0.05 after the assignment), as for fig2g-localization-set1. It is the criterion's own tolerance for the link. Under the rule of all indices within 0.1 the set 1 count is 30, below 31.5, and no part of the claim would hold.")
n('figs5-tip-of-shank','25 of them from wasp 3.','25 of them from wasp 3. It holds because of that wasp: without it the last quarter has 7 and the second quarter 9.')
n('figs5-tip-of-shank','neither set holds (2 of 45 and 3 of 38).','neither set holds (2 of 45 and 3 of 38), and the claim would be not reproduced.')
D=O['figs5-tip-of-shank']['deviations']; i=[k for k,x in enumerate(D) if x.startswith("The criterion reads the table's depth 0")][0]
D[i]="Assumed: the shank tip is at large depth. The criterion reads the table's depth 0 as the tip for reading (a). The other end is taken here, from \"Electrode shanks were inserted through the mushroom bodies\" (STAR Methods) and the small depths of the mushroom body units; both ends are shown."
O['figs5-tip-of-shank']['assumed']=True
add('fig4b-cv-wasp-vs-silhouette','The per-stimulus readings, -9.960 among them, are biased towards the claim, as they set single front wasp trials against silhouettes averaged over about 16 presentations; the per-trial readings (-5.410 and -5.541) support the same outcome.')
n('fig4d-scramble-si-declines','from 100 ms to about 540 ms, in the observed bin means and in the 6 df fit, but not throughout: it is below both in','from 100 to 540 ms without a break, in the observed bin means and in the 6 df fit, but not in every later bin: it is below both in')
add('fig4d-scramble-si-declines','In the model with a spline per category, averaged over the 27 bins, scramble SI is lower than front wasp SI by 0.369 and than silhouette SI by 0.181 (p < 1e-6), and by 0.373 and 0.179 with cell as random intercept. "Partially reproduced" rests on asking for "below both" in every later bin, which the criterion does not ask; see the proposed change.')
O['fig4d-scramble-si-declines']['proposed']={'outcome':'reproduced','reason':'The criterion asks that the scramble SI be lower than both other categories with p < 0.05 and that the scramble smooth fall "below both after its first peak bin". Both hold: p < 1e-6 against each, in the additive model and in the model with a spline per category, pooled and with cell as random intercept, and the smooth falls below both in the first bin after its 60 ms peak and stays there to 540 ms. The recorded outcome asked for "below both" in every later bin, which neither the criterion nor the paper says ("quickly dropped lower than either the front wasps or their silhouettes, particularly after the initial onset response"). Raised by the round-2 verifier; the analysis is in cell claim:fig4d-scramble-si-declines.'}
add('fig5c-face-variation-exceeds-body','The images were compared for a sample of 3 of the 30 faces on the 10 bodies.')
n('face-cv-subsampled','(t -1.37 to -2.50 under the claim\'s seed, max p = 0.18)','(t -1.37 to -2.50 under the claim\'s seed, p 0.018 to 0.18; two of the five have p < 0.05 with the body CV higher)')
add('lmm-face-population','The population part also rests on which cells are used: without cells 394 and 412 of wasp 3, whose face CVs are more than 0.1 off Table S2\'s, F under P(b) is 2.288, still significant (p = 9.8e-05) but outside tolerance; with the 30 cells of the variant link rule it is 2.488, within.')
O['lmm-face-population']['deviations'].append("Assumed: the link rule (front wasp SI within 0.05 after the assignment), which keeps cells 394 and 412 of wasp 3. Without them F is outside tolerance under both windows (cell strict-link).")
add('fig5d-idiosyncratic-preferences','This is weak evidence: no single cell differs significantly among faces, no cell\'s face CV exceeds its label shuffles, and with the three cells\' trials shuffled over the faces the criterion is still met in 89.7% (P(b)) and 90.4% (P(c)) of 1000 shuffles (87.1 to 90.4% over the five seeds).')
n('figs9-mantel-single-wasps','and wasp 4 has p < 0.05 in none.','and wasp 4 has p < 0.05 in none. Without the doubtful links wasp 3 has p < 0.05 in 4 tests (23 cells) or none (24 cells), with no R within tolerance.')
n('scramble-mantel-null','In these files the front wasp face face_649_side_edit has no scrambles and the scrambles of face_659_side_edit have no front wasp images; that face is left out.','In all 17 set 1 files face_649_side_edit has no scrambles and the scrambles named face_659_side_edit have no front wasp images; that face is left out. Their colour counts match face_649_side_edit (cell finding-scramble-names), and with them taken as its scrambles, over all 30 faces, p >= 0.22 under every reading.')
n('mb-mantel-null','By the letter, as a claim of absence:','By the letter, as a claim of absence, and conditional on the facial pattern space computed here:')
F=d['findings']; assert len(F)==15
F[4]['notebook']=F[5]['notebook']=F[7]['notebook']='reproduce_jernigan_2026.ipynb'
F[4]['output']='finding-set2-categories'; F[5]['output']='finding-onset-spacing'; F[7]['output']='finding-missing-trials'
F[6]['output']='finding-scramble-names'
F[6]['statement']="In all 17 set 1 files the front wasp face face_649_side_edit has no scramble images, and ten scrambles, one per body, are named after a face, face_659_side_edit, that has no front wasp images. They are the scrambles of face_649_side_edit under another name, by their colours: compared in wasp 4's file on three bodies, their colour counts are nearest to that face's (distance 683, the next face 1695), and the same matching puts the right face first for 26 of the 29 sets of scrambles that carry their face's name and second for the other three."
s=F[8]['statement']; a='With the dandiset\'s labels the face over body result of Figure 5 reverses.'; assert a in s
F[8]['statement']=s.replace(a,"With the dandiset's labels the face over body result of Figure 5 is not found, and the direction flips (face above body in 13 of 33 cells, paired t = -1.852, p = 0.073).")
s=F[13]['statement']; a='match all three F and the 55 units the residual degrees of freedom imply.'; assert a in s
F[13]['statement']=s.replace(a,'match all three F and are near the 55 units the residual degrees of freedom imply. This population was one of six others tried after the first result.')
# text of the round-1 responses that said too much
R1={x['claim']:x for x in d['verifications'][0]['results']}
R1['wasp-cell-count']['response']="No change of outcome. Claims on set 1 wasp cells are repeated for the 30 cells of the variant link. The set 1 counts of this claim and of fig2g fall below tolerance under it (corrected in round 2, as this first said that no outcome changes)."
R1['mb-mantel-null']['response']=R1['mb-mantel-null']['response'].replace('and the result is worded as conditional on the space.','and the summary says that it is conditional on the space (the result itself since round 2).')
R1['si-positive-units-face-variation']['response']=R1['si-positive-units-face-variation']['response'].replace('stricter link','variant link')
yaml.safe_dump(d,open(A,'w'),sort_keys=False,width=112,allow_unicode=True)
E
python3 $TMPDIR/rec.py; grep -n "stricter" attempts/jernigan-2026-02.yaml entries/jernigan-2026/*; date -u
( time python tools/entry.py all entries/jernigan-2026 ) > $TMPDIR/run.txt 2>&1; tail -25 $TMPDIR/run.txt; date -u
```

```
ok
ok
grep: entries/jernigan-2026/__pycache__: Is a directory
Mon Dec 28 23:55:41 UTC 2026
Installed kernelspec registry-jernigan-2026 in executed/jernigan-2026/.venv/share/jupyter/kernels/registry-jernigan-2026
0 error(s)
pass  reproduce_jernigan_2026.ipynb  (530 s)

real	9m5.216s
user	8m16.803s
sys	0m11.365s
Tue Dec 29 00:04:46 UTC 2026
```

**Agent**

The run passed (530 s). Now I'll check the new outputs against the text and compare the unchanged cells with the previous run.

**Agent calls Bash**

```bash
rm -r entries/jernigan-2026/__pycache__
python3 $TMPDIR/dump.py executed/jernigan-2026/reproduce_jernigan_2026.ipynb 0 300 > $TMPDIR/new.txt
diff <(grep -v "^#####" $TMPDIR/nb.txt) <(grep -v "^#####" $TMPDIR/new.txt) > $TMPDIR/d.txt; grep "^<" $TMPDIR/d.txt | grep -v "^< *#" | cut -c1-260 | head -150; echo =====; grep -n "criterion met\|lmm F\|lmm single\|nearest face\|control: the named\|p < 0.05 with body\|cells as the unit\|against front_\|without a break\|notebook time\|05May2022_237:\|14Mar2022_403:\|smooths:" $TMPDIR/new.txt | cut -c1-420
grep -n "README\|def entry_hash" -A12 tools/entry.py | grep -n "README\|suffix\|glob" | head
```

```
< loaded 20 sessions in 79 s, peak memory 1.50 GB
< selective, with true onsets and with onsets shifted by 0.9 s (half an inter-onset interval, which puts
< the window in the grey period).
< set 1 wasp cells are repeated under the stricter rule near the end (cell `strict-link`). To show how much the
< when matched to another session's units. The evidence for the link is the closeness over all indices (median
< within tolerance, near the 55 units implied. The Results say "an SI score greater than 0.2 to front wasp
< Sets 3 and 4 cannot be counted.
< **Result: partially reproduced. 33 set 1 wasp cells, within 35 +/- 3.5 (30 under the variant link); all 33
< carry the table's Wasp_cell label, and the two table wasp cells not found did not link. Set 2 has 38
< central brain, medulla and medial units. Both ends are shown.
< 
< **Result: partially reproduced: it holds in set 1 under reading (b) and fails in set 2. Mushroom body units lie at
< the small depths (median 150 um in the central tract, against 600 um for the central brain), so the tip is at
< large depth. In set 1 the last quarter of the shank holds 32 of the 45 selective units, more than any other;
< 26 of those 45 are wasp 3's. In the table's bins (a) the last bin (800 um and beyond, which few sites reach)
< readings.** With depth 0 taken as the tip, as the claims file has it for reading (a), no bin holds in either set
< (2 of 45 and 3 of 38 selective units there). The orientation is asked as a question for a reader.
< set 1 wasp cells:
< --- out
<  33 ; P(c) window start (ms) range 0 to 140
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/def entry_hash/,/^def /p' tools/entry.py; grep -n "scramble-mantel-null'\|named face_659_side_edit taken" -A9 $TMPDIR/new.txt | tail -12; sed -n '/tests with p < 0.05/,/+5p/p' $TMPDIR/new.txt | head -6; grep -n "wasp 3, \|scrambles, 3" $TMPDIR/new.txt | cut -c1-200
```

```
def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
2689-5  peak_c   c     33     30 -0.025  0.59411
--
2696:draws is not shown.** With the scrambles named face_659_side_edit taken as those of face_649_side_edit, which their
2697-colours match (above), all 30 faces are used and p >= 0.22.
2698-
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec2.py <<'E'
import yaml
R='entries/jernigan-2026/README.md'; r=open(R).read(); a='It takes about six minutes'; assert a in r
open(R,'w').write(r.replace(a,'It takes about nine minutes'))
A='attempts/jernigan-2026-02.yaml'; d=yaml.safe_load(open(A)); assert len(d['verifications'])==1
GEN='Among the 44 of the 45 outcomes agreed with; no separate reason given.'
MA='The assumption is stated and reasonable. The segmentation figure (cell 102) shows aligned faces and clean colour classes. The face space (B3) is resolved, with the cited method, six spaces and 108 tests per population.'
NC='No change of outcome.'
T={
'data-s1-unit-link':('Agrees with the outcome changed since round 1. The "stricter" link is not strict. In set 1, 53.6% of units matched to the wrong session pass it, against 50.2% for the rule used (cell 13). Cell 14 and the record omit this.',NC+' The result and the notes now give both shares, and the rule is called the variant rule.'),
'figs4-body-context-population':('Among the 44 outcomes agreed with. The silhouette population was one of six alternatives tried after the fact. The result cell and notes should say so. The 53 units are near the 55 units, not equal. The claim follows the Methods\' "for one wasp cell", while the files hold head-only faces in four recordings (cell 37); the record reports this.',NC+' The result, the notes and the finding now say that the population was one of six tried after the first result, and that 53 is near 55. The four recordings are not asked of a reader, as the claims file follows the paper there and the files differ from it.'),
'fig2g-localization-set1':('Among the 44 outcomes agreed with. The assumption is stated and reasonable. The fig2g counts fall below tolerance under the other link, which would change that outcome.',NC+' The section on doubtful links now says that this outcome would change under the variant rule.'),
'wasp-cell-count':('Among the 44 outcomes agreed with. The assumption is not stated. No deviation says what is assumed. It is the link rule: 33 cells pass, but 30 under the variant link fall below 31.5. That the two missing table cells "did not link" is not shown; 05May2022_237 could have linked and fallen just below 0.33.',NC+' The assumption is stated in a deviation and in the notebook. The two cells are printed: 05May2022_237 links and has SI 0.3085, and 14Mar2022_403 does not link. The round-1 response, which said that no outcome changes under the other link, is corrected.'),
'figs5-tip-of-shank':('Agrees with the outcome changed since round 1. It should be marked as assumed. With depth 0 as the tip, as the claims file reads it, neither set holds and the outcome would be not reproduced. The assumption itself is reasonable: cells 18 and 46 put the mushroom bodies at small depth. Set 1 holds because of one animal: wasp 3 gives 25 of the 32 units in the last quarter, and without it that quarter has 7 units and the second quarter has 9. The claims file calls the bins "about 250 um", while cell 46 shows 200 um.',NC+' Marked as assumed, with the assumption stated. The counts without wasp 3 are printed (7 and 9) and the result says that set 1 holds because of that wasp. The width of the bins is added to the question for a reader.'),
'fig4b-cv-wasp-vs-silhouette':('Among the 44 outcomes agreed with. The per-stimulus readings are biased. They compare single wasp trials with silhouettes averaged over about 16 presentations, which inflates the wasp CV. The headline t of -9.96 is one of these. The per-trial readings (-5.41 and -5.54) still support the outcome.',NC+' The result and the notes now say this.'),
'fig5c-face-variation-exceeds-body':('Among the 44 outcomes agreed with. The body CV point (B4) is resolved as far as the files allow. "The images are identical across the three files" is overstated, as cell 90 compares 3 of the 30 faces. "The face over body result of Figure 5 reverses" is not supported: the direction flips, but t = -1.852 and p = 0.073.',NC+' The notebook, the README and the notes say that the images are a sample, and the README and the Table S2 finding that the result is not found and the direction flips.'),
'fig5b-ftest-face-vs-body':('Among the 44 outcomes agreed with. The F-test bias (B5) is resolved, with a shuffle control and a finding.',NC),
'face-cv-subsampled':('Among the 44 outcomes agreed with. "No draw has p < 0.05" is wrong. Only the largest p per seed is printed, and draws with |t| above about 2.04 are significant, with body CV higher. The outcome is unaffected.',NC+' The p of every draw is printed, and the result says that 7 of the 25 draws have p < 0.05 with the body CV higher.'),
'lmm-face-population':('Among the 44 outcomes agreed with. The assumption is stated and reasonable. The convergence point (B10) is resolved. Cell 118 does not repeat the per-cell mixed models. The strict link may drop the wrong cells: it removes 281 and 343, whose face CVs match Table S2 within 0.01, and keeps 412, whose face CV is off by 0.17.',NC+' The per-cell models are repeated, and a second set of cells leaves out 394 and 412, whose face CVs are off. In that set the population F under P(b) is 2.288, outside tolerance though still significant. The notes, the result and a deviation now say that the outcome rests on the link of these cells.'),
'fig5d-idiosyncratic-preferences':('Among the 44 outcomes agreed with. It is weak evidence. No single cell discriminates faces (cell 93), and no cell\'s face CV exceeds its shuffles (cell 90). Noise alone could give different top faces and low correlations. The result should say this.',NC+' The result and the notes say this. A control is added: with the trials shuffled over the faces the criterion is met in 87 to 90% of shuffles.'),
'fig5e-neural-face-dimensionality':(MA,NC),
'fig5f-mantel-neural-face':(MA,NC+' The tests are repeated for the 31 cells without 394 and 412 too.'),
'figs9-mantel-single-wasps':(MA+' That the 3 significant wasp 3 tests are all with the brown raster, P(b) and the first 3 neural PCs is not shown: cell 115 prints only the one with the smallest p.',NC+' The three tests are printed, and are as stated.'),
'scramble-mantel-null':('Agrees with the outcome changed since round 1. '+MA+' The mistyped scrambles are shown for at least one file only, as cell 108 pools the cells, and "the files do not settle it" was not tested; comparing colour counts with face_649 might settle it.',NC+' The names are printed for each set 1 file (the same in all 17), and the colour counts match the scrambles to face_649_side_edit. The tests are repeated with them, over all 30 faces, and the absence holds. The finding is rewritten.'),
'mb-mantel-null':(MA+' Cell 111 does not say that the result is conditional on the space; only the Summary and README do.',NC+' The result now says so.'),
'lp-relaxed-cutoff-mantel':(MA,NC),
'figs6b-scramble-lateral':('Agrees with the outcome changed since round 1. The assumption is stated and reasonable.',NC),
'figs3a-silhouette-selective-broad':('Agrees with the outcome changed since round 1.',NC),
'fig3e-scramble-si-correlation':('Among the 44 outcomes agreed with. The set 2 correlation (B9) is resolved.',NC),
}
for c in ('figs10-top-faces-across-bodies','set3-pigment-proportion-null'):
    T[c]=('The 15 blocks stand. The more direct reason is that set 3 wasp cells cannot be identified.',NC+' The notes give this as the first reason.')
res=[]
for o in d['outcomes']:
    c=o['claim']
    if c=='fig4d-scramble-si-declines':
        res.append({'claim':c,'agrees':False,'outcome':'reproduced','reason':'I would now say reproduced, which changes my round-1 view. The criterion asks for two things: scramble SI lower than both others with p < 0.05, and the scramble smooth "falls below both after its first peak bin". Cell 75 shows both. The p-values are below 1e-8. In the observed means and the 6 df fit, scramble is below both in every bin from 100 to 540 ms. The notebook grades on "below both throughout", which neither the criterion nor the paper says. "But not later" is also wrong, as in the observed means 4 of the 16 bins are later.',
          'response':'The author agrees. As no outcome may change in this round, partially reproduced is kept and the change to reproduced is written under `proposed`, for a third round. The notebook now shows both parts of the criterion in one model with a spline per category, pooled and with cell as random intercept, and with cells as the unit, and the sentence on later bins is corrected.'}); continue
    if o['outcome']=='blocked': rs,rp=T.get(c,('The 15 blocks stand.',NC))
    else: rs,rp=T.get(c,(GEN,NC))
    res.append({'claim':c,'agrees':True,'outcome':o['outcome'],'reason':rs,'response':rp})
assert not set(T)-{o['claim'] for o in d['outcomes']}
d['verifications'].append({'date':'2026-12-28','kind':'agent','by':d['verifications'][0]['by'],
 'reviewed':"Round 2. The full executed notebook with the author's conclusions, the README and the attempt record, with the paper's text and the preprint tables. The verifier worked from the printed outputs and figures, did not re-run the notebook and opened no NWB data; the questions file was not supplied to it. Cell numbers in its reasons are those of the notebook it read. No finding is rated critical, so none was reviewed as one; it would raise none to critical, and says of the electrode locations, the renumbered unit ids and wasp 19's onsets that major is right.",
 'results':res})
yaml.safe_dump(d,open(A,'w'),sort_keys=False,width=112,allow_unicode=True)
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']),len(res),[o['claim'] for o in d['outcomes'] if o.get('proposed')])
t=open(A).read()+open(R).read()+open('questions/jernigan-2026.yaml').read(); print(t.count('—'),t.count('rather'))
E
python3 $TMPDIR/rec2.py; head -5 transcripts/jernigan-2026/verifier-2.md | grep -o "202[67]-[0-9-]*"; 
grep -n "wasp-cell-count\|figs10" transcripts/jernigan-2026/verifier-2-report.md | head -3
python tools/entry.py check entries/jernigan-2026 && ( time python tools/entry.py all entries/jernigan-2026 ) > $TMPDIR/run.txt 2>&1; tail -8 $TMPDIR/run.txt; date -u
```

```
Counter({'blocked': 15, 'reproduced': 11, 'partially_reproduced': 10, 'not_reproduced': 9}) 45 ['fig4d-scramble-si-declines']
0 0
21:| wasp-cell-count | yes | **Not stated.** No deviation says what is assumed. It is the link rule: 33 cells pass, but 30 under the variant link fall below 31.5. |
34:- **Cell 119:** "no outcome above changes", and the record's wasp-cell-count response, "none changes outcome". These go too far for the same reason. The next sentence of cell 119 also says the fig2g counts fall below tolerance, which would change that outcome.
40:- **Cell 44 and the wasp-cell-count notes:** the two missing table cells "did not link". Cell 43 prints only that they are absent. The table SI of 05May2022_237 is 0.3314, so it could have linked and fallen just below 0.33.
0 error(s)
Installed kernelspec registry-jernigan-2026 in executed/jernigan-2026/.venv/share/jupyter/kernels/registry-jernigan-2026
0 error(s)
pass  reproduce_jernigan_2026.ipynb  (708 s)

real	12m1.256s
user	8m13.527s
sys	0m10.814s
Tue Dec 29 00:17:40 UTC 2026
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/jernigan-2026/reproduce_jernigan_2026.ipynb 0 300 > $TMPDIR/new2.txt; diff $TMPDIR/new.txt $TMPDIR/new2.txt | grep "^[<>]" | grep -v "^[<>] *$\|--- out" | cut -c1-160
rm -rf entries/jernigan-2026/__pycache__; ls entries/jernigan-2026
grep -n "disagree with the\|do not match\|reverses\|did not link\|stricter" attempts/jernigan-2026-02.yaml entries/jernigan-2026/README.md entries/jernigan-2026/*.ipynb | cut -c1-200
python tools/entry.py check entries/jernigan-2026; cat executed/jernigan-2026/result.json; python3 -c "
import json;print(sum(bool(c.get('outputs')) for c in json.load(open('entries/jernigan-2026/reproduce_jernigan_2026.ipynb'))['cells']))"
```

```
< loaded 20 sessions in 76 s, peak memory 1.44 GB
> loaded 20 sessions in 326 s, peak memory 1.46 GB
< /tmp/claude-1001/ipykernel_83/593559752.py:2: RuntimeWarning: invalid value encountered in scalar divide
> /tmp/claude-1001/ipykernel_35/593559752.py:2: RuntimeWarning: invalid value encountered in scalar divide
< /tmp/claude-1001/ipykernel_83/593559752.py:2: RuntimeWarning: invalid value encountered in scalar divide
> /tmp/claude-1001/ipykernel_35/593559752.py:2: RuntimeWarning: invalid value encountered in scalar divide
< /tmp/claude-1001/ipykernel_83/593559752.py:2: RuntimeWarning: invalid value encountered in scalar divide
> /tmp/claude-1001/ipykernel_35/593559752.py:2: RuntimeWarning: invalid value encountered in scalar divide
< notebook time 522 s; peak memory 8.11 GB
> notebook time 700 s; peak memory 8.13 GB
README.md
entry.yaml
reproduce_jernigan_2026.ipynb
requirements.in
requirements.lock.txt
wasp.py
attempts/jernigan-2026-02.yaml:1152:    reason: Agrees with the outcome changed since round 1. The "stricter" link is not strict. In set 1, 53.6% of units
attempts/jernigan-2026-02.yaml:1214:      "did not link" is not shown; 05May2022_237 could have linked and fallen just below 0.33.'
attempts/jernigan-2026-02.yaml:1323:      over body result of Figure 5 reverses" is not supported: the direction flips, but t = -1.852 and p = 0.073.'
0 error(s)
[... 13 more lines not kept]
```

**Agent**

The round-2 revision of `jernigan-2026-02` is finished. The entry re-ran cleanly from a fresh environment, and its checks report 0 errors. Two consecutive full runs gave the same numbers. Nothing is committed.

## Outcomes
No outcome changed: 11 reproduced, 10 partially reproduced, 9 not reproduced and 15 blocked.

**One change is proposed for round 3: `fig4d-scramble-si-declines`, from partially reproduced to reproduced.** I agree with the verifier that I had asked for "below both" in every later bin, which neither the criterion nor the paper does. Both parts of the criterion hold:
- **Lower selectivity:** the scramble index is below both others (p < 1e-6), with cells pooled and with cell as a random effect.
- **Curve:** the scramble curve falls below both in the first bin after its peak and stays there to 540 ms.

## Added
- **`lmm-face-population` depends on two doubtful cells (new).** Without cells 394 and 412, F is 2.288. That is just outside tolerance, though still significant (p = 9.8e-05). The outcome stands under the recorded link rule, and the notes now say so.
- **`fig5d` is weak evidence.** With trials shuffled so that no cell has a face preference, the criterion is still met 87 to 90% of the time.
- **Mistyped scrambles are settled.** The scrambles named `face_659_side_edit` match `face_649_side_edit` by colour, in all 17 set 1 files by name and in one file by image. Using them does not change the Mantel result.
- **`figs5` holds in set 1 because of one wasp.** Without wasp 3, the last quarter of the shank has 7 selective units and the second has 9.
- **Other outputs:**
  - the p-value of every subsampling draw
  - the three significant wasp 3 Mantel tests
  - what happened to the two missing wasp cells
  - cells showing three minor data findings
  - the remaining wasp cell claims repeated without the doubtful links

## Corrected
- Every sentence the verifier listed as wrong, unsupported or overstated is fixed.
- `figs5-tip-of-shank` is now marked as resting on an assumption, and `wasp-cell-count` now states its own.
- Two of my round-1 responses said too much and are corrected.
- The width of the depth bins (200 µm, not "about 250") is added to the existing question for a reader.

## Not done
- **`figs4` recordings:** I did not ask a reader about "one wasp cell" against the four recordings in the files. The claims file follows the paper there; it is the files that differ.
- **Image comparison:** it still covers 3 of the 30 faces, and the text now calls it a sample.
- **Critical findings:** none is rated critical, so the round has no review of findings to record.
- **Runtime:** the last run took 12 minutes because the download was slow; the one before took 9, which is what the README says.

## End of run

37 turns, 38 minutes, $3.60 at API prices, result: success.
