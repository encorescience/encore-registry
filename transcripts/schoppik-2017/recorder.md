# schoppik-2017 · recorder · run 52111757704

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; python tools/readme_row.py schoppik-2017; ls -la transcripts/schoppik-2017 summaries | head -60; grep -n -i -A25 -B5 '3372782' targets/dandisets.json; wc attempts/schoppik-2017-01.yaml claims/schoppik-2017.yaml transcripts/schoppik-2017/*.md
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e915cdf-0e25-4bb6-9864-b231bc7c6325/tool-results/betuggpv7.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/schoppik-2017.yaml; cat transcripts/schoppik-2017/author-report.md
```

```
<persisted-output>
Output too large (51.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e915cdf-0e25-4bb6-9864-b231bc7c6325/tool-results/bnxaj8mfx.txt

Preview (first 2KB):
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
#
# Data the paper used. Larval zebrafish, 2 to 11 days post fertilization (dpf).
# - Anatomy (Figs 1 to 4). Confocal stacks of Tg(-6.7FRhcrtR:gal4VP16) fish on Tg(isl1:GFP); 27
#   singly labeled, traced vestibular neurons (5 to 7 dpf); 20 electroporated wild-type fish with
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/schoppik-2017-01.yaml"
}
```

```
1	schema_version: 3
2	id: schoppik-2017-01
3	datasets:
4	- archive: zenodo
5	  id: '3372782'
6	  version: '3372782'
7	  doi: 10.5281/zenodo.3372782
8	  relation: primary
9	paper: doi:10.1523/jneurosci.1711-17.2017
10	date: 2026-12-27
11	entry: schoppik-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1249 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e915cdf-0e25-4bb6-9864-b231bc7c6325/tool-results; head -c 24000 $F/betuggpv7.txt
```

```
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e915cdf-0e25-4bb6-9864-b231bc7c6325/tool-results; tail -c +24001 $F/betuggpv7.txt
```

**Agent calls Bash**

```bash
cat transcripts/schoppik-2017/author-report.md
```

```
reproduced: its electrode counts match the minimum over days for 4 of 5
participants, and at most 4 of the 15 minute values are within 10%. Round 1
found that the analysed channels (electrodes good on every day) fell short of
Table 1, that the main region reading was the author's own and not one the
claims file names, that the reproductions rest on disjoint readings, that
region reading (a) took electrodes with zero weight, that the type III ANOVA
used treatment coding, and that reading O15 (b) ranks regions on accuracies
that include the test folds; in reply the main channel set became the
electrodes good on the participant's day with the fewest good electrodes, the
main region reading became O5 (a)(ii), a section on claims holding together and
per-day accuracies were added, and the bugs were fixed, which moved
`fig4-missing-rois` and `fig5-parietal-temporal-no-gamma` to reproduced and
`all-rois-but-inferior-parietal` to partially reproduced. Round 2 found
sentences the outputs did not support, among them that leaving out participant
04's day 3 changes nothing, when that check covered only the 12 Figure 2 and 5
claims under the main reading, which were corrected; in reply every judged
pipeline was rerun without that day, and `fig2-single-band-rois` then holds in
no reading, so its outcome rests on the day being kept. The author's session
took about 1 h 50 min, and the notebook ran in 21 min at first, 16 of them
streaming 89 GB, and 28.7 min at the end. The first full extraction crashed
[... 225 more lines not kept]
```

```
The attempt on `schoppik-2017` is finished: 23 claims reproduced (6 of them resting on a stated assumption), 1 partially reproduced and 8 blocked. The entry passes its checks, the notebook runs in about 8.5 minutes, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Main result (paper) |
|---|---|---|
| fig1-labeled-population | blocked, data_missing | no count; facial nucleus not marked separately |
| fig1-axons-reach-niii-and-niv | blocked, data_missing | one-channel stacks only |
| fig2-majority-project-to-niv | reproduced | 27, 23, 4 (same) |
| text-ascending-only | **partially reproduced** | 27 and 0 (25 and 2) |
| fig3-niv-collateral-stable | reproduced | both neurons keep their class |
| text-electroporated-niv | blocked, data_missing | |
| fig4-presynaptic-puncta | blocked, data_missing | |
| fig5b-vestibular-ablation-gain | reproduced | gain falls 96.5% (94.5%), p = 1.2e-4 |
| text-postlesion-up-down-equal | reproduced | 0.0142 and 0.0133, p = 0.80 (0.77) |
| fig5c-facial-lesion-gain | reproduced | p = 0.44 (0.41) |
| fig5c-facial-lesion-range | reproduced | p = 0.69 (0.44) |
| fig5d-nitroreductase-ablation | reproduced | p = 0.0079 (0.008) |
| fig5d-killerred-ablation | reproduced | p = 0.0079 (0.008) |
| text-saccades-spared | blocked, data_missing | notes on three fish only |
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/schoppik-2017.yaml
```

**Agent calls Bash**

```bash
tail -c +28001 claims/schoppik-2017.yaml; ls transcripts/schoppik-2017
```

```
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
#
# Data the paper used. Larval zebrafish, 2 to 11 days post fertilization (dpf).
# - Anatomy (Figs 1 to 4). Confocal stacks of Tg(-6.7FRhcrtR:gal4VP16) fish on Tg(isl1:GFP); 27
#   singly labeled, traced vestibular neurons (5 to 7 dpf); 20 electroporated wild-type fish with
#   singly labeled neurons; one fish with two neurons traced at 5 and 11 dpf; synaptophysin puncta.
# - Tilts and lesions (Fig 5). Torsional angle of the left eye at 200 Hz, in the dark, with
#   platform velocity and acceleration. 10 cycles of 10 degree steps, 0 to -60, -60 to 60 and back
#   to 0 degrees (positive is nose-down), peak velocity 35 degrees/s, 5 s between steps. Laser
[... 386 more lines not kept]
```

```
in the 200 ms after the flash less that in the 200 ms before. Reproduced when (1) shows
    a decrease at p < 0.05 and (2) finds no response at p < 0.05; partially reproduced when (1) holds and
    a response remains. The percent decrease of the median peak is reported.
- id: text-no-vertical-component
  statement: The light-evoked eye rotation has no systematic vertical component.
  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
    3
  quote: We observed no systematic vertical component to the eye's rotation.
  criterion: A claim of absence with no measure or test in the paper. The tracking gives torsional
    angle only (Methods, Behavior), so vertical movement could only be read from the eye videos.
    Vertical is the direction set by superior against inferior muscles (Results, same section,
    paragraph 2). If videos or a vertical trace are available, the Methods' test applies, the signed
    rank test over fish of the vertical displacement after the flash. Reproduced when p is not below
    0.05; not reproduced when it is. Open are the displacement measure (centroid of the eye or of a
    tracked feature) and its window, for which the readings are the 200 ms after the flash and the
    peak over the first 2 s, as for torsion.
- id: fig7c-panneuronal-eyes-down
  statement: With channelrhodopsin in all neurons, light on the region of the vestibular nucleus also
    rotates the eyes downward, in all 6 fish.
  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
[... 255 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'schoppik\|3372782' -r targets | cut -c1-600; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d), str(d)[:600])
E
cd transcripts/schoppik-2017; cat author-revise-*-report.md claims-report.md claims-check-report.md
```

```
targets/zenodo.json:1331:   "id": "3372782",
targets/zenodo.json:1333:   "url": "https://zenodo.org/records/3372782",
targets/zenodo.json:1334:   "doi": "10.5281/zenodo.3372782",
targets/zenodo.json:1335:   "published_version": "3372782",
targets/zenodo.json:1339:    "3372782"
<class 'dict'> 5 {'schema_version': 1, 'generated': '2026-12-21T00:16:19+00:00', 'source': 'https://api.dandiarchive.org/api', 'counts': {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}, 'targets': [{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral appro
I've answered the round-1 report, and the entry re-ran cleanly in 856 s; `tools/entry.py check` gives 0 errors. The record now has 23 claims reproduced, 1 not reproduced and 8 blocked. All 32 results are under `verifications`. Nothing is committed.

**Outcomes changed**
- **`text-ascending-only`:** now not reproduced (was partially reproduced), as the verifier judged. The traces give 27 and 0 against 25 and 2. The `.traces` files hold no extra branch, and the measure does find descending branches added as a test.
- **`fig8d-larger-population-encodes-better`:** still reproduced, but now marked as resting on an assumption.

**Corrected**
- **Tilt direction:** I had nose-up and nose-down swapped. This was the sign conflict the verifier saw. The gains after the lesion are 0.0133 nose-up and 0.0142 nose-down, still within tolerance. The eyes-down sign is now checked on the videos.
- **Vertical movement:** my two earlier measures fail when the eye turns. A new one, exact on made-up movements, gives p = 0.094 and 0.56. The test is still weak, with six fish.

**Added**
- **Tilts and light:** gai
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/schoppik-2017/verifier-1-report.md transcripts/schoppik-2017/verifier-3-report.md
```

```
Exit code 2
cat: transcripts/schoppik-2017/verifier-1-report.md: No such file or directory
cat: transcripts/schoppik-2017/verifier-3-report.md: No such file or directory
```

**Agent calls Bash**

```bash
cat transcripts/schoppik-2017/verifier-2-report.md; cat summaries/README.md summaries/adams-2017-01.md summaries/aimon-2019-01.md summaries/ali-2023-01.md; git status --short
```

```
cat: transcripts/schoppik-2017/verifier-2-report.md: No such file or directory
cat: summaries/README.md: No such file or directory
cat: summaries/adams-2017-01.md: No such file or directory
cat: summaries/aimon-2019-01.md: No such file or directory
cat: summaries/ali-2023-01.md: No such file or directory
?? ../../.bash_profile
?? ../../.bashrc
?? ../../.gitconfig
?? ../../.idea
?? ../../.mcp.json
?? ../../.profile
?? ../../.ripgreprc
?? ../../.vscode
?? ../../.zprofile
?? ../../.zshrc
?? ../../scripts
```

**Agent calls Bash**

```bash
cd  sed -n 1325,1375p targets/zenodo.json; grep -c catalystneuro targets/zenodo.json; for f in adams-2017-01 aimon-2019-01 ali-2023-01 alasfour-2024-01; do cat summaries/$f.md; echo; done; cat summaries/README.md; cat transcripts/schoppik-2017/verifier-1-report.md
```

```
"preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "3372782",
   "name": "Gaze-Stabilizing Central Vestibular Neurons Project Asymmetrically to Extraocular Motoneuron Pools",
   "url": "https://zenodo.org/records/3372782",
   "doi": "10.5281/zenodo.3372782",
   "published_version": "3372782",
   "concept_id": "3372781",
   "concept_doi": "10.5281/zenodo.3372781",
   "version_ids": [
    "3372782"
   ],
   "version": null,
   "resource_type": "dataset",
   "access_right": "open",
   "published": "2017-11-22",
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/schoppik-2017/verifier-2-report.md transcripts/schoppik-2017/verifier-3-report.md
```

```
# Verifier report, round 2: Schoppik et al. 2017

The claims file has 32 claims. The attempt record gives 23 reproduced, 1 not reproduced and 8 blocked, with 7 marked `assumed: true`.

I agree with 31 outcomes. I no longer agree that text-ascending-only is settled.

## 1. Outcomes and assumptions

**Disagree: text-ascending-only (not_reproduced).** The outcome rests on the traces alone, and an image in the notebook suggests that a descending branch was left untraced.
- Fish 126 is image c189 (cell 97), which is traced cell 26 (cell 28, `c189.traces`).
- In that image a thin process meets the axon between the soma and the midline. It runs caudally for roughly 130 µm by my estimate and has side branches.
- The trace of cell 26 ends at x = 58 µm and does not contain it.
- It could belong to another neuron, and it runs lateral to the midline. It is still a direct candidate for one of the two bifurcated axons.
- The dataset README says that the raw stacks used for tracing are deposited. The images and stacks of the traced cells should be examined before this outcome stands. Until then the traces cannot count against the paper.
- In round 1 I accepted not_reproduced with low confidence, before this image was shown.

**Agree: the other 31.**

| Claims | Comment |
|---|---|
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
def f(o):
    if isinstance(o,dict):
        if o.get('id')=='3372782': print({k:v for k,v in o.items() if k not in('description','files')})
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
cat > docs/pilot-notes/schoppik-2017-01.md <<'E'
# schoppik-2017, Schoppik et al. 2017

23 claims reproduced on the dataset, none partially, none not reproduced and
nine blocked, seven for missing data and two for insufficient metadata. Eight
outcomes rest on an assumption: four on the light responses, that they are
judged at the 100 ms flash or, for `text-panneuronal-smaller`, that the
comparison is with the fish of Figure 7B, and four on the model, with a time
constant of 1.5 ms and the larger of the two threshold values, as in the
deposited code. The first verification round agreed with 31 of the 32 outcomes
and gave `text-ascending-only` as not reproduced where the record had partially
reproduced; the author took it. The second round agreed with the other 31 and
held that this claim was not settled, as an image suggested a descending branch
left untraced; the author examined the raw stacks and proposed blocked
(`metadata_insufficient`), and a third round reviewed that one claim and agreed.
It pins record 3372782, the only version. The paper, Schoppik et al. (Journal of
Neuroscience, doi:10.1523/jneurosci.1711-17.2017), studies a genetically defined
population of central vestibular neurons in rhombomeres 5 to 7 of larval
zebrafish, and reports that most project to nIV, that activating them turns the
eyes down, that ablating them nearly eliminates the vestibulo-ocular reflex to
nose-up and nose-down tilts, that in a model larger populations encode the input
better without changing the strength of motoneuron output, and that fish that
lose them early fail to inflate the swim bladder. The claims were written from
the full text without the figures or movies; the paper links no code, but the
dataset holds some. The tracing, tilt, lesion, light and model claims could be
tested; the labeled population and its projections (Figure 1), the
electroporated neurons, the presynaptic puncta (Figure 4), the saccades after
ablation, the nIV collaterals of the sparsely labeled fish and the swim bladder
counts after early ablation (Figure 9 and text) could not. 23 of 27 traced
neurons have a collateral to nIV, which is the authors' own classification read
from their table. Laser ablation lowers the gain by a median of 96.5% in 14 fish
(94.5% in the paper, p = 0.00012), and the nitroreductase and KillerRed
ablations each separate from their siblings at p = 0.0079. At 100 ms the eyes
turn down in all 8 fish with at least 25 trials, and ablation cuts the median
peak from 4.46 to 0.22 degrees. In the model the variance explained rises from
0.153 for 30 neurons to 0.523 for 180. Several reproduced outcomes are weak or
fragile. The correlation of MLF fluorescence with the response is rho = 0.406,
just within tolerance, and 0.11 with the peak over 2 s that the Methods define;
9 of 12 sparse fish respond at 100 ms, but 8 of 12 with each fish's longest
flash, outside the tolerance; the 45 degrees/s is matched by one fish and one
filter (44.6); the model output peaks at 14 inputs and then falls, and whether
it passes as saturating depends on the threshold; the drop in variance explained
with basal activity (0.380 to 0.371) depends on the fit; and the facial lesion
and vertical movement claims are absences tested on six fish with little power.
Round 1 found that the eyes-down sign had not been checked and conflicted with
the tilt responses; in reply the author found that nose-up and nose-down had
been exchanged, corrected them and confirmed the sign on the videos, and
replaced the measure of vertical movement, which failed when the eye turns.
Round 2 found sentences the outputs did not support, which were corrected, an
assumption not marked on `fig7d-sparse-activation`, and the copied trace of
cell 17. An early sequential download failed partway and was replaced by ranged
requests with retries. The notebook ran in 502 s at first and 22 minutes at the
end, and the repository's own tests were not run, as `pytest` is not installed.

In the recordings of fish 95, 96, 109 to 124 and 126 the light channel is not on
the clock of the trials (critical): the logged 100 ms flash falls anywhere in
the 5 s of a trial, fish 114 and 118 turn by 3.05 and 2.46 degrees at the trial
start and by -0.04 at the logged light, and aligning to the light channel
removes the response. In `processed.mat` the somata of cells 12, 13 and 14 are
attached to each other's traces (critical), each 36 to 70 micrometres from its
own. The trace of cell 17 holds copies of 13 of the 14 paths of cell 16, 36% of
its points in `processed.mat`, so any measure of its arbor comes out wrong
(critical). The record lacks the data behind Figures 1, 4 and 9 and part of the
text, for which seven claims are blocked (major). Which two of the 27 traced
neurons also descend is not recorded: the traces show none, and the raw stack of
cell 15 shows a probable untraced branch (major). The type and brightness of
fish 120 and 123 differ between the table and the authors' code, whose version
gives the paper's 12 of 27 fish where the table gives 13 (major). The five
KillerRed fish and their siblings are marked "none or baseline" though the notes
of nine of them put the light exposure hours before the recording (major), and
eight lesion image folders, of three fish of Figure 5B, hold stacks named for
another fish (major). The minor findings are undescribed table columns and
fields, `num pulses` in unstated units of 10 microseconds, six facial lesion
fish where the paper has five, folder names and ages that do not match, a tilt
order that starts nose-down with a velocity channel of opposite sign to the
position, summed images that the README calls maximum projections, and no raw
stack for cells 24 and 25. The deposited code differs from the Methods. For the
tilts it uses another filter and window, with the same outcomes; for the model
it uses 1.5 ms where the text prints 1.5 s, the larger threshold where the text
says the minimum, and a basal rate of 28% of the peak where the text says 15%;
and for Figure 7D it takes the peak within 200 ms, which gives the printed 0.23
+/- 0.16 degrees. In the paper, the p = 0.41 for the gain after facial lesions
cannot come from an exact signed rank test on five fish, and the rule of 25
responses per fish is not met by most recordings of Figure 7B. The questions put
to the paper's authors cover how the 200 neurons were counted, which two neurons
are bifurcated, which five facial lesion fish were used and what the test ran
on, how the light responses were measured and compared, and the model's time
constant, threshold, basal activity and fit window. One question went to a
reader in `questions/schoppik-2017.yaml`, on the claims file's wording of the
model threshold.

The author's points on the protocol: the entry check rejects any `Image.open(`
call, even for raw camera images that belong to the dataset, which were decoded
with `imagecodecs`; it says to read only what is needed, but `tar.gz` files must
be read from start to end, and about 9 GB was streamed; it does not say whether
code inside the dataset record counts as an input, and it was treated as part of
the dataset; `text-ascending-only` has exact counts but no rule for a partial
match; it gives no rule for a count in the files that differs from the paper's
n, and all six facial lesion fish were used with every set of five also tested;
it is not clear whether the main reading alone settles an outcome when another
reading disagrees, and the main reading was taken and marked as assumed; it asks
for a printed number behind every conclusion, which judgements by eye such as
the swim bladders lack, and the pictures were shown with a contrast measure; and
it is unclear which value `measured` should hold when the test and the size each
have readings, and the first listed was recorded.
E
cat > summaries/schoppik-2017-01.md <<'E'
Most of the paper's main findings held up in this data, but its behavioral finding, that fish need these vestibular neurons to inflate the swim bladder, could not be tested because the counts after early ablation are not deposited. Most traced neurons project to the motoneurons that turn the eyes down, going by the authors' own classification. Activating the population with light turned the eyes down, and ablating it cut the gain of the vestibulo-ocular reflex by 96.5%. The model's result, that larger populations encode tilt better without changing motor strength, also held, with settings taken from the authors' code where the text is unclear. The link between labeling brightness and response size held only narrowly.
E
wc -w summaries/schoppik-2017-01.md; grep -n -i 'rather\|—\|–\|\*\*' docs/pilot-notes/schoppik-2017-01.md summaries/schoppik-2017-01.md; awk 'length>81' docs/pilot-notes/schoppik-2017-01.md; git status --short docs summaries; grep -n "assumed: true" attempts/schoppik-2017-01.yaml | wc -l; ls questions/schoppik-2017.yaml
```

```
{'id': '3372782', 'name': 'Gaze-Stabilizing Central Vestibular Neurons Project Asymmetrically to Extraocular Motoneuron Pools', 'url': 'https://zenodo.org/records/3372782', 'doi': '10.5281/zenodo.3372782', 'published_version': '3372782', 'concept_id': '3372781', 'concept_doi': '10.5281/zenodo.3372781', 'version_ids': ['3372782'], 'version': None, 'resource_type': 'dataset', 'access_right': 'open', 'published': '2017-11-22', 'license': 'cc-zero', 'asset_count': 6, 'size_gb': 8.9186, 'data_standards': ['gzip', 'text', 'zip'], 'readme': True, 'code': [], 'species': [], 'approaches': [], 'keywords': [], 'papers': [{'doi': '10.1523/jneurosci.1711-17.2017', 'title': 'Gaze-Stabilizing Central Vestibular Neurons Project Asymmetrically to Extraocular Motoneuron Pools', 'relation': 'isSupplementTo', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': []}
116 summaries/schoppik-2017-01.md
?? docs/pilot-notes/schoppik-2017-01.md
?? summaries/schoppik-2017-01.md
10
questions/schoppik-2017.yaml
```

**Agent**

Both files are written and nothing else was changed. This dataset has no entry in `targets/dandisets.json`. Its entry is in `targets/zenodo.json`, where the `catalystneuro` field is empty, so the notes carry no conversion sentence.

**`docs/pilot-notes/schoppik-2017-01.md`**

# schoppik-2017, Schoppik et al. 2017

23 claims reproduced on the dataset, none partially, none not reproduced and
nine blocked, seven for missing data and two for insufficient metadata. Eight
outcomes rest on an assumption: four on the light responses, that they are
judged at the 100 ms flash or, for `text-panneuronal-smaller`, that the
comparison is with the fish of Figure 7B, and four on the model, with a time
constant of 1.5 ms and the larger of the two threshold values, as in the
deposited code. The first verification round agreed with 31 of the 32 outcomes
and gave `text-ascending-only` as not reproduced where the record had partially
reproduced; the author took it. The second round agreed with the other 31 and
held that this claim was not settled, as an image suggested a descending branch
left untraced; the author examined the raw stacks and proposed blocked
(`metadata_insufficient`), and a third round reviewed that one claim and agreed.
It pins record 3372782, the only version. The paper, Schoppik et al. (Journal of
Neuroscience, doi:10.1523/jneurosci.1711-17.2017), studies a genetically defined
population of central vestibular neurons in rhombomeres 5 to 7 of larval
zebrafish, and reports that most project to nIV, that activating them turns the
eyes down, that ablating them nearly eliminates the vestibulo-ocular reflex to
nose-up and nose-down tilts, that in a model larger populations encode the input
better without changing the strength of motoneuron output, and that fish that
lose them early fail to inflate the swim bladder. The claims were written from
the full text without the figures or movies; the paper links no code, but the
dataset holds some. The tracing, tilt, lesion, light and model claims could be
tested; the labeled population and its projections (Figure 1), the
electroporated neurons, the presynaptic puncta (Figure 4), the saccades after
ablation, the nIV collaterals of the sparsely labeled fish and the swim bladder
counts after early ablation (Figure 9 and text) could not. 23 of 27 traced
neurons have a collateral to nIV, which is the authors' own classification read
from their table. Laser ablation lowers the gain by a median of 96.5% in 14 fish
(94.5% in the paper, p = 0.00012), and the nitroreductase and KillerRed
ablations each separate from their siblings at p = 0.0079. At 100 ms the eyes
turn down in all 8 fish with at least 25 trials, and ablation cuts the median
peak from 4.46 to 0.22 degrees. In the model the variance explained rises from
0.153 for 30 neurons to 0.523 for 180. Several reproduced outcomes are weak or
fragile. The correlation of MLF fluorescence with the response is rho = 0.406,
just within tolerance, and 0.11 with the peak over 2 s that the Methods define;
9 of 12 sparse fish respond at 100 ms, but 8 of 12 with each fish's longest
flash, outside the tolerance; the 45 degrees/s is matched by one fish and one
filter (44.6); the model output peaks at 14 inputs and then falls, and whether
it passes as saturating depends on the threshold; the drop in variance explained
with basal activity (0.380 to 0.371) depends on the fit; and the facial lesion
and vertical movement claims are absences tested on six fish with little power.
Round 1 found that the eyes-down sign had not been checked and conflicted with
the tilt responses; in reply the author found that nose-up and nose-down had
been exchanged, corrected them and confirmed the sign on the videos, and
replaced the measure of vertical movement, which failed when the eye turns.
Round 2 found sentences the outputs did not support, which were corrected, an
assumption not marked on `fig7d-sparse-activation`, and the copied trace of
cell 17. An early sequential download failed partway and was replaced by ranged
requests with retries. The notebook ran in 502 s at first and 22 minutes at the
end, and the repository's own tests were not run, as `pytest` is not installed.

In the recordings of fish 95, 96, 109 to 124 and 126 the light channel is not on
the clock of the trials (critical): the logged 100 ms flash falls anywhere in
the 5 s of a trial, fish 114 and 118 turn by 3.05 and 2.46 degrees at the trial
start and by -0.04 at the logged light, and aligning to the light channel
removes the response. In `processed.mat` the somata of cells 12, 13 and 14 are
attached to each other's traces (critical), each 36 to 70 micrometres from its
own. The trace of cell 17 holds copies of 13 of the 14 paths of cell 16, 36% of
its points in `processed.mat`, so any measure of its arbor comes out wrong
(critical). The record lacks the data behind Figures 1, 4 and 9 and part of the
text, for which seven claims are blocked (major). Which two of the 27 traced
neurons also descend is not recorded: the traces show none, and the raw stack of
cell 15 shows a probable untraced branch (major). The type and brightness of
fish 120 and 123 differ between the table and the authors' code, whose version
gives the paper's 12 of 27 fish where the table gives 13 (major). The five
KillerRed fish and their siblings are marked "none or baseline" though the notes
of nine of them put the light exposure hours before the recording (major), and
eight lesion image folders, of three fish of Figure 5B, hold stacks named for
another fish (major). The minor findings are undescribed table columns and
fields, `num pulses` in unstated units of 10 microseconds, six facial lesion
fish where the paper has five, folder names and ages that do not match, a tilt
order that starts nose-down with a velocity channel of opposite sign to the
position, summed images that the README calls maximum projections, and no raw
stack for cells 24 and 25. The deposited code differs from the Methods. For the
tilts it uses another filter and window, with the same outcomes; for the model
it uses 1.5 ms where the text prints 1.5 s, the larger threshold where the text
says the minimum, and a basal rate of 28% of the peak where the text says 15%;
and for Figure 7D it takes the peak within 200 ms, which gives the printed 0.23
+/- 0.16 degrees. In the paper, the p = 0.41 for the gain after facial lesions
cannot come from an exact signed rank test on five fish, and the rule of 25
responses per fish is not met by most recordings of Figure 7B. The questions put
to the paper's authors cover how the 200 neurons were counted, which two neurons
are bifurcated, which five facial lesion fish were used and what the test ran
on, how the light responses were measured and compared, and the model's time
constant, threshold, basal activity and fit window. One question went to a
reader in `questions/schoppik-2017.yaml`, on the claims file's wording of the
model threshold.

The author's points on the protocol: the entry check rejects any `Image.open(`
call, even for raw camera images that belong to the dataset, which were decoded
with `imagecodecs`; it says to read only what is needed, but `tar.gz` files must
be read from start to end, and about 9 GB was streamed; it does not say whether
code inside the dataset record counts as an input, and it was treated as part of
the dataset; `text-ascending-only` has exact counts but no rule for a partial
match; it gives no rule for a count in the files that differs from the paper's
n, and all six facial lesion fish were used with every set of five also tested;
it is not clear whether the main reading alone settles an outcome when another
reading disagrees, and the main reading was taken and marked as assumed; it asks
for a printed number behind every conclusion, which judgements by eye such as
the swim bladders lack, and the pictures were shown with a contrast measure; and
it is unclear which value `measured` should hold when the test and the size each
have readings, and the first listed was recorded.

**`summaries/schoppik-2017-01.md`**

Most of the paper's main findings held up in this data, but its behavioral finding, that fish need these vestibular neurons to inflate the swim bladder, could not be tested because the counts after early ablation are not deposited. Most traced neurons project to the motoneurons that turn the eyes down, going by the authors' own classification. Activating the population with light turned the eyes down, and ablating it cut the gain of the vestibulo-ocular reflex by 96.5%. The model's result, that larger populations encode tilt better without changing motor strength, also held, with settings taken from the authors' code where the text is unclear. The link between labeling brightness and response size held only narrowly.

## End of run

15 turns, 1 minutes, $1.10 at API prices, result: success.
