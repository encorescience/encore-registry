# wu-2025 · author-revise-2 · run 52227841279

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/wu-2025/verifier-2-report.md; ls -la entries/wu-2025 transcripts/wu-2025 questions paper; wc docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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

```
Mon Dec 28 05:04:45 UTC 2026
# Verifier report, round 2: doi:10.1073/pnas.2410768122

The claims file and the attempt record both hold 38 claims, with the same ids. The attempt states 33 reproduced, 4 partially reproduced and 1 not reproduced. Cell indices below are those of the round-2 notebook, counted from 0.

I did not have `docs/protocol.md`; I take its seed rule as the record quotes it. I had no tool to extract the SI PDF text, so I did not recheck statements that rest on the SI alone.

## 1. Outcomes and assumptions

**I agree with all 38 stated outcomes.**

- **fig1e-sinusoid-obeys-symmetry: I now agree with `not_reproduced`, seed sensitive.**
  - In round 1 I gave "reproduced, open to dispute", because the criterion does not say which split decides.
  - The quoted rule (the claim's own seed decides) settles that. Cell 18 gives p = 0.046 for that seed, and 0.47, 0.095, 0.69 and 0.27 for the other four.
  - The caveats are now stated: 4.2% of 1000 further splits fail, and the expected value is 0 whatever the fly does. The outcome is not evidence against the paper.
- **The four partial outcomes hold:**
  - fig5a-contrast-symmetric-stimuli-break-time (cell 73): S4 has corrected p = 0.092.
  - fig5b-strongest-contrast-time-net-zero (cell 76): the sixth response is S8.
  - fig5d-symmetry-model-time (cell 87): r2 = 0.210, below the lower bound of 0.227.
  - fig7ij-depth-restores-symmetry (cell 127): 31 of 32 cases.
[... 419 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/wu-2025-01.yaml
```

```
<persisted-output>
Output too large (53.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91d67a93-2367-476b-b048-1d18dc1a30e2/tool-results/blpnszodg.txt

Preview (first 2KB):
schema_version: 3
id: wu-2025-01
datasets:
- archive: dandi
  id: "001063"
  version: 0.250125.0601
  doi: 10.48324/dandi.001063/0.250125.0601
  relation: primary
paper: doi:10.1073/pnas.2410768122
date: 2026-12-28
entry: wu-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/wu-2025 2>&1; cat entries/wu-2025/README.md entries/wu-2025/entry.yaml; cat questions/wu-2025.yaml; cat transcripts/wu-2025/author-revise-1-report.md; git status --short | head
```

```
total 328
drwxr-xr-x 3 runner runner   4096 Dec 28 04:35 .
drwxr-xr-x 3 runner runner   4096 Dec 28 05:04 ..
-rw-r--r-- 1 runner runner    308 Dec 28 04:35 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 28 04:31 .venv
-rw-r--r-- 1 runner runner 312952 Dec 28 04:35 reproduce_wu_2025.ipynb
-rw-r--r-- 1 runner runner    162 Dec 28 04:35 result.json
# Wu, Zhou, Agrochao & Clark (2025) from dandiset 001063

Tests the findings of [Wu et al. (2025)](https://doi.org/10.1073/pnas.2410768122), "Broken time-reversal symmetry in visual motion detection". [DANDI:001063](https://dandiarchive.org/dandiset/001063/0.250125.0601), version 0.250125.0601, holds the turning of flies shown 24 edge-tile stimuli (Figures 4, 5, S3 and S4). The rest comes from the paper's [code repository](https://github.com/ClarkLabCode/TimeReversalSymmetry) at commit 7ebd6d6.

Of 38 claims, one of them a link the registry added, 33 are reproduced, 4 partially and 1 is not.

| Claim | Data | Outcome |
|---|---|---|
| stimulus-label-link | dandiset, with names | reproduced |
| fig1e-sinusoid-obeys-symmetry | repository | not reproduced (seed sensitive) |
| fig1f-stationary-sawtooth | repository | reproduced |
| fig1g-light-edges | repository | reproduced |
| fig1h-uneven-square-wave | repository | reproduced |
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/wu-2025/reproduce_wu_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if i in (0,1,3,4,5,6,7,8,9,10,16,17,18,19,20,30,55) or i>=100: print('=====',i,c['cell_type'],c['metadata'].get('tags'),c.get('id'));print(s)
E
```

```
<persisted-output>
Output too large (44.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91d67a93-2367-476b-b048-1d18dc1a30e2/tool-results/bmtsc9ccv.txt

Preview (first 2KB):
===== 0 markdown None cell-000
# Reproducing Wu et al. (2025), "Broken time-reversal symmetry in visual motion detection"

**Paper.** Wu N, Zhou B, Agrochao M, Clark DA (2025). Broken time-reversal symmetry in visual motion detection. *PNAS*. [doi:10.1073/pnas.2410768122](https://doi.org/10.1073/pnas.2410768122). The claims file was written from the version of record (PubMed Central PMC11912477) and the SI Appendix.

**Dataset.** [DANDI:001063](https://dandiarchive.org/dandiset/001063/0.250125.0601), version 0.250125.0601. It is pinned because the paper cites it (SI Methods, "Data and code availability"). It is also the only published version.

**What it holds.** Turning velocity of tethered flies shown the 24 edge-tile stimuli of Figures 4, 5, S3 and S4. The recordings of Figures 1 and S2 are not in it. They are in the paper's code repository, [ClarkLabCode/TimeReversalSymmetry](https://github.com/ClarkLabCode/TimeReversalSymmetry) at commit 7ebd6d6, and are read from there.

**Networks (Figures 6 and 7).** No network was trained here. The training images (doi:10.4119/unibi/2689637) could not be fetched on 28 December 2026. The attempt is shown at the head of the section on Figures 6 and 7. The claims are tested on the responses of the authors' own trained networks, which the repository stores for each network. So these claims check what the paper concludes from its networks, not the training.

**Letters** (R), (M), (T4), (T5), (L) and (N) are the shared methods in the header of `claims/wu-2025.yaml`. Loading and measures are in `trsym.py`, which says where each parameter comes from. S_t, S_c and S_ct are stimulus S reversed in time, in contrast, and in both.

| Claims | Data | Status |
|---|---|---|
| stimulus-label-link | dandiset, n
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cp /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91d67a93-2367-476b-b048-1d18dc1a30e2/tool-results/*.txt $TMPDIR/; sed -n '40,330p' attempts/wu-2025-01.yaml | cut -c1-600
```

```
exactly with the run it holds. For all 24 the best match is the stimulus of the same name.
  deviations:
  - The criterion was written by the author of the attempt after a first look at the data, as link claims
    are added by the author.
  - Flies are compared in sorted order for each of the four versions, as the published tables carry no
    fly numbers.
- claim: fig1e-sinusoid-obeys-symmetry
  outcome: not_reproduced
  notebook: reproduce_wu_2025.ipynb
  output: claim:fig1e-sinusoid-obeys-symmetry
  seed_sensitive: true
  notes: 'The paper''s test is met or missed by a random split of the trials, and the criterion does not
    say which split decides. The protocol does (Author, step 3): the outcome is the one under the claim''s
    own seed, and it is marked as sensitive to the seed when four others differ. Under the claim''s seed
    the test finds an effect: mean 13.05 degrees/s, p = 0.046, n = 10 flies, against a mean response of
    101.7. The other four seeds give p = 0.47, 0.095, 0.69 and 0.27 (means 3.97, 7.53, -1.81 and -8.32).
    Of 1000 further splits 4.2% have p < 0.05, about the 5% expected when there is no effect. Judged by
    the share of splits, the claim would hold. So the outcome follows from the draw and is not evidence
    against the paper''s finding. The test says little either way. The reversed grating is the mirror
    image of the original, so the metric compares two random halves of the same mirrored trials, and its
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '330,640p' attempts/wu-2025-01.yaml
```

```
outcome: partially_reproduced
  notebook: reproduce_wu_2025.ipynb
  output: claim:fig5d-symmetry-model-time
  measured: 0.21
  notes: 'The weight agrees: that on space-contrast-time symmetry is negative (-3.59) and has the smallest
    p of the six (0.016). r2 = 0.210 is just below 0.252 +- 0.025. The missing runs of S15 and S16 explain
    it, so the outcome reflects what the dandiset lacks and not a failure of the paper''s analysis: the
    published values, which include them, give 0.2524 and a weight of -4.02 (p = 0.0065). In the dandiset
    the time metric of S16 is 6.28 degrees/s, against 3.35 with both runs. With the two pooled values
    of a fly averaged first, the smallest p of the six moves to the weight on time symmetry (+3.21, p
    = 0.048), and that on space-contrast-time symmetry has p = 0.058.'
  deviations:
  - S15 and S16 lack one of the two runs per fly that the paper pooled. This is what moves r2 out of its
    tolerance.
  - The names S1 to S24 and the unit cells come from the repository (stimulus-label-link).
- claim: fig5f-symmetry-model-contrast-time
  outcome: reproduced
  notebook: reproduce_wu_2025.ipynb
  output: claim:fig5f-symmetry-model-contrast-time
  measured: 0.49
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '640,1100p' attempts/wu-2025-01.yaml
```

```
reason: 'Cell 17: the claim''s own seed gives p = 0.046. Only 4.2% of 1000 further splits have p <
      0.05 (median p 0.47), which is the false-positive rate expected if the symmetry holds. (B1) The
      pre-set seed gives p = 0.046, which read literally is "not reproduced". The criterion does not say
      whether the first seed or the share of splits decides. The conclusion must state this and must not
      quote only the favourable seeds. The test is also close to empty. Its expected value is 0 whatever
      the fly does. This limit comes from the paper''s own method.'
    response: Kept as not reproduced, and the disagreement is recorded. The criterion gives the test and
      asks for the share of splits only as a report. The protocol (Author, step 3) settles which split
      decides, the claim's own seed, and has the outcome marked as seed sensitive, which it is. The conclusion
      now states this rule, all five seeds, that the claim would hold by the share of splits, and that
      the metric has an expected value of 0 whatever the fly does. The mean over the 1000 splits is printed
      (0.01 degrees/s). The split of MATLAB seed 14 was not emulated, as the way randperm uses its random
      stream is not documented.
  - claim: fig1f-stationary-sawtooth
    agrees: true
    outcome: reproduced
    reason: 'Cell 19: p = 0.011, and 0.0095 to 0.025 over the other seeds; n = 12.'
    response: No change.
  - claim: fig1g-light-edges
    agrees: true
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91d67a93-2367-476b-b048-1d18dc1a30e2/tool-results/bmtsc9ccv.txt; head -c 23000 $F
```

```
===== 0 markdown None cell-000
# Reproducing Wu et al. (2025), "Broken time-reversal symmetry in visual motion detection"

**Paper.** Wu N, Zhou B, Agrochao M, Clark DA (2025). Broken time-reversal symmetry in visual motion detection. *PNAS*. [doi:10.1073/pnas.2410768122](https://doi.org/10.1073/pnas.2410768122). The claims file was written from the version of record (PubMed Central PMC11912477) and the SI Appendix.

**Dataset.** [DANDI:001063](https://dandiarchive.org/dandiset/001063/0.250125.0601), version 0.250125.0601. It is pinned because the paper cites it (SI Methods, "Data and code availability"). It is also the only published version.

**What it holds.** Turning velocity of tethered flies shown the 24 edge-tile stimuli of Figures 4, 5, S3 and S4. The recordings of Figures 1 and S2 are not in it. They are in the paper's code repository, [ClarkLabCode/TimeReversalSymmetry](https://github.com/ClarkLabCode/TimeReversalSymmetry) at commit 7ebd6d6, and are read from there.

**Networks (Figures 6 and 7).** No network was trained here. The training images (doi:10.4119/unibi/2689637) could not be fetched on 28 December 2026. The attempt is shown at the head of the section on Figures 6 and 7. The claims are tested on the responses of the authors' own trained networks, which the repository stores for each network. So these claims check what the paper concludes from its networks, not the training.

**Letters** (R), (M), (T4), (T5), (L) and (N) are the shared methods in the header of `claims/wu-2025.yaml`. Loading and measures are in `trsym.py`, which says where each parameter comes from. S_t, S_c and S_ct are stimulus S reversed in time, in contrast, and in both.

| Claims | Data | Status |
|---|---|---|
| stimulus-label-link | dandiset, names from the repository | tested |
| fig1e, fig1f, fig1g, fig1h, figs2a, figs2b, figs2cd (2) | repository recordings | tested |
| fig3-symmetry-suite | repository, stimulus definitions | tested |
| figs3, fig4a, fig4b, fig4-s2-s20, f
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91d67a93-2367-476b-b048-1d18dc1a30e2/tool-results/bmtsc9ccv.txt; tail -c +23001 $F
```

```
910 over all 500 networks and over those above 0.8. Of 500, 477 are at 0.8 or above, with r2 from 0.860 to 0.910. The first 100 starts give 0.910. The r2 are the authors' own, stored rounded to two decimals, so this reads their result again and does not compute it. The predictions behind them are not in the repository.
===== 107 markdown None cell-106
### Figure 6G: light and dark edges

`fig6g-models-edges`. Networks trained on natural scenes respond more strongly to light edges than to time-reversed light edges (dark edges), so their responses break time reversal symmetry.

> The trained models responded more strongly to light edges than to time-reversed light edges (dark edges), indicating that they had broken time reversal symmetry in their responses

(Figure 6G; Results, Optimized Model Responses Break Time Reversal Symmetry, paragraph 2)
===== 108 code ['claim:fig6g-models-edges'] cell-107
kept = networks["natural", 2, 1][:, 0].astype(int) - 1
raw = networks["light edges", ""][0, 0, 0, 1, 5][kept]
print(f"median response: light edges {np.median(raw[:, 0]):.2f}, dark edges {np.median(raw[:, 1]):.2f}; "
      f"light response positive in {np.mean(raw[:, 0] > 0):.3f} of networks")
print(base[(base.stimulus == "light edges") & (base.training == "natural")].round(3).to_string(index=False))
===== 109 markdown None cell-108
**Result: reproduced, on the authors' stored network outputs.** The median metric is 6.56 degrees/s, positive in all 477 networks. The median response is 30.4 to light edges and 23.5 to dark edges.
===== 110 markdown None cell-109
### Figure 6H and 6I: stationary sawtooth and S14

[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/wu-2025/result.json executed/wu-2025/.clean-run.json; python3 - <<'E'
import json
nb=json.load(open('executed/wu-2025/reproduce_wu_2025.ipynb'))
for i in (1,3,6,7,8,9,10,16,18,103,117,123,125,127):
    c=nb['cells'][i]
    print('=====',i)
    for o in c['outputs']:
        print(''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])))
E
```

```
{
 "entry": "wu-2025",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_wu_2025.ipynb",
   "ok": true,
   "seconds": 252,
   "error": null
  }
 ]
}
{
 "entry": "wu-2025",
 "hash": "0ae209a790c25b5e18157124f5051b9e29fe270179aea2e88e7800d9b144dad3",
 "finished": 1798432541,
 "results": [
  {
   "notebook": "reproduce_wu_2025.ipynb",
   "ok": true,
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/wu-2025/trsym.py | sed -n 1,330p; grep -rn "both runs\|two runs" entries/wu-2025/reproduce_wu_2025.ipynb | cut -c1-400
```

```
"""Loading and measures for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual
motion detection", doi:10.1073/pnas.2410768122.

Sources
- DANDI:001063, version 0.250125.0601, the version the paper cites (SI Methods, "Data and code
  availability"). Turning velocity of flies shown the 24 edge-tile stimuli. Streamed, never saved.
- github.com/ClarkLabCode/TimeReversalSymmetry at COMMIT, the paper's repository (same passage). It gives the
  names S1 to S24, the edge-tile encodings, the recordings behind Figure 1 and Figure S2, and the
  responses of the authors' trained networks. Read over HTTPS into memory.

Letters (R), (M), (T4), (T5), (L), (N) are the shared methods in the header of claims/wu-2025.yaml.

Where each parameter comes from
- Response window, 0.05 s after onset to 0.05 s after offset: criterion (R); SaveTurningData.m, startTime and
  endTime. On the code's time axis (PlotTimeTraces_Nathan.m, timeX) this is samples onset+2 to onset+181 of a
  3 s stimulus at 60 Hz.
- Trials dropped near the ends of a recording: GetProcessedTrials.m and FilterStartTimes.m. A trial is
  kept when onset - 60 samples is inside the recording and onset + (longest stimulus + 2.5 s) - 30 samples
  is too (LEAD_FIGURE1: XTFlipFigure.m and XTFlipFigureSelfSymmetry.m, ttSnipShift -1000 ms). SaveTurningData.m,
  which made the values of Figures 4 iii, 5, S3 and S4, shifts by -1020 ms, 61 samples (LEAD_TILES). The first
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ln "Round 2" attempts/*.yaml | head -5; f=$(grep -ln "Round 2" attempts/*.yaml | xargs grep -l "^  findings:" | head -1); echo $f; grep -n "Round 2" $f; awk '/^  findings:/{p=1} p' $f | head -40; grep -n "verifications" -A60 tools/entry.py | grep -n "round\|findings\|agrees" | head -20; tail -c 600 attempts/wu-2025-01.yaml
```

```
attempts/adams-2017-01.yaml
attempts/alonso-2020-01.yaml
attempts/amjad-2025-02.yaml
attempts/andreassen-2022-01.yaml
attempts/andrews-2024-01.yaml
xargs: grep: terminated by signal 13
attempts/amjad-2025-02.yaml
417:  reviewed: 'Round 2: the full executed notebook after the round-1 revision (conclusion cells and summary included),
  findings:
  - finding: 3
    agrees: false
    severity: major
    reason: Finding 3 (no implant dates or list of implanted sensors) is rated minor, but it blocks two claims, insertion-yield
      and chronic-duration, which carry the paper's headline numbers. By the definition given, that makes it major,
      the same as findings 1 and 2.
    response: Changed the severity to major.
  - finding: 8
    agrees: true
    reason: Finding 8 is the raw FSCV current against the PCA da. minor is acceptable there, because the files do not
      show which of the two is wrong (cells 43, 49).
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "open to dispute" transcripts/wu-2025/*report.md | cut -c1-400; cat > $TMPDIR/x.py <<'E'
import sys; sys.path.insert(0,'entries/wu-2025')
import trsym as ts, requests, collections
paths=ts.repo_paths()
d=collections.defaultdict(set)
for p in paths:
    if p.startswith('raw_data/') and p.endswith('respdata.mat'):
        q=p.split('/'); d[q[1]].add(q[2])
for k,v in d.items(): print(k,sorted(v))
print([p for p in paths if 'DANDI' in p])
for p in paths:
    if 'DANDI' in p and p.endswith('.m'):
        print('#####',p); print(ts.fetch(p).decode()[:9000])
r=requests.get(f"{ts.API}/dandisets/001063/versions/{ts.DANDISET_VERSION}/",timeout=60).json()
print(r['assetsSummary'])
for s in ts.STIMULI:
  pass
E
executed/wu-2025/.venv/bin/python $TMPDIR/x.py
```

```
Mon Dec 28 05:05:13 UTC 2026
transcripts/wu-2025/verifier-1-report.md:10:| fig1e-sinusoid-obeys-symmetry | reproduced, open to dispute (B1) | Cell 17: the claim's own seed gives p = 0.046. Only 4.2% of 1000 further splits have p < 0.05 (median p 0.47), which is the false-positive rate expected if the symmetry holds. |
transcripts/wu-2025/verifier-2-report.md:12:  - In round 1 I gave "reproduced, open to dispute", because the criterion does not say which split decides.
transcripts/wu-2025/verifier-2-report.md:53:- For fig1e, my outcome was "reproduced, open to dispute". The record gives "reproduced", with the dispute visible only in the reason.
IsoD1_margarida ['sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3']
Nathan_IsoD1 ['UnevenSquareGratingScreen_60px_medium_1s', 'all_gliders', 'movingEdges_C', 'movingEdges_C,T,CT', 'movingEdges_C,XT,XCT', 'movingEdges_CX', 'movingEdges_T', 'movingEdges_T,XC,XCT', 'movingEdges_TC', 'movingEdges_TX', 'movingEdges_XC,XT,CT', 'movingEdges_XTC', 'movingEdges_nosymm_1', 'movingEdges_nosymm_2', 'movingEdges_spatialTemporalIntegration']
w_+;+;+(empty single) ['sawtoothSpatial_stat_mov_lam45_C1_sinewave_5sec_moreVels_2_numDeg1']
xtplot ['UnevenSquareGratingScreen_60px_medium_1s', 'all_gliders', 'movingEdges_spatialTemporalIntegration', 'sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3', 'sawtoothSpatial_stat_mov_lam45_C1_sinewave_5sec_moreVels_2_numDeg1']
['analysis/DANDI_Data', 'analysis/DANDI_Data/C,T,CT_18426145381231582657.nwb', 'analysis/DANDI_Data/C,T,CT_18426145381231582658.nwb', 'analysis/DANDI_Data/C,T,CT_18426145381231582659.nwb', 'analysis/DANDI_Data/C,T,CT_18426145381231582660.nwb', 'analysis/DANDI_Data/C,T,CT_2107473211285938945.nwb', 'analysis/DANDI_Data/C,T,CT_2107473211285938946.nwb', 'analysis/DANDI_Data/C,T,CT_2107473211285938947.nwb', 'analysis/DANDI_Data/C,T,CT_2107473211285938948.nwb', 'analysis/DANDI_Data/C,XT,XCT_16858754531108060616.nwb', 'analysis/DANDI_Data/C,XT,XCT_168587
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rt.py <<'E'
import json,yaml
s=open('entries/wu-2025/reproduce_wu_2025.ipynb').read()
for ea in (0,1):
  for ind in (1,2):
    for nl in ('','\n'):
      if json.dumps(json.loads(s),indent=ind,ensure_ascii=bool(ea))+nl==s: print('nb',ea,ind,repr(nl))
t=open('attempts/wu-2025-01.yaml').read()
for w in (80,90,95,100,110,120):
  if yaml.safe_dump(yaml.safe_load(t),sort_keys=False,width=w,allow_unicode=True)==t: print('yaml',w)
E
python3 $TMPDIR/rt.py; grep -n "one of the two\|two runs\|one of their\|Nothing in\|S15 and S16\|IsoD1\|Oregon" entries/wu-2025/reproduce_wu_2025.ipynb entries/wu-2025/README.md entries/wu-2025/trsym.py| cut -c1-700; grep -n "one of the\|two runs\|S15 and S16\|both runs" attempts/wu-2025-01.yaml; grep -n "allow_unicode\|safe_dump\|width" tools/*.py | head
```

```
nb 0 1 '\n'
nb 1 1 '\n'
entries/wu-2025/reproduce_wu_2025.ipynb:179:    "# Group C,XT,XCT (S15, S16): the paper's values pool two runs per fly, the dandiset holds the second only.\n",
entries/wu-2025/reproduce_wu_2025.ipynb:180:    "both, _, _ = ts.repo_flies(paths, \"Nathan_IsoD1/movingEdges_C,XT,XCT\")\n",
entries/wu-2025/reproduce_wu_2025.ipynb:233:    "# Nothing in a file says what the stimuli are: the epoch names are Stim1 and Stim2, whatever the group.\n",
entries/wu-2025/reproduce_wu_2025.ipynb:333:    "**Result: reproduced.** Twenty-two stimuli give the published per-fly values exactly under this naming. S15 and S16 differ from them by up to 7.7 and 17.6 degrees/s because the dandiset lacks one of their two runs, and agree exactly with the run it does hold. For all 24 the best match is the stimulus of the same name."
entries/wu-2025/reproduce_wu_2025.ipynb:343:    "The code drops flies that walk or turn too little (`GetResponsiveFlies.m`), which the Methods do not mention. That is followed, and all flies on a ball are a variant. A fly recorded in two runs counts once. The folders of the recordings carry the names of the fly lines, and none is Oregon R, the strain the Methods name. The paper does not say how the names relate to it.\n",
entries/wu-2025/reproduce_wu_2025.ipynb:381:    "                     \"with two runs\": sum(v[2] > 1 for v in flies[k].values()),\n",
entries/wu-2025/reproduce_wu_2025.ipynb:799:    "- `both runs`: the values published in the repository, which for S15 and S16 include the run the dandiset lacks."
entries/wu-2025/reproduce_wu_2025.ipynb:1038:    "**Result: reproduced.** S2: contrast metric 10.87 degrees/s, corrected p = 0.00034, and contrast-time 2.46, p = 0.26. S20: both -15.08, p = 0.00054. The pattern is the same under every variant. Unpooled, one of the two contrast and one of the two contrast-time metrics of S20 are not significant (p = 0.264 each), as in the repository's panel."
entries/wu-2025/reproduce_wu_2025.ipynb:1406
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json
P='entries/wu-2025/reproduce_wu_2025.ipynb'
nb=json.load(open(P)); C=nb['cells']
def rep(i,*pairs):
    s=''.join(C[i]['source'])
    for a,b in pairs:
        assert s.count(a)==1,(i,a,s.count(a)); s=s.replace(a,b)
    C[i]['source']=s.splitlines(True)
def app(i,t): C[i]['source']=(''.join(C[i]['source']).rstrip('\n')+'\n'+t).splitlines(True)
def find(t):
    r=[i for i,c in enumerate(C) if t in ''.join(c['source'])]; assert len(r)==1,(t,r); return r[0]

app(6,'''print("pairs whose two file names carry the same fly number and session time:",
      sum(len({p.split("-")[-2].split("_")[0] + p.split("_ses-")[1] for p in v}) == 1 for v in copies.values()),
      "; different fly numbers with session times in all file names:",
      len({p.split("-")[-2].split("_")[0] + p.split("_ses-")[1] for v in copies.values() for p in v}))
print("pairs whose two files hold the same subject_id:",
      sum(len({r["subject"]["subject_id"] for r in recordings if r["digest"] == d}) == 1 for d in copies))''')
rep(7,("the paper's values pool two runs per fly, the dandiset holds the second only.","the paper's values pool two runs for 8 of the 9 flies, the dandiset holds the later run only."))
app(7,'''print("the conversion code (lib/matlab/utils/BuildDANDIDataset.m), its loop over runs and the name of each file:")
code = ts.fetch("lib/matlab/utils/BuildDANDIDataset.m").decode().splitlines()
print(*("  " + l.strip() for l in code if "length(runDetails)" in l or "nwbExport(" in l), sep="\\n")''')
rep(9,("# Nothing in a file says what the stimuli are: the epoch names are Stim1 and Stim2, whatever the group.",
"# The files name the symmetry group and the reversals (x, t, c), and not the patterns or S1 to S24."))
app(10,'''summary = ts.requests.get(f"{ts.API}/dandisets/{ts.DANDISET_ID}/versions/{ts.DANDISET_VERSION}/", timeout=60).json()["assetsSummary"]
print("the archive's summary of this version:", {k: summary[k] for k in ("numberOfFiles", "numberOfSubjects")})''')
rep(16,('''print("folders of the edge-tile recordings:", sorted({p.split("/")[1] for p in paths if p.startswith("raw_data/") and "/movingEdges_nosymm_1/" in p
                                                     and not p.startswith("raw_data/xtplot")}), "; strain in the dandiset:", {r["subject"]["strain"] for r in unique})''',
'''print("folder of the edge-tile recordings, by group:", {g: sorted({p.split("/")[1] for p in paths if p.endswith("/respdata.mat") and f"/movingEdges_{g}/" in p})
                                                       for g in ts.GROUPS})
print("strain in the dandiset:", {r["subject"]["strain"] for r in unique})'''))
rep(19,("Judged by the share of splits, the claim would hold.","With no fly dropped (n = 15) the claim's own seed gives p = 0.22 (mean 3.31), so the outcome also depends on the choice of flies. Judged by the share of splits, the claim would hold."))
rep(find('**Result: reproduced.** Twenty-two stimuli give'),("because the dandiset lacks one of their two runs, and agree exactly with the run it does hold","because the dandiset lacks the first of two runs for 8 of their 9 flies, and agree exactly with the later run, which it does hold"))
app(123,'''print("networks with a positive metric for S14:",
      {t: f"{int(np.sum(ts.network_metric(networks, 'S14', t) > 0))} of {len(ts.network_metric(networks, 'S14', t))}" for t in ts.TRAINING})''')
rep(127,('''print("\\nsawtooth, 4 channels, 1 layer''','''share = {(s, c, t, l): mad.loc[(s, c, t), l] / min(mad.loc[(s, c, n), 1] for n in ts.TRAINING[:2])
         for s in ("light edges", "sawtooth") for c in (2, 4) for t in ts.TRAINING[2:] for l in (1, 2, 3, 4)}
print("MAD as a share of the bound, the four largest of 32:", {k: round(share[k], 3) for k in sorted(share, key=share.get)[:-5:-1]})
print("\\nsawtooth, 4 channels, 1 layer'''))
rep(128,("The fall with depth is not steady","A second case passes only narrowly: phase randomized training with 4 channels and 1 layer on the sawtooth has a MAD of 5.36, 98% of the bound of 5.46. The fall with depth is not steady"))
app(137,'''print(f"\\ntime from the start of loading to here: {time.time() - started:.0f} s")''')
rep(139,("- S15 and S16 rest on one run per fly, where the paper pooled two.","- S15 and S16 rest on one run per fly, where the paper pooled two for 8 of the 9 flies."),
("Under the first of them the sinusoid fails the paper's test by chance.","Under the first of them the sinusoid fails the paper's test (p = 0.046), and with no fly dropped it passes (p = 0.22)."),
("- Every recording is in it twice, so its 220 files are 110 recordings.","- Every recording is in it twice, so its 220 files are 110 recordings. The two copies carry the same fly number and session time in their names, and the same subject_id."),
("- Nothing in it says what the stimuli are. The names and patterns are only in the repository.","- It names the symmetry group of the stimuli and the reversals, and not their patterns or which of S1 to S24 they are. Those are only in the repository."),
("The folders of the same recordings in the repository are named Nathan_IsoD1.","In the repository the recordings of all 12 groups are in a folder named Nathan_IsoD1."))
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
E
python3 $TMPDIR/nb.py && git diff --stat && time python tools/entry.py all entries/wu-2025 2>&1 | tail -20; python3 - <<'E'
import json
nb=json.load(open('executed/wu-2025/reproduce_wu_2025.ipynb'))
for i in (1,6,7,9,10,16,18,123,127,137):
    print('=====',i)
    for o in nb['cells'][i]['outputs']: print(''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))[-2600:])
E
date -u
```

```
entries/wu-2025/reproduce_wu_2025.ipynb |  52 ++-
 tools/build_site.py                     | 645 +++++++++++++++++++++++---------
 tools/site_assets/app.css               |  38 +-
 tools/site_assets/list.js               |  31 +-
 4 files changed, 550 insertions(+), 216 deletions(-)
Installed kernelspec registry-wu-2025 in executed/wu-2025/.venv/share/jupyter/kernels/registry-wu-2025
0 error(s)
pass  reproduce_wu_2025.ipynb  (231 s)

real	4m7.874s
user	3m26.496s
sys	0m10.326s
===== 1
dandiset 001063, version 0.250125.0601: 220 files read in 44 s, 110 different recordings

repository ClarkLabCode/TimeReversalSymmetry at 7ebd6d6 read; 51 s in all

===== 6
220 files, 110 different recordings, copies of each: Counter({2: 110})
one pair:
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import yaml,difflib
t=open('attempts/wu-2025-01.yaml').read(); d=yaml.safe_load(t)
for w in range(96,112):
    o=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)
    x=[l for l in difflib.unified_diff(t.splitlines(),o.splitlines(),lineterm='',n=0) if l[0] in '+-']
    print(w,len(x)); 
    if len(x)<20: print('\n'.join(x))
E
python3 $TMPDIR/d.py; grep -n "hash\b\|def .*hash\|README" tools/entry.py | head -20
```

```
96 733
97 650
98 511
99 359
100 4
--- 
+++ 
-  id: "001063"
+  id: '001063'
101 211
102 430
103 502
104 612
105 690
106 746
107 764
108 775
109 812
110 861
111 872
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
P='attempts/wu-2025-01.yaml'
d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}; F=d['findings']
def rep(x,k,a,b):
    assert x[k].count(a)==1,(a,x[k].count(a)); x[k]=x[k].replace(a,b)
n=0
for o in d['outcomes']:
    dv=o.get('deviations',[])
    for i,s in enumerate(dv):
        old='S15 and S16 lack one of the two runs per fly that the paper pooled.'
        if old in s: dv[i]=s.replace(old,'S15 and S16 have one run per fly in the dandiset, where the paper pooled two for 8 of the 9 flies.'); n+=1
print('deviations reworded',n)
rep(O['stimulus-label-link'],'notes','because the dandiset lacks one of their two runs, and agree exactly with the run it holds','because the dandiset lacks the first of two runs for 8 of their 9 flies, and agree exactly with the later run, which it holds')
rep(O['fig1e-sinusoid-obeys-symmetry'],'notes','Judged by the share of splits, the claim would hold.',"With no fly dropped (n = 15) the claim's own seed gives p = 0.22 (mean 3.31), so the outcome also depends on the choice of flies. Judged by the share of splits, the claim would hold.")
rep(O['fig7ij-depth-restores-symmetry'],'notes','The fall with depth is not steady','A second case passes only narrowly: phase randomized training with 4 channels and 1 layer on the sawtooth has a MAD of 5.36, 98% of the bound of 5.46. The fall with depth is not steady')
F[0]['statement']+=' The copies can be found from the file names: both files of a pair carry the same fly number and session time, and they hold the same subject_id. Keeping one file for each fly number and session time leaves the 110 recordings.'
rep(F[1],'statement','The conversion code writes both runs of a fly to one file name, which would explain it.','The conversion code (BuildDANDIDataset.m) names a file by the stimulus group and the fly, without the time of the run, so a second run of a fly would overwrite the first. That would explain it.')
rep(F[3],'statement','Nothing in the files says what the stimuli are. The epochs are named Stim1 and Stim2 in every group, with no link to S1 to S24 of the paper and no description of the patterns, and /stimulus is empty.','The files do not say what the patterns of the stimuli are, or which of S1 to S24 of the paper they are. The session description names the symmetry group (such as T,XC,XCT), and the epochs are named Stim1 and Stim2 in every group, with suffixes for the reversals (x, t, c). /stimulus is empty.')
rep(F[7],'statement','and the remaining recordings, those of the dandiset among them, under Nathan_IsoD1.','and the remaining recordings, those of all 12 groups of the dandiset among them, under Nathan_IsoD1.')
r1=d['verifications'][0]
r1['reviewed']+=' The cell numbers in the reasons of this round are those of the first notebook. Cells were added after it, so they do not match the present one (its cell 17 is now cell 18, and its cell 43 is now cell 55).'
e=next(r for r in r1['results'] if r['claim']=='fig1e-sinusoid-obeys-symmetry')
e['reason']='Outcome given as "reproduced, open to dispute (B1)". '+e['reason']

G="The outcome is supported by its tagged cell."
S=G+" (B2) Resolved. Every Figure 6 and 7 outcome carries the qualification."
R={c:(G,'No change.') for c in O}
for c in O:
    if c.startswith(('fig6','fig7')): R[c]=(S,'No change.')
runs='No change of outcome. The deviation on the runs now says that the paper pooled two runs for 8 of the 9 flies.'
rr=' "S15 and S16 rest on one run per fly, where the paper pooled two." Cell 7 shows two runs for 8 of the 9 flies and one for the ninth. The deviations worded "one of the two runs per fly" share the slip.'
for c,o in O.items():
    if any('for 8 of the 9 flies' in s for s in o.get('deviations',[])): R[c]=(G+rr,runs)
R['stimulus-label-link']=(G,'No change of outcome. The conclusion and the notes now say that the dandiset lacks the first of two runs for 8 of the 9 flies.')
R['fig1e-sinusoid-obeys-symmetry']=("I now agree with not_reproduced, seed sensitive. In round 1 I gave \"reproduced, open to dispute\", because the criterion does not say which split decides. The quoted rule (the claim's own seed decides) settles that. Cell 18 gives p = 0.046 for that seed, and 0.47, 0.095, 0.69 and 0.27 for the other four. The caveats are now stated. The outcome is not evidence against the paper. Cell 18 also shows that, with no fly dropped, the claim's own seed gives p = 0.22 (n = 15). The conclusion omits this. It is further evidence that the outcome is fragile.",
 "The conclusion, the notes and the summary now give the result with no fly dropped (p = 0.22, n = 15). Outcome unchanged.")
R['figs2a-drifting-sawtooth']=(G+' It holds only with one outlying fly removed, and says so. (B3) Resolved. Cell 30 also shows that one fly (-47.2) decides it.','No change.')
R['fig4b-s20-time']=(G+" It holds only under the code's correction, and says so.",'No change.')
R['fig5a-many-break-time']=(G+" It holds only under the code's correction, and says so."+rr,runs)
R['fig5a-contrast-symmetric-stimuli-break-time']=('The partial outcome holds (cell 73): S4 has corrected p = 0.092.','No change.')
R['fig5b-strongest-contrast-time-net-zero']=('The partial outcome holds (cell 76): the sixth response is S8.','No change.')
R['fig5d-symmetry-model-time']=('The partial outcome holds (cell 87): r2 = 0.210, below the lower bound of 0.227.'+rr,runs)
R['fig6-models-same-direction-as-flies']=(S+' (B11) Resolved in cell 114.','No change.')
R['fig7dg-s14-training']=(S+' "none of the 500 has a positive metric". Cells 103 and 123 print the share positive as 0.00, rounded to two decimals. One or two positive networks of 500 would also print as 0.00. Print the count, or write "at least 99%". The outcome is unaffected.',
 'The cell now prints the count of networks with a positive metric. It is 0 of 500 for Gaussian training, so the sentence stands, here and in finding 12. Outcome unchanged.')
R['fig7ij-depth-restores-symmetry']=("The partial outcome holds (cell 127): 31 of 32 cases. A second case passes only narrowly. Phase randomized training with 4 channels and 1 layer on the sawtooth has a MAD of 5.36 against a bound of 5.46 (cells 125 and 127). The conclusion presents the Gaussian case as the only exception and does not mention this.",
 'The conclusion and the notes now give the narrow case, and the cell prints the four cases closest to or above their bound (0.982 of the bound for this one, 0.399 for the next). Outcome unchanged.')
d['verifications'].append({
 'date':'2026-12-28','kind':'agent','by':r1['by'],
 'reviewed':"Round 2. The full executed notebook after the round-1 revision, with its conclusions and summary, the README, the helper module, the claims file and this record. Its report is transcripts/wu-2025/verifier-2-report.md. The verifier did not have docs/protocol.md and took its seed rule as this record quotes it, and it did not recheck statements that rest on the SI alone. Cell numbers are those of the round-2 notebook, which the revision keeps. Points on no single claim were answered as follows. Folder names of the recordings, the notebook now prints them for all 12 groups (Nathan_IsoD1 for each). README, the time is corrected to about four minutes, and the notebook prints the total. Finding 5, the cell now prints the archive's summary (184 subjects). Finding 4, reworded, as the files do name the symmetry group and the reversals. Finding 2, the cell now prints the line of the conversion code that names each file. Round-1 record, a note on the cell numbers and the verifier's own wording of its fig1e outcome were added to that round.",
 'results':[{'claim':c,'agrees':True,'outcome':O[c]['outcome'],'reason':R[c][0],'response':R[c][1]} for c in O],
 'findings':[{'finding':1,'agrees':True,
  'reason':'The cell shows it. It prints 220 files, 110 different recordings and two copies of each. That an analysis of every file counts each fly twice follows directly. critical is right: one recording deposited as two is a named case of the definition, and no error or odd value would warn a user who pools all files. One qualification: the duplication can be found from the names. Both paths of the printed pair carry the same fly number and session time, and cell 10 shows only 110 subject ids across the 220 files. The finding could say this, as it gives users a way to remove the copies.',
  'response':'Severity kept. The finding now says how to find the copies from the file names, and the cell checks it: the names match in all 110 pairs, and fly number with session time takes 110 different values.'}]})
o=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True).replace("id: '001063'",'id: "001063"',1)
open(P,'w').write(o)
R='entries/wu-2025/README.md'; s=open(R).read()
a='It takes about five minutes, most of it streaming the files.'; assert a in s
s=s.replace(a,'It takes about four minutes, and its last lines print the time it took.')
a='It fails under the seed the protocol fixes (p = 0.046) and holds under four others,'; assert a in s
s=s.replace(a,'It fails under the seed the protocol fixes (p = 0.046) and holds under four others, holds under that seed when no fly is dropped (p = 0.22),')
open(R,'w').write(s)
E
python3 $TMPDIR/rec.py; sed -i 's/runtime_minutes: 5/runtime_minutes: 4/' entries/wu-2025/entry.yaml
git diff --word-diff=porcelain attempts/wu-2025-01.yaml | grep '^-' | head -60
grep -n "—\|\brather\b" attempts/wu-2025-01.yaml entries/wu-2025/* | head; grep -n "its last\|time from" entries/wu-2025/README.md
( python tools/entry.py all entries/wu-2025 2>&1 | tail -8 ) & 
ls tools | grep -i "valid\|check\|test"; ls tests 2>/dev/null | head; wait; date -u
```

```
deviations reworded 10
--- a/attempts/wu-2025-01.yaml
-one
-their
-runs,
-run
-lack
-of the two runs
-that
-pooled.
-lack
-of the two runs
-that
-pooled.
-lack
-of the two runs
-that
-pooled.
-lack
-of the two runs
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
git status --short | grep -v '^??'; git status --short entries attempts questions; git diff --stat -- entries attempts
python3 - <<'E'
import json,re,yaml
nb=json.load(open('executed/wu-2025/reproduce_wu_2025.ipynb'))['cells']
print('errors',sum(o['output_type']=='error' for c in nb for o in c.get('outputs',[])))
num=lambda t:[x for x in re.findall(r'-?\d+\.\d+(?:e-?\d+)?',t)]
allout=''
for c in nb:
    for o in c.get('outputs',[]): allout+=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))+'\n'
vals=[abs(float(x)) for x in re.findall(r'-?\d+\.?\d*(?:e[-+]?\d+)?',allout)]
def ok(x):
    d=len(x.split('.')[1]); v=abs(float(x))
    return any(abs(v-w)<=.5001*10**-d or abs(v/100-w)<=.5001*10**-(d+2) for w in vals)
for i,c in enumerate(nb):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and '**Result' in s:
        bad=[x for x in num(s) if not ok(x)]
        if bad: print(i,bad)
print(''.join(nb[137]['outputs'][-1]['text'])[-60:])
d=yaml.safe_load(open('attempts/wu-2025-01.yaml'))
v=d['verifications'][1]; print(len(v['results']),all(r['agrees'] for r in v['results']),v['findings'][0]['finding'])
E
python tools/entry.py check entries/wu-2025; python tools/entry.py hash entries/wu-2025; grep hash executed/wu-2025/.clean-run.json
```

```
M attempts/wu-2025-01.yaml
 M entries/wu-2025/README.md
 M entries/wu-2025/entry.yaml
 M entries/wu-2025/reproduce_wu_2025.ipynb
 M tools/build_site.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
 M attempts/wu-2025-01.yaml
 M entries/wu-2025/README.md
 M entries/wu-2025/entry.yaml
 M entries/wu-2025/reproduce_wu_2025.ipynb
 attempts/wu-2025-01.yaml                | 358 ++++++++++++++++++++++++++++----
 entries/wu-2025/README.md               |   4 +-
 entries/wu-2025/entry.yaml              |   2 +-
 entries/wu-2025/reproduce_wu_2025.ipynb |  52 +++--
 4 files changed, 359 insertions(+), 57 deletions(-)
errors 0
118 ['99.6']
R[S]|: 0.226

[... 7 more lines not kept]
```

**Agent**

No outcome changed in round 2. The verifier agreed with all 38: 33 reproduced, 4 partially reproduced and 1 not reproduced. I proposed no changes, so a third round isn't needed. The entry re-ran cleanly (0 errors, 224 s), and the conclusions match the new outputs.

**Outputs added to the notebook**
- **fig7dg:** the cell now prints the count behind "none of the 500". It is 0 of 500 Gaussian networks, so the sentence stands.
- **fig7ij:** the conclusion now mentions the second case, which passes only narrowly (5.36 against a bound of 5.46, or 98% of it).
- **fig1e:** the conclusion now says that keeping every fly gives p = 0.22 (n = 15) under the claim's own seed. The result therefore depends on the choice of flies as well as on the seed.
- **Problems in the dataset:** the cells now print:
  - the repository folder for all 12 stimulus groups (`Nathan_IsoD1` each time);
  - the archive's own count of 184 subjects;
  - the line of conversion code that names each file.

**Wording corrected**
- **S15 and S16:** the paper pooled two runs for 8 of the 9 flies, not for all of them. This is fixed in the conclusions, the summary and ten deviations.
- **Finding 4:** the files do name the symmetry group and the reversals. What they lack is the patterns and the link to S1 to S24.
- **README:** the running time is now given as about four minutes, and the claim that most of it is streaming is gone.
- **Round-1 record:** it now notes that its cell numbers are from the first notebook, and it quotes the verifier's own "reproduced, open to dispute" for fig1e.

**Critical finding (every recording is in the dandiset twice)**

The verifier agreed with the `critical` rating, so it stays. The finding now explains how to remove the copies: both files of a pair carry the same fly number and session time, which I checked for all 110 pairs.

**Not done**
- **Network training, test split and possible leakage:** these still can't be checked, because the predictions are not in the repository and the training images are closed.
- **MATLAB seed 14 split:** still not emulated; the verifier accepts that the outcome doesn't need it.
- **SI-only statements:** the verifier could not recheck statements that rest on the SI alone, and the record says so.
- **Questions for a reader:** none added, as the verifier found no misreading that changes a test.

I did not commit or push. The three modified files under `tools/` were there before this run, and I left them alone.

## End of run

20 turns, 11 minutes, $1.61 at API prices, result: success.
