# glassburn-2026 · recorder · run 51805774311

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tee $TMPDIR/n; for f in $(cat $TMPDIR/n); do echo "== $f"; cat $f; done; python tools/readme_row.py glassburn-2026; ls transcripts/glassburn-2026 summaries | head -80; wc attempts/glassburn-2026-01.yaml claims/glassburn-2026.yaml transcripts/glassburn-2026/*.md
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef3025e5-f0d5-456f-8567-e086336cd49d/tool-results/b9brchjja.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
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
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and '001510' in v for v in x.values()): print(json.dumps(x,indent=1)[:5000]);return
        for k,v in x.items():
            if '001510' in k: print(k,json.dumps(v,indent=1)[:5000])
            else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
{
 "dandiset": "001510",
 "name": "Whole-Cell Patch-Clamp and Fluorescence Imaging of SuM Neurons in Mouse Brain Slices",
 "published_version": "0.260915.2135",
 "asset_count": 215,
 "size_gb": 24.16,
 "data_standards": [
  "Brain Imaging Data Structure (BIDS)",
  "Neurodata Without Borders (NWB)"
 ],
 "species": [
  "Mus musculus - House mouse"
 ],
 "approaches": [
  "microscopy approach; cell population imaging",
  "electrophysiological approach"
 ],
 "papers": [
  {
   "doi": "10.1113/jp291809",
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/glassburn-2026.yaml"
}
```

```
1	# Claims for Glassburn, Havener, Stangler, Marron Fernandez de Velasco & Krook-Magnuson (2026),
2	# "Hippocampal long-range GABAergic neurons target hippocampal-projecting cells of the
3	# supramammillary area", The Journal of Physiology, doi:10.1113/jp291809, tested on DANDI:001510
4	# ("Whole-Cell Patch-Clamp and Fluorescence Imaging of SuM Neurons in Mouse Brain Slices").
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read. The version of record (paper/10.1113-jp291809.txt, JATS XML of PMC13577689): main text,
9	# figure legends, Materials and methods, and the appendix (Tables A1 and A2, legends of Figures A1
10	# to A5). The only supplement is the peer review history, read in the same file; it adds no method.
11	# No PDF of the article was supplied, so the figures themselves were not seen: panels were read from
12	# their legends and the Results sentences that cite them.
13	#
14	# Code. The paper links none. It says that data and analysis are available on request and that the
15	# imaging files for the SypEGFP+ synapses and the slice electrophysiology are on DANDI 001510 (Data
16	# availability statement). It gives no dandiset version. Tests were run in MATLAB R2024b, traces
17	# measured in Clampfit 11.4, and puncta counted in a custom Nikon Elements pipeline that is not
18	# published.
19	#
20	# Data the paper describes. Adult mice of both sexes, older than P45.
[... 1073 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/glassburn-2026-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/glassburn-2026/author-report.md"
}
```

```
1	schema_version: 3
2	id: glassburn-2026-01
3	datasets:
4	- archive: dandi
5	  id: '001510'
6	  version: 0.260915.2135
7	  doi: 10.48324/dandi.001510/0.260915.2135
8	  relation: primary
9	paper: doi:10.1113/jp291809
10	date: 2026-12-25
11	entry: glassburn-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1388 more lines not kept]
```

```
1	The glassburn-2026 author attempt is finished and handed over for verification. Of the 46 claims, 31 are reproduced, 2 partially reproduced, 1 not reproduced and 12 blocked. `entry.py check` gives 0 errors and the final clean run passed. Nothing was committed or pushed.
2	
3	## 1. Outcomes
4	
5	"Assumed" means the outcome rests on a choice the paper leaves open. The other readings are in the notebook.
6	
7	| Claim | Outcome | Key numbers |
8	|---|---|---|
9	| fig2d-sst-more-than-nos | Reproduced | F = 76.58 |
10	| fig2d-ventral-sst-densest | Reproduced | 79.0, 26.0, 9.7 and 5.9 puncta per ROI |
11	| fig2-no-sex-effect | Reproduced | P = 0.637 |
12	| fig2g-anterior-posterior-similar | Reproduced | P = 0.607 |
13	| fig2hi-mediolateral-effect | Reproduced | F = 92.32 |
14	| fig2h-dorsal-medial-sparse | Reproduced, assumed | P = 0.015, 0.044, 0.005, 0.016 |
15	| fig2h-dorsal-ipsi-contra-similar | Reproduced | P = 0.574, 0.505 |
16	| fig2i-ventral-sst-ipsilateral | Reproduced | 146.6, 19.6 and 41.2 puncta |
17	| tablea2-ventral-nos-no-region-preference | Reproduced | P ≥ 0.151 |
18	| figa2c-tac1-negative-rebound | **Partially, assumed** | 16/22 and 12/16 cells; paper 8/22 and 11/16 |
19	| figa2e-tac1-rmp-similar | Reproduced | P = 1.0 |
20	| figa2h-tac1-evoked-rate-similar | Reproduced | P = 0.510 |
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c $(cat $TMPDIR/n); cat $(sed -n '1,2p' $TMPDIR/n)
```

```
6600 docs/pilot-notes/adams-2017-01.md
 7293 docs/pilot-notes/aimon-2019-01.md
 7429 docs/pilot-notes/alasfour-2024-01.md
 7247 docs/pilot-notes/allen-2026-01.md
 8254 docs/pilot-notes/alonso-2020-01.md
36823 total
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
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cat $(sed -n '3,5p' $TMPDIR/n)
```

```
# alasfour-2024, Alasfour et al. 2024

One claim reproduced on the dataset and one not reproduced; the 28 claims that
also use the electrode-to-ROI projection matrices of Peterson et al. (2021a) on
Figshare (`with_inputs`) are counted apart, with 19 reproduced and 9 partially
reproduced, and the link claim `roi-projection-link`, which the author added,
is partially reproduced. No claim is blocked. 28 outcomes rest on an
assumption, the main reading of the details the paper leaves open, and many on
a criterion met under few of the readings. The first verification round agreed
with all 31 outcomes but raised problems that bore on them; in reply three
outcomes changed, and the second round agreed with all 31. Nothing was proposed
after it, so there was no third round. It pins version 0.220127.0436. The
paper, Alasfour and Gilja, "Consistent spectro-spatial features of human ECoG
successfully decode naturalistic behavioral states" (Front. Hum. Neurosci.
18:1388267), decodes talking against watching TV with LDA from the band power
(theta, alpha, beta, low and high gamma) of eight regions in five AJILE12
participants, and reports that inferior temporal high gamma decodes best at
69%, that region and band both affect accuracy with no interaction, which
bands rise and fall during talking, a three-class analysis with using
electronics, and per-participant accuracies above 70% when regions are
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py glassburn-2026; ls transcripts/glassburn-2026; ls summaries | tail -5; for f in $(ls -t summaries/*.md | head -3); do cat $f; echo; done; cd transcripts/glassburn-2026; wc -c *.md
```

```
| [001510](https://dandiarchive.org/dandiset/001510) | [Glassburn et al. 2026](https://doi.org/10.1113/jp291809) | 31 | 2 | 1 | 12 | [`glassburn-2026`](entries/glassburn-2026) |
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
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat author-revise-1-report.md author-revise-2-report.md claims-check-report.md claims-report.md verifier-1-report.md verifier-2-report.md
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef3025e5-f0d5-456f-8567-e086336cd49d/tool-results/byw6a382s.txt

Preview (first 2KB):
The round 1 revision of `glassburn-2026-01` is finished, and no outcome changed. The verifier's 46 outcomes match mine: 31 reproduced, 2 partially reproduced, 1 not reproduced and 12 blocked. The clean run passed in about 6 minutes, and `entry.py check` gives 0 errors. Nothing was committed or pushed.

## Changes to how outcomes are recorded
- **`fig5f-rebound-not-predictive`** now rests on an assumption. The paper gives no time limit for a rebound spike. Limits of 0.1 or 0.15 s after any step from rest would give P = 0.010 and 0.041, so the claim would not be reproduced.
- **`figa4n-projection-evoked-rate-similar`** now rests on assumptions about which steps and which recording are used.
    - The recording from -60 mV must now be a later one than the first, as the paper describes. This gives 17 and 18 cells, with P = 0.892, or 0.441 without the outlier.
    - I made this change knowing both results, and the notebook says so. Two other rules still give P below 0.05 in some ranges without the outlier.
- **`figa2h-tac1-evoked-rate-similar`** now rests on the range of steps. Up to 300 pA, which only 13 cells reach, P = 0.029.
- **`fig4i-responses-anterior-and-posterior`** is now blocked as `metadata_insufficient` instead of `data_missing`.
- **`fig5-burst-wave-no-marker`** stays blocked, but the record now says that three of its four groups were tested and agree with the paper.

## Added or corrected
- **Mediolateral test:** the paper's F of 92.32 is not a valid test of region. The conclusion now rests on the valid version, F = 71.06.
- **Post hoc model (`fig2h`):** the assumption is now stated before the tests, so it survives the handover.
- **Onset latency (`figa5c`):** every averaged trace is now plotted with its onset. Using the early
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef3025e5-f0d5-456f-8567-e086336cd49d/tool-results/byw6a382s.txt"
}
```

```
1	The round 1 revision of `glassburn-2026-01` is finished, and no outcome changed. The verifier's 46 outcomes match mine: 31 reproduced, 2 partially reproduced, 1 not reproduced and 12 blocked. The clean run passed in about 6 minutes, and `entry.py check` gives 0 errors. Nothing was committed or pushed.
2	
3	## Changes to how outcomes are recorded
4	- **`fig5f-rebound-not-predictive`** now rests on an assumption. The paper gives no time limit for a rebound spike. Limits of 0.1 or 0.15 s after any step from rest would give P = 0.010 and 0.041, so the claim would not be reproduced.
5	- **`figa4n-projection-evoked-rate-similar`** now rests on assumptions about which steps and which recording are used.
6	    - The recording from -60 mV must now be a later one than the first, as the paper describes. This gives 17 and 18 cells, with P = 0.892, or 0.441 without the outlier.
7	    - I made this change knowing both results, and the notebook says so. Two other rules still give P below 0.05 in some ranges without the outlier.
8	- **`figa2h-tac1-evoked-rate-similar`** now rests on the range of steps. Up to 300 pA, which only 13 cells reach, P = 0.029.
9	- **`fig4i-responses-anterior-and-posterior`** is now blocked as `metadata_insufficient` instead of `data_missing`.
10	- **`fig5-burst-wave-no-marker`** stays blocked, but the record now says that three of its four groups were tested and agree with the paper.
11	
12	## Added or corrected
13	- **Mediolateral test:** the paper's F of 92.32 is not a valid test of region. The conclusion now rests on the valid version, F = 71.06.
14	- **Post hoc model (`fig2h`):** the assumption is now stated before the tests, so it survives the handover.
15	- **Onset latency (`figa5c`):** every averaged trace is now plotted with its onset. Using the early inward part of cell LG361_2_11f still gives P = 0.037, so "not reproduced" stands, though the evidence is not strong.
16	- **Gabazine:** all 10 informative cells lose their response. The authors' n
[... 308 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c 'assumed: true' attempts/glassburn-2026-01.yaml; git status --short; ls questions | grep glass; sed -n 1,40p tools/readme_row.py
```

```
15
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
?? scripts
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/glassburn-2026-01.md <<'E'
# glassburn-2026, Glassburn et al. 2026

Thirty-one claims reproduced on the dataset, two partially, one not reproduced
and 12 blocked, 11 for missing data and one, `fig4i-responses-anterior-and-posterior`,
for insufficient metadata. Fifteen outcomes rest on an assumption, among them
the main targeting claims, which take the authors' own calls of which cells
respond and which fire in burst waves. Both verification rounds agreed with all
46 outcomes, and nothing was proposed after the second, so there was no third
round. It pins version 0.260915.2135. The paper, Glassburn, Havener, Stangler,
Marron Fernandez de Velasco and Krook-Magnuson, "Hippocampal long-range
GABAergic neurons target hippocampal-projecting cells of the supramammillary
area" (The Journal of Physiology, doi:10.1113/jp291809), counts SypEGFP+ puncta
in the supramammillary area (SuM) of 16 SST-Cre and NOS-Cre mice and patches SuM
cells in slices with ChR2 in hippocampal inhibitory neurons, and reports that
ventral SST+ cells innervate the SuM most densely and that hippocampal
inhibition favours SuM cells that project back to the hippocampus and burst-wave
cells. The claims were written from the version of record without its figures;
the paper links no code and gives no numeric rule for a light-evoked response, a
failed release, rebound firing or burst-wave firing. The puncta claims, tested
on the authors' counts per ROI, all reproduce, many with the printed F and P
(SST+ against NOS+ F(1,10) = 76.58; 79.03 puncta per ROI for ventral SST+).
`fig2h-dorsal-medial-sparse` does so under a post hoc model chosen after seeing
that it gives the printed P values, and would be partial with sex and virus in
the model. The authors' calls give the paper's bias to labelled cells (13/71
against 9/113, P = 0.0353) and to burst-wave cells (5/17 against 17/167, P =
0.0199), so these claims test the counts and statistics and not how responses
were identified; the author's call from the traces agrees on 24 of the 32
responding cells, and with it the first bias has P = 0.110.
`figa5c-inward-outward-latency-similar` is not reproduced: outward currents
start at 6.8 ms and inward ones at 4.5 ms (P = 0.013; 4.9 and 4.3 ms in the
paper), but this depends on two cells with an inward deflection just before the
outward one, and without them P = 0.074. `figa2c-tac1-negative-rebound` is
partial, as no reading of rebound firing gives the paper's 8/22 and 11/16 cells,
and `fig3i-paired-pulse-depression` is partial with 9 of 10 cells depressing and
one at +0.004. The hippocampal tracing and immunohistochemistry claims (Figures
1, A1 and A3) and the claim on cells projecting to the medial septum have no
data in the dataset; `fig5-burst-wave-no-marker` is blocked for its NOS+ cells,
while its other three groups agree with the paper. Round 1 found that the
firing-rate claim `figa4n-projection-evoked-rate-similar` was fragile to the
range of steps, that no time limit on rebound firing had been tried, that the
printed F of 92.32 for the mediolateral factor is not a valid test of region,
and that the post hoc model was not stated as an assumption; in reply the
recording from -60 mV had to be a later one than the first, a change made with
both results known, limits on rebound time were run, two of which would reverse
`fig5f-rebound-not-predictive` (P = 0.010 and 0.041), and the mediolateral claim
now rests on orthogonal contrasts (F = 71.06). Round 2 found the second of the
two cells behind the latency result, two truncated recordings chosen as the
ones from -60 mV, a rule on baseline current that followed an offset of
amplifier channel 1, and sentences the outputs did not support, which were
corrected; no outcome changed in either round. The author asked a reader no
questions. The author's session ran from 11:16 to 13:19 UTC, and the notebook
took 517 s at first and 314 s in the final run. The first two full runs failed
because the archive's signed links reject HEAD requests, which Python 3.13 keeps
when following a redirect, and the helper was fixed; during development the
author kept a cache of over 2 GB of streamed arrays on disk against the
instructions, since deleted.

The dataset holds 236 of the paper's 290 patched cells, from 49 of 65 mice: the
17 NOS+ cells, the 11 cells that project to the medial septum, 26 cells that the
paper counts but does not describe and one of the 14 mice with ChR2 in dorsal
hippocampus are missing (major). No position or section level is recorded for
any patched cell, which blocks the claim on anterior and posterior responses,
and the resting potentials, response amplitudes, onset latencies and rebound
calls are not recorded either (major). The injected current is missing from 74
of 473 current-clamp recordings, so their steps were inferred from the voltage
(major). Every recording is one continuous series with its sweeps joined end to
end and no record of the sweep length, the number of sweeps or the step protocol
(major). The current-clamp files given for cells LG543_1_1f_ch1 and
LG385_2_8nf_ch1 are named for the step protocol of the other amplifier channel
and hold no usable steps, and the light file of the responding cell
LG318_1_4nf_ch2 has no membrane current (both major). Light file 2022_12_16_0007
looks as if it had been sampled at 10 kHz and is stored at 20 kHz; the cell-type
codes 8, 10 and 11, the middle digit of the cell codes, which seems to number
the sections, and a baseline current offset that differs between the amplifier
channels are not explained; the image stacks carry no pixel size or plane
spacing and have 301 planes (one 285, one 291) where the paper describes about
200; mouse LG499 was counted with thresholds of 320 and 220 where the paper says
the threshold was constant within a mouse; five index rows name recordings that
are not in the NWB files; and the light pulses are 6 ms in 761 of 779 files where
the paper gives 5 ms (all minor). In the paper, the within-mouse rows of Table A1
follow from the automated NOS-Cre counts where the Methods say manual, and the
SEM of the ventral NOS+ scheme is printed as 1.6 where the deposited counts give
0.34. Nine questions are put to the paper's authors: what counted as a
light-evoked response, how rebound firing was scored, how onset latency was read
and the two cells with both currents classed, how the second amplitude of a
pulse pair was measured, from which recording and with what thresholds
burst-wave firing was identified, how the maximum firing rate of PV+ cells was
computed, which steps, cells and recordings entered the firing-rate ANOVAs,
which model gave the Tukey-Kramer tests of Table A2, and how long after gabazine
responses were judged.

The author's points on the protocol: it does not say how to treat a claim whose
key variable is the authors' own call in the dataset; `assumed` covers methods
the paper leaves open and not values the dataset lacks, so the substituted
resting potentials were recorded as deviations only; the reader section says
several readings do not apply to claims of absence, while step 1.6 says to run
every reading; it has no rule for choices made after seeing results, which were
disclosed; it does not cover claims that can be tested in part; "Loads only what
it needs" conflicts with reusing tables already loaded; no kind of finding fits
data that differ from the paper's description, and `other` was used; it gives no
form for a breakdown by animal with one to five cells per animal; it could
advise developing on the locked Python version, as `lock` chose 3.13 while the
author worked on 3.12, which hid a failure; and any text edit to the entry
forces a full rerun, about 9 minutes each time.
E
cat > summaries/glassburn-2026-01.md <<'E'
Most of the paper's main findings on hippocampal inhibition of the supramammillary area (SuM) held up in this data. Ventral hippocampal SST+ cells gave the densest innervation, and dorsal and ventral hippocampus each inhibited SuM cells projecting to either pole. The preference for hippocampal-projecting and burst-wave cells also held using the authors' own response calls, but the preference for hippocampal-projecting cells was not significant when responses were called from the traces (P = 0.11). Which hippocampal subregions and cell types project to the SuM could not be tested from the tracing, because those images are not in the dataset. Among minor findings, similar latencies of inward and outward currents did not reproduce, a result that hinges on two cells.
E
wc -w summaries/glassburn-2026-01.md; grep -nPi '—|–|\brather\b|\*\*' docs/pilot-notes/glassburn-2026-01.md summaries/glassburn-2026-01.md; awk 'length>85' docs/pilot-notes/glassburn-2026-01.md; git status --short docs summaries entries attempts claims
```

```
119 summaries/glassburn-2026-01.md
and 12 blocked, 11 for missing data and one, `fig4i-responses-anterior-and-posterior`,
?? docs/pilot-notes/glassburn-2026-01.md
?? summaries/glassburn-2026-01.md
```

**Agent**

The notes and summary are drafted. The counts match the record, and I'm tightening one awkward sentence in the summary.

**Agent calls Bash**

```bash
python - <<'E'
p='summaries/glassburn-2026-01.md'
s=open(p).read()
a="Which hippocampal subregions and cell types project to the SuM could not be tested from the tracing, because those images are not in the dataset."
assert a in s
s=s.replace(a,"The tracing of which hippocampal subregions and cell types project to the SuM could not be tested, because its images are not in the dataset.")
s=s.replace("Among minor findings, similar latencies of inward and outward currents did not reproduce, a result that hinges on two cells.","A minor finding, similar latencies of inward and outward currents, did not reproduce, but this hinges on two cells.")
open(p,'w').write(s)
E
wc -w summaries/glassburn-2026-01.md; cat docs/pilot-notes/glassburn-2026-01.md summaries/glassburn-2026-01.md
```

```
118 summaries/glassburn-2026-01.md
# glassburn-2026, Glassburn et al. 2026

Thirty-one claims reproduced on the dataset, two partially, one not reproduced
and 12 blocked, 11 for missing data and one, `fig4i-responses-anterior-and-posterior`,
for insufficient metadata. Fifteen outcomes rest on an assumption, among them
the main targeting claims, which take the authors' own calls of which cells
respond and which fire in burst waves. Both verification rounds agreed with all
46 outcomes, and nothing was proposed after the second, so there was no third
round. It pins version 0.260915.2135. The paper, Glassburn, Havener, Stangler,
Marron Fernandez de Velasco and Krook-Magnuson, "Hippocampal long-range
GABAergic neurons target hippocampal-projecting cells of the supramammillary
area" (The Journal of Physiology, doi:10.1113/jp291809), counts SypEGFP+ puncta
in the supramammillary area (SuM) of 16 SST-Cre and NOS-Cre mice and patches SuM
cells in slices with ChR2 in hippocampal inhibitory neurons, and reports that
ventral SST+ cells innervate the SuM most densely and that hippocampal
inhibition favours SuM cells that project back to the hippocampus and burst-wave
cells. The claims were written from the version of record without its figures;
the paper links no code and gives no numeric rule for a light-evoked response, a
failed release, rebound firing or burst-wave firing. The puncta claims, tested
[... 86 more lines not kept]
```

**Agent**

# glassburn-2026, Glassburn et al. 2026

Thirty-one claims reproduced on the dataset, two partially, one not reproduced
and 12 blocked, 11 for missing data and one, `fig4i-responses-anterior-and-posterior`,
for insufficient metadata. Fifteen outcomes rest on an assumption, among them
the main targeting claims, which take the authors' own calls of which cells
respond and which fire in burst waves. Both verification rounds agreed with all
46 outcomes, and nothing was proposed after the second, so there was no third
round. It pins version 0.260915.2135. The paper, Glassburn, Havener, Stangler,
Marron Fernandez de Velasco and Krook-Magnuson, "Hippocampal long-range
GABAergic neurons target hippocampal-projecting cells of the supramammillary
area" (The Journal of Physiology, doi:10.1113/jp291809), counts SypEGFP+ puncta
in the supramammillary area (SuM) of 16 SST-Cre and NOS-Cre mice and patches SuM
cells in slices with ChR2 in hippocampal inhibitory neurons, and reports that
ventral SST+ cells innervate the SuM most densely and that hippocampal
inhibition favours SuM cells that project back to the hippocampus and burst-wave
cells. The claims were written from the version of record without its figures;
the paper links no code and gives no numeric rule for a light-evoked response, a
failed release, rebound firing or burst-wave firing. The puncta claims, tested
on the authors' counts per ROI, all reproduce, many with the printed F and P
(SST+ against NOS+ F(1,10) = 76.58; 79.03 puncta per ROI for ventral SST+).
`fig2h-dorsal-medial-sparse` does so under a post hoc model chosen after seeing
that it gives the printed P values, and would be partial with sex and virus in
the model. The authors' calls give the paper's bias to labelled cells (13/71
against 9/113, P = 0.0353) and to burst-wave cells (5/17 against 17/167, P =
0.0199), so these claims test the counts and statistics and not how responses
were identified; the author's call from the traces agrees on 24 of the 32
responding cells, and with it the first bias has P = 0.110.
`figa5c-inward-outward-latency-similar` is not reproduced: outward currents
start at 6.8 ms and inward ones at 4.5 ms (P = 0.013; 4.9 and 4.3 ms in the
paper), but this depends on two cells with an inward deflection just before the
outward one, and without them P = 0.074. `figa2c-tac1-negative-rebound` is
partial, as no reading of rebound firing gives the paper's 8/22 and 11/16 cells,
and `fig3i-paired-pulse-depression` is partial with 9 of 10 cells depressing and
one at +0.004. The hippocampal tracing and immunohistochemistry claims (Figures
1, A1 and A3) and the claim on cells projecting to the medial septum have no
data in the dataset; `fig5-burst-wave-no-marker` is blocked for its NOS+ cells,
while its other three groups agree with the paper. Round 1 found that the
firing-rate claim `figa4n-projection-evoked-rate-similar` was fragile to the
range of steps, that no time limit on rebound firing had been tried, that the
printed F of 92.32 for the mediolateral factor is not a valid test of region,
and that the post hoc model was not stated as an assumption; in reply the
recording from -60 mV had to be a later one than the first, a change made with
both results known, limits on rebound time were run, two of which would reverse
`fig5f-rebound-not-predictive` (P = 0.010 and 0.041), and the mediolateral claim
now rests on orthogonal contrasts (F = 71.06). Round 2 found the second of the
two cells behind the latency result, two truncated recordings chosen as the
ones from -60 mV, a rule on baseline current that followed an offset of
amplifier channel 1, and sentences the outputs did not support, which were
corrected; no outcome changed in either round. The author asked a reader no
questions. The author's session ran from 11:16 to 13:19 UTC, and the notebook
took 517 s at first and 314 s in the final run. The first two full runs failed
because the archive's signed links reject HEAD requests, which Python 3.13 keeps
when following a redirect, and the helper was fixed; during development the
author kept a cache of over 2 GB of streamed arrays on disk against the
instructions, since deleted.

The dataset holds 236 of the paper's 290 patched cells, from 49 of 65 mice: the
17 NOS+ cells, the 11 cells that project to the medial septum, 26 cells that the
paper counts but does not describe and one of the 14 mice with ChR2 in dorsal
hippocampus are missing (major). No position or section level is recorded for
any patched cell, which blocks the claim on anterior and posterior responses,
and the resting potentials, response amplitudes, onset latencies and rebound
calls are not recorded either (major). The injected current is missing from 74
of 473 current-clamp recordings, so their steps were inferred from the voltage
(major). Every recording is one continuous series with its sweeps joined end to
end and no record of the sweep length, the number of sweeps or the step protocol
(major). The current-clamp files given for cells LG543_1_1f_ch1 and
LG385_2_8nf_ch1 are named for the step protocol of the other amplifier channel
and hold no usable steps, and the light file of the responding cell
LG318_1_4nf_ch2 has no membrane current (both major). Light file 2022_12_16_0007
looks as if it had been sampled at 10 kHz and is stored at 20 kHz; the cell-type
codes 8, 10 and 11, the middle digit of the cell codes, which seems to number
the sections, and a baseline current offset that differs between the amplifier
channels are not explained; the image stacks carry no pixel size or plane
spacing and have 301 planes (one 285, one 291) where the paper describes about
200; mouse LG499 was counted with thresholds of 320 and 220 where the paper says
the threshold was constant within a mouse; five index rows name recordings that
are not in the NWB files; and the light pulses are 6 ms in 761 of 779 files where
the paper gives 5 ms (all minor). In the paper, the within-mouse rows of Table A1
follow from the automated NOS-Cre counts where the Methods say manual, and the
SEM of the ventral NOS+ scheme is printed as 1.6 where the deposited counts give
0.34. Nine questions are put to the paper's authors: what counted as a
light-evoked response, how rebound firing was scored, how onset latency was read
and the two cells with both currents classed, how the second amplitude of a
pulse pair was measured, from which recording and with what thresholds
burst-wave firing was identified, how the maximum firing rate of PV+ cells was
computed, which steps, cells and recordings entered the firing-rate ANOVAs,
which model gave the Tukey-Kramer tests of Table A2, and how long after gabazine
responses were judged.

The author's points on the protocol: it does not say how to treat a claim whose
key variable is the authors' own call in the dataset; `assumed` covers methods
the paper leaves open and not values the dataset lacks, so the substituted
resting potentials were recorded as deviations only; the reader section says
several readings do not apply to claims of absence, while step 1.6 says to run
every reading; it has no rule for choices made after seeing results, which were
disclosed; it does not cover claims that can be tested in part; "Loads only what
it needs" conflicts with reusing tables already loaded; no kind of finding fits
data that differ from the paper's description, and `other` was used; it gives no
form for a breakdown by animal with one to five cells per animal; it could
advise developing on the locked Python version, as `lock` chose 3.13 while the
author worked on 3.12, which hid a failure; and any text edit to the entry
forces a full rerun, about 9 minutes each time.

---

Most of the paper's main findings on hippocampal inhibition of the supramammillary area (SuM) held up in this data. Ventral hippocampal SST+ cells gave the densest innervation, and dorsal and ventral hippocampus each inhibited SuM cells projecting to either pole. The preference for hippocampal-projecting and burst-wave cells also held using the authors' own response calls, but the preference for hippocampal-projecting cells was not significant when responses were called from the traces (P = 0.11). The tracing of which hippocampal subregions and cell types project to the SuM could not be tested, because its images are not in the dataset. A minor finding, similar latencies of inward and outward currents, did not reproduce, but this hinges on two cells.

## End of run

14 turns, 1 minutes, $1.23 at API prices, result: success.
