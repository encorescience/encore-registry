# lerousseau-2022 · recorder · run 53137702267

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py lerousseau-2022; ls -la transcripts/lerousseau-2022 summaries | head -60; wc -c attempts/lerousseau-2022-01.yaml claims/lerousseau-2022.yaml; grep -n -B12 -A25 ds003922 targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/lerousseau-2022.yaml
```

**Agent calls Bash**

```bash
cat transcripts/lerousseau-2022/author-report.md
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a048f1f2-f2a8-4d81-8304-8ad482d8556b/tool-results/beghp9kar.txt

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

**Agent calls Read**

```json
{
 "file_path": "attempts/lerousseau-2022-01.yaml"
}
```

```
<persisted-output>
Output too large (56.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a048f1f2-f2a8-4d81-8304-8ad482d8556b/tool-results/ben3hsgdy.txt

Preview (first 2KB):
# Claims for Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022), "Multisensory correlation
# computations in the human brain identified by a time-resolved encoding model", Nature
# Communications, doi:10.1038/s41467-022-29687-6, on OPENNEURO:ds003922.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# TEXT READ. The version of record as served by PubMed Central (PMC9072402, JATS), in
# paper/10.1038-s41467-022-29687-6.txt (main text, legends, Methods, Table 1), and three PDFs, the
# Supplementary Information (14 pages, Supplementary Figures 1 to 9, Supplementary Tables 1 and 2),
# the Peer Review File (29 pages) and the Reporting Summary. No PDF of the article was supplied, so
# main Figures 2 to 4 were read from their legends only; the authors' replies in the Peer Review
# File show Figure 3A and the bar plots of Figure 4B. "Peer Review File" below cites those replies.
# Not in the supplement: Supplementary Table 3, which the Results cite for individual values of the
# clusters, and the source data file that the Data availability statement says comes with the paper.
# No claim rests on either.
#
[... 11 more lines not kept]
```

```
The reproduction attempt is finished. Of 36 claims, **8 are reproduced, 13 partially reproduced, 11 not reproduced and 4 blocked**. The locked entry ran cleanly twice with identical results, the checks give 0 errors, and the handover is built. I haven't committed anything or verified my own work.

## 1. Outcomes

| Claim | Outcome | Main number (paper's value) |
|---|---|---|
| judgments-weakly-correlated | Reproduced | 0.267 (0.267) |
| fig2c-mcdlag-predicts-order | Reproduced | beta 0.994, R2 0.763 (1.02, 0.81) |
| suppfig2-rt-faster-causality | Reproduced | 0.111 s faster; not significant on log reaction times |
| epochs-kept | Reproduced | 99.9% (98.9%) |
| fig3b-no-mcdcorr-effect-order | Reproduced | p = 0.64 |
| fig3c-activity-predicts-causal-report | Reproduced | interaction p = 0.014 |
| fig3c-activity-not-predict-order-report | Reproduced, barely | p = 0.052 (0.90) |
| suppfig9-sensitivity | Reproduced | 22 of 22 combinations |
| fig2b-mcdcorr-predicts-causality | Partial | beta and R2 never both match |
| corr-better-predictor-than-lag | Partial | 0.169 (0.108), refitted time constants only |
| table1-time-constants | Partial | 98.7 / 69.5 / 991 ms (126 / 69 / 746) |
| fig3a-task-cluster | Partial | left 736–876, right 712–832 ms (260–1250, 540–1025) |
| suppfig5-cluster-without-removal | Partial | left 732–876, right 708–832 ms |
| fig3b-cluster-tracks-mcdcorr-causality | Partial | 1.82 fT, p = 0.049 (9.66) |
[... 66 more lines not kept]
```

```
1	schema_version: 3
2	id: lerousseau-2022-01
3	datasets:
4	- archive: openneuro
5	  id: ds003922
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds003922.v1.0.1
8	  relation: primary
9	paper: doi:10.1038/s41467-022-29687-6
10	date: '2027-01-01'
11	entry: lerousseau-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1638 more lines not kept]
```

**Agent calls Bash**

```bash
fs=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); set -- $fs; cat $1 $2; echo; wc -w $fs; head -2 docs/pilot-notes/knierim-2000-02.md
```

```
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
75.1 in the paper), and also by the FIT and p-value metrics and with peaks in
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
fs=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); set -- $fs; cat $3 $4 $5
```

```
# aerts-2018, Aerts et al. 2018

Twenty-six claims reproduced on the dataset, none partially and four not
reproduced, and none blocked; the link claim `link-participants`, which matches
the 25 patients and 11 controls to Table 1, is counted apart and reproduced.
Eleven outcomes rest on an assumption, eight of them on tumor regions rebuilt
here because the authors' are not deposited, and four are marked seed
sensitive. The first verification round agreed with 30 of the 31 outcomes and
gave `fig5-g-global-efficiency` as partially reproduced where the record had
reproduced; the author took it. The second round agreed with all 31; after it
the author proposed three changes, and a third round reviewed those claims and
agreed with all three. It pins version 5.0.1. The paper, "Modeling Brain
Dynamics in Brain Tumor Patients Using the Virtual Brain" (eNeuro, 2018,
doi:10.1523/eneuro.0083-18.2018), fits a reduced Wong-Wang model to the
structural and functional connectivity of 11 glioma patients, 14 meningioma
patients and 11 controls the day before the patients' surgery, and reports that
individual tuning improves the fit, that local inhibition (J) corrected for
region size is lower in tumor regions and higher outside them than in controls,
and that the model parameters go with global efficiency and, in tumor regions,
with reaction time and sustained attention. The claims were written from the
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py lerousseau-2022; ls -la transcripts/lerousseau-2022; ls -t summaries | head; grep -n -B12 -A25 ds003922 targets/dandisets.json; tail -n +1658 attempts/lerousseau-2022-01.yaml
```

**Agent calls Bash**

```bash
sed -n 30,420p claims/lerousseau-2022.yaml | cut -c1-400 | head -c 28000
```

```
| [OPENNEURO:ds003922](https://openneuro.org/datasets/ds003922/versions/1.0.1) | [Lerousseau et al. 2022](https://doi.org/10.1038/s41467-022-29687-6) | 8 | 13 | 11 | 4 | [`lerousseau-2022`](entries/lerousseau-2022) |
total 936
drwxr-xr-x   2 runner runner   4096 Jan  1 12:30 .
drwxr-xr-x 757 runner runner  24576 Jan  1 12:30 ..
-rw-r--r--   1 runner runner   6748 Jan  1 12:30 author-report.md
-rw-r--r--   1 runner runner   2692 Jan  1 12:30 author-revise-1-report.md
-rw-r--r--   1 runner runner 211513 Jan  1 12:30 author-revise-1.md
-rw-r--r--   1 runner runner   2516 Jan  1 12:30 author-revise-2-report.md
-rw-r--r--   1 runner runner 107898 Jan  1 12:30 author-revise-2.md
-rw-r--r--   1 runner runner 356547 Jan  1 12:30 author.md
-rw-r--r--   1 runner runner   2650 Jan  1 12:30 claims-check-report.md
-rw-r--r--   1 runner runner  31024 Jan  1 12:30 claims-check.md
-rw-r--r--   1 runner runner   3092 Jan  1 12:30 claims-report.md
-rw-r--r--   1 runner runner  72454 Jan  1 12:30 claims.md
-rw-r--r--   1 runner runner  12252 Jan  1 12:30 verifier-1-report.md
-rw-r--r--   1 runner runner  51630 Jan  1 12:30 verifier-1.md
-rw-r--r--   1 runner runner  10497 Jan  1 12:30 verifier-2-report.md
-rw-r--r--   1 runner runner  30530 Jan  1 12:30 verifier-2.md
zynudheen-2026-01.md
zhu-2022-01.md
[... 8 more lines not kept]
```

```
# Response time (RT) from an auditory cue 800 to 1200 ms after the sequence ends.
#
# STIMULI. Six 1 s sequences of 5 sounds and 5 flashes (10 ms each), timings in ms from
# Supplementary Table 1, whose two rows per sequence are not labelled:
#   1  53 194 372 511 800 / 288 494 601 731 834     2  118 214 693 752 807 / 163 364 524 614 940
#   3  338 397 534 734 844 / 104 188 262 442 807    4  65 184 238 646 883 / 117 184 322 413 469
#   5  108 298 489 739 900 / 128 278 505 783 879    6  64 165 491 587 645 / 58 130 363 624 788
# Read here as upper row sound, lower row flash. Reason, computed by the reader from the printed
# equations and Table 1: only this gives the printed signs of MCD_LAG (negative for sequence 1,
# most positive for sequence 3; Supplementary Table 2). The same computation (z-scores averaged over
# participants) gives the x positions of the points in Supplementary Figure 2 to within about 0.25,
# which identifies the colours: purple 1, orange 2, brown 3, red 4, green 5, blue 6.
# The paper disagrees with itself here: the MCD_CORR column of Supplementary Table 2 (15.9, 15.0,
# 15.4, 14.7, 15.4, 16.2) has another order (sequence 6 highest) than the equations and
# Supplementary Figure 2 (sequence 5 highest). The equations are followed, not that column.
#
# SHARED METHOD "MCD" (Methods, Multisensory correlation detector model, equations 1 to 7).
# f(t) = t exp(-t/tau). A = fA*SA, V = fV*SV (convolution). S1 = (A*fAV) x V, S2 = (V*fAV) x A.
# MCD_CORR(t) = S1 x S2, MCD_LAG(t) = S2 - S1 (positive when vision leads). Time average over 3 s
# from the first impulse, z-scored across the 6 stimuli (Methods, model fitting), separately per
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/lerousseau-2022; for f in *-report.md; do [ $f = author-report.md ] || { echo "=== $f"; head -c 14000 $f; }; done
```

```
<persisted-output>
Output too large (33.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a048f1f2-f2a8-4d81-8304-8ad482d8556b/tool-results/bgeamxkwk.txt

Preview (first 2KB):
=== author-revise-1-report.md
The round 1 revision of `lerousseau-2022-01` is finished and no outcome changed. The full run passes in 55 minutes, `entry.py check` gives 0 errors, and I checked the text against the new outputs. Nothing is committed.

**Outcomes**
- The verifier's outcome matches mine on all 36 claims.
- The one disagreement is the reason for blocking three source localization claims. The verifier says `other`. I kept `not_runnable`, which the protocol gives to software that cannot be installed in the locked environment. This is recorded in the round.

**Corrected**
- **Unscaled signals (problem 1):** the verifier was right that this variant was an artefact. The corrected fit matches the base, and the MCD_CORR clusters of 91 and 92 sensors are gone and no longer cited.
- **Epoch rejection:** it now uses the window about the first event. 20 epochs are rejected instead of 18, and all MEG numbers were updated.
- **Wording:**
  - The temporal response function settings are now stated as assumptions. For MCD_A and MCD_V in the two tasks they decide between partial and full reproduction.
  - A posterior place for MCD_V is no longer implied.
  - The text now says that the larger absolute field in causality blocks fails on the right side.
- **Loading the recordings:** my first full run hung while loading the data and timed out. The likely cause is a deadlock in how worker processes were started. I changed that, and the two participants I compared gave identical data.

[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/lerousseau-2022/author-revise-*-report.md transcripts/lerousseau-2022/verifier-1-report.md
```

```
The round 1 revision of `lerousseau-2022-01` is finished and no outcome changed. The full run passes in 55 minutes, `entry.py check` gives 0 errors, and I checked the text against the new outputs. Nothing is committed.

**Outcomes**
- The verifier's outcome matches mine on all 36 claims.
- The one disagreement is the reason for blocking three source localization claims. The verifier says `other`. I kept `not_runnable`, which the protocol gives to software that cannot be installed in the locked environment. This is recorded in the round.

**Corrected**
- **Unscaled signals (problem 1):** the verifier was right that this variant was an artefact. The corrected fit matches the base, and the MCD_CORR clusters of 91 and 92 sensors are gone and no longer cited.
- **Epoch rejection:** it now uses the window about the first event. 20 epochs are rejected instead of 18, and all MEG numbers were updated.
- **Wording:**
  - The temporal response function settings are now stated as assumptions. For MCD_A and MCD_V in the two tasks they decide between partial and full reproduction.
  - A posterior place for MCD_V is no longer implied.
  - The text now says that the larger absolute field in causality blocks fails on the right side.
- **Loading the recordings:** my first full run hung while loading the data and timed out. The likely cause is a deadlock in how worker processes were started. I changed that, and the two participants I compared gave identical data.

**Added**
- **Finger analysis:** the early finger clusters disappear when sequences are balanced, so they probably come from the stimuli. A late finger cluster remains at 1248 to 1284 ms, so the claim stays not reproduced. I added a question for the authors as the last finding.
- **Other checks the verifier asked for:**
  - wider search bounds for the time constants
  - sequences 2 and 6 exchanged throughout
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/lerousseau-2022/verifier-2-report.md transcripts/lerousseau-2022/claims*-report.md
```

```
# Verifier report, round 2: Pesnot Lerousseau et al. 2022, ds003922 v1.0.1

Cell indices count from 0 in the current notebook. Counts from the files: 36 claims and 36 outcomes (8 reproduced, 13 partially reproduced, 11 not reproduced, 4 blocked).

## 1. Outcomes and assumptions

**I agree with all 36 outcomes.** This includes the three source claims blocked by `not_runnable`, where I had written "other". The record now says the data exist and the limit is one of tools and time. The protocol text is not among my materials, so I rely on the author's account of what that reason covers.

Every `assumed: true` outcome states its assumptions, and they are reasonable. These rest most heavily on them:

| Claim(s) | What decides the outcome |
|---|---|
| `corr-better-predictor-than-lag` | Refitted time constants. Under Table 1's constants the difference is not significant (stated). |
| `suppfig2-rt-faster-causality` | Raw, not log, reaction times (stated). |
| `fig3c-activity-not-predict-order-report` | Base p = 0.051, but 0.006 without the four doubtful participants (stated). |
| `suppfig7-stable-across-halves` | Fitting each half alone. The other reading gives partial (stated). |
| `suppfig4-late-cluster` | No baseline. With a baseline it would be partial. The notes say the right side "alone meets the criterion" but do not say "partial". |
| `fig4b-causality-mcda`, `-mcdv`, `fig4b-order-mcda`, `-mcdv` | TRF base settings decide partial against full (stated). |
| `fig4b-causality-mcdcorr`, `fig4b-order-mcdcorr`, `fig4b-order-mcdlag` | TRF base settings decide not reproduced against partial. **This is not stated** (see 3, point A). |

[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i 3922 targets/*.json | cut -c1-600; grep -c catalystneuro targets/dandisets.json; tail -n +1658 attempts/lerousseau-2022-01.yaml; grep -n -E "^- id|^  (statement|data|with_inputs|link|source):" claims/lerousseau-2022.yaml | tail -80; for f in $(ls summaries/*.md | tail -3); do cat $f; echo; done; ls docs/pilot-notes/lerousseau* summaries/lerousseau* questions/lerousseau*
```

```
Exit code 2
targets/dryad.json:1077:     "sha256": "4244fb71fbff94b9a2219c65cb68e35aedf039223eb848fc0f11a5355e4af101"
targets/ebrains.json:11789:     "etag": "5b55f10384b73922ea206e18c4f50190"
targets/openneuro.json:4545:     "id": "a3922063738ae5abef6c03f4d0ab63120d81c5fc",
targets/openneuro.json:4546:     "git_sha1": "a3922063738ae5abef6c03f4d0ab63120d81c5fc"
targets/openneuro.json:24922:     "id": "09715515882c851c0392248eb232a5edf107611d",
targets/openneuro.json:24923:     "git_sha1": "09715515882c851c0392248eb232a5edf107611d"
targets/openneuro.json:25961:     "size": 263922400
targets/openneuro.json:27282:     "size": 3922545
targets/openneuro.json:35155:    "warnings": 3922,
targets/openneuro.json:35573:     "id": "3c2f60aa18ab63b4e6c43922c3af1fb14bb44579",
targets/openneuro.json:35574:     "git_sha1": "3c2f60aa18ab63b4e6c43922c3af1fb14bb44579"
targets/openneuro.json:46828:   "id": "ds003922",
targets/openneuro.json:46830:   "url": "https://openneuro.org/datasets/ds003922/versions/1.0.1",
targets/openneuro.json:46831:   "doi": "10.18112/openneuro.ds003922.v1.0.1",
targets/openneuro.json:67576:     "size": 23239220
targets/osf.json:2624:     "sha256": "2c03dec1d2e7abe4e319aab056392244292c9f8e60f6c1fcfe327ae3d96434c4",
targets/osf.json:9255:     "size": 43922801,
targets/osf.json:17628:     "sha256": "c99e72df87b3bc3220369523ca42e939222a1c27d8ff56c8deab18382510050a",
targets/osf.json:19213:     "modified": "2024-07-26T19:09:43.392217",
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c '"ds003922"' targets/dandisets.json; sed -n 46820,46850p targets/openneuro.json | cut -c1-500; grep -n -A12 catalystneuro targets/openneuro.json | head -5; python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/lerousseau-2022-01.yaml'))
print(sum(bool(o.get('assumed')) for o in a['outcomes']),[o['claim'] for o in a['outcomes'] if not o.get('assumed')])
print(len(a['verifications']), [k for k in a])
v=a['verifications'][1]; print(v['findings'][2:], {k:v[k] for k in v if k not in('results','findings')})
for k in a:
  if k not in('outcomes','findings','verifications'): print(k,a[k])
E
grep -n -A10 -E "^- id: (fig3c-activity|fig3d|suppfig4|fig4c|suppfig9)" claims/lerousseau-2022.yaml | cut -c1-300
```

```
0
     "preprint": false,
     "pmid": "34600102",
     "pmcid": "PMC8626533"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds003922",
   "name": "Multisensory Correlation Detector",
   "url": "https://openneuro.org/datasets/ds003922/versions/1.0.1",
   "doi": "10.18112/openneuro.ds003922.v1.0.1",
   "published_version": "1.0.1",
   "git_commit": "7960b6fe83e3e2028234bfb26aec306bbac5649a",
   "versions": 2,
   "latest": true,
   "published": "2022-05-02",
   "license": "CC0",
   "bids_version": "1.6.0",
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/lerousseau-2022-01.md <<'E'
# lerousseau-2022, Pesnot Lerousseau et al. 2022

Eight claims reproduced on the dataset, 13 partially and 11 not reproduced, and
four blocked, three as `not_runnable` and one as `methods_underspecified`.
Twenty-nine outcomes rest on an assumption, mostly on the preprocessing and the
settings of the encoding model, which the paper leaves open. Both verification
rounds agreed with all 36 outcomes; round 1 gave `other` as the reason for the
three `not_runnable` blocks, which the author kept and round 2 accepted. No
change of outcome was proposed after the second, so there was no third round. It
pins version 1.0.1. The paper, Pesnot Lerousseau, Parise, Ernst and van
Wassenhove, "Multisensory correlation computations in the human brain identified
by a time-resolved encoding model" (Nature Communications,
doi:10.1038/s41467-022-29687-6), records MEG in 13 participants who judge the
causality or the temporal order of the same six audiovisual sequences, and
reports that the two outputs of a Multisensory Correlation Detector (MCD),
MCD_CORR and MCD_LAG, predict the two judgments, that evoked responses are
larger in causality blocks and follow MCD_CORR, and that the model's units
predict the MEG over time. The claims were written from the version of record,
the supplement and the peer review file, with Figures 2 to 4 read from their
legends. The behavioral and sensor-level claims could be tested; the three
source claims could not, as FreeSurfer cannot be installed from the Python
package index, though the MRIs are in the archive, and the absence of a source
for MCD_LAG has no named test. MCD_LAG predicts temporal order judgments as
published (beta 0.994, R2 0.763, against 1.02 and 0.81). MCD_CORR predicts
causality judgments, but no reading matches both values: Table 1's time
constants give beta 1.631 and R2 of 0.67 to 0.71, refitted ones beta 2.162 and
R2 of 0.93 to 0.98, against 1.80 and 0.92. The task clusters near 700 ms are on
both sides with the paper's polarity but much shorter, left 736 to 876 ms and
right 712 to 832 ms against 260 to 1250 and 540 to 1025 ms, and the response is
larger in causality blocks only on the left. Activity in them rises with
MCD_CORR in causality blocks by 1.86 fT per SD (p = 0.043) against 9.66, with no
significant interaction with task (p = 0.17). It predicts the causality reports
(p = 0.011) and not the order reports, the latter narrowly (p = 0.051 against
0.90). A late cluster is there on both sides but ends before the epoch does;
without the 1 Hz high-pass that the Methods state it would be a full
reproduction. In the encoding model MCD_A and MCD_V predict the MEG in every
block type tested, in 13 of 13 participants, with a rho mostly above the printed
one, while MCD_CORR has no significant cluster in either task (smallest p = 0.40
and 0.16). MCD_LAG has one in causality blocks, where the paper has none, and
none in temporal order blocks (p = 0.11), where the paper has one; with time
zero at the trigger that last criterion is met in full. Other settings changed
alone give MCD_CORR small clusters, none on both sides with a rho near the
published one. The first full analysis trusted the dataset's EOG and ECG labels
and left blinks in the data, which was fixed before any outcome was settled; the
author calls the outcomes that changed with it fragile. Round 1 found that a
variant on unscaled signals, which seemed to give MCD_CORR clusters of 91 and 92
sensors, was a numerical artefact, that the finger analysis mixed the finger
with the stimulus, and that the settings of the encoding model were not stated
as assumptions. In reply the variant was corrected and then matched the base,
balanced cells and other checks were added, and blink removal was found doubtful
in four participants: without them the left cluster is not significant (p =
0.27) and activity does predict the order reports (p = 0.006). Round 2 found
sentences the outputs did not support, among them one on the time constants that
rested on searches that had not converged, and a wrong matching rule for
MCD_LAG; all were corrected. The author asked a reader no questions. The
notebook took 37 minutes at first and 54 at the end, close to the 60-minute
limit. One development run was killed, most likely for lack of memory, and the
first full run of round 1 hung while loading the data and timed out, which a
change in how worker processes start resolved.

Two of the six stimuli have exchanged names in the two places that name them
(critical): codes ending in 2 are DC and codes ending in 5 are AV in all 130
events files and the README, and the reverse in
`sourcedata/behavioral_data.txt`, so joining MEG and behavior by name mixes two
stimuli, while the numeric codes agree trial by trial. Run-05 of sub-Mp150285 is
a byte-identical copy of run-03, so using all runs counts 150 trials twice
(critical). In the 11 participants with EOG and ECG channels the labels do not
match the contents (major, lowered from critical in round 2): EOG063 carries the
heartbeat in 11 of 11, ECG064 is the clearest heartbeat in nobody, and EOG062 is
probably the eye channel, on weak evidence. The custom code that the paper says
is deposited in the dataset is not there (major). Sub-Jl150443 has two temporal
order blocks in place of three, and sub-Mm150194 has no behavior for its second
causality block; in all there are 19,274 MEG trials where the paper states
19,500 (major). The times of the sounds and flashes, and which code is which
sequence, are not in the dataset; they were taken from Supplementary Table 1 and
the photodiode channel (major). In `sourcedata/fig4.csv` the MCD_LAG scores
labeled as causality blocks are the same numbers as those labeled auditory only
and visual only, with a mean of -0.030 where the paper prints 0.01 (major). The
other findings on the data are minor. Sub-Ab140232 and sub-Mm150194 have no EOG
or ECG channels, and no MEG channel is marked as bad, though the README says
otherwise on both. `participants.tsv` lists the empty room recording as a
participant of 88 years, and without it there are 9 women and a mean age of
24.8, where the paper states 10 and 25.8. `sourcedata/fig3b.csv` gives slopes of
4.50 and 0.93 fT where the paper prints 9.66 and 2.37, and holds negative values
though the legend calls the activity a root mean square. In the paper, the fit
of MCD_A in causality blocks is 0.14 in the Results and 0.16 in the legend of
Figure 4, and the MCD_LAG cluster is on the left in one passage and on the right
in another. The questions put to the paper's authors are whether the 1 Hz
high-pass and a baseline were applied to the evoked responses; which sequence
each stimulus code was taken to be in the model fit and who is each row of Table
1, as Table 1 fits the judgments better with sequences 2 and 6 swapped (negative
log likelihood 5325 against 5797); what the lags, penalty, scaling, unit of test
and sensors of the encoding model were; how the activity of Figure 3B and 3C was
measured, which test relates the late cluster to reaction time and which sensors
and components were removed; what the observations of the finger analysis were
and how sequences spread unevenly over the fingers were handled; and by what
test the MCD_LAG fit was found to have no consistent source.

The author's points on the protocol: it says to check metadata against the data
but does not mention EOG and ECG channels, and a check was added that changed
results; it does not say what to do when a claim relies on a cluster that only
partly reproduced, and the attempt's own clusters were used and recorded as a
deviation; running every reading is not feasible in combination for the encoding
model, and one setting was varied at a time from a stated base; some criteria
accept a match under any reading while the protocol wants one adopted reading,
and the criterion was followed where explicit and the base used and marked
`assumed` elsewhere; five preprocessing seeds are required, but five runs of ICA
do not fit the time limit, and ICA used one seed and the tests five; it gives no
guidance for software outside PyPI such as FreeSurfer, and `not_runnable` was
used; it is unclear whether names that differ between two files are `critical`
when neither can be shown wrong, and they were rated so; and numbers from
outside the notebook cannot go in the record, so the effect of the first
cleaning is described there without values.
E
cat > summaries/lerousseau-2022-01.md <<'E'
The paper's behavioural findings largely held up in this data, its MEG findings held only in part, and its brain sources could not be tested. The correlation detector model predicted both causality and temporal order judgments. Evoked responses differed between the two tasks and predicted causality reports, but the effect was much shorter than published and rose only weakly with the model's correlation signal (1.86 against 9.66 fT). In the encoding model, the auditory and visual units predicted MEG activity, but the correlation unit in both tasks and the lag unit in temporal order judgments did not, most likely because the paper leaves the fit settings open. Source localization needs FreeSurfer, which could not be installed in the entry's environment.
E
wc -w docs/pilot-notes/lerousseau-2022-01.md summaries/lerousseau-2022-01.md
grep -n -i -E "rather|—|–|\*\*" docs/pilot-notes/lerousseau-2022-01.md summaries/lerousseau-2022-01.md
python - <<'E'
import json
def f(o):
  if isinstance(o,dict):
    if o.get('id')=='ds003922': print(o.get('catalystneuro','absent'))
    for v in o.values(): f(v)
  elif isinstance(o,list):
    for v in o: f(v)
f(json.load(open('targets/openneuro.json')))
E
git status --short | head
```

```
1458 docs/pilot-notes/lerousseau-2022-01.md
 120 summaries/lerousseau-2022-01.md
1578 total
[]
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
```

**Agent**

Both files are drafted. I'm trimming the summary to get it under 120 words and fixing one imprecise sentence in the notes.

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/lerousseau-2022-01.md'; s=open(p).read()
a='''In the encoding model MCD_A and MCD_V predict the MEG in every
block type tested, in 13 of 13 participants, with a rho mostly above the printed
one, while'''
b='''In the encoding model MCD_A and MCD_V predict the MEG in
their own localizer and in both tasks, in 13 of 13 participants, with a rho
above the printed one, while'''
assert a in s; open(p,'w').write(s.replace(a,b))
p='summaries/lerousseau-2022-01.md'; s=open(p).read()
a="Source localization needs FreeSurfer, which could not be installed in the entry's environment."
assert a in s; s=s.replace(a,"Source localization needs FreeSurfer, which could not be installed here.")
open(p,'w').write(s)
E
wc -w summaries/lerousseau-2022-01.md; git status --short docs summaries entries attempts claims; cat docs/pilot-notes/lerousseau-2022-01.md summaries/lerousseau-2022-01.md
```

```
117 summaries/lerousseau-2022-01.md
?? docs/pilot-notes/lerousseau-2022-01.md
?? summaries/lerousseau-2022-01.md
# lerousseau-2022, Pesnot Lerousseau et al. 2022

Eight claims reproduced on the dataset, 13 partially and 11 not reproduced, and
four blocked, three as `not_runnable` and one as `methods_underspecified`.
Twenty-nine outcomes rest on an assumption, mostly on the preprocessing and the
settings of the encoding model, which the paper leaves open. Both verification
rounds agreed with all 36 outcomes; round 1 gave `other` as the reason for the
three `not_runnable` blocks, which the author kept and round 2 accepted. No
change of outcome was proposed after the second, so there was no third round. It
pins version 1.0.1. The paper, Pesnot Lerousseau, Parise, Ernst and van
Wassenhove, "Multisensory correlation computations in the human brain identified
by a time-resolved encoding model" (Nature Communications,
doi:10.1038/s41467-022-29687-6), records MEG in 13 participants who judge the
causality or the temporal order of the same six audiovisual sequences, and
reports that the two outputs of a Multisensory Correlation Detector (MCD),
MCD_CORR and MCD_LAG, predict the two judgments, that evoked responses are
larger in causality blocks and follow MCD_CORR, and that the model's units
[... 97 more lines not kept]
```

**Agent**

# lerousseau-2022, Pesnot Lerousseau et al. 2022

Eight claims reproduced on the dataset, 13 partially and 11 not reproduced, and four blocked, three as `not_runnable` and one as `methods_underspecified`. Twenty-nine outcomes rest on an assumption, mostly on the preprocessing and the settings of the encoding model, which the paper leaves open. Both verification rounds agreed with all 36 outcomes; round 1 gave `other` as the reason for the three `not_runnable` blocks, which the author kept and round 2 accepted. No change of outcome was proposed after the second, so there was no third round. It pins version 1.0.1. The paper, Pesnot Lerousseau, Parise, Ernst and van Wassenhove, "Multisensory correlation computations in the human brain identified by a time-resolved encoding model" (Nature Communications, doi:10.1038/s41467-022-29687-6), records MEG in 13 participants who judge the causality or the temporal order of the same six audiovisual sequences, and reports that the two outputs of a Multisensory Correlation Detector (MCD), MCD_CORR and MCD_LAG, predict the two judgments, that evoked responses are larger in causality blocks and follow MCD_CORR, and that the model's units predict the MEG over time. The claims were written from the version of record, the supplement and the peer review file, with Figures 2 to 4 read from their legends. The behavioral and sensor-level claims could be tested; the three source claims could not, as FreeSurfer cannot be installed from the Python package index, though the MRIs are in the archive, and the absence of a source for MCD_LAG has no named test. MCD_LAG predicts temporal order judgments as published (beta 0.994, R2 0.763, against 1.02 and 0.81). MCD_CORR predicts causality judgments, but no reading matches both values: Table 1's time constants give beta 1.631 and R2 of 0.67 to 0.71, refitted ones beta 2.162 and R2 of 0.93 to 0.98, against 1.80 and 0.92. The task clusters near 700 ms are on both sides with the paper's polarity but much shorter, left 736 to 876 ms and right 712 to 832 ms against 260 to 1250 and 540 to 1025 ms, and the response is larger in causality blocks only on the left. Activity in them rises with MCD_CORR in causality blocks by 1.86 fT per SD (p = 0.043) against 9.66, with no significant interaction with task (p = 0.17). It predicts the causality reports (p = 0.011) and not the order reports, the latter narrowly (p = 0.051 against 0.90). A late cluster is there on both sides but ends before the epoch does; without the 1 Hz high-pass that the Methods state it would be a full reproduction. In the encoding model MCD_A and MCD_V predict the MEG in their own localizer and in both tasks, in 13 of 13 participants, with a rho above the printed one, while MCD_CORR has no significant cluster in either task (smallest p = 0.40 and 0.16). MCD_LAG has one in causality blocks, where the paper has none, and none in temporal order blocks (p = 0.11), where the paper has one; with time zero at the trigger that last criterion is met in full. Other settings changed alone give MCD_CORR small clusters, none on both sides with a rho near the published one. The first full analysis trusted the dataset's EOG and ECG labels and left blinks in the data, which was fixed before any outcome was settled; the author calls the outcomes that changed with it fragile. Round 1 found that a variant on unscaled signals, which seemed to give MCD_CORR clusters of 91 and 92 sensors, was a numerical artefact, that the finger analysis mixed the finger with the stimulus, and that the settings of the encoding model were not stated as assumptions. In reply the variant was corrected and then matched the base, balanced cells and other checks were added, and blink removal was found doubtful in four participants: without them the left cluster is not significant (p = 0.27) and activity does predict the order reports (p = 0.006). Round 2 found sentences the outputs did not support, among them one on the time constants that rested on searches that had not converged, and a wrong matching rule for MCD_LAG; all were corrected. The author asked a reader no questions. The notebook took 37 minutes at first and 54 at the end, close to the 60-minute limit. One development run was killed, most likely for lack of memory, and the first full run of round 1 hung while loading the data and timed out, which a change in how worker processes start resolved.

Two of the six stimuli have exchanged names in the two places that name them (critical): codes ending in 2 are DC and codes ending in 5 are AV in all 130 events files and the README, and the reverse in `sourcedata/behavioral_data.txt`, so joining MEG and behavior by name mixes two stimuli, while the numeric codes agree trial by trial. Run-05 of sub-Mp150285 is a byte-identical copy of run-03, so using all runs counts 150 trials twice (critical). In the 11 participants with EOG and ECG channels the labels do not match the contents (major, lowered from critical in round 2): EOG063 carries the heartbeat in 11 of 11, ECG064 is the clearest heartbeat in nobody, and EOG062 is probably the eye channel, on weak evidence. The custom code that the paper says is deposited in the dataset is not there (major). Sub-Jl150443 has two temporal order blocks in place of three, and sub-Mm150194 has no behavior for its second causality block; in all there are 19,274 MEG trials where the paper states 19,500 (major). The times of the sounds and flashes, and which code is which sequence, are not in the dataset; they were taken from Supplementary Table 1 and the photodiode channel (major). In `sourcedata/fig4.csv` the MCD_LAG scores labeled as causality blocks are the same numbers as those labeled auditory only and visual only, with a mean of -0.030 where the paper prints 0.01 (major). The other findings on the data are minor. Sub-Ab140232 and sub-Mm150194 have no EOG or ECG channels, and no MEG channel is marked as bad, though the README says otherwise on both. `participants.tsv` lists the empty room recording as a participant of 88 years, and without it there are 9 women and a mean age of 24.8, where the paper states 10 and 25.8. `sourcedata/fig3b.csv` gives slopes of 4.50 and 0.93 fT where the paper prints 9.66 and 2.37, and holds negative values though the legend calls the activity a root mean square. In the paper, the fit of MCD_A in causality blocks is 0.14 in the Results and 0.16 in the legend of Figure 4, and the MCD_LAG cluster is on the left in one passage and on the right in another. The questions put to the paper's authors are whether the 1 Hz high-pass and a baseline were applied to the evoked responses; which sequence each stimulus code was taken to be in the model fit and who is each row of Table 1, as Table 1 fits the judgments better with sequences 2 and 6 swapped (negative log likelihood 5325 against 5797); what the lags, penalty, scaling, unit of test and sensors of the encoding model were; how the activity of Figure 3B and 3C was measured, which test relates the late cluster to reaction time and which sensors and components were removed; what the observations of the finger analysis were and how sequences spread unevenly over the fingers were handled; and by what test the MCD_LAG fit was found to have no consistent source.

The author's points on the protocol: it says to check metadata against the data but does not mention EOG and ECG channels, and a check was added that changed results; it does not say what to do when a claim relies on a cluster that only partly reproduced, and the attempt's own clusters were used and recorded as a deviation; running every reading is not feasible in combination for the encoding model, and one setting was varied at a time from a stated base; some criteria accept a match under any reading while the protocol wants one adopted reading, and the criterion was followed where explicit and the base used and marked `assumed` elsewhere; five preprocessing seeds are required, but five runs of ICA do not fit the time limit, and ICA used one seed and the tests five; it gives no guidance for software outside PyPI such as FreeSurfer, and `not_runnable` was used; it is unclear whether names that differ between two files are `critical` when neither can be shown wrong, and they were rated so; and numbers from outside the notebook cannot go in the record, so the effect of the first cleaning is described there without values.

---

The paper's behavioural findings largely held up in this data, its MEG findings held only in part, and its brain sources could not be tested. The correlation detector model predicted both causality and temporal order judgments. Evoked responses differed between the two tasks and predicted causality reports, but the effect was much shorter than published and rose only weakly with the model's correlation signal (1.86 against 9.66 fT). In the encoding model, the auditory and visual units predicted MEG activity, but the correlation unit in both tasks and the lag unit in temporal order judgments did not, most likely because the paper leaves the fit settings open. Source localization needs FreeSurfer, which could not be installed here.

---

`targets/dandisets.json` has no entry for ds003922. Its entry is in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes carry no conversion sentence.

## End of run

16 turns, 1 minutes, $1.25 at API prices, result: success.
