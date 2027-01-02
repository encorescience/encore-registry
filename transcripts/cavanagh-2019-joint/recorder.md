# cavanagh-2019-joint · recorder · run 53302937956

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; ls transcripts/cavanagh-2019-joint; python tools/readme_row.py cavanagh-2019-joint; ls summaries | head; cat $(ls summaries/*.md | head -3); wc attempts/cavanagh-2019-joint-01.yaml claims/cavanagh-2019-joint.yaml transcripts/cavanagh-2019-joint/*.md
```

```
<persisted-output>
Output too large (39.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results/bzhjen0me.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('ds005114' in str(v) for v in o.values() if isinstance(v,(str,int))): print(json.dumps(o,indent=1)[:5000])
        else:
            for k,v in o.items():
                if 'ds005114' in k: print(k,json.dumps(v,indent=1)[:5000])
                else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
cat claims/cavanagh-2019-joint.yaml
```

```
<persisted-output>
Output too large (55.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results/btnhaw2bx.txt

Preview (first 2KB):
# Claims for Cavanagh et al. (2019), Brain Imaging and Behavior, doi:10.1007/s11682-019-00171-y,
# "Joint analysis of frontal theta synchrony and white matter following mild traumatic brain injury".
# Data in OPENNEURO:ds005114.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md. The dataset's files were not opened; what its archive page says
# was read only as quoted in papers/match/openneuro-ds005114.yaml.
#
# Text read: the full text as served by PubMed Central (PMC6992511, JATS flattened), main text with
# Methods, Tables 1 to 3, footnote and figure legends. NOT READ: the supplement (Supplemental Figures 1 to
# 11, Supplemental Table 1), which is cited but was not supplied and could not be fetched. The main text
# states in words every result that a claim below takes from it. What is lost is the flow diagrams
# (Supplemental Figures 1 to 3, the N of each analysis), the numbers behind the FA null results
# (Supplemental Figure 8), the posterior electrode sites (Supplemental Figure 11) and the TOPF
# correlations (Supplemental Figure 10). The behavioral shift index (Supplemental Table 1) has no result in
# the main text, so it has no claim. No PDF or figure image was at hand, so values shown only inside
# figures are not given here.
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/cavanagh-2019-joint-01.yaml
```

```
<persisted-output>
Output too large (81.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results/b4p1l0fck.txt

Preview (first 2KB):
schema_version: 3
id: cavanagh-2019-joint-01
datasets:
- archive: openneuro
  id: ds005114
  version: 1.0.0
  doi: 10.18112/openneuro.ds005114.v1.0.0
  relation: primary
paper: doi:10.1007/s11682-019-00171-y
date: '2027-01-02'
entry: cavanagh-2019-joint
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/cavanagh-2019-joint/author-report.md; for f in transcripts/cavanagh-2019-joint/*-report.md; do case $f in *author*) ;; *) echo "=== $f"; cat $f;; esac; done
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results/bcsyvn8zl.txt

Preview (first 2KB):
The attempt is finished: of the 33 claims, 18 are reproduced, 1 is partially reproduced, 6 are not reproduced and 8 are blocked. The entry's checks pass with 0 errors, the notebook runs cleanly and the handover package is built. I did not verify, commit or push anything.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| table1-sample-and-attrition | reproduced | all six counts exact |
| table1-groups-differ-premorbid-iq | reproduced | 105.38 vs 94.51, p = .0007 |
| table1-neuropsychology | reproduced | all means within tolerance |
| table2-injury-characteristics | reproduced (assumption) | motor vehicle share 48.1% vs 52% |
| fig1-more-symptoms-in-mtbi | reproduced | group F values identical to Table 3 |
| table3-only-nsi-converges | reproduced | NSI interaction p = .009 |
| rivermead-no-change | reproduced | ANOVA p = .885 |
| table3-questionnaire-reliability | reproduced | 7 of 7 within tolerance |
| nsi-dimensions-correlated | reproduced | all four readings agree |
| fig3b-slower-rt-in-mtbi | **not reproduced** | p = .097 |
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results; head -c 29000 $D/bzhjen0me.txt
```

```
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results; tail -c +29001 $D/bzhjen0me.txt
```

```
recording deposited as two as critical, but two cells from one
field are a milder case, rated minor; 116 SHA-256 values do not fit in the
notebook's header, so the first code cell prints them; reading only what is
needed was much slower than reading whole files into memory, as the small data
streams are scattered through each file; and the supplement's bucket gives no
object version, so it was pinned by hash.
=== docs/pilot-notes/aimon-2019-01.md
# aimon-2019, Aimon et al. 2019

Four claims reproduced on the dataset and 21 blocked, 14 for insufficient
metadata and seven for missing data; the two claims on data elsewhere are
counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths
in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the
two-photon data of Mann and colleagues cannot be identified. Two outcomes rest
on an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take
the inverted V and claw-like shapes from the colours the paper's code gives the
components, as the shapes could not be judged from the maps. The first
verification round agreed with 25 of the 27 outcomes and gave
`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`
as blocked where the record had reproduced and not reproduced; the author kept
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results; head -c 29000 $D/btnhaw2bx.txt
```

```
# Claims for Cavanagh et al. (2019), Brain Imaging and Behavior, doi:10.1007/s11682-019-00171-y,
# "Joint analysis of frontal theta synchrony and white matter following mild traumatic brain injury".
# Data in OPENNEURO:ds005114.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md. The dataset's files were not opened; what its archive page says
# was read only as quoted in papers/match/openneuro-ds005114.yaml.
#
# Text read: the full text as served by PubMed Central (PMC6992511, JATS flattened), main text with
# Methods, Tables 1 to 3, footnote and figure legends. NOT READ: the supplement (Supplemental Figures 1 to
# 11, Supplemental Table 1), which is cited but was not supplied and could not be fetched. The main text
# states in words every result that a claim below takes from it. What is lost is the flow diagrams
# (Supplemental Figures 1 to 3, the N of each analysis), the numbers behind the FA null results
# (Supplemental Figure 8), the posterior electrode sites (Supplemental Figure 11) and the TOPF
# correlations (Supplemental Figure 10). The behavioral shift index (Supplemental Table 1) has no result in
# the main text, so it has no claim. No PDF or figure image was at hand, so values shown only inside
# figures are not given here.
# Table 3 drops the decimal point of some p values ("p=78"); they are recorded as 0.78 and so on. The quote
# checker reports 0.18, 0.33 and 0.82 as not found for that reason; they were confirmed by reading.
#
# Code read: the paper says "Data and code for this experiment are available on the PRED+CT website:
[... 521 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results; tail -c +29001 $D/btnhaw2bx.txt
```

```
ext and the script is not in the folder;
    readings are p < 0.05 and p < 0.01. Theta is 4 to 8 Hz (Introduction). Reproduced when a
    significant cluster with B above A covers part of 300 to 600 ms at 4.5 Hz and the largest mean
    difference (B minus A) from 0 to 1000 ms lies from 4 to 8 Hz. Partially reproduced when only the first
    holds. Both readings of O1 are run.
- id: fig4eg-theta-synchrony-cue-effect
  statement: >-
    B cues evoked more medio-lateral phase synchrony (FCz with F5 and F6) than A cues, dominant at 4.5 Hz in a
    slightly later window than power, 400 to 700 ms.
  source: Results, Identifying the Functional EEG Network, paragraph 1; Figure 4E to 4G
  quote: >-
    Bilateral ISPC was similarly dominant at 4.5 Hz within a slightly later time window
  criterion: >-
    As fig4ac-theta-power-cue-effect, with ISPC averaged over FCz-F5 and FCz-F6 (s6). Reproduced when a
    significant cluster with B above A covers part of 400 to 700 ms at 4.5 Hz and the largest mean difference
    from 0 to 1000 ms lies in the theta band, 4 to 8 Hz. Partially reproduced when only the first holds.
    The time of the largest difference at 4.5 Hz is given for ISPC and for power, to show which is later. The
    readings of the cluster-forming threshold and of O1 are run.
- id: fig4d-theta-power-no-group-effect
  statement: >-
[... 395 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results; head -c 28000 $D/b4p1l0fck.txt
```

```
schema_version: 3
id: cavanagh-2019-joint-01
datasets:
- archive: openneuro
  id: ds005114
  version: 1.0.0
  doi: 10.18112/openneuro.ds005114.v1.0.0
  relation: primary
paper: doi:10.1007/s11682-019-00171-y
date: '2027-01-02'
entry: cavanagh-2019-joint
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-21
  runner:
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results; tail -c +28001 $D/b4p1l0fck.txt | head -c 28000
```

```
overy
  seed_sensitive: true
  measured: -0.198
  notes: mTBI r = -0.159, p = 0.39 (a) and r = -0.198, p = 0.28 (b), n = 32; controls r = 0.16, p = 0.44
    and r = -0.03, p = 0.89, n = 26. Over the seeds +0 to +4000 the mTBI r is -0.16, -0.01, -0.34, -0.16,
    -0.10 (a) and -0.20, -0.04, -0.26, -0.10, -0.08 (b). Reading (a) with +2000 (p = 0.059) has the paper's
    value and would be partially reproduced. The direction is the paper's in all ten runs. The mean of
    55 draws gives -0.22 and -0.23. With 32 patients an r of -.34 has p = 0.057. The measured value is
    reading (b). The left synchrony the authors deposited gives r = -0.29, p = 0.135 in 28 patients and
    r = -0.02 in 24 controls. A second ICA solution gives the same outcome at the claim's seed.
  deviations:
  - The blink components the authors chose by hand are not available; both automatic rules of APPLE_DPX.m
    were run.
  - The VEOG is set to zero mean in each epoch before rule (a). The deposited recordings are not high-passed,
    and the rule finds no blink in the raw VEOG.
  - The ICA is infomax solved by Picard's algorithm on about 60,000 samples per recording, not EEGLAB's
    runica on all. It has several solutions for a recording, and another starting point changes the left
    synchrony of a recording by 0.005 (median; 0.14 at most). The numerical routines are held fixed, as
    rounding alone can send a recording to another solution.
  - Bad channels are interpolated with EEGLAB's own spline formula (1 minus the distance between two sites
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results; tail -c +56001 $D/b4p1l0fck.txt
```

```
as bY, the reverse of the task program. The result
      depends on the slip, and the conclusion should say so (B7). Cell 4 says the probe shares are those
      of the Methods; they are bX 10.3% and bY 8.3%, against 12.5% and 5% (B11).
    response: The conclusion, the summary and the notes now say that the result depends on the slip. The
      data check gives the shares under both sets of codes (10.3 and 8.3%, 12.5 and 6.2%) and no longer
      says that they are those of the Methods.
  - claim: table3-task-reliability-range
    agrees: true
    outcome: not_reproduced
    reason: 3 of 8 values are in tolerance under (a) and 4 under (b); five are needed. With the rows exchanged
      it is 6 of 8 (cell 43).
    response: No change.
  - claim: fig4ac-theta-power-cue-effect
    agrees: true
    outcome: reproduced
    reason: The cluster holds in 18 of 20 runs, and the peak lies in 4 to 8 Hz in all 20. Seed +4000 fails
      at forming p < .05 (p = 0.064 and 0.066) (cell 50). Three recordings exceed 10 dB (B5).
    response: Changed to partially_reproduced. All EEG results were computed again after the interpolation
      was corrected (see fig4eg-theta-synchrony-cue-effect). The cluster now holds in all 20 tests, but
      the largest difference lay just below the band at the claim's seed. Variants were added with the
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results; head -c 20000 $D/bcsyvn8zl.txt
```

```
The attempt is finished: of the 33 claims, 18 are reproduced, 1 is partially reproduced, 6 are not reproduced and 8 are blocked. The entry's checks pass with 0 errors, the notebook runs cleanly and the handover package is built. I did not verify, commit or push anything.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| table1-sample-and-attrition | reproduced | all six counts exact |
| table1-groups-differ-premorbid-iq | reproduced | 105.38 vs 94.51, p = .0007 |
| table1-neuropsychology | reproduced | all means within tolerance |
| table2-injury-characteristics | reproduced (assumption) | motor vehicle share 48.1% vs 52% |
| fig1-more-symptoms-in-mtbi | reproduced | group F values identical to Table 3 |
| table3-only-nsi-converges | reproduced | NSI interaction p = .009 |
| rivermead-no-change | reproduced | ANOVA p = .885 |
| table3-questionnaire-reliability | reproduced | 7 of 7 within tolerance |
| nsi-dimensions-correlated | reproduced | all four readings agree |
| fig3b-slower-rt-in-mtbi | **not reproduced** | p = .097 |
| fig3a-accuracy-not-different | **not reproduced** | groups differ, p = .011 |
| table3-no-control-specific-deficit | reproduced | accuracy near the threshold, p = .069 |
| table3-task-reliability-range | **not reproduced** | 3 or 4 of 8 within tolerance; 6 if the RT and accuracy rows are exchanged |
| fig4ac-theta-power-cue-effect | reproduced (seed-sensitive) | cluster p = .016 to .018 |
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162c6509-8108-4687-b583-c7feff76613c/tool-results; tail -c +20001 $D/bcsyvn8zl.txt
```

```
ich the notebook does not mention.

4. **[affects a conclusion] TOPF and FrSBe change (cells 76 and 77).**
   - In the mTBI patients of the joint ICA, r = -0.49, p = 0.009, n = 27. Among all mTBI patients, p = 0.33.
   - The criterion says not reproduced when any test has p < 0.05, so the choice of sample could decide the claim without any FA data.
   - The paper's sentence sits in the joint ICA section, which favors the 61-participant sample. This needs more weight than "decides no outcome".

5. **[affects a conclusion] Extreme power values remain in the data (cells 50 and 64).**
   - Participant 3026 has -26.4 dB at session 2, and three recordings exceed 10 dB.
   - Without 3026, mTBI power reliability rises from about 0.10 to 0.42 to 0.46, still far from 0.85.
   - The group models for power (fig4d) were not rerun without these recordings. Extra noise makes a null result easier to obtain.

6. **[affects a conclusion] Recordings the authors marked "BAD" cannot be excluded.**
   - `STEP2_DPX_PostProc.m` skips sessions marked BAD in `QUALITY_CHECK.xlsx`, which is not deposited.
   - The notebook says the file is missing, but only as the blink list, not as an exclusion list.
   - Session 1 has 68 participants, as in the paper. Sessions 2 and 3 cannot be confirmed.

7. **[affects a conclusion] The code slip on bX probes (cells 11, 12 and 41).**
   - Code 62 is scored as bX and 63 as bY, the reverse of the task program. I confirmed the slip in STEP2 and `BEH_DPX.m`.
   - Using the scripts' codes as the main analysis follows the claims file. But the "no control-specific deficit" result depends on the slip, and the conclusion should say so.
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B3 -A25 'ds005114' targets/dandisets.json | head -80; ls -la targets; cat transcripts/cavanagh-2019-joint/author-revise-{1,2,3}-report.md; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
```

```
total 14840
drwxr-xr-x  2 runner runner    4096 Jan  2 13:20 .
drwxr-xr-x 19 runner runner    4096 Jan  2 13:20 ..
-rw-r--r--  1 runner runner  237365 Jan  2 13:20 contributors.yaml
-rw-r--r--  1 runner runner  102352 Jan  2 13:20 crcns.json
-rw-r--r--  1 runner runner  327650 Jan  2 13:20 dandisets.json
-rw-r--r--  1 runner runner   45619 Jan  2 13:20 description_papers.yaml
-rw-r--r--  1 runner runner  225038 Jan  2 13:20 dryad.json
-rw-r--r--  1 runner runner  708887 Jan  2 13:20 ebrains.json
-rw-r--r--  1 runner runner   20966 Jan  2 13:20 ebrains_choices.yaml
-rw-r--r--  1 runner runner   57052 Jan  2 13:20 figshare.json
-rw-r--r--  1 runner runner 1627575 Jan  2 13:20 openneuro.json
-rw-r--r--  1 runner runner 7420531 Jan  2 13:20 osf.json
-rw-r--r--  1 runner runner 2437669 Jan  2 13:20 physionet.json
-rw-r--r--  1 runner runner    2620 Jan  2 13:20 pilot.yaml
-rw-r--r--  1 runner runner   62640 Jan  2 13:20 reuse.yaml
-rw-r--r--  1 runner runner    1778 Jan  2 13:20 reuse_datasets.json
-rw-r--r--  1 runner runner 1611235 Jan  2 13:20 sparc.json
-rw-r--r--  1 runner runner  267659 Jan  2 13:20 zenodo.json
The round-1 revision is finished. The verifier's concern about the EEG pipeline was right: I had made an error, and correcting it changed three outcomes. The notebook ran cleanly from a fresh environment (884 s, no errors), and the entry check passes. The notebook, README and attempt record agree on all 33 claims. Nothing is committed or pushed.
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ln 'not in .targets/dandisets\|CatalystNeuro' docs/pilot-notes/*.md | head; grep -l ds00 attempts/*.yaml | head; head -3 docs/pilot-notes/knierim-2000-02.md; ls summaries/cavanagh* docs/pilot-notes/cavanagh*; ls docs/agents; cat docs/agents/recorder.md | head -80
```

```
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/amjad-2025-01.md
docs/pilot-notes/amjad-2025-02.md
docs/pilot-notes/azcorra-2023-01.md
docs/pilot-notes/azcorra-2023-02.md
docs/pilot-notes/bouabid-2026-01.md
docs/pilot-notes/brezovec-2022-01.md
docs/pilot-notes/brezovec-2022-02.md
docs/pilot-notes/carcea-2021-01.md
docs/pilot-notes/chandravadia-2020-01.md
attempts/aerts-2018-01.yaml
attempts/alatorre-cruz-2022-01.yaml
attempts/aminoff-2015-01.yaml
attempts/anjum-2024-01.yaml
attempts/aubonnet-2026-01.yaml
attempts/bai-2025-01.yaml
attempts/bezmaternykh-2021-01.yaml
attempts/braboszcz-2017-01.yaml
attempts/brandmeyer-2020-01.yaml
attempts/brands-2024-01.yaml
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/cavanagh-2019-joint-01.md <<'E'
# cavanagh-2019-joint, Cavanagh et al. 2019

Sixteen claims reproduced on the dataset, two partially and seven not
reproduced, and eight blocked for missing data. Three outcomes rest on an
assumption: `table2-injury-characteristics`, on which free-text entries count
as motor vehicle accidents, `fig4ac-theta-power-cue-effect`, on the rule for
removing blink components, and `suppfig11-no-posterior-difference`, on the
sites CP3 and CP4, taken from the authors' revision script; nine EEG outcomes
are marked seed sensitive, as they depend on the random draw of A trials. The
first verification round agreed with 32 of the 33 outcomes and gave
`suppfig7-recovery-by-hemisphere` as not reproduced where the record had
reproduced. The second also agreed with 32 and gave that same claim, by then
not reproduced in the record, as reproduced; the author kept it and the
disagreement is recorded. The author then proposed `table3-eeg-reliability` as
not reproduced in place of partially reproduced, and a third round reviewed
that one claim and agreed. It pins version 1.0.0, the only published version.
The paper, "Joint analysis of frontal theta synchrony and white matter
following mild traumatic brain injury" (Brain Imaging and Behavior,
doi:10.1007/s11682-019-00171-y), follows 52 patients with sub-acute mild
traumatic brain injury (mTBI) and 32 controls over three sessions with
questionnaires, a dot pattern expectancy (DPX) task with EEG and, at the first
session, diffusion MRI, and reports more symptoms and slower responses in the
patients, frontal theta synchrony that predicts their recovery, and a joint
component of synchrony and fractional anisotropy (FA) that separates the
groups. The claims were written from the main text and the authors' scripts,
without the supplement or the figure images. The questionnaire, behavior and
EEG claims could be tested, behavior only as scored from the EEG triggers; the
joint ICA claims and the whole-brain FA comparison could not, and the claim on
clusters of abnormal FA was checked only at its last step, on the authors'
deposited counts. The group effects on the three questionnaires match Table 3
to the digits printed (F = 10.15, 13.06 and 15.21). The patients are not
significantly slower (p = 0.097) but are less accurate (p = 0.011), the
reverse of the paper, which fits a Table 3 with its RT and accuracy rows
exchanged. B cues evoke more theta power than A cues in all ten runs (two blink
rules by five seeds), but the largest difference lies at 3.95 Hz in the adopted
one, just below the 4 to 8 Hz asked for. The same effect on synchrony has no
significant cluster at the claim's seed (p = 0.100 and 0.317), though the mean
in the window is above zero. The group by session interaction of left synchrony
appears (p = 0.025 and 0.015) without the group effect, and in only three of
ten runs. Session 1 synchrony goes with recovery in the paper's direction in
all ten runs but weakly (r = -0.198, p = 0.28, against -.34), and the
reliability of power is 0.157 and 0.127 against .68 and .85, an outcome that is
fragile, as seven of ten runs would be partially reproduced. The result of no
deficit specific to control depends on a slip in the scripts' probe codes: the
group effect on accuracy has p = 0.069 with them and 0.033 with the codes of
the task program. Round 1 found that the left synchrony matched the authors'
deposited values poorly (r = 0.36 to 0.45); the cause was an error of the
attempt, which interpolated bad channels with another formula than EEGLAB's,
and correcting it changed three outcomes. Round 2 found that the EEG text
quoted numbers from another execution than the notebook it reviewed; the ICA
had stopped before converging and has several solutions, so the fit was made to
converge with fixed numerical routines, and two full runs then printed the same
numbers. The match with the deposited synchrony is now r = 0.75 and 0.79 under
the two blink rules with the draws averaged. The author asked a reader no
questions. The notebook ran in 22 minutes at first and 52 minutes at the end,
and no run failed.

Session 1 of participant 3013 is stored twice, as sub-036 and sub-037, with
the same checksum and identical events, so counting folders gives 91
participants where there are 90 (critical). In `events.tsv`, `trial_type` names
only 1954 of 9590 B cues and no bX probe: the other 7636 B cues are STATUS, and
the bX probes are labelled as bY onsets (2522 events) or STATUS (3876), so an
analysis by `trial_type` loses most B cues and takes bX probes for bY, while
the trigger codes in the value column are right (critical). The diffusion data
are missing, as the README says that MRI will be uploaded later, and no
participant's FA map is in the snapshot, which blocks the eight claims (major).
25 recordings have fewer than 240 of the 250 cues and 12 have fewer than 100,
one of them empty, and nothing in the files marks them as incomplete; the
authors' script merges second parts for some of these participants that are not
in the dataset (major). Session 1 of sub-056 and sub-079 has triggers of
another kind, which `events.tsv` labels as 1269 and 1271 cue onsets, five times
the number of trials, and the script that repaired them is not in the snapshot
(major). The other findings on the data are minor. The behavior files and
`QUALITY_CHECK.xlsx` are missing, and with the latter the list of blink
components and the mark of the sessions the authors left out. `channels.tsv`
gives no units, and `eeg.json` states a CPz reference for all recordings where
six have CPz as a recorded channel and lack T7 and T8. Participants 3008, 3022
and 3120 are in the authors' table and not in `participants.tsv`. In the
paper's code, script s1 stores accuracy first and RT second and s4b names them
the other way round; the scripts take trigger 62 as bX and 63 as bY, the
reverse of the task program; the 500 shuffles of the cluster test are commented
out in favor of a fixed threshold; and s6b pairs F5 with AF8 where the paper
has F6, which makes the group by session by laterality term significant. In the
paper, the t printed for the Rivermead is that of a slope over session and not
of the one-way ANOVA the Methods name, and TOPF, the estimate of pre-morbid IQ,
is reported not to correlate with the change in FrSBe, where the 27 mTBI
patients of the joint ICA with both scores give r = -0.49 (p = 0.009) and all
40 give r = -0.16 (p = 0.33). The questions put to the paper's authors are
whether the RT and accuracy rows of Table 3 are exchanged, whether the slip in
the probe codes was noticed, whether the list of blink components or the
preprocessed data can be deposited, which cluster test and threshold made
Figure 4, what the repeated and random terms of the mixed models were, whether
Table 3 rests on F6 or AF8, which posterior sites were compared, which injuries
make up the 52% of motor vehicle accidents, which participants entered the TOPF
correlation, and how the joint ICA was run.

The author's points on the protocol: it blocks any claim that depends on a
blocked one, though the deposited component maps would allow
`fig6d-fewer-voxels-in-mtbi` to be tested and show its pattern, and the numbers
went in the notes; it does not say whether an author's deposited results per
participant can test a claim, and they were used for the cluster claim and
recorded as a deviation; the rule for several readings is said not to apply to
claims of absence, but the criterion of `suppfig11-no-posterior-difference`
lists readings, and the criterion was followed with the sites of the authors'
script; it does not cover a script in the dataset that the reader never saw,
which was treated as the paper's code; it does not say what to do when the
claims file repeats an error of the authors' code, and the file's codes were
kept as the main test with the corrected ones as a variant; it does not say
which reading the five-seed check applies to when readings differ, and the
adopted one was used; and it does not cover using the paper's unversioned
shared folder for debugging, where eight participants' files were compared
while preparing and this was disclosed as not run in the notebook.
E
cat > summaries/cavanagh-2019-joint-01.md <<'E'
The paper's main findings held up only in part in this data, and its link between brain synchrony and white matter could not be tested because the dataset has no diffusion MRI. Patients with mild traumatic brain injury reported more symptoms than controls, as published. They were less accurate on the task but not significantly slower, the reverse of the paper, most likely because two rows of its results table were exchanged. Cues requiring control raised frontal theta power, peaking slightly below the expected band, but the matching rise in synchrony was not significant. Early synchrony predicted recovery only weakly (r = -0.20 against -0.34), and the EEG results shift with the random choice of trials and with blink removal, which the authors did by hand.
E
wc -w summaries/cavanagh-2019-joint-01.md; grep -nE '—|–|rather|\*\*' docs/pilot-notes/cavanagh-2019-joint-01.md summaries/cavanagh-2019-joint-01.md; git status --short; grep -n "seed_sensitive: true" attempts/cavanagh-2019-joint-01.yaml | wc -l; grep -c "assumed: true" attempts/cavanagh-2019-joint-01.yaml
```

```
126 summaries/cavanagh-2019-joint-01.md
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? docs/pilot-notes/cavanagh-2019-joint-01.md
?? scripts
?? summaries/cavanagh-2019-joint-01.md
10
5
```

**Agent calls Bash**

```bash
cat > summaries/cavanagh-2019-joint-01.md <<'E'
The paper's main findings held up only in part in this data, and its link between frontal theta synchrony and white matter could not be tested because the dataset has no diffusion MRI. Patients with mild traumatic brain injury reported more symptoms than controls, as published. They were less accurate on the task but not significantly slower, the reverse of the paper, probably because its table exchanges the two measures. Cues requiring control raised theta power, peaking just below the theta band, but not synchrony significantly. Early synchrony predicted recovery only weakly (r = -0.198 against -0.34), and the synchrony results shift with the random choice of trials and may depend on the authors' unpublished, hand-picked blink removal.
E
python - <<'E'
p='docs/pilot-notes/cavanagh-2019-joint-01.md'
s=open(p).read()
for a,b in [("questionnaires, a dot pattern expectancy (DPX) task with EEG and, at the first\nsession, diffusion MRI,","questionnaires, the DPX cue and probe task with EEG and, at the first session,\ndiffusion MRI,"),
 ("questions. The notebook ran in 22 minutes at first and 52 minutes at the end,\nand no run failed.","questions. The notebook ran in 22 minutes at first and 52 minutes at the end.")]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
E
wc -w summaries/cavanagh-2019-joint-01.md; awk 'length>80' docs/pilot-notes/cavanagh-2019-joint-01.md; cat docs/pilot-notes/cavanagh-2019-joint-01.md
```

```
118 summaries/cavanagh-2019-joint-01.md
# cavanagh-2019-joint, Cavanagh et al. 2019

Sixteen claims reproduced on the dataset, two partially and seven not
reproduced, and eight blocked for missing data. Three outcomes rest on an
assumption: `table2-injury-characteristics`, on which free-text entries count
as motor vehicle accidents, `fig4ac-theta-power-cue-effect`, on the rule for
removing blink components, and `suppfig11-no-posterior-difference`, on the
sites CP3 and CP4, taken from the authors' revision script; nine EEG outcomes
are marked seed sensitive, as they depend on the random draw of A trials. The
first verification round agreed with 32 of the 33 outcomes and gave
`suppfig7-recovery-by-hemisphere` as not reproduced where the record had
reproduced. The second also agreed with 32 and gave that same claim, by then
not reproduced in the record, as reproduced; the author kept it and the
disagreement is recorded. The author then proposed `table3-eeg-reliability` as
not reproduced in place of partially reproduced, and a third round reviewed
that one claim and agreed. It pins version 1.0.0, the only published version.
The paper, "Joint analysis of frontal theta synchrony and white matter
following mild traumatic brain injury" (Brain Imaging and Behavior,
doi:10.1007/s11682-019-00171-y), follows 52 patients with sub-acute mild
[... 92 more lines not kept]
```

**Agent**

Both files are written, and nothing is committed. `targets/dandisets.json` has no entry for ds005114, so the notes do not mention a CatalystNeuro conversion.

# cavanagh-2019-joint, Cavanagh et al. 2019

Sixteen claims reproduced on the dataset, two partially and seven not reproduced, and eight blocked for missing data. Three outcomes rest on an assumption: `table2-injury-characteristics`, on which free-text entries count as motor vehicle accidents, `fig4ac-theta-power-cue-effect`, on the rule for removing blink components, and `suppfig11-no-posterior-difference`, on the sites CP3 and CP4, taken from the authors' revision script; nine EEG outcomes are marked seed sensitive, as they depend on the random draw of A trials. The first verification round agreed with 32 of the 33 outcomes and gave `suppfig7-recovery-by-hemisphere` as not reproduced where the record had reproduced. The second also agreed with 32 and gave that same claim, by then not reproduced in the record, as reproduced; the author kept it and the disagreement is recorded. The author then proposed `table3-eeg-reliability` as not reproduced in place of partially reproduced, and a third round reviewed that one claim and agreed. It pins version 1.0.0, the only published version. The paper, "Joint analysis of frontal theta synchrony and white matter following mild traumatic brain injury" (Brain Imaging and Behavior, doi:10.1007/s11682-019-00171-y), follows 52 patients with sub-acute mild traumatic brain injury (mTBI) and 32 controls over three sessions with questionnaires, the DPX cue and probe task with EEG and, at the first session, diffusion MRI, and reports more symptoms and slower responses in the patients, frontal theta synchrony that predicts their recovery, and a joint component of synchrony and fractional anisotropy (FA) that separates the groups. The claims were written from the main text and the authors' scripts, without the supplement or the figure images. The questionnaire, behavior and EEG claims could be tested, behavior only as scored from the EEG triggers; the joint ICA claims and the whole-brain FA comparison could not, and the claim on clusters of abnormal FA was checked only at its last step, on the authors' deposited counts. The group effects on the three questionnaires match Table 3 to the digits printed (F = 10.15, 13.06 and 15.21). The patients are not significantly slower (p = 0.097) but are less accurate (p = 0.011), the reverse of the paper, which fits a Table 3 with its RT and accuracy rows exchanged. B cues evoke more theta power than A cues in all ten runs (two blink rules by five seeds), but the largest difference lies at 3.95 Hz in the adopted one, just below the 4 to 8 Hz asked for. The same effect on synchrony has no significant cluster at the claim's seed (p = 0.100 and 0.317), though the mean in the window is above zero. The group by session interaction of left synchrony appears (p = 0.025 and 0.015) without the group effect, and in only three of ten runs. Session 1 synchrony goes with recovery in the paper's direction in all ten runs but weakly (r = -0.198, p = 0.28, against -.34), and the reliability of power is 0.157 and 0.127 against .68 and .85, an outcome that is fragile, as seven of ten runs would be partially reproduced. The result of no deficit specific to control depends on a slip in the scripts' probe codes: the group effect on accuracy has p = 0.069 with them and 0.033 with the codes of the task program. Round 1 found that the left synchrony matched the authors' deposited values poorly (r = 0.36 to 0.45); the cause was an error of the attempt, which interpolated bad channels with another formula than EEGLAB's, and correcting it changed three outcomes. Round 2 found that the EEG text quoted numbers from another execution than the notebook it reviewed; the ICA had stopped before converging and has several solutions, so the fit was made to converge with fixed numerical routines, and two full runs then printed the same numbers. The match with the deposited synchrony is now r = 0.75 and 0.79 under the two blink rules with the draws averaged. The author asked a reader no questions. The notebook ran in 22 minutes at first and 52 minutes at the end.

Session 1 of participant 3013 is stored twice, as sub-036 and sub-037, with the same checksum and identical events, so counting folders gives 91 participants where there are 90 (critical). In `events.tsv`, `trial_type` names only 1954 of 9590 B cues and no bX probe: the other 7636 B cues are STATUS, and the bX probes are labelled as bY onsets (2522 events) or STATUS (3876), so an analysis by `trial_type` loses most B cues and takes bX probes for bY, while the trigger codes in the value column are right (critical). The diffusion data are missing, as the README says that MRI will be uploaded later, and no participant's FA map is in the snapshot, which blocks the eight claims (major). 25 recordings have fewer than 240 of the 250 cues and 12 have fewer than 100, one of them empty, and nothing in the files marks them as incomplete; the authors' script merges second parts for some of these participants that are not in the dataset (major). Session 1 of sub-056 and sub-079 has triggers of another kind, which `events.tsv` labels as 1269 and 1271 cue onsets, five times the number of trials, and the script that repaired them is not in the snapshot (major). The other findings on the data are minor. The behavior files and `QUALITY_CHECK.xlsx` are missing, and with the latter the list of blink components and the mark of the sessions the authors left out. `channels.tsv` gives no units, and `eeg.json` states a CPz reference for all recordings where six have CPz as a recorded channel and lack T7 and T8. Participants 3008, 3022 and 3120 are in the authors' table and not in `participants.tsv`. In the paper's code, script s1 stores accuracy first and RT second and s4b names them the other way round; the scripts take trigger 62 as bX and 63 as bY, the reverse of the task program; the 500 shuffles of the cluster test are commented out in favor of a fixed threshold; and s6b pairs F5 with AF8 where the paper has F6, which makes the group by session by laterality term significant. In the paper, the t printed for the Rivermead is that of a slope over session and not of the one-way ANOVA the Methods name, and TOPF, the estimate of pre-morbid IQ, is reported not to correlate with the change in FrSBe, where the 27 mTBI patients of the joint ICA with both scores give r = -0.49 (p = 0.009) and all 40 give r = -0.16 (p = 0.33). The questions put to the paper's authors are whether the RT and accuracy rows of Table 3 are exchanged, whether the slip in the probe codes was noticed, whether the list of blink components or the preprocessed data can be deposited, which cluster test and threshold made Figure 4, what the repeated and random terms of the mixed models were, whether Table 3 rests on F6 or AF8, which posterior sites were compared, which injuries make up the 52% of motor vehicle accidents, which participants entered the TOPF correlation, and how the joint ICA was run.

The author's points on the protocol: it blocks any claim that depends on a blocked one, though the deposited component maps would allow `fig6d-fewer-voxels-in-mtbi` to be tested and show its pattern, and the numbers went in the notes; it does not say whether an author's deposited results per participant can test a claim, and they were used for the cluster claim and recorded as a deviation; the rule for several readings is said not to apply to claims of absence, but the criterion of `suppfig11-no-posterior-difference` lists readings, and the criterion was followed with the sites of the authors' script; it does not cover a script in the dataset that the reader never saw, which was treated as the paper's code; it does not say what to do when the claims file repeats an error of the authors' code, and the file's codes were kept as the main test with the corrected ones as a variant; it does not say which reading the five-seed check applies to when readings differ, and the adopted one was used; and it does not cover using the paper's unversioned shared folder for debugging, where eight participants' files were compared while preparing and this was disclosed as not run in the notebook.

Summary:

The paper's main findings held up only in part in this data, and its link between frontal theta synchrony and white matter could not be tested because the dataset has no diffusion MRI. Patients with mild traumatic brain injury reported more symptoms than controls, as published. They were less accurate on the task but not significantly slower, the reverse of the paper, probably because its table exchanges the two measures. Cues requiring control raised theta power, peaking just below the theta band, but not synchrony significantly. Early synchrony predicted recovery only weakly (r = -0.198 against -0.34), and the synchrony results shift with the random choice of trials and may depend on the authors' unpublished, hand-picked blink removal.

## End of run

18 turns, 1 minutes, $1.22 at API prices, result: success.
