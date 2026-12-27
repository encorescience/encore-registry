# dimitriadis-2018 · recorder · run 51899135355

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat "$f"; done; ls transcripts/dimitriadis-2018 summaries | head -60; python tools/readme_row.py dimitriadis-2018; wc -c attempts/dimitriadis-2018-01.yaml claims/dimitriadis-2018.yaml transcripts/dimitriadis-2018/*.md; python3 -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'hdr-1' in json.dumps({k:v for k,v in x.items() if isinstance(v,str)}): print(json.dumps(x,indent=1)[:5000])
        for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)"
```

```
<persisted-output>
Output too large (38.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cee1264-30b3-4237-8e82-dc3cb55655fe/tool-results/br58l9ozh.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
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

**Agent calls Read**

```json
{
 "file_path": "claims/dimitriadis-2018.yaml"
}
```

```
1	# Claims for Dimitriadis, Neto, Aarts, ... & Kampff (2018), "Why not record from every electrode
2	# with a CMOS scanning probe?", bioRxiv, doi:10.1101/275818, tested on CRCNS data set hdr-1
3	# (doi:10.6080/K02V2D9Z).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read. The bioRxiv preprint, the version posted March 24, 2020 (28 pages with Tables 1 and
8	# 2), main text, Methods and legends, and its Supplementary Information (Figures 1 to 5, Tables 1
9	# to 3). The PDF pages of Box 1, Figures 2, 4, 5 (legend), 6 and 7 and of Supplementary Figures 4
10	# and 5 were opened to read the panels. Supplementary Movie 1 was not supplied; no claim uses it.
11	#
12	# Data the paper used, in four sets.
13	# (S1) Ultra-dense survey (Figure 7, Supplementary Table 2), the set hdr-1 is described as
14	# holding. Passive 256-channel probe, 255 electrodes of 5 x 5 um at 6 um pitch in 17 rows of 15,
15	# plus one large reference. Lister Hooded rats, 400 to 700 g, both sexes, urethane. Four
16	# penetrations, 18 recordings of 30 minutes. Labels, depth of tip (mm), AP and ML (mm):
17	#   AP -3.15, ML 1.94: Co1 0.6, Co2 0.7, Co3 0.8, H1 2.5, H2 3.3, H3 3.5, T1 4.6, T2 6.4
18	#   AP -10.60, ML 0.65: CR1 1.5, CR2 1.7, CR3 2.1
19	#   AP +1.91, ML 1.79: Co4 1.4, St1 3.8, St2 5.5, St3 5.6
20	#   AP +2.02, ML 4.11: CoP1 2.8, CoP2 3.2, CoP3 3.6
[... 785 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/dimitriadis-2018-01.yaml"
}
```

**Agent calls Bash**

```bash
cat transcripts/dimitriadis-2018/author-report.md
```

```
1	schema_version: 3
2	id: dimitriadis-2018-01
3	datasets:
4	- archive: crcns
5	  id: hdr-1
6	  version: unversioned
7	  doi: 10.6080/K02V2D9Z
8	  relation: primary
9	- archive: ebrains
10	  id: 1YN8-1J4
11	  version: v1
12	  doi: 10.25493/1YN8-1J4
13	  relation: primary
14	paper: doi:10.1101/275818
15	date: '2026-12-22'
16	entry: dimitriadis-2018
17	provenance:
18	  kind: agent
19	  accountable:
20	    name: CatalystNeuro
[... 884 more lines not kept]
```

```
The attempt on dimitriadis-2018 is finished: of 27 claims, 18 are reproduced, 3 partially reproduced, 2 not reproduced and 4 blocked. The entry passes its checks and ran from a clean environment, and the handover is built. I did not commit anything or verify my own work.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| fig7a-survey-18-recordings | reproduced | 18 recordings, 4 penetrations, 5 regions |
| fig7a-13-fold-density | reproduced | 255 electrodes, ratio 12.75 |
| fig7b-adjacent-electrodes | reproduced, assumed | 15 cortex, 17 cerebellum and 15 striatum units, all on 3 or more electrodes |
| fig7b-example-peaks | partial, assumed | 1 panel of 4; random places match one 46 to 48% of the time |
| noise-active-groups | reproduced | 10.15 and 12.01 uV |
| noise-reference-type | reproduced | 11.65 and 12.54 uV |
| noise-in-vivo-similar | reproduced | 11.65 and 10.40 uV |
| fig1-spikes-three-regions | reproduced | 3, 3 and 9 separate sources |
| table1-units-per-session | reproduced | all within 4%, Animals 2 and 3 exact |
| units-seven-regions | reproduced | Animal 2, over 1000 units; only 1 to 3 in the zona incerta |
| chronic-stability-10-days | reproduced | 0.75 and 0.98 |
| probe-reuse-same-quality | reproduced | later animals not consistently lower |
| spike-rate-per-session | reproduced | 3.26 to 8.37 million per hour |
| spike-spread-40-electrodes | not reproduced | none of 17 readings gives both halves |
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/$(basename $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | sed -n 2p)); cat docs/pilot-notes/$(basename $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | sed -n 3p)); wc -w $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); tail -c +2000 docs/pilot-notes/adams-2017-01.md
```

```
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
the first, and with saved checkpoint copies of the turning notebooks that
colour three more flies changed the second to reproduced (assumed). The second
round agreed with 25 outcomes, would have rated `fig5-v-precedes-lag`
partially reproduced, which the author kept as reproduced with the
disagreement recorded, and held that `methods-photobleaching` had not been
shown too large; the author proposed reproduced, and a third round reviewed
that one claim and agreed. CRCNS has one published state of fly-1, recorded as
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
for n in 4 5; do cat $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | sed -n ${n}p); done
```

```
# allen-2026, Allen et al. 2026

Fifteen claims reproduced on the dataset, one partially, one not reproduced
and four blocked, all four for missing data; the ten transcriptomic claims,
whose reads and assembly are in NCBI SRA and TSA (`data: elsewhere`), are
counted apart, with seven reproduced, two partially and one not reproduced.
One outcome, `fig4a-pca`, rests on an assumption. The first verification round
agreed with 28 of the 31 outcomes and gave `fig2g-attack-willingness` as
reproduced where the record had not reproduced, and
`sfig3-prey-velocity-unchanged` and `rnaseq-assembly` as partially reproduced
where it had reproduced; the author took all three. The second round agreed
with all 31, and nothing was proposed after it, so there was no third round. It
pins version 439366, the only public version. The paper, Allen, Yan, Kuan et
al., "Neurometabolic rewiring in squid (Sepioteuthis lessoniana) optic lobes
drives behavioral plasticity and visual integration under environmental
acidification" (Communications Biology 9:229), rears bigfin reef squid at pH
8.2, with 7 days at pH 7.8 after 90 days (acute-OA) or at pH 7.8 from hatching
(chronic-OA), and reports a higher metabolic rate, lower ammonia excretion and
higher blood pH, PCO2 and [HCO3-] under chronic-OA, more time in the upper half
of the arena and longer hunts under acute-OA, fewer attacks on prey under both,
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py dimitriadis-2018; ls transcripts/dimitriadis-2018 ; ls summaries | tail -5; for f in $(ls -t summaries/*.md | head -3); do echo "== $f"; cat $f; done; grep -n -B12 -A25 'hdr-1' targets/dandisets.json | head -120; wc -c transcripts/dimitriadis-2018/*report.md
```

**Agent calls Bash**

```bash
cd transcripts/dimitriadis-2018; for f in $(ls *-report.md | grep -v '^author-report'); do echo "=== $f"; head -c 14000 $f; done
```

```
| [CRCNS:hdr-1](http://crcns.org/data-sets/methods/hdr-1), [EBRAINS:1YN8-1J4](https://doi.org/10.25493/1yn8-1j4) | [Dimitriadis et al. 2018](https://doi.org/10.1101/275818) | 14 | 3 | 2 | 4 | [`dimitriadis-2018`](entries/dimitriadis-2018) |
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
zhong-2026-01.md
zhu-2022-01.md
zhu-2023-02.md
zhuang-2025-01.md
zynudheen-2026-01.md
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cee1264-30b3-4237-8e82-dc3cb55655fe/tool-results/bkkynt1e2.txt

Preview (first 2KB):
=== author-revise-1-report.md
The round 1 revision is done and no outcomes changed, but the clean run is incomplete: `acute_cmos.ipynb` failed. Google Drive's daily quota for the acute CMOS recordings ran out, partly because of my own runs, and tries from 01:32 to 02:09 UTC all failed.

- **Affected claims:** `noise-active-groups`, `noise-reference-type`, `noise-in-vivo-similar` and `fig1-spikes-three-regions`.
- **Where their numbers come from:** the same cells ran successfully at 23:08 UTC, before I moved them to their own notebook. The main values equal those the verifier reviewed. The record says this for each claim.
- **What is missing:** those four claims have no executed copy, there is no clean-run stamp, and the handover was not built. Before round 2, re-run `python tools/entry.py all entries/dimitriadis-2018` once the quota resets, then run `handover`.

The other two notebooks passed (49 and 9 minutes), their conclusions match the new numbers, and `entry.py check` gives 0 errors.

## Outcomes
The verifier agreed with all 27: 18 reproduced, 3 partially reproduced, 2 not reproduced and 4 blocked. No findings are rated critical, and there are no questions for a reader.

## Added or corrected
- **Three notebooks:** the entry is split into the ultra-dense survey, the chronic recordings and the acute recordings. The single notebook had taken 70 minutes, over the 60-minute limit.
- **Figure 7B:**
  - All ten candidate recordings are now sorted, not five, with a quality table for every good unit.
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/dimitriadis-2018; tail -c +1900 author-revise-1-report.md; echo; echo =====2; cat author-revise-2-report.md; echo ====; cat claims-check-report.md claims-report.md
```

```
ies both halves of the claim.
- **Noise claims:** the text now says they match only in the paper's scale. The deposit's own document states a gain of 1000, which puts the values outside tolerance. I also added RMS values, a channel-order check and a check of the electrode lists.
- **Wording:** PCA is described as matching in direction only, Figure 6B as weak and Figure 6C as fragile.
- **Other outputs:** archive listings behind the blocked claims, region coverage for the variant poke tests, and how 90 deposited pokes become 88.

## Not done
- **Kilosort 1 comparison:** it needs MATLAB and a GPU.
- **t-SNE re-run:** I did not run or time one, so the deposited embeddings are still taken as given.
- **The paper's 83 pokes for Animal 1:** nothing I found in the deposit or the code explains how they were chosen. It remains a question for the paper's authors.

=====2
The round 2 revision is finished. No outcome changed and none is proposed, so a third verification round has nothing to review. The clean run passed all three notebooks, and `entry.py check` gives 0 errors.

## Outcomes
The verifier agreed with all 27: 18 reproduced, 3 partially reproduced, 2 not reproduced and 4 blocked. No finding is rated critical, and there are no questions for a reader.

## The main correction: `fig7b-example-peaks`
- **Cause:** the notes and conclusion were not wrong for the run they came from. The spike sorting gives slightly different units on different machines, and the verifier read a copy made on another one.
- **Numbers:** this run matches two of the four panels in the main reading, as the record said. The verifier's copy matched three. Both counts are partial under the criterion.
- **Text:** the conclusion, summary, notes and README now say that the count depends on the machine and that the evidence is weak.
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/dimitriadis-2018; cat verifier-1-report.md; echo; echo ====2; cat verifier-2-report.md
```

```
## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig7a-survey-18-recordings | reproduced | 18 distinct files, 4 AP/ML pairs, 5 regions and both orientations (cells 3, 9). File names and coordinates match Supplementary Table 2, apart from an `_int16` suffix on four. Lengths run from 17.3 to 31.6 min against "30 minutes", which does not decide the outcome. |
| fig7a-13-fold-density | reproduced | The map holds 255 electrodes in 17 x 15, and the ratio is 12.75 (cell 11). |
| fig7b-adjacent-electrodes | reproduced | Under reading (a), every "good" unit in Co2, Co3, Co4, CR1 and St2 covers at least 3 electrodes; averages at random times never do (cell 15). Reading (b) cannot discriminate, because 93–100% of random-time averages pass it. |
| fig7b-example-peaks | partially_reproduced | At most 2 of 4 panels match under one reading and mirror image, and Cerebellum never matches (cell 17). This is weak evidence: randomly moved panels give at least 1 match in about 82% of draws and at least 2 in about 19%. |
| suppfig5-impedance | blocked (data_missing) | The hdr-1 listing holds only the 18 recordings, documents and checksums. The authors' script reads the impedances from a private drive path. |
| ultradense-noise-saline | blocked (data_missing) | No saline file is in hdr-1, spe-2, the Google Drive folder or EBRAINS. |
| noise-active-groups | reproduced | 10.15 and 12.01 uV against 10.2 and 12.0, in the right order (cell 21). This holds only in the authors' scale (B1). |
| noise-reference-type | reproduced | 11.65 and 12.54 uV against 11.7 and 12.5 (cell 23). Same scale caveat. |
| noise-saline-cmos-vs-passive | blocked (data_missing) | The Drive folder lists 13 in-brain recordings and documents, and no saline file. |
| noise-in-vivo-similar | reproduced | 11.65 and 10.40 uV, a difference of 1.24, below 6.7 (cell 25). Same scale caveat for the CMOS value. |
| fig1-spikes-three-regions | reproduced | There are 3, 3 and 9 separate sources in cortex, hippocampus and
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i 'hdr' targets/dandisets.json | head; grep -rn -il 'hdr-1' targets | head; python3 -c "
import json
d=json.load(open('targets/dandisets.json'));print(type(d),list(d)[:8] if isinstance(d,dict) else d[0])"; head -c 1200 targets/dandisets.json; git status --short; ls questions | grep dimit; cat docs/pilot-notes/knierim-2000-02.md | head -5; grep -ln 'CRCNS' docs/pilot-notes/*.md
```

```
targets/crcns.json
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
{
 "schema_version": 1,
 "generated": "2026-12-21T00:16:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 698,
  "with_a_paper": 425,
  "with_a_published_version": 376,
  "papers": 411,
  "converted_by_catalystneuro": 52
 },
 "targets": [
  {
   "dandiset": "000003",
   "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
   "published_version": "0.261122.2143",
   "asset_count": 101,
   "size_gb": 1887.65,
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/dimitriadis-2018-01.md <<'EOF'
# dimitriadis-2018, Dimitriadis et al. 2018

Fourteen claims reproduced on the dataset, three partially reproduced, two not
reproduced and four blocked, all four for missing data; the four claims on the
acute CMOS recordings in the authors' Google Drive folder (`data: elsewhere`)
are counted apart, all reproduced. Three outcomes rest on an assumption:
`fig7b-adjacent-electrodes` and `fig7b-example-peaks`, that Kilosort4 and its
"good" label stand in for the paper's Kilosort with curation by hand, and
`fig6b-self-similar-regions`, that the DBSCAN rule the Methods give for the
video applies to the firing-rate embedding. Both verification rounds agreed
with all 27 outcomes, and nothing was proposed after the second, so there was
no third round. CRCNS gives hdr-1 no version, recorded as `unversioned`; the
record also lists EBRAINS 1YN8-1J4, version v1, as a primary dataset. The paper,
Dimitriadis, Neto, Aarts, ... and Kampff, "Why not record from every electrode
with a CMOS scanning probe?" (bioRxiv, doi:10.1101/275818), records with the
NeuroSeeker CMOS probe in anesthetized and freely moving rats and with a
256-channel ultra-dense probe, and reports more than 1000 units at once across
seven regions with one shaft, noise in the brain close to that of a passive
probe, firing changes around nose pokes, and a loss of units and of structure in
t-SNE embeddings when electrode density is lowered. The claims were written from
the preprint version posted March 24, 2020, its supplement and the authors' code
at commit f138cf5. hdr-1 holds only the ultra-dense survey, four of the 27
claims. The claims file names no deposit for the chronic recordings, but the
author found them in the EBRAINS deposit by the paper's authors, which made 15
claims testable; these start from the authors' curated sorting and deposited
t-SNE embeddings, and neither the sorting nor the t-SNE was run again. The unit
totals are within 3.8% of Table 1 and exact in Animals 2 and 3, the factors of
unit loss at 16 times lower density are 6.88 for all units and 19.05 for single
units summed over animals, and all twelve shares of Table 2 are within 10%.
Several reproduced outcomes are thin: in `units-seven-regions` the zona incerta
holds 3 and 1 units of Animal 2's 1172 and 1147, `fig6b-self-similar-regions` is
weak, with 0.983 against 0.977 in Animal 3, where "lost" is not shown, and
`fig6c-six-of-72-clusters` turns on one ratio of 0.5398 at a cut-off of 0.54 and
gives 6, 5, 5, 6 and 5 over the five seeds. The CMOS noise values (10.15 and
12.01 uV with 2 and 12 groups, 11.65 and 12.54 uV with external and internal
reference) match only in the paper's scale, a factor of 1171.87; at the gain of
1000 the deposit states they are outside the tolerance. `spike-spread-40-electrodes`
is not reproduced, as none of 24 combinations of reading and session puts spikes
on 10 to 50 electrodes with most on at least 40, and
`fig4-order-across-animals` gives three different orders of the six shared
regions (Kendall tau -0.60, 0.33 and -0.73). `fig4-poke-time-and-regions` is
partial because Animal 1 has significant points in one or two of seven regions,
and `pca-variance-explained` because average rates give 23.1% and 49.3% against
13% and 33%, with only the direction holding. `fig7b-example-peaks` matches two
panels of four in the final run, and random places match two or more in 33 to
36% of draws, so the evidence is weak. The impedance and the noise of the
ultra-dense probe in saline, the comparison of the two probes in saline and the
count of probes removed intact are blocked. Round 1 found that only five of the
ten candidate recordings for Figure 7B had been sorted, that the noise reading
of the spike spread covered one animal, and that the scale of the CMOS noise,
the PCA variant and the fragile Figure 6 results had to be stated; in reply all
ten were sorted, a stricter set of units was added, the noise reading was
extended to all three animals and the single notebook was split into three.
Round 2 found that the text on Figure 7B contradicted the output it reviewed,
which matched three panels; the sorting gives slightly different units on
different machines, and the notes now give both sets of numbers. An early run
failed after 19 minutes when a sorting worker died, probably from lack of
memory, and the author's final run took 46 minutes. In the first revision the
acute notebook failed on Google Drive's daily quota, and it ran in full before
round 2. In the second, the first clean run failed when a sorting cell passed
the limit of 3600 s, and in the run kept the survey notebook took 72 minutes,
over the protocol's 60.

hdr-1 does not say which electrodes are non-functional, although the paper says
16 of 255 are (major); the authors' code lists the 16 channels, and they are the
quietest of nearly every recording (4 to 5 uV against 8 to 15), so a user would
take them for good ones. In the EBRAINS deposit, "Data sets used.docx" says to
use the denoised sorting for Animal 1 day 7, but only 102 of its 2240 templates
are labelled as units, while the sorting in Analysis/Kilosort has 840 and matches
Table 1 (major). Files there above about 1 GB are served as a JSON list of pieces
under the file's own name, which the user must join (major). The hdr-1
recordings last 17.3 to 31.6 minutes, where the paper's table says 30 minutes
each, and the file names of CoP1, CoP2, CoP3 and St2 end in _int16, which
DataSummary.xlsx does not have; the saline recording and the impedances behind
Supplementary Figure 5 are not in hdr-1; and Animal 1's labels give 1155, 840 and
868 units against Table 1's 1113, 831 and 848 (all minor). In the paper, the
Bonsai workflow deposited with the acute files multiplies volts by 1171.87 where
a gain of 1000 calls for 1000, so the CMOS noise values look about 17% too high;
the 13% and 33% of variance come out only when each neuron is reduced to fired or
not in the window, as the code does, and not with the average rates of the
Methods; and Sparse long is a reduction by 4 in the Results and by 8 in the
legend of Figure 5, where the deposited channel maps have 360 of 1440 electrodes
in Animals 1 and 2 and 296 in Animal 3. Seven questions are put to the paper's
authors: whether the gain differed from 1000, which matrix was used for the
published embeddings, which recordings, units and sorter settings are behind
Figure 7B, the rule for an electrode that shows a spike, whether the video's
DBSCAN rule and the cut-off of 0.54 were used for Figure 6, how the order of
regions was compared over animals, and how the 83 pokes of Animal 1 and the 100
of Animal 3 were chosen.

The author's points on the protocol: the claims file gives `data: dataset` for
the chronic claims but names no deposit, and the EBRAINS one was used and listed
with the claims file left unchanged; Google Drive files and CRCNS data have no
version to pin, and file ids and dates or MD5 sums were recorded; the archive
page describes opening zips in place, but hdr-1 is `.tar.gz`, which can only be
read forward and was streamed; it does not say whether an authors' curated
sorting may replace a new one, which was done and recorded as a deviation; five
seeds are costly for a spike sorter, and all five were run on one recording per
region only; it defines no outcome for a variant that matches when the main
method does not, and partial was chosen for the PCA as the ordering holds;
correcting `runtime_minutes` after a run invalidates that run; and `lock` keeps
old hashes from an existing lock file, which broke the torch install until the
file was deleted.
EOF
cat > summaries/dimitriadis-2018-01.md <<'EOF'
Most of the main findings hold up in this data, though the chronic results start from the authors' own curated spike sorting. One CMOS probe shaft recorded more than 1000 units at once across seven brain regions, and lowering electrode density 16-fold cut all units by a factor of 6.88. Firing changed around nose pokes in all three rats, but a shared order of regions did not reproduce, probably because the paper judged it by eye. Behaviour-related structure in the population activity was clearer with the full probe, though only weakly so in one animal. Noise in the brain was close to that of a passive probe, but the contrast in saline could not be tested because those recordings are not deposited.
EOF
wc -w summaries/dimitriadis-2018-01.md docs/pilot-notes/dimitriadis-2018-01.md; grep -nE '—|–|\brather\b|\*\*' summaries/dimitriadis-2018-01.md docs/pilot-notes/dimitriadis-2018-01.md; git status --short docs summaries entries attempts claims; grep -n '"data: dataset"\|data: dataset' transcripts/dimitriadis-2018/author-report.md
```

```
122 summaries/dimitriadis-2018-01.md
1320 docs/pilot-notes/dimitriadis-2018-01.md
1442 total
?? docs/pilot-notes/dimitriadis-2018-01.md
?? summaries/dimitriadis-2018-01.md
69:1. **Unnamed deposit:** the claims file says `data: dataset` but names no deposit for the chronic data. I used the EBRAINS one, listed it under datasets and inputs, and left the claims file unchanged.
```

**Agent calls Bash**

```bash
cat > summaries/dimitriadis-2018-01.md <<'EOF'
Most of the main findings hold up in this data, though the chronic results start from the authors' own curated spike sorting. One CMOS probe shaft recorded more than 1000 units at once across seven brain regions, and lowering electrode density 16-fold cut all units by a factor of 6.88. Firing changed around nose pokes in all three rats, but a shared order of regions did not reproduce, probably because the paper judged it by eye. Behaviour-related structure in population activity was clearer with the full probe, though only slightly in one animal. Noise in the brain was close to a passive probe's, but the contrast in saline could not be tested because those recordings are not deposited.
EOF
wc -w summaries/dimitriadis-2018-01.md; cat docs/pilot-notes/dimitriadis-2018-01.md | wc -L
```

```
118 summaries/dimitriadis-2018-01.md
84
```

**Agent**

I've written both files and changed nothing else. hdr-1 has no entry in `targets/dandisets.json` (it is listed in `targets/crcns.json`), so there is no `catalystneuro` field to read and the notes leave out the CatalystNeuro sentence.

**`docs/pilot-notes/dimitriadis-2018-01.md`**

# dimitriadis-2018, Dimitriadis et al. 2018

Fourteen claims reproduced on the dataset, three partially reproduced, two not reproduced and four blocked, all four for missing data; the four claims on the acute CMOS recordings in the authors' Google Drive folder (`data: elsewhere`) are counted apart, all reproduced. Three outcomes rest on an assumption: `fig7b-adjacent-electrodes` and `fig7b-example-peaks`, that Kilosort4 and its "good" label stand in for the paper's Kilosort with curation by hand, and `fig6b-self-similar-regions`, that the DBSCAN rule the Methods give for the video applies to the firing-rate embedding. Both verification rounds agreed with all 27 outcomes, and nothing was proposed after the second, so there was no third round. CRCNS gives hdr-1 no version, recorded as `unversioned`; the record also lists EBRAINS 1YN8-1J4, version v1, as a primary dataset. The paper, Dimitriadis, Neto, Aarts, ... and Kampff, "Why not record from every electrode with a CMOS scanning probe?" (bioRxiv, doi:10.1101/275818), records with the NeuroSeeker CMOS probe in anesthetized and freely moving rats and with a 256-channel ultra-dense probe, and reports more than 1000 units at once across seven regions with one shaft, noise in the brain close to that of a passive probe, firing changes around nose pokes, and a loss of units and of structure in t-SNE embeddings when electrode density is lowered. The claims were written from the preprint version posted March 24, 2020, its supplement and the authors' code at commit f138cf5. hdr-1 holds only the ultra-dense survey, four of the 27 claims. The claims file names no deposit for the chronic recordings, but the author found them in the EBRAINS deposit by the paper's authors, which made 15 claims testable; these start from the authors' curated sorting and deposited t-SNE embeddings, and neither the sorting nor the t-SNE was run again. The unit totals are within 3.8% of Table 1 and exact in Animals 2 and 3, the factors of unit loss at 16 times lower density are 6.88 for all units and 19.05 for single units summed over animals, and all twelve shares of Table 2 are within 10%. Several reproduced outcomes are thin: in `units-seven-regions` the zona incerta holds 3 and 1 units of Animal 2's 1172 and 1147, `fig6b-self-similar-regions` is weak, with 0.983 against 0.977 in Animal 3, where "lost" is not shown, and `fig6c-six-of-72-clusters` turns on one ratio of 0.5398 at a cut-off of 0.54 and gives 6, 5, 5, 6 and 5 over the five seeds. The CMOS noise values (10.15 and 12.01 uV with 2 and 12 groups, 11.65 and 12.54 uV with external and internal reference) match only in the paper's scale, a factor of 1171.87; at the gain of 1000 the deposit states they are outside the tolerance. `spike-spread-40-electrodes` is not reproduced, as none of 24 combinations of reading and session puts spikes on 10 to 50 electrodes with most on at least 40, and `fig4-order-across-animals` gives three different orders of the six shared regions (Kendall tau -0.60, 0.33 and -0.73). `fig4-poke-time-and-regions` is partial because Animal 1 has significant points in one or two of seven regions, and `pca-variance-explained` because average rates give 23.1% and 49.3% against 13% and 33%, with only the direction holding. `fig7b-example-peaks` matches two panels of four in the final run, and random places match two or more in 33 to 36% of draws, so the evidence is weak. The impedance and the noise of the ultra-dense probe in saline, the comparison of the two probes in saline and the count of probes removed intact are blocked. Round 1 found that only five of the ten candidate recordings for Figure 7B had been sorted, that the noise reading of the spike spread covered one animal, and that the scale of the CMOS noise, the PCA variant and the fragile Figure 6 results had to be stated; in reply all ten were sorted, a stricter set of units was added, the noise reading was extended to all three animals and the single notebook was split into three. Round 2 found that the text on Figure 7B contradicted the output it reviewed, which matched three panels; the sorting gives slightly different units on different machines, and the notes now give both sets of numbers. An early run failed after 19 minutes when a sorting worker died, probably from lack of memory, and the author's final run took 46 minutes. In the first revision the acute notebook failed on Google Drive's daily quota, and it ran in full before round 2. In the second, the first clean run failed when a sorting cell passed the limit of 3600 s, and in the run kept the survey notebook took 72 minutes, over the protocol's 60.

hdr-1 does not say which electrodes are non-functional, although the paper says 16 of 255 are (major); the authors' code lists the 16 channels, and they are the quietest of nearly every recording (4 to 5 uV against 8 to 15), so a user would take them for good ones. In the EBRAINS deposit, "Data sets used.docx" says to use the denoised sorting for Animal 1 day 7, but only 102 of its 2240 templates are labelled as units, while the sorting in Analysis/Kilosort has 840 and matches Table 1 (major). Files there above about 1 GB are served as a JSON list of pieces under the file's own name, which the user must join (major). The hdr-1 recordings last 17.3 to 31.6 minutes, where the paper's table says 30 minutes each, and the file names of CoP1, CoP2, CoP3 and St2 end in _int16, which DataSummary.xlsx does not have; the saline recording and the impedances behind Supplementary Figure 5 are not in hdr-1; and Animal 1's labels give 1155, 840 and 868 units against Table 1's 1113, 831 and 848 (all minor). In the paper, the Bonsai workflow deposited with the acute files multiplies volts by 1171.87 where a gain of 1000 calls for 1000, so the CMOS noise values look about 17% too high; the 13% and 33% of variance come out only when each neuron is reduced to fired or not in the window, as the code does, and not with the average rates of the Methods; and Sparse long is a reduction by 4 in the Results and by 8 in the legend of Figure 5, where the deposited channel maps have 360 of 1440 electrodes in Animals 1 and 2 and 296 in Animal 3. Seven questions are put to the paper's authors: whether the gain differed from 1000, which matrix was used for the published embeddings, which recordings, units and sorter settings are behind Figure 7B, the rule for an electrode that shows a spike, whether the video's DBSCAN rule and the cut-off of 0.54 were used for Figure 6, how the order of regions was compared over animals, and how the 83 pokes of Animal 1 and the 100 of Animal 3 were chosen.

The author's points on the protocol: the claims file gives `data: dataset` for the chronic claims but names no deposit, and the EBRAINS one was used and listed with the claims file left unchanged; Google Drive files and CRCNS data have no version to pin, and file ids and dates or MD5 sums were recorded; the archive page describes opening zips in place, but hdr-1 is `.tar.gz`, which can only be read forward and was streamed; it does not say whether an authors' curated sorting may replace a new one, which was done and recorded as a deviation; five seeds are costly for a spike sorter, and all five were run on one recording per region only; it defines no outcome for a variant that matches when the main method does not, and partial was chosen for the PCA as the ordering holds; correcting `runtime_minutes` after a run invalidates that run; and `lock` keeps old hashes from an existing lock file, which broke the torch install until the file was deleted.

**`summaries/dimitriadis-2018-01.md`**

Most of the main findings hold up in this data, though the chronic results start from the authors' own curated spike sorting. One CMOS probe shaft recorded more than 1000 units at once across seven brain regions, and lowering electrode density 16-fold cut all units by a factor of 6.88. Firing changed around nose pokes in all three rats, but a shared order of regions did not reproduce, probably because the paper judged it by eye. Behaviour-related structure in population activity was clearer with the full probe, though only slightly in one animal. Noise in the brain was close to a passive probe's, but the contrast in saline could not be tested because those recordings are not deposited.

## End of run

14 turns, 1 minutes, $1.02 at API prices, result: success.
