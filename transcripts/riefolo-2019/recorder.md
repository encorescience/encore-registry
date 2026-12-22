# riefolo-2019 · recorder · run 51090191626

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; echo; done; head -3 docs/pilot-notes/knierim-2000-02.md; ls transcripts/riefolo-2019 summaries | head -40; python tools/readme_row.py riefolo-2019; wc attempts/riefolo-2019-01.yaml claims/riefolo-2019.yaml transcripts/riefolo-2019/*.md; grep -n -B5 -A40 '9V51-TJT' targets/dandisets.json | cut -c1-1500
```

**Agent calls Bash**

```bash
cat claims/riefolo-2019.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/riefolo-2019-01.yaml"
}
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e00e6cbb-8257-4a1a-b94d-cfc7c97da9d1/tool-results/b0h6hk25z.txt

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

```
1	schema_version: 3
2	id: riefolo-2019-01
3	datasets:
4	- archive: ebrains
5	  id: 9V51-TJT
6	  version: v1
7	  doi: 10.25493/9V51-TJT
8	  relation: primary
9	paper: doi:10.1021/jacs.9b03505
10	date: 2026-12-22
11	entry: riefolo-2019
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1035 more lines not kept]
```

```
<persisted-output>
Output too large (47.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e00e6cbb-8257-4a1a-b94d-cfc7c97da9d1/tool-results/b663qjg06.txt

Preview (first 2KB):
# Claims for Riefolo, Matera, Garrido-Charles, Gomila, Sortino, Agnetta, Claro, Masgrau, Holzgrabe,
# Batlle, Decker, Guasch & Gorostiza (2019), "Optical Control of Cardiac Function with a
# Photoswitchable Muscarinic Agonist", J. Am. Chem. Soc., doi:10.1021/jacs.9b03505. Its data are in
# EBRAINS 10.25493/9V51-TJT.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: paper/10.1021-jacs.9b03505.txt, whose header calls it the version of record with its
# supplements. It holds the main text with figure legends and the Supporting Information (SI, pages
# S1 to S23), which contains all the Methods. PDF pages 3 to 6 and SI pages S8, S9, S15, S20 and S22
# were opened to read figures. "By eye" marks a value read from a figure; none is used as an
# expected value, and one criterion takes its limit from one (fig6c-2p-near-ipx). Not supplied:
# Supporting Movie S1, an example only, on which no claim rests.
#
# Code: none. The paper links no repository. It names custom ImageJ and R scripts for the tadpole
# videos (SI 7.1) and FIJI for the calcium images (SI 4.1), without depositing them.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,330p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e00e6cbb-8257-4a1a-b94d-cfc7c97da9d1/tool-results/b0h6hk25z.txt | cut -c1-900 | head -c 24000
```

```
of record; the paper has no supplement and publishes no code, and its two
display equations were lost in extraction, so how Group A was evaluated, the
form of Eq 2 and the scikit-learn version are among nine details left open.
The two Table 3 cohort claims reproduce, the analysis subset of 53 exactly
under its assumption. No reading of Table 7 comes within tolerance in any of
192 combinations under any seed: the best is 83.0% accuracy (AUC 0.90), and
only in schemes where test participants enter the fitting; with
pre-processing inside the folds accuracy is at most 58.5% (AUC 0.53). The
same biased schemes give median accuracies of 78% to 81% on random features.
The latency, ensemble, LDA, weight, single-feature and 400-word claims fail
under the every-reading rule, and the single-feature comparison cannot tell
features apart, as the ensemble is below the 62.3% of calling everyone
non-PD. Group B gives at most 75.9% accuracy and AUC 0.635 in 256
combinations under the claim seed, and the clinician and combined abstract claims fail. The two
Welch ANOVAs (Figs 7 and 9) reproduce only when P_PD is grouped by predicted
class, cut from P_PD itself, which gives a large F by construction (118 of
120 Group A readings on random features); grouped by true status they do
not, and the record says the match is not evidence. Round 1 found that
circular grouping, that schemes b, c and e-b are biased upward, that the
Group B levodopa reading rested on an unmarked assumption, and that the
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 325,900p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e00e6cbb-8257-4a1a-b94d-cfc7c97da9d1/tool-results/b0h6hk25z.txt | cut -c1-900 | head -c 16000; python tools/readme_row.py riefolo-2019; ls transcripts/riefolo-2019; ls summaries | tail -3
```

```
claims were written from the version of record and its supplement; the paper
links no code, and its scripts are in the deposit. The dataset holds per-squid
values, not the recordings they were computed from, and the attempt tests
those. The metabolic, blood, exploration, hunting and CFF claims reproduce, often
with the paper's F, H and p exactly; `fig2g-attack-willingness` reproduces on
the counts of the R workspace's Figure 2G table (29 of 46, 8 of 36 and 8 of 22),
which give the paper's model exactly, since the per-squid file lacks 11
chronic-OA squid. `fig3c-ratio-declines` is not reproduced: only group means of
the ratio are deposited, and in no group is the mean below its 20 Hz value at
every frequency above 40 Hz; part of this is rounding to FFT bins of 1.953 Hz,
but acute-OA at 57.5 Hz (1.062) and chronic-OA at 47 Hz (1.039) are not.
`sfig3-prey-velocity-unchanged` is partial because the CO2 shrimp at 20 min are
not in the deposit. Body size, seawater chemistry, mean depth and ERG amplitude
attenuation are blocked. The transcriptomic claims were tested on the authors'
saved DESeq2 and GSEA objects in `Squid.RData`, not re-run, as R,
clusterProfiler and the authors' AnnotationForge database were not available,
so they show agreement with the authors' saved results; a new cell confirmed
that the saved DESeq2 fits use the deposited counts. `fig4a-pca` gives PC1 35.0%
and PC2 15.0%, but chronic-OA lies within the range of the control samples on
PC2 (reproduced if spread means their SD), `rnaseq-assembly` lacks the mapping
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 20,330p claims/riefolo-2019.yaml | head -c 24000
```

**Agent calls Bash**

```bash
head -c 25000 transcripts/riefolo-2019/author-report.md
```

```
# cells expressing M2 receptors under one-photon illumination, given as F/F0. The registry's record of
# the dataset (targets/ebrains.json) also printed its three file names and sizes. No file was opened
# and nothing here rests on those names.
#
# Data the paper used, as it reports them.
# - One-photon (1P) calcium imaging (Fig. 3, Fig. S4.1A, Fig. S4.2). HEK tsA201 cells expressing the
#   human M2 receptor and a chimeric Gi/Gq protein (GqTOP), loaded with OGB-1 AM, one image every 4 s,
#   F/F0 per cell. Cells: 130 with 30 pM iperoxo (IPX); 8 with 30 pM trans-PAI (Fig. 3b and S4.2C);
#   356 from 5 experiments at 10 pM and 293 from 6 experiments at 30 pM (Fig. 3d); 34 with light only;
#   direct application of trans or cis PAI, 167 and 150 cells at 3 pM, 296 and 150 at 10 pM, 8 and
#   230 at 30 pM. M1 against M2 receptor cells at 10 pM trans-PAI, numbers not given.
# - Two-photon (2P) calcium imaging at 840 nm (Fig. 6), 29 cells, one image every 4 s.
# - ECG of 9 anaesthetised male Wistar rats, trans group 5 and cis group 4, one of each used only to
#   find the dose range; heart rate and PR interval as change from baseline at 7 cumulative doses.
# - Video of the hearts of 4 paralysed Xenopus tropicalis tadpoles, before and in 10 uM PAI.
# - Absorption spectra, NMR and HPLC of PAI and NAI, and docking runs.
#
# Shared details of the calcium imaging, and what the paper leaves open.
#
# Periods. SI 4.1 gives light intervals of 5 min, with flashes of 3.5 s. The times are read from the
[... 291 more lines not kept]
```

```
# Reproduction attempt riefolo-2019-01: report

The attempt is recorded and handed over: of 40 claims, 6 are reproduced and 34 blocked. The dataset holds only the source data of Fig. 3, so 31 of the blocked claims have no data to test. The entry passes its checks with 0 errors, and both notebooks ran from a clean environment. I did not verify my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| fig3a-ipx-response | Reproduced (assumed) | 130 cells, average F/F0 peaks at 1.212 |
| fig3bc-trans-pai-activates | Reproduced (assumed) | peaks of 1.132 at 30 pM (8 cells) and 1.178 at 10 pM (7 cells) |
| fig3bcd-uv-reduces | Reproduced (assumed) | 0.0463 to 0.0068 at 10 pM; 0.0376 to 0.0127 at 30 pM |
| fig3bc-blue-restores | Reproduced (assumed) | larger under 460 nm than 365 nm by every measure |
| fig3c-diverse-time-courses | Reproduced (assumed) | all three types seen in 7 cells, under 12 threshold pairs |
| picomolar-potency | Reproduced (assumed) | iperoxo (IPX) and both PAI doses give a response |
| fig3a-ipx-light-no-effect | Blocked, `metadata_insufficient` | nothing shows whether light was applied |
| figs5-1-docking-pose, tables1-docking-affinity | Blocked, `methods_underspecified` | mean affinities -8.7 to -9.4 kcal/mol, against -11.5 and -11.8 |
| The other 31 (chemistry, SI controls, rats, tadpoles, two-photon) | Blocked, `data_missing` | not in the workbook |

- **Weakest result, trans-PAI at 30 pM:** the response comes mostly from 3 cells of one experiment. The other 5 cells alone do not pass the rule.
- **UV reduction:** this repeats only the paper's last averaging step. On the 8 deposited cells at 30 pM, the peak falls under UV but the mean rises.
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/riefolo-2019; cat author-revise-1-report.md author-revise-2-report.md claims-report.md claims-check-report.md
```

```
I've answered every point in the round-1 report, and one outcome changed. The entry runs clean, its checks give 0 errors, and round 1 is recorded for all 40 claims. Nothing is committed or pushed.

## Outcome changed
**`fig3a-ipx-light-no-effect`: blocked → not reproduced (assumed).**
- **What the search found:** the `Overview` sheet and `DataDescriptor.pdf` give no light times. A chart on the Fig. 3A sheet, plotting one cell of the first IPX recording, has unlabelled purple and blue blocks. They put 365 nm at about 5 to 10 min and 460 nm at about 10 to 15 min.
- **Why it is now tested:** the claims file says to use event times marked in the dataset. The criterion fails at those times, at shifts of half a minute, and at the published times.
- **What it does not show:** this is not evidence that light affects the response. The light starts while the IPX response is still fading, and the notebook and record say so.
- **For round 2 to judge:** reading the blocks as light is an assumption, based on the colours in the Fig. 3 legend.

The totals are now 6 reproduced, 1 not reproduced and 33 blocked.

## Corrected or added
- **Docking poses (B1):** the atom mapping is fixed, with a round-trip check, package versions and best poses printed. The statement that trans agrees with the paper is withdrawn.
- **Docking controls (B4):**
  - Iperoxo docks back to within 1.1 Å in the crystal structure, but lies more than 6 Å off in both opened models.
  - I also found that the receptor's hydrogens were placed differently on each run. They are now fixed, and two full runs gave identical results.
- **365 nm reduction (B3):** the notes and conclusion now report that the mean rises at 30 pM, and that the signal recovers before the 460 nm light.
- **First IPX recording (B6):** at least 7 of its 70 cells had already received PAI and light, which is now stated.
- **Fig. 3B (B7):** the sheet's MEAN and SEM columns match its 8 cells. The gap to the published panel is given by eye.
- **Time-co
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/riefolo-2019/verifier-1-report.md transcripts/riefolo-2019/verifier-2-report.md 2>/dev/null || cat verifier-1-report.md verifier-2-report.md
```

```
## A. Outcomes

There are 40 claims in the claims file. The notebooks test 6 and treat 34 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig3a-ipx-response | reproduced | The rule holds for the 130 pooled cells (peak 1.212 ± 0.010, bound 1.017). It also holds for each recording alone and under both F0 readings (cell 23). |
| fig3a-ipx-light-no-effect | blocked, metadata_insufficient | Only the 70-cell recording reaches the light periods, and nothing shown says whether or when it was lit. It falls where published Fig. 3a rises. At the figure's light times it fails all four readings: the 365 nm mean is 0.044 to 0.056 below the prior level, against an SEM of 0.008 (cell 25). That would be not_reproduced if the times were confirmed. See B2. |
| fig3bc-trans-pai-activates | reproduced | The rule holds at 30 pM (1.075 against 1.051) and 10 pM (1.116 against 1.030) (cell 27). The evidence is thin: exp_5 (5 of the 8 cells at 30 pM) fails alone, and the 10 pM cells are the paper's 7 example traces. |
| fig3bcd-uv-reduces | reproduced | The authors' per-experiment amplitudes fall from 0.046 to 0.007 at 10 pM (5 of 5 experiments) and from 0.038 to 0.013 at 30 pM (6 of 6 pairs) (cell 29). This checks their summary values, not a recomputation from traces. See B3. |
| fig3bc-blue-restores | reproduced | P, M and T are all larger under 460 nm at both doses. Peak minus SEM exceeds the 365 nm mean (1.098 against 1.046, and 1.080 against 1.011) (cell 32). |
| fig3c-diverse-time-courses | reproduced | All three types appear under all 12 threshold pairs (cell 34), and the plotted traces agree by eye. The step type rests mainly on cell18. |
| picomolar-potency | reproduced | Both claims it depends on hold. At 30 pM the peaks are 1.212 (IPX) and 1.132 (PAI) (cell 36). |
| figs5-1-docking-pose | blocked, methods_underspecified | The paper does not give the rotamers, and the criterion calls the receptor model open. The poses shown are mislabelled (B1), so they support neither
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -A25 '9V51-TJT' targets/dandisets.json | cut -c1-1200; grep -l '9V51' targets/*; grep -n -i -A25 '9V51-TJT' targets/ebrains.json | cut -c1-1200; ls docs/pilot-notes/riefolo* summaries/riefolo* ; cat summaries/README.md summaries/alonso-2020-01.md summaries/bianchi-2022-01.md; sed -n 330,699p claims/riefolo-2019.yaml | cut -c1-110 | grep -E -A3 '^- id|data:'
```

```
targets/ebrains.json
targets/ebrains_choices.yaml
6415:   "id": "9v51-tjt",
6416-   "kg_id": "d1a381b3-fa2f-4801-89ca-7cacf61ec2b3",
6417-   "name": "Characterization of a light-sensitive muscarinic agonist",
6418-   "url": "https://search.kg.ebrains.eu/instances/d1a381b3-fa2f-4801-89ca-7cacf61ec2b3",
6419:   "doi": "10.25493/9V51-TJT",
6420-   "published_version": "",
6421-   "latest": true,
6422-   "versions": [
6423:    "10.25493/9V51-TJT"
6424-   ],
6425-   "released": "2020-03-06",
6426-   "license": "Creative Commons Attribution Non Commercial No Derivatives 4.0 International",
6427-   "description": "Muscarinic acetylcholine receptors (mAChRs) are class A GPCRs characterized by a widespread tissue distribution and involved in the control of numerous central and peripheral physiological responses. We developed an M2 photoswitchable ligand, named PAI, for the optical control of (neuro)biological functions. This dataset contains the evaluation in vitro of the photopharmacological activity of PAI. We performed calcium imaging assay in genetically unmodified M2 mAChRs receptors overexpressed in mammalian HEK cells under 1P-illumination. Oregon Green BAPTA-1, AM was used as a fluorescent calcium probe. Cytosolic calcium oscillations are indicative of M2 receptor activation and are recorded as increments of the intracellular fluorescence (F/F0). The raw data are here available: PAI turned out to be a potent activator of M2 receptors in the dark or under illumination with blue light (460 nm) or white light (trans isomer), but inactive under UV illumination (cis isomer).",
6428-   "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p25b4e-hbp-d000023_Char_light-sensitive_musc_agon_pub/DataDescriptor.pdf",
6429-   "asset_count": 3,
6430-   "size_gb": 0.0023,
6431-   "data_standards": [
6432-    "Excel"
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/riefolo-2019-01.md <<'E'
# riefolo-2019, Riefolo et al. 2019

Six claims reproduced on the dataset, one not reproduced and 31 blocked, all 31
for missing data; the two docking claims, which also use the crystal structure
PDB 4MQT (`with_inputs`), are counted apart and are blocked as
`methods_underspecified`. All seven outcomes that are not blocked rest on an
assumption: the paper gives no test and no definition of a response on an
average trace, so the claims file's rule is used (peak minus SEM above the
highest average plus SEM of the first 3 min), and drug and light times are read
from the paper's figures or, for `fig3a-ipx-light-no-effect`, from unlabelled
shapes on a chart in the workbook. The first verification round agreed with all
40 outcomes, `fig3a-ipx-light-no-effect` then being blocked, but found the
search for light times incomplete; the author's wider search found the chart
shapes and changed that claim to not reproduced (assumed). The second round
agreed with all 40, and no outcome changed after it, so there was no third
round. EBRAINS gives the dataset no version name, and it is recorded as `v1`
with its DOI. The paper, Riefolo, Matera, Garrido-Charles et al., "Optical
Control of Cardiac Function with a Photoswitchable Muscarinic Agonist" (J. Am.
Chem. Soc., doi:10.1021/jacs.9b03505), presents PAI, an azobenzene ligand of the
M2 muscarinic receptor that is active in its trans form and is switched to cis
by 365 nm light and back by 460 nm light, and reports picomolar activation in
HEK cells, slowing of the heart in rats, reversible light control of the heart
rate in tadpoles, and activation with two-photon light. The claims were written
from the version of record with its Supporting Information; the paper links no
code, and its ImageJ and R scripts are not deposited. The dataset holds one
workbook with the one-photon calcium imaging of Fig. 3a to 3d, so the chemistry,
the calcium controls, the rat, tadpole and two-photon claims have no data to
test. The average response to 30 pM iperoxo (IPX) peaks at 1.212 in F/F0 over
130 cells, and trans-PAI gives peaks of 1.132 at 30 pM (8 cells) and 1.178 at
10 pM (7 cells, the authors' example traces); at 30 pM the response comes mostly
from 3 cells of one experiment, and the other 5 alone do not pass the rule.
`fig3bcd-uv-reduces` reproduces on the authors' per-experiment amplitudes (0.0463
to 0.0068 at 10 pM and 0.0376 to 0.0127 at 30 pM), which checks their summary
values and does not recompute them; on the 8 deposited cells at 30 pM the peak
falls under 365 nm but the mean rises (0.029 to 0.045), as the signal recovers
before the 460 nm light, which also qualifies `fig3bc-blue-restores`. All three
time-course types of Fig. 3c appear under each of 36 sets of thresholds, the step
resting on one cell. `fig3a-ipx-light-no-effect` fails in all of 16 rows, the
mean under 365 nm lying 0.070 below the last minute before the light, but the
record says this does not show an effect of light, as the light starts while the
response is fading and the shapes may not belong to the recording. For docking,
two receptor models were tried; the mean affinities are -9.30 to -9.80 kcal/mol
against the paper's -11.5 and -11.8, which cannot be told apart from a wrong
receptor model. Round 1 found that the docking code put coordinates on the wrong
atoms, that the docking had no positive control, that the rise of the mean under
365 nm at 30 pM had to be reported, and that the first IPX recording is not of
untreated cells; in reply the atom mapping was corrected, the statement that
trans-PAI agrees with the paper was withdrawn, and iperoxo was docked back as a
control. Round 2 found sentences the outputs did not support, among them that
the data descriptor cites the 3 pM result, and caveats left out, which were
corrected or added; the author's check of the hydrogen placement then showed
that the statement that iperoxo does not redock in either model was too strong,
as in one model it returns under 3 of 5 other placements. The author asked a
reader no questions. At first the main notebook ran in 12 s and the docking
notebook in about 19.5 min. The EBRAINS Knowledge Graph record timed out on all
three tries, so the file listing, the data descriptor, DataCite and the
registry's own list were used; the entry is locked to Python 3.12, as AutoDock
Vina would not install on 3.13; and an energy minimisation that had turned the
cis ligand into trans was fixed before the final runs.

The last 300 frames (20 min, from 26.4 min) of the seven cells in the Fig. 3C
sheet, titled 28042017_10pM PAI TRANS, are identical to the first IPX recording
of the Fig. 3A sheet for the same cell names, and the sheet does not mention IPX,
so read as titled it shows a large late response to PAI that is a response to
IPX (critical); by the order of the frames these cells had been given PAI before
IPX, so that recording is not of untreated cells. No cell of the workbook, nor
the data descriptor, says when the drug was given or the light was on; the only
marks are an orange bar and a purple and a blue block without labels on a chart
of the Fig. 3A sheet, which put the light at about 5 to 10 and 10 to 15 min where
the published Fig. 3a has it at 10 to 15 and 15 to 20 min, and the bar has the
colour the paper uses for PAI (major). The Fig. 3A sheet is not the published
Fig. 3a: it holds recordings of 20 min (70 cells) and 10 min (60 cells) where the
figure shows one trace of 25 min, and in the figure's light periods the deposited
average falls to 1.017 and 0.990 where the published one lies by eye at 1.05 to
1.10 (major). Traces are deposited for 7 of the 356 cells given 10 pM PAI and 8
of the 293 given 30 pM, and the recordings the descriptor cites as its technical
validation (light without PAI, cis-PAI at 10 and 30 pM, and the M1 receptor) are
not deposited (major). In the Fig. 3A sheet the average and SEM of the first
recording use 60 of the 70 cells while n is given as 70, so the peak is 1.287 in
the sheet and 1.269 over all 70; raw fluorescence in the Fig. 3B sheet is in the
hundreds for the exp_2 cells and in the millions for the exp_5 cells, with no
unit or explanation; and the Fig. 3D sheet has 7 experiments for 30 pM trans-PAI
and 6 under 365 nm where the legend says 6, with no cell counts (all minor).
Three questions are put to the paper's authors: which F0 and which measure give
the amplitudes of Fig. 3d, which recording is shown in Fig. 3a and whether the
blocks mark the light on the first deposited recording, and which rotamers of
Tyr-104, Tyr-403 and Tyr-426 were used for docking.

The author's points on the protocol: the entry needs a version name where EBRAINS
gives none; it does not say whether a claim that can be computed, but whose
condition is not shown to exist in the data, is not reproduced or blocked; it
does not say whether averaging deposited derived values counts as a test, which
was done here and marked as assumed; the severity table has no exact case for the
same data under two labels, which was rated critical; the claims file gives no
times for Fig. 3c, and they were measured from its scale bar; the schema does not
allow `assumed` on a blocked outcome, so those choices are listed as deviations;
the five-seed rule does not cover a blocked claim, and only the paper's three
docking runs per isomer and model were made; and editing the README forces a full
re-run, which the protocol could say.
E
cat > summaries/riefolo-2019-01.md <<'E'
In the deposited calcium imaging of cells expressing M2 receptors, the paper's findings on its light-switchable drug PAI hold: it activates the receptor at picomolar concentrations, 365 nm light reduces the response and 460 nm light restores it. The support is thin, as traces are deposited for only 15 of the 649 cells and the reduction rests mainly on the authors' summary values. The slowing of the heart in rats, the light control of heart rate in tadpoles and the two-photon activation could not be tested, as their data are not in the dataset. The control showing that light leaves the response to iperoxo unchanged did not reproduce, likely because the deposited recording is not the published one and its light times are uncertain.
E
wc -w summaries/riefolo-2019-01.md; grep -nP '—|\brather\b|\*\*' docs/pilot-notes/riefolo-2019-01.md summaries/riefolo-2019-01.md; git status --short; grep -n -A12 'tables1-docking-affinity' claims/riefolo-2019.yaml | head -30
```

```
124 summaries/riefolo-2019-01.md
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
?? docs/pilot-notes/riefolo-2019-01.md
?? scripts
?? summaries/riefolo-2019-01.md
329:- id: tables1-docking-affinity
330-  statement: The best docking poses have predicted affinities of -11.6, -11.6 and -11.3 kcal/mol for
331-    trans-PAI and -12.0, -11.8 and -11.6 kcal/mol for cis-PAI.
332-  source: SI Table S1
333-  inferred: Numbers from SI Table S1; no sentence states them.
334-  data: with_inputs
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/riefolo-2019-01.md <<'E'
In the deposited calcium imaging of cells expressing M2 receptors, the paper's findings on its light-switchable drug PAI hold: it activates the receptor at picomolar concentrations, UV light reduces the response and blue light restores it. The support is thin, as traces are deposited for only 15 of 649 cells and the UV reduction rests mainly on the authors' summary values. Slowing of the heart in rats, light control of heart rate in tadpoles and two-photon activation could not be tested, as their data are not in the dataset. The control finding that light leaves the iperoxo response unchanged did not reproduce, likely because the deposited recording is not the published one and its light times are uncertain.
E
wc -w summaries/riefolo-2019-01.md
sed -i 's/^workbook with the one-photon calcium imaging of Fig. 3a to 3d, so the chemistry,$/workbook with the one-photon calcium imaging of Fig. 3a to 3d, so the chemistry,/; s/^the calcium controls, the rat, tadpole and two-photon claims have no data to$/calcium control, rat, tadpole and two-photon claims have no data to/' docs/pilot-notes/riefolo-2019-01.md
grep -n -B1 -A1 '^calcium control, rat' docs/pilot-notes/riefolo-2019-01.md
cat docs/pilot-notes/riefolo-2019-01.md; git status --short docs summaries
```

```
118 summaries/riefolo-2019-01.md
26-workbook with the one-photon calcium imaging of Fig. 3a to 3d, so the chemistry,
27:calcium control, rat, tadpole and two-photon claims have no data to
28-test. The average response to 30 pM iperoxo (IPX) peaks at 1.212 in F/F0 over
# riefolo-2019, Riefolo et al. 2019

Six claims reproduced on the dataset, one not reproduced and 31 blocked, all 31
for missing data; the two docking claims, which also use the crystal structure
PDB 4MQT (`with_inputs`), are counted apart and are blocked as
`methods_underspecified`. All seven outcomes that are not blocked rest on an
assumption: the paper gives no test and no definition of a response on an
average trace, so the claims file's rule is used (peak minus SEM above the
highest average plus SEM of the first 3 min), and drug and light times are read
from the paper's figures or, for `fig3a-ipx-light-no-effect`, from unlabelled
shapes on a chart in the workbook. The first verification round agreed with all
40 outcomes, `fig3a-ipx-light-no-effect` then being blocked, but found the
search for light times incomplete; the author's wider search found the chart
shapes and changed that claim to not reproduced (assumed). The second round
agreed with all 40, and no outcome changed after it, so there was no third
round. EBRAINS gives the dataset no version name, and it is recorded as `v1`
[... 85 more lines not kept]
```

**Agent**

# riefolo-2019, Riefolo et al. 2019

Six claims reproduced on the dataset, one not reproduced and 31 blocked, all 31 for missing data; the two docking claims, which also use the crystal structure PDB 4MQT (`with_inputs`), are counted apart and are blocked as `methods_underspecified`. All seven outcomes that are not blocked rest on an assumption: the paper gives no test and no definition of a response on an average trace, so the claims file's rule is used (peak minus SEM above the highest average plus SEM of the first 3 min), and drug and light times are read from the paper's figures or, for `fig3a-ipx-light-no-effect`, from unlabelled shapes on a chart in the workbook. The first verification round agreed with all 40 outcomes, `fig3a-ipx-light-no-effect` then being blocked, but found the search for light times incomplete; the author's wider search found the chart shapes and changed that claim to not reproduced (assumed). The second round agreed with all 40, and no outcome changed after it, so there was no third round. EBRAINS gives the dataset no version name, and it is recorded as `v1` with its DOI. The paper, Riefolo, Matera, Garrido-Charles et al., "Optical Control of Cardiac Function with a Photoswitchable Muscarinic Agonist" (J. Am. Chem. Soc., doi:10.1021/jacs.9b03505), presents PAI, an azobenzene ligand of the M2 muscarinic receptor that is active in its trans form and is switched to cis by 365 nm light and back by 460 nm light, and reports picomolar activation in HEK cells, slowing of the heart in rats, reversible light control of the heart rate in tadpoles, and activation with two-photon light. The claims were written from the version of record with its Supporting Information; the paper links no code, and its ImageJ and R scripts are not deposited. The dataset holds one workbook with the one-photon calcium imaging of Fig. 3a to 3d, so the chemistry, calcium control, rat, tadpole and two-photon claims have no data to test. The average response to 30 pM iperoxo (IPX) peaks at 1.212 in F/F0 over 130 cells, and trans-PAI gives peaks of 1.132 at 30 pM (8 cells) and 1.178 at 10 pM (7 cells, the authors' example traces); at 30 pM the response comes mostly from 3 cells of one experiment, and the other 5 alone do not pass the rule. `fig3bcd-uv-reduces` reproduces on the authors' per-experiment amplitudes (0.0463 to 0.0068 at 10 pM and 0.0376 to 0.0127 at 30 pM), which checks their summary values and does not recompute them; on the 8 deposited cells at 30 pM the peak falls under 365 nm but the mean rises (0.029 to 0.045), as the signal recovers before the 460 nm light, which also qualifies `fig3bc-blue-restores`. All three time-course types of Fig. 3c appear under each of 36 sets of thresholds, the step resting on one cell. `fig3a-ipx-light-no-effect` fails in all of 16 rows, the mean under 365 nm lying 0.070 below the last minute before the light, but the record says this does not show an effect of light, as the light starts while the response is fading and the shapes may not belong to the recording. For docking, two receptor models were tried; the mean affinities are -9.30 to -9.80 kcal/mol against the paper's -11.5 and -11.8, which cannot be told apart from a wrong receptor model. Round 1 found that the docking code put coordinates on the wrong atoms, that the docking had no positive control, that the rise of the mean under 365 nm at 30 pM had to be reported, and that the first IPX recording is not of untreated cells; in reply the atom mapping was corrected, the statement that trans-PAI agrees with the paper was withdrawn, and iperoxo was docked back as a control. Round 2 found sentences the outputs did not support, among them that the data descriptor cites the 3 pM result, and caveats left out, which were corrected or added; the author's check of the hydrogen placement then showed that the statement that iperoxo does not redock in either model was too strong, as in one model it returns under 3 of 5 other placements. The author asked a reader no questions. At first the main notebook ran in 12 s and the docking notebook in about 19.5 min. The EBRAINS Knowledge Graph record timed out on all three tries, so the file listing, the data descriptor, DataCite and the registry's own list were used; the entry is locked to Python 3.12, as AutoDock Vina would not install on 3.13; and an energy minimisation that had turned the cis ligand into trans was fixed before the final runs.

The last 300 frames (20 min, from 26.4 min) of the seven cells in the Fig. 3C sheet, titled 28042017_10pM PAI TRANS, are identical to the first IPX recording of the Fig. 3A sheet for the same cell names, and the sheet does not mention IPX, so read as titled it shows a large late response to PAI that is a response to IPX (critical); by the order of the frames these cells had been given PAI before IPX, so that recording is not of untreated cells. No cell of the workbook, nor the data descriptor, says when the drug was given or the light was on; the only marks are an orange bar and a purple and a blue block without labels on a chart of the Fig. 3A sheet, which put the light at about 5 to 10 and 10 to 15 min where the published Fig. 3a has it at 10 to 15 and 15 to 20 min, and the bar has the colour the paper uses for PAI (major). The Fig. 3A sheet is not the published Fig. 3a: it holds recordings of 20 min (70 cells) and 10 min (60 cells) where the figure shows one trace of 25 min, and in the figure's light periods the deposited average falls to 1.017 and 0.990 where the published one lies by eye at 1.05 to 1.10 (major). Traces are deposited for 7 of the 356 cells given 10 pM PAI and 8 of the 293 given 30 pM, and the recordings the descriptor cites as its technical validation (light without PAI, cis-PAI at 10 and 30 pM, and the M1 receptor) are not deposited (major). In the Fig. 3A sheet the average and SEM of the first recording use 60 of the 70 cells while n is given as 70, so the peak is 1.287 in the sheet and 1.269 over all 70; raw fluorescence in the Fig. 3B sheet is in the hundreds for the exp_2 cells and in the millions for the exp_5 cells, with no unit or explanation; and the Fig. 3D sheet has 7 experiments for 30 pM trans-PAI and 6 under 365 nm where the legend says 6, with no cell counts (all minor). Three questions are put to the paper's authors: which F0 and which measure give the amplitudes of Fig. 3d, which recording is shown in Fig. 3a and whether the blocks mark the light on the first deposited recording, and which rotamers of Tyr-104, Tyr-403 and Tyr-426 were used for docking.

The author's points on the protocol: the entry needs a version name where EBRAINS gives none; it does not say whether a claim that can be computed, but whose condition is not shown to exist in the data, is not reproduced or blocked; it does not say whether averaging deposited derived values counts as a test, which was done here and marked as assumed; the severity table has no exact case for the same data under two labels, which was rated critical; the claims file gives no times for Fig. 3c, and they were measured from its scale bar; the schema does not allow `assumed` on a blocked outcome, so those choices are listed as deviations; the five-seed rule does not cover a blocked claim, and only the paper's three docking runs per isomer and model were made; and editing the README forces a full re-run, which the protocol could say.

**Summary** (`summaries/riefolo-2019-01.md`)

In the deposited calcium imaging of cells expressing M2 receptors, the paper's findings on its light-switchable drug PAI hold: it activates the receptor at picomolar concentrations, UV light reduces the response and blue light restores it. The support is thin, as traces are deposited for only 15 of 649 cells and the UV reduction rests mainly on the authors' summary values. Slowing of the heart in rats, light control of heart rate in tadpoles and two-photon activation could not be tested, as their data are not in the dataset. The control finding that light leaves the iperoxo response unchanged did not reproduce, likely because the deposited recording is not the published one and its light times are uncertain.

(This dataset has no entry in `targets/dandisets.json`, only in `targets/ebrains.json`, so there is no `catalystneuro` field and the notes say nothing about a conversion.)

## End of run

13 turns, 1 minutes, $0.92 at API prices, result: success.
