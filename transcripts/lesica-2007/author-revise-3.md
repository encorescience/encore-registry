# lesica-2007 · author-revise-3 · run 50874991699

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/lesica-2007/verifier-3-report.md; ls entries/lesica-2007 entries/lesica-2007/*; grep -n "step 6\|^## \|^### " docs/protocol.md | head -80
```

```
Mon Dec 21 19:04:29 UTC 2026
**Round 3 verifier report: lesica-2007-01 (doi:10.1016/j.neuron.2007.07.013, DANDI:002028 version 0.261102.1631)**

The claims file has 38 claims, and the attempt record gives 38 outcomes. The attempt record proposes four changes of outcome, each under `proposed`. I reviewed only these four. Cell indices refer to the re-executed notebook, which ran in 50.3 min (cell 110).

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig3b-spatial-width-correlations | not reproduced | Yes | — | Under the main penalty the criterion is met as written: 0.694 to 0.563 deg, −18.9% (P1 a) or −20.5% (P1 b), p = 3.9e-07, n = 31 (cell 29/31). But the result depends on the penalty. With 1000× variance it is −5.08%, p = 0.114 (cell 107). The paper's selection rule hardly tells the two penalties apart: held-out r is 0.420, 0.434 and 0.437 at 1000×, 3000× and 10000×, on 8 cases from 4 units (cell 9). The penalty was chosen by that rule, not to reach the result, but the evidence does not favour it over 1000×. The record's figures match the outputs. Caveats: the estimator-bias argument rests on my own synthetic check, which is not in the notebook, and the record says so. Under the 1000× variant the RFs are noisier (only 29 cells pass inclusion), but the drop is in the mean, not just a loss of significance. Keep `assumed: true`. |
| fig3c-surround-correlations | not reproduced | Yes | — | Under the main penalty, only P1 (b) with peak reading (a) falls within 30.6–37.4%, at 37.18%. The others are 38.66%, 44.2% and 43.08% (cell 35); p = 2.7e-10. With 1000× variance the effect is gone under both peak readings: (a) −2.65%, p = 0.67; (b) −12.1%, p = 0.068 (cell 107). The record cites only reading (a); reading (b) also fails, which supports the proposal. The rest of the reasoning is the same as for fig3b. Keep `assumed: true`. |
| fig3d-temporal-width-contrast | not reproduced | Yes | — | The criterion's partial outcome needs
[... 40 more lines not kept]
```

**Agent**

All four agreed. Let me read the protocol step 6 and the record.

**Agent calls Bash**

```bash
sed -n 463,575p docs/protocol.md; sed -n 705,760p docs/protocol.md; cat entries/lesica-2007/entry.yaml | head -50; grep -n "proposed\|verifications\|round:" -n entries/lesica-2007/entry.yaml | head -40
```

```
### 5. Record the attempt

Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
  `reuses`). Use as many of the paper's datasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
  - `reproduced`: the result matches the claim.
  - `partially_reproduced`: the effect is present but weaker, or holds only in
    part.
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts/lesica-2007*; f=attempts/lesica-2007-01.yaml; wc -l $f; grep -n "proposed\|^verifications\|  - round\|round:" $f | head -40
```

```
attempts/lesica-2007-01.yaml
1613 attempts/lesica-2007-01.yaml
201:  proposed:
262:  proposed:
298:  proposed:
354:  proposed:
1072:verifications:
1368:    response: The verified outcome is kept, and a change to not reproduced is proposed under `proposed`, resting on the
1371:      on the verifier's own check. The notebook's conclusion now says the change is proposed.
1382:    response: The verified outcome is kept, and a change to not reproduced is proposed under `proposed`, as for fig3b-spatial-width-correlations.
1388:    response: The verified outcome is kept, and a change to not reproduced is proposed under `proposed`. The 128 Hz RFs
1406:      both from the same RF. The verified outcome is kept, and a change to reproduced (assumed) is proposed under `proposed`.
```

**Agent calls Bash**

```bash
f=attempts/lesica-2007-01.yaml; sed -n 170,380p $f
```

```
Natural Scene Movie and White Noise Stimuli, par. 1). The literal penalty predicts worst (mean r 0.170 against
    0.437) and gives RFs at the noise level, so that no cell passes the inclusion rule; it is run as a variant with
    1000 x variance. Making the penalty relative to the variance is an assumption. The 128 Hz RFs use the same penalty
    per second of data.
  - Cells are the 111 that pass the paper's inclusion rule at both contrasts here, where the paper has 68; the paper's
    cells cannot be identified.
- claim: fig3b-spatial-width-correlations
  outcome: reproduced
  notebook: reproduce_lesica_2007.ipynb
  output: claim:fig3b-spatial-width-correlations
  measured: 18.9
  notes: '31 cells: LC NS 0.694, LC WN 0.563 deg; decrease 18.9% (P1 a) and 20.5% (P1 b), within 18 to 22%; paired
    t p = 3.9e-07, WN narrower. With the variant penalty 1000 x variance the decrease is 5.1% (P1 a), p = 0.11,
    so the outcome rests on the chosen penalty, which pulls the movie RFs towards the spike-triggered average (verifier,
    problem 1).'
  deviations:
  - Spatial width, surround/center ratio and the NLs come from RFs with 12 lags of one stimulus frame (16.7 ms).
    Temporal width, latency and biphasic ratio come from RFs at the paper's resolution, 128 Hz bins and 24 lags
    of 8 ms (Estimation of Receptive Fields, par. 4), but estimated in a 15 x 15 window centred on the maximal point
    of the HC movie RF in place of 21 x 21, to fit the time limit (an assumption); the frame-rate values are shown
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
f=attempts/lesica-2007-01.yaml; sed -n 1072,1110p $f; echo ...; sed -n 1300,1613p $f
```

```
verifications:
- date: '2026-11-19'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: 'Round 1: the executed notebook with the conclusion cells and the summary removed, the helper module
    and the claims file, with the paper''s full text. The verifier read the archive''s asset list through the DANDI
    API and tested the helpers (_xtx, _half_width, fit_rectifier, sparseness, reliability, the ridge solve and estimate_rf)
    on synthetic inputs. Its report is transcripts/lesica-2007/verifier-1-report.md. Problems 6 to 9 do not affect
    a conclusion; the pct_change docstring (problem 7) was corrected, and problems 6, 8 and 9 needed no change.'
  results:
  - claim: sample-composition
    agrees: true
    outcome: not_reproduced
    reason: 111 cells pass under reading (a) and 133 under (b), against 68 +- 6.8. The 90 s set has 58/73 cells
      against 26 +- 2.6. Only the WN/12 s count matches (31/34 against 31 +- 3.1). ON/OFF split is 55/56 against
      44/24 (cell 16).
    response: 'No change of outcome. The paper''s own penalty (1000 in gray levels) and 1000 x variance are now
      run in the same pass: 0 and 29 cells pass at both contrasts, against 111 under the chosen penalty, so the
      count depends on the penalty and the paper''s literal value gives RFs at the noise level. Units whose RFs
      change sign are counted (13 of the 111). A per-file inventory of the recordings used was added (problem 1,
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
f=attempts/lesica-2007-01.yaml; sed -n 1,30p $f; grep -n "^[a-z_]*:" $f; grep -n -i "propos" entries/lesica-2007/README.md; python - <<'E'
import json
nb=json.load(open('entries/lesica-2007/reproduce_lesica_2007.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'propos' in s.lower() or (c['cell_type']=='markdown' and 'ummary' in s[:200]):
        print('=====',i,c['cell_type']); print(s)
E
```

```
schema_version: 3
id: lesica-2007-01
datasets:
- archive: dandi
  id: 002028
  version: 0.261102.1631
  doi: 10.48324/dandi.002028/0.261102.1631
  relation: primary
paper: doi:10.1016/j.neuron.2007.07.013
date: '2026-11-19'
entry: lesica-2007
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-16
  runner:
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/lesica-2007/README.md; grep -n "outcome\|reproduced" entries/lesica-2007/lesica.py | head; python - <<'E'
import json
nb=json.load(open('entries/lesica-2007/reproduce_lesica_2007.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='code' and ('reproduced' in s ): print(i, s[:300])
E
```

```
# Lesica, Jin, Weng, Yeh, Butts, Stanley & Alonso (2007) from dandiset 002028

Tests the findings of [Lesica et al. (2007)](https://doi.org/10.1016/j.neuron.2007.07.013) on
[DANDI:002028](https://dandiarchive.org/dandiset/002028/0.261102.1631), which holds cat LGN units
recorded during natural movies and binary white noise at two contrasts, with the stimulus frames. The
paper's data are the Expt1 and Expt2 recordings.

Of 38 claims, 16 are reproduced, 7 partially reproduced and 15 not reproduced; none is blocked.
After the second verification, changes of outcome are proposed for four claims and wait for a third
round. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/lesica-2007-01.yaml`](../../attempts/lesica-2007-01.yaml).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

- `reproduce_lesica_2007.ipynb`: the analysis. It took 47 minutes in the verified run, most of it estimating
  receptive fields for 143 units in four parallel processes (at the frame rate under three ridge
  penalties, and at 128 Hz for the temporal properties). On the slower machine of the second
  revision its main pass ran past the 3600 s cell limit.
- `lesica.py`: loading the files and the stimulus library, receptive field and nonlinearity
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd attempts && python - <<'E'
import re
p='lesica-2007-01.yaml'
s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1, old[:80]
    s=s.replace(old,new)
# fig3b
rep("""- claim: fig3b-spatial-width-correlations
  outcome: reproduced
""","""- claim: fig3b-spatial-width-correlations
  outcome: not_reproduced
""")
rep("""  notes: '31 cells: LC NS 0.694, LC WN 0.563 deg; decrease 18.9% (P1 a) and 20.5% (P1 b), within 18 to 22%; paired
    t p = 3.9e-07, WN narrower. With the variant penalty 1000 x variance the decrease is 5.1% (P1 a), p = 0.11,
    so the outcome rests on the chosen penalty, which pulls the movie RFs towards the spike-triggered average (verifier,
    problem 1).'
""","""  notes: '31 cells: LC NS 0.694, LC WN 0.563 deg; decrease 18.9% (P1 a) and 20.5% (P1 b), within 18 to 22%; paired
    t p = 3.9e-07, WN narrower. With the variant penalty 1000 x variance the decrease is 5.1% (P1 a), p = 0.11,
    outside the tolerance and not significant. The paper''s rule for choosing the penalty barely separates the two
    (mean held-out r 0.420 at 1000 x and 0.437 at 10000 x, on 8 cases from 4 units), and the verifier''s synthetic
    check (not run in the notebook) gives a narrower noise-driven centre from the same true RF under the main penalty.
    The criterion is met only under the main penalty, which the evidence does not favour, so the outcome is not
    reproduced; it was proposed after round 2 and agreed in round 3.'
""")
rep("""  assumed: true
  proposed:
    outcome: not_reproduced
    reason: The assumption the outcome rests on, the main penalty, is not one the evidence supports for this comparison.
      Under 1000 x variance the decrease is 5.1% (P1 a), p = 0.11, outside 18 to 22% and not significant (notebook,
      "Ridge penalty variants"). The paper's selection rule does not separate the two penalties (mean held-out r 0.420
      at 1000 x and 0.437 at 10000 x, on 8 cases from 4 units; "Choice of the ridge penalty"). The round-2 verifier
      reports that in its synthetic check this estimator, under the main penalty, gives a narrower noise-driven centre
      than movie-driven from the same true RF, so the effect can arise with no difference behind it. That check is
      the verifier's; a version for the notebook was written but could not be run in this revision (see the round-2
      response).
""","""  assumed: true
""")
# fig3c corr
rep("""- claim: fig3c-surround-correlations
  outcome: reproduced
""","""- claim: fig3c-surround-correlations
  outcome: not_reproduced
""")
rep("""    reading (a) is in tolerance. With the variant penalty 1000 x variance the decrease is 2.7% (P1 a, surround reading
    a), p = 0.67, so the outcome rests on the chosen penalty.'
""","""    reading (a) is in tolerance. With the variant penalty 1000 x variance the decrease is 2.7% (P1 a, surround reading
    a), p = 0.67, or 12.1% under surround reading (b), p = 0.068, so the effect does not hold under either reading.
    As for fig3b-spatial-width-correlations, the paper''s rule barely separates the penalties, and the criterion
    is met only under the main penalty and one combination of readings, so the outcome is not reproduced; it was
    proposed after round 2 and agreed in round 3.'
""")
rep("""  assumed: true
  proposed:
    outcome: not_reproduced
    reason: As for fig3b-spatial-width-correlations. Under 1000 x variance the decrease is 2.7% (P1 a, surround reading
      a), p = 0.67, outside 30.6 to 37.4% (notebook, "Ridge penalty variants"); held-out prediction does not separate
      the penalties (0.420 against 0.437); and the round-2 verifier's synthetic check gives a weaker noise-driven surround
      from the same true RF under the main penalty. Only one of four combinations of readings is within tolerance
      under the main penalty (37.2%; the others 38.7 to 44.2%).
""","""  assumed: true
""")
# fig3d
rep("""- claim: fig3d-temporal-width-contrast
  outcome: partially_reproduced
""","""- claim: fig3d-temporal-width-contrast
  outcome: not_reproduced
""")
rep("""    criterion''s partial outcome needs both tests at p < 0.001; partially reproduced is used because the movie result
    matches in size and significance and the noise widening is present at p = 0.011. Frame-rate RFs (variant): movie
    +2.4%, p = 0.36; noise +43.1%, p = 0.0030.'
""","""    criterion''s partial outcome needs both tests at p < 0.001, so the result is not reproduced, though the movie
    part matches in size and significance and the noise widening is present at p = 0.011. Frame-rate RFs (variant):
    movie +2.4%, p = 0.36; noise +43.1%, p = 0.0030. Frame-rate RFs at 1000 x variance: movie p = 0.0093, noise p =
    1.1e-4. No tested variant has both tests at p < 0.001. The penalty of the 128 Hz RFs was not varied. The outcome
    was partially reproduced until round 3, which agreed with the proposed change.'
""")
rep("""  assumed: true
  proposed:
    outcome: not_reproduced
    reason: The criterion's partial outcome is "the tests hold and the sizes do not". The noise test does not hold
      (p = 0.011 against p < 0.001, notebook cell for this claim), so under the criterion the result is not reproduced,
      whatever the movie part shows. The verified outcome departed from the criterion; the round-2 verifier pointed
      this out.
""","""  assumed: true
""")
# surround-temporal
rep("""- claim: surround-temporal-correlation
  outcome: partially_reproduced
  notebook: reproduce_lesica_2007.ipynb
  output: claim:surround-temporal-correlation
  measured: -0.366
  notes: 'Pooled HC and LC movie values of 111 cells (222 points). Main, frame-rate surround/center ratio (21 x
    21 window) with the 128 Hz temporal width: r = -0.366, p = 1.9e-08 (surround reading a); r = -0.331, p = 4.4e-07
    (reading b); per animal -0.21 to -0.37. Negative and significant, but outside -0.55 to -0.45. Both measures
    from the 128 Hz RFs: r = -0.466 (a) and -0.480 (b), p below 1e-12, within tolerance. Both from the frame-rate
    RFs: r = -0.091 (p = 0.18) and -0.145 (p = 0.031). The criterion gives no partial outcome; partially reproduced
    is used because the correlation is present at p < 0.001 and reaches the paper''s size only when both measures
    come from the 128 Hz RFs.'
""","""- claim: surround-temporal-correlation
  outcome: reproduced
  notebook: reproduce_lesica_2007.ipynb
  output: claim:surround-temporal-correlation
  measured: -0.466
  notes: 'Pooled HC and LC movie values of 111 cells (222 points). The paper takes both measures from the same RF,
    at 128 Hz with 24 lags of 8 ms, so both are taken from the 128 Hz RFs here (an assumption): r = -0.466, p =
    2.2e-13 (surround reading a) and r = -0.480, p = 3.4e-14 (reading b), within -0.55 to -0.45. Per animal, Expt2
    gives -0.381 and -0.391, outside the tolerance; the criterion pools the cells. Other readings: the frame-rate
    surround/center ratio (21 x 21 window) with the 128 Hz temporal width gives r = -0.366, p = 1.9e-08 (a) and
    -0.331, p = 4.4e-07 (b); both from the frame-rate RFs give r = -0.091 (p = 0.18) and -0.145 (p = 0.031). The
    result depends on the RF used; the penalty of the 128 Hz RFs was not varied, and their 15 x 15 window can clip
    the surround ring of larger centres. The outcome was partially reproduced until round 3, which agreed with the
    proposed change.'
""")
rep("""  assumed: true
  proposed:
    outcome: reproduced
    reason: The criterion has no partial outcome, so one reading must be stated. The paper measures the surround/center
      ratio and the temporal width on the same RF, and the paper's RFs are at 128 Hz with 24 lags of 8 ms (Estimation
      of Receptive Fields, par. 4). With both measures from the 128 Hz RFs, r = -0.466 (surround reading a) and -0.480
      (reading b), p below 1e-12 over 222 points of 111 cells, within -0.55 to -0.45 (notebook cell for this claim).
      The reading is an assumption, and the outcome stays assumed. The penalty of the 128 Hz RFs was not varied (see
      the round-2 response).
""","""  assumed: true
""")
open(p,'w').write(s)
E
grep -n "proposed:" lesica-2007-01.yaml; grep -n -B3 -A30 "claim: surround-temporal-correlation" lesica-2007-01.yaml | grep -n "deviations"
```

```
18:325-  deviations:
```

**Agent**

The four outcomes are applied in the record. Now I'll add the adopted reading as a deviation for surround-temporal-correlation, since its first deviation describes the frame-rate surround.

**Agent calls Bash**

```bash
cd  && sed -n 318,345p attempts/lesica-2007-01.yaml
```

```
2.2e-13 (surround reading a) and r = -0.480, p = 3.4e-14 (reading b), within -0.55 to -0.45. Per animal, Expt2
    gives -0.381 and -0.391, outside the tolerance; the criterion pools the cells. Other readings: the frame-rate
    surround/center ratio (21 x 21 window) with the 128 Hz temporal width gives r = -0.366, p = 1.9e-08 (a) and
    -0.331, p = 4.4e-07 (b); both from the frame-rate RFs give r = -0.091 (p = 0.18) and -0.145 (p = 0.031). The
    result depends on the RF used; the penalty of the 128 Hz RFs was not varied, and their 15 x 15 window can clip
    the surround ring of larger centres. The outcome was partially reproduced until round 3, which agreed with the
    proposed change.'
  deviations:
  - Spatial width, surround/center ratio and the NLs come from RFs with 12 lags of one stimulus frame (16.7 ms).
    Temporal width, latency and biphasic ratio come from RFs at the paper's resolution, 128 Hz bins and 24 lags
    of 8 ms (Estimation of Receptive Fields, par. 4), but estimated in a 15 x 15 window centred on the maximal point
    of the HC movie RF in place of 21 x 21, to fit the time limit (an assumption); the frame-rate values are shown
    as a variant.
  - The ridge penalty is 10000 x the stimulus variance, chosen by the rule the paper gives for D, the most accurate
    held-out prediction of the movie responses (Estimation of Receptive Fields, par. 3), over a grid that now includes
    the paper's literal penalty, 1000 in gray levels (D = 0.001 on a stimulus with values between -106 and 106,
    Natural Scene Movie and White Noise Stimuli, par. 1). The literal penalty predicts worst (mean r 0.170 against
    0.437) and gives RFs at the noise level, so that no cell passes the inclusion rule; it is run as a variant with
    1000 x variance. Making the penalty relative to the variance is an assumption. The 128 Hz RFs use the same penalty
    per second of data.
[... 8 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/lesica-2007-01.yaml",
 "old_string": "    proposed change.'\n  deviations:\n  - Spatial width, surround/center ratio and the NLs come from RFs with 12 lags of one stimulus frame (16.7 ms).",
 "new_string": "    proposed change.'\n  deviations:\n  - For this claim both the surround/center ratio and the temporal width come from the 128 Hz RFs (15 x 15 window),\n    as the paper takes both from the same RF at that resolution (Estimation of Receptive Fields, par. 4). This reading\n    is an assumption; the main frame-rate surround/center ratio is shown as a variant.\n  - Spatial width, surround/center ratio and the NLs come from RFs with 12 lags of one stimulus frame (16.7 ms)."
}
```

```
The file attempts/lesica-2007-01.yaml has been updated successfully.
```

**Agent**

Now the round-3 verification entry.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/lesica-2007-01.yaml",
 "old_string": "      on one seed with a toy RF (75 s per seed), but could not be run in the notebook in this revision (see `reviewed`).\nfindings:",
 "new_string": "      on one seed with a toy RF (75 s per seed), but could not be run in the notebook in this revision (see `reviewed`).\n- date: '2026-12-21'\n  kind: agent\n  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)\n  reviewed: 'Round 3: only the four changes of outcome proposed after round 2, with the analysis behind them in the\n    re-executed notebook (50.3 min), the helper module, the claims file and the paper. Its report is\n    transcripts/lesica-2007/verifier-3-report.md. It agreed with all four, and the revision applied them; it found\n    no new misreadings of the paper in the claims file.'\n  results:\n  - claim: fig3b-spatial-width-correlations\n    agrees: true\n    outcome: not_reproduced\n    reason: 'Under the main penalty the criterion is met as written: 0.694 to 0.563 deg, -18.9% (P1 a) or -20.5% (P1\n      b), p = 3.9e-07, n = 31 (cell 29/31). But the result depends on the penalty. With 1000 x variance it is -5.08%,\n      p = 0.114 (cell 107). The paper''s selection rule hardly tells the two penalties apart: held-out r is 0.420, 0.434\n      and 0.437 at 1000 x, 3000 x and 10000 x, on 8 cases from 4 units (cell 9). The penalty was chosen by that rule,\n      not to reach the result, but the evidence does not favour it over 1000 x. The record''s figures match the outputs.\n      The estimator-bias argument rests on its own synthetic check, which is not in the notebook, and the record says\n      so. Under the 1000 x variant the RFs are noisier (only 29 cells pass inclusion), but the drop is in the mean, not\n      just a loss of significance. Keep assumed.'\n    response: Changed to not reproduced, still assumed, and the proposal removed. The notes give the 1000 x result and\n      say that the synthetic check is the verifier's.\n  - claim: fig3c-surround-correlations\n    agrees: true\n    outcome: not_reproduced\n    reason: 'Under the main penalty, only P1 (b) with peak reading (a) falls within 30.6 to 37.4%, at 37.18%. The others\n      are 38.66%, 44.2% and 43.08% (cell 35); p = 2.7e-10. With 1000 x variance the effect is gone under both peak readings:\n      (a) -2.65%, p = 0.67; (b) -12.1%, p = 0.068 (cell 107). The record cites only reading (a); reading (b) also fails,\n      which supports the proposal. The rest of the reasoning is the same as for fig3b. Keep assumed.'\n    response: Changed to not reproduced, still assumed, and the proposal removed. The notes now give the 1000 x result\n      under reading (b) as well.\n  - claim: fig3d-temporal-width-contrast\n    agrees: true\n    outcome: not_reproduced\n    reason: 'The criterion''s partial outcome needs both tests at p < 0.001. With the 128 Hz RFs the white-noise test\n      gives p = 0.0107 (+23.8% or +27.1%, n = 31). The movie test passes: +14.4% or +16.8%, p = 1.4e-10, n = 111 (cell\n      37). Applied as written, the criterion gives not reproduced. No tested variant has both tests passing: frame-rate\n      RFs, movie p = 0.36, noise p = 0.003 (cell 37); frame-rate RFs at 1000 x, movie p = 0.0093, noise p = 1.1e-4 (cell\n      107). The penalty of the 128 Hz RFs is still untested, and the record states this.'\n    response: Changed to not reproduced and the proposal removed. The notes add the 1000 x frame-rate variant and that\n      no tested variant passes both tests.\n  - claim: surround-temporal-correlation\n    agrees: true\n    outcome: reproduced\n    reason: 'The criterion has no partial outcome, so the verified partially reproduced had to be replaced. The adopted\n      reading takes both measures from the 128 Hz RF (24 lags of 8 ms), the RF the paper uses for both. It is grounded\n      in the paper, not in the result, and it is the reading it suggested in round 2. Under it, over 222 points from 111\n      cells (cell 42): r = -0.466, p = 2.2e-13 (surround reading a) and r = -0.480, p = 3.4e-14 (reading b). Both are inside\n      -0.55 to -0.45 with p < 0.001. It must stay assumed, for three reasons: the result depends strongly on which RF is\n      used (both from the frame-rate RF, r is -0.091, p = 0.18, or -0.145, p = 0.031; with the main mixed reading -0.366,\n      cell 42); the penalty of the 128 Hz RFs was not varied; and the 128 Hz RFs use a 15 x 15 window, so the 4-pixel\n      surround ring (lesica.py, center_surround) can be clipped at the window edge for larger centres. If the 128 Hz\n      surround/center ratio is the paper''s measure, the fig3c claims (cells 33 to 36) still use the frame-rate ratio\n      and were not shown with the 128 Hz one; this does not change this claim''s outcome. Per animal, Expt2 is outside\n      tolerance (-0.381/-0.391), but the criterion pools the cells.'\n    response: Changed to reproduced, still assumed, and the proposal removed; measured is now -0.466. A deviation states\n      the reading, and the notes give the per-animal values, the other readings and the window caveat. Showing the fig3c\n      claims with the 128 Hz ratio needs an analysis not yet run and waits for a new attempt.\nfindings:"
}
```

```
The file attempts/lesica-2007-01.yaml has been updated successfully.
```

**Agent**

Now the notebook conclusions, summary and README.

**Agent calls Bash**

```bash
cd entries/lesica-2007 && python - <<'E'
import json
p='reproduce_lesica_2007.ipynb'
nb=json.load(open(p))
def setc(i,start,text):
    c=nb['cells'][i]; s=''.join(c['source']); assert s.startswith(start),(i,s[:60])
    lines=text.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
setc(32,"**Result: reproduced.**","""**Result: not reproduced (assumption).** From LC NS to LC WN the width falls from 0.694 to 0.563 deg,
a decrease of 18.9% (P1 a) or 20.5% (P1 b), within 18 to 22%, paired t p = 3.9e-07 over 31 cells.
The criterion is met only under the main penalty. Under 1000 x variance the decrease is 5.1%
(p = 0.11; section "Ridge penalty variants"), and held-out prediction barely separates the two
penalties (mean r 0.420 against 0.437, section "Choice of the ridge penalty"), so the evidence does
not favour the main penalty for this comparison. The round-2 verifier reports that in its own
synthetic check this estimator, under the chosen penalty, gives a narrower noise-driven RF centre
from the same true RF; that check is the verifier's and is not run here. The outcome was
reproduced until the third verification, which agreed with the proposed change.""")
setc(36,"**Result: reproduced.**","""**Result: not reproduced (assumption).** From LC NS to LC WN the surround/center ratio falls from
0.0964 to 0.0591, a decrease of 38.7% (P1 a) or 37.2% (P1 b); only 37.2% is within 30.6 to 37.4%.
Paired t p = 2.7e-10 over 31 cells. With the opposite-sign surround peak (reading b) the decreases
are 44.2% and 43.1%. Under 1000 x variance the effect is gone under both peak readings: 2.7%
(p = 0.67, reading a) and 12.1% (p = 0.068, reading b; section "Ridge penalty variants"). As for
the spatial width, the criterion is met only under the main penalty, which the evidence does not
favour, and the round-2 verifier's synthetic check gives a weaker noise-driven surround from the
same true RF (not run here). The outcome was reproduced until the third verification, which agreed
with the proposed change.""")
setc(38,"**Result: partially reproduced.**","""**Result: not reproduced.** With the 128 Hz RFs (24 lags of 8 ms), the temporal width widens
at low contrast for the movie, from 24.1 to 27.6 ms over 111 cells, by 14.4% (P1 a) or 16.8% (P1 b),
p = 1.4e-10; 16.8% is within 14.4 to 17.6%. For the noise it widens by 23.8% (P1 a) or 27.1% (P1 b)
over 31 cells, above 13.5 to 16.5%, with p = 0.011, which misses p < 0.001. With the frame-rate RFs
(variant) the movie width does not change (+2.4%, p = 0.36) and the noise width rises by 43%
(p = 0.0030).

The criterion's partial outcome requires the tests to hold and the sizes not; here the noise test
misses p < 0.001, so the result is not reproduced. No tested variant passes both tests, and the
penalty of the 128 Hz RFs was not varied. The outcome was partially reproduced until the third
verification, which agreed with the proposed change.""")
setc(43,"**Result: partially reproduced.**","""**Result: reproduced (assumption).** The paper takes the surround/center ratio and the temporal
width from the same RF, at 128 Hz with 24 lags of 8 ms, so both are taken from the 128 Hz RFs here.
Over 222 points of 111 cells, r = -0.466 (p = 2.2e-13, surround reading a) and -0.480 (p = 3.4e-14,
reading b), within -0.55 to -0.45. Per animal, Expt2 gives -0.381 and -0.391, outside the tolerance,
but the criterion pools the cells.

The result depends on the RF used. With the frame-rate surround/center ratio and the 128 Hz temporal
width, r = -0.366 (p = 1.9e-08, a) and -0.331 (p = 4.4e-07, b); with both from the frame-rate RFs,
r = -0.091 (p = 0.18) and -0.145 (p = 0.031). The penalty of the 128 Hz RFs was not varied, and
their 15 x 15 window can clip the surround ring of larger centres. The fig3c claims use the
frame-rate ratio and were not tested with the 128 Hz one. The outcome was partially reproduced
until the third verification, which agreed with the proposed change.""")
c=nb['cells'][109]; s=''.join(c['source'])
reps=[("| fig3b-spatial-width-correlations | reproduced (assumption; not reproduced proposed) |","| fig3b-spatial-width-correlations | not reproduced (assumption) |"),
("| fig3c-surround-correlations | reproduced (assumption; not reproduced proposed) |","| fig3c-surround-correlations | not reproduced (assumption) |"),
("| fig3d-temporal-width-contrast | partially reproduced (assumption; not reproduced proposed) |","| fig3d-temporal-width-contrast | not reproduced (assumption) |"),
("| surround-temporal-correlation | partially reproduced (assumption; reproduced proposed) |","| surround-temporal-correlation | reproduced (assumption) |")]
for a,b in reps:
    assert s.count(a)==1,a; s=s.replace(a,b)
i=s.index("**After the second verification.**"); j=s.index("**What was found about the dataset.**")
s=s[:i]+"""**After the verifications.** The third verification agreed with the four changes of outcome
proposed after the second, and they are applied: fig3b-spatial-width-correlations and
fig3c-surround-correlations are not reproduced (under 1000 x variance neither effect holds, the
paper's rule for the penalty barely separates the two penalties, and the verifier's synthetic check
gives both effects from the estimator alone), fig3d-temporal-width-contrast is not reproduced (the
noise test misses p < 0.001, and the criterion's partial outcome requires the tests to hold), and
surround-temporal-correlation is reproduced under the stated reading that both measures come from
the 128 Hz RFs. fig7d and fig8de pass under opposite stimulus readings (12 s clips and long segments)
and are marked as assumptions, as are fig5 and methods-spherical-asymmetry. Three variants the
verifier asked for were not run: a second penalty for the 128 Hz RFs, a noise penalty scaled to its
frame count in the spherical-asymmetry simulation, and a penalty scaled to each third's frames in
Figure 5. Nor were the fig3c claims shown with the 128 Hz surround/center ratio. These wait for a
new attempt.

"""+s[j:]
lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff --stat reproduce_lesica_2007.ipynb; grep -c "fig3d-temporal-width-contrast | not" reproduce_lesica_2007.ipynb
```

```
entries/lesica-2007/reproduce_lesica_2007.ipynb | 89 +++++++++++++------------
 1 file changed, 46 insertions(+), 43 deletions(-)
1
```

**Agent calls Bash**

```bash
cd  && python - <<'E'
p='entries/lesica-2007/README.md'
s=open(p).read()
old="""Of 38 claims, 16 are reproduced, 7 partially reproduced and 15 not reproduced; none is blocked.
After the second verification, changes of outcome are proposed for four claims and wait for a third
round. The attempt record"""
new="""Of 38 claims, 15 are reproduced, 5 partially reproduced and 18 not reproduced; none is blocked.
Three verification rounds reviewed the outcomes; the third agreed with four changes of outcome
proposed after the second, and they are applied. The attempt record"""
assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
E
python - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/lesica-2007-01.yaml'))
print(collections.Counter(o['outcome'] for o in d['outcomes']))
E
sed -n 1,80p tools/entry.py | grep -n "def \|all\|timeout" | head -30; date -u
```

```
Counter({'not_reproduced': 18, 'reproduced': 15, 'partially_reproduced': 5})
7:    python tools/entry.py all   entries/<name>   # check, then run
26:notebook through a Jupyter kernel installed in that environment, in the entry
33:so, without executing anything; --fresh executes all the same.
80:    def __init__(self):
Mon Dec 21 19:05:57 UTC 2026
```

**Agent**

Counts match (15/5/18). Now the checks, then the run.

**Agent calls Bash**

```bash
sed -n 1,50p tools/entry.py; python tools/entry.py check entries/lesica-2007 2>&1 | tail -20
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 31 more lines not kept]
```

**Agent**

Checks pass. The full run took about 50 min in the verified run (it ran past a cell limit on a slower machine in round 2); there are 4 hours left, so I'll run it in full now.

**Agent calls Bash**

```bash
date -u; nproc; timeout 7000 python tools/entry.py all entries/lesica-2007 2>&1 | tail -30; date -u
```

```
Mon Dec 21 19:06:08 UTC 2026
4
  File "executed/lesica-2007/.venv/lib/python3.13/site-packages/nbconvert/preprocessors/execute.py", line 132, in preprocess_cell
    cell = self.execute_cell(cell, index, store_history=True)
  File "executed/lesica-2007/.venv/lib/python3.13/site-packages/jupyter_core/utils/__init__.py", line 165, in wrapped
    return loop.run_until_complete(inner)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/base_events.py", line 726, in run_until_complete
    return future.result()
           ~~~~~~~~~~~~~^^
  File "executed/lesica-2007/.venv/lib/python3.13/site-packages/nbclient/client.py", line 1005, in async_execute_cell
    exec_reply = await self.task_poll_for_reply
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/lesica-2007/.venv/lib/python3.13/site-packages/nbclient/client.py", line 806, in _async_poll_for_reply
    error_on_timeout_execute_reply = await self._async_handle_timeout(timeout, cell)
                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/lesica-2007/.venv/lib/python3.13/site-packages/nbclient/client.py", line 856, in _async_handle_timeout
    raise CellTimeoutError.error_from_timeout_and_cell(
        "Cell execution timed out", timeout, cell
    )
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "add_argument\|timeout\|3600" tools/entry.py | head -30; grep -n "def run_all" -A25 entries/lesica-2007/lesica.py | head -40
```

```
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
736:    parser.add_argument("entry", type=Path, nargs="+",
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
742:    parser.add_argument("--fresh", action="store_true",
744:    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
746:    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
669:def run_all(T, jobs, procs=4):
670-    """process_session over penetrations in parallel (fork; one BLAS thread per process)."""
671-    import multiprocessing as mp
672-    global _T
673-    _T = T
674-    with mp.get_context("fork").Pool(procs) as pool:
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; timeout 9900 python tools/entry.py run entries/lesica-2007 --timeout 9000 --max-minutes 160 2>&1 | tail -8; date -u
```

```
Mon Dec 21 20:11:11 UTC 2026
Installed kernelspec registry-lesica-2007 in executed/lesica-2007/.venv/share/jupyter/kernels/registry-lesica-2007
pass  reproduce_lesica_2007.ipynb  (5641 s)
Mon Dec 21 21:45:17 UTC 2026
```

**Agent**

It finished in 94 min with the raised limits. Let me check that the outputs behind the four claims match the record.

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/lesica-2007/reproduce_lesica_2007.ipynb'))
for i in (9,29,31,35,37,42,107):
    c=nb['cells'][i]
    out=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
    print('=====',i); print(out[-1500:])
E
```

```
===== 9
266      0.368       0.425       0.439        0.446        0.442
Expt1 a13 sig002a H       0.168    0.222     0.340      0.419       0.466       0.479        0.481        0.469
Expt1 a13 sig001a L       0.183    0.138     0.231      0.319       0.380       0.396        0.404        0.403
Expt1 a13 sig002a L       0.170    0.134     0.210      0.289       0.346       0.363        0.371        0.364
Expt2 a11 sig002a H       0.153    0.192     0.311      0.408       0.464       0.477        0.477        0.463
Expt2 a11 sig005a H       0.223    0.284     0.425      0.510       0.547       0.553        0.542        0.513
Expt2 a11 sig002a L       0.148    0.109     0.194      0.277       0.341       0.361        0.371        0.369
Expt2 a11 sig005a L       0.191    0.146     0.242      0.330       0.390       0.404        0.406        0.393
mean: {'paper 1000': 0.1697, '1 x var': 0.1724, '10 x var': 0.2774, '100 x var': 0.365, '1000 x var': 0.4201, '3000 x var': 0.4341, '10000 x var': 0.4373, '30000 x var': 0.4269}

penalty over the mean eigenvalue of X'X of one segment (frames per segment x variance), range over the cases:
  paper 1000: 7.9e-05 to 0.00057
  1 x var: 0.00019 to 0.00019
  10 x var: 0.0019 to 0.0019
  100 x var: 0.019 to 0.019
  1000 x var: 0.19 to 0.19
  3000 x var: 0.56 to 0.56
  10000 x var: 1.9 to 1.9
  30000 x var: 5.6 to 5.6
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/lesica-2007/reproduce_lesica_2007.ipynb'))
out=''.join(''.join(o.get('text','')) for o in nb['cells'][107].get('outputs',[]))
for l in out.splitlines():
    if ('spatial_width' in l or 'surround_ratio' in l or 'temporal_width' in l or 'penalty' in l.lower()) and ('ns_L->wn_L' in l or 'wn_H->wn_L' in l or 'ns_H->ns_L' in l or 'x var' in l): print(l)
c=nb['cells'][-1]; print(''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))[-300:])
E
python tools/entry.py check entries/lesica-2007 2>&1 | tail -3; git status --short entries attempts; date -u
```

```
spatial_width ns_H->ns_L 110   0.6011   0.6121  1.824  2.316    101.8    0.3266
   spatial_width wn_H->wn_L  31   0.5517   0.5726  3.777  4.676    103.8     0.178
   spatial_width ns_L->wn_L  31   0.6032   0.5726  -5.08  -5.32    94.92    0.1143
surround_ratio_a ns_H->ns_L 111  0.08404  0.06934 -17.49 -10.05    82.51  4.81e-06
surround_ratio_a wn_H->wn_L  31  0.05935  0.06042  1.803   13.1    101.8    0.8294
surround_ratio_a ns_L->wn_L  31  0.06206  0.06042 -2.653  2.201    97.35    0.6664
surround_ratio_b ns_H->ns_L 111  0.08276  0.06812  -17.7 -9.621     82.3  3.37e-06
surround_ratio_b wn_H->wn_L  31  0.05408  0.05402 -0.105  13.46    99.89    0.9907
surround_ratio_b ns_L->wn_L  31  0.06147  0.05402 -12.11 -8.091    87.89   0.06793
  temporal_width ns_H->ns_L 111  0.02496  0.02715  8.786  11.46    108.8  0.009322
  temporal_width wn_H->wn_L  31  0.02557   0.0369  44.32   48.5    144.3 0.0001117
  temporal_width ns_L->wn_L  31  0.02933   0.0369  25.83  31.91    125.8   0.01479
   spatial_width ns_H->ns_L 107    0.1339    0.1065 -20.46     51.31    79.54  0.002572
   spatial_width wn_H->wn_L  29    0.1696    0.1781  5.043        23      105    0.7252
   spatial_width ns_L->wn_L  29   0.08786     0.183  108.2      1025    208.2  0.000921
surround_ratio_a ns_H->ns_L 111   0.03226   0.02483 -23.02     7.826    76.98  0.008188
surround_ratio_a wn_H->wn_L  31    0.1029   0.07833 -23.85     11.16    76.15    0.1626
surround_ratio_a ns_L->wn_L  31   0.02294   0.07833  241.4     271.4    341.4 3.361e-06
surround_ratio_b ns_H->ns_L 111   0.03012   0.02288 -24.01     9.211    75.99  0.006794
surround_ratio_b wn_H->wn_L  31   0.09547   0.06973 -26.96     116.8    73.04    0.1507
[... 11 more lines not kept]
```

**Agent**

All outputs match the record. The README should say how this revision's run went, so I'll update its run note and the round-3 entry.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/lesica-2007/README.md'
s=open(p).read()
old="""  penalties, and at 128 Hz for the temporal properties). On the slower machine of the second
  revision its main pass ran past the 3600 s cell limit."""
new="""  penalties, and at 128 Hz for the temporal properties). On the slower 4-core machine of the
  later revisions its main pass ran past the 3600 s cell limit; with a 9000 s cell limit the
  notebook ran in 94 minutes there, with the same values."""
assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
p='attempts/lesica-2007-01.yaml'
s=open(p).read()
old="""    transcripts/lesica-2007/verifier-3-report.md. It agreed with all four, and the revision applied them; it found
    no new misreadings of the paper in the claims file.'"""
new="""    transcripts/lesica-2007/verifier-3-report.md. It agreed with all four, and the revision applied them; it found
    no new misreadings of the paper in the claims file. The revision changed text and the record only. Its re-run
    (tools/entry.py all) failed when the main-pass cell ran past the 3600 s limit (3881 s in all) on a 4-core machine
    slower than the verified run''s; run again with a 9000 s cell limit and a 160 min notebook limit, it passed in
    93.9 min, and the values cited for the four claims are unchanged.'"""
assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
E
python tools/entry.py check entries/lesica-2007 2>&1 | tail -2; python -c "import yaml;yaml.safe_load(open('attempts/lesica-2007-01.yaml'))" && echo ok
```

```
0 error(s)
ok
```

**Agent calls Bash**

```bash
git diff -U0 attempts entries | grep "^+" | grep -n -i "—\|rather" ; echo done
```

```
done
```

**Agent**

The round-3 verifier agreed with all four proposed changes, so all four are applied and no proposals remain open.

**Outcomes that changed:**
- **fig3b-spatial-width-correlations**: reproduced → not reproduced, still marked assumed. The criterion is met only under the main ridge penalty. Under the 1000 × variance penalty the decrease is 5.1% (p = 0.11), and the paper's rule for choosing the penalty barely separates the two (held-out r 0.420 against 0.437).
- **fig3c-surround-correlations**: reproduced → not reproduced, still assumed. Under 1000 × variance the effect is gone under both surround readings. The notes now also give reading (b), 12.1% with p = 0.068, which the verifier pointed out.
- **fig3d-temporal-width-contrast**: partially reproduced → not reproduced. The white-noise test misses p < 0.001 (p = 0.011), and the criterion's partial outcome needs both tests to hold.
- **surround-temporal-correlation**: partially reproduced → reproduced, still assumed. Both measures now come from the 128 Hz RFs, as in the paper, giving r = -0.466. I added a deviation stating this reading. The notes carry the verifier's caveats: the per-animal value for Expt2, the dependence on which RF is used, the untested 128 Hz penalty and the 15 × 15 window.

The totals are now 15 reproduced, 5 partially reproduced and 18 not reproduced, with none blocked. The `proposed` blocks are removed, and the outcome notes, the notebook conclusions and summary, and the README all say the same thing. Round 3 is recorded under `verifications` with the four results, the verifier's reasons and my responses.

**Still open:** the verifier noted that the fig3c claims were never tested with the 128 Hz surround/center ratio. That needs an analysis not yet run, so the record says it waits for a new attempt.

**The re-run:**
- `python tools/entry.py all entries/lesica-2007` failed, as it did in round 2: the main receptive-field pass took longer than the 3600 s cell limit on this slower 4-core machine.
- With the limits raised (`--timeout 9000 --max-minutes 160`) the notebook passed in 93.9 min. The values behind the four claims match the record.
- The README and the round-3 entry say the default-limit run failed and how the passing run was made.
- `entry.py check` reports 0 errors.

Nothing is committed.

## End of run

22 turns, 161 minutes, $1.70 at API prices, result: success.
