# lahijanian-2024 · recorder · run 52748671877

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo ==== ROW; python tools/readme_row.py lahijanian-2024; ls -la transcripts/lahijanian-2024 summaries docs/pilot-notes | head -80; head -5 docs/pilot-notes/knierim-2000-02.md; grep -n -B5 -A40 ds005048 targets/dandisets.json | head -120
```

```
<persisted-output>
Output too large (41.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20dfd122-09a9-4984-a90a-3fe3dd49052e/tool-results/bzwthpzp1.txt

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
cat attempts/lahijanian-2024-01.yaml; wc -c claims/lahijanian-2024.yaml transcripts/lahijanian-2024/*
```

**Agent calls Bash**

```bash
cat claims/lahijanian-2024.yaml
```

```
<persisted-output>
Output too large (68.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20dfd122-09a9-4984-a90a-3fe3dd49052e/tool-results/bb6mqe0h5.txt

Preview (first 2KB):
schema_version: 3
id: lahijanian-2024-01
datasets:
- archive: openneuro
  id: ds005048
  version: 1.0.1
  doi: 10.18112/openneuro.ds005048.v1.0.1
  relation: primary
paper: doi:10.1038/s41598-024-63727-z
date: 2026-12-30
entry: lahijanian-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20dfd122-09a9-4984-a90a-3fe3dd49052e/tool-results/bo7vboxtv.txt

Preview (first 2KB):
# Claims for Lahijanian, Aghajan & Vahabi (2024), Sci. Rep., "Auditory gamma-band entrainment
# enhances default mode network connectivity in dementia patients", doi:10.1038/s41598-024-63727-z,
# on OpenNeuro ds005048.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC11161471, open access JATS), in
# paper/10.1038-s41598-024-63727-z.txt, with Methods, legends and Discussion, and the
# supplement (MOESM1, PDF, Supplementary Tables 1 and 2). No PDF of the paper was supplied, so
# Figures 1 to 4 were read from the image files on the publisher's site. Values said below to be
# read from a figure are approximate and are never used as expected values.
#
# Code read. None. The paper links no analysis code. It names EEGLAB with DIPFIT (Methods, EEG
# recording and preprocessing; Source (dipole) localization), BrainNet Viewer, and "Makoto's
# preprocessing pipeline" (its reference 62), a public wiki page
# (eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline). About the first 200,000 of its 251,513
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/lahijanian-2024/author-report.md
```

```
All 27 claims in `claims/lahijanian-2024.yaml` were tested on ds005048 1.0.1: 18 reproduced, 7 partially, 2 not, none blocked. The entry passes its checks and a clean run, and the handover package is built. I have not verified my own work, and nothing is committed.

**Please act on this first:** the EEGLAB `history` field in all 35 `.set` files contains a word that looks like a person's surname, possibly the participant's. I left it out of the entry, the record and the findings. At least one was printed in this session's output, so clean the transcript before publishing it, and consider telling the dataset's owners privately.

## 1. Outcomes

An asterisk marks an outcome that rests on an assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1a-psd-peak-40hz | Reproduced | +3.94 dB, p = 7.9e-08 |
| fig1b-topography | Reproduced | score 2.80 against 1.67 |
| discussion-temporal-lower | Reproduced | T7 and T8 0.78, other regions at least 2.55 |
| fig1c-es-fz-stimulus-vs-rest | Reproduced | t = 6.39 (paper 6.95) |
| fig1c-es-variability | Reproduced* | range -0.28 to 8.27 |
| fig2b-rest-f2p-highest | Reproduced | t = 6.44 and 7.41 |
| fig2b-f2p-increase | Reproduced | t = 4.35 (paper 4.90) |
| fig2b-p2p-increase | **Not reproduced*** | t = 1.97, p = 0.057 (paper 3.53) |
| fig2b-f2f-no-increase | Reproduced | p = 0.89 |
| fig2c-order-of-enhancement | Reproduced* | 0.068, 0.010, 0.001 |
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20dfd122-09a9-4984-a90a-3fe3dd49052e/tool-results/bzwthpzp1.txt; head -c 22000 $f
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
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20dfd122-09a9-4984-a90a-3fe3dd49052e/tool-results/bzwthpzp1.txt; tail -c +22001 $f
```

**Agent calls Bash**

```bash
head -c 28000 attempts/lahijanian-2024-01.yaml
```

```
st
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
`unversioned`. The paper, Aimon, Katsuki, Jia, Grosenick, Broxton, Deisseroth,
Sejnowski and Greenspan, "Fast near-whole-brain imaging in adult Drosophila
during responses to stimuli and behavior" (PLoS Biology 17(2):e2006732),
images head-fixed flies on a ball with a light field microscope, with GCaMP6
and ArcLight under pan-neuronal and restricted drivers, and reports regional
responses to odor and UV light, a global increase of activity with walking,
local activation with grooming, antisymmetric patterns with turning, PCA/ICA
components that match anatomy and track turning, dopaminergic maps matching
PPL1 neurons, and voltage components with slow state switches and fast
[... 276 more lines not kept]
```

```
schema_version: 3
id: lahijanian-2024-01
datasets:
- archive: openneuro
  id: ds005048
  version: 1.0.1
  doi: 10.18112/openneuro.ds005048.v1.0.1
  relation: primary
paper: doi:10.1038/s41598-024-63727-z
date: 2026-12-30
entry: lahijanian-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/lahijanian-2024-01.yaml | head -c 28000
```

```
hoot in both sets and none gives both times. The undershoot carries no evidence, though.
    Curves not tied to the stimulus fall below their initial level in both sets in every one of 5,000
    draws, and at least as deep as here (0.0102 for F2P, 0.0137 for P2P) in 83 to 86% and 46 to 51% of
    them. Those curves still hold misplaced responses to the stimulus. With the mean response taken out,
    both sets undershoot in at least 99.8% of draws, and at least as deep in 72 to 78% and 49 to 51%.
    "Partially reproduced" is what this criterion gives by chance. Over the bootstrap the return runs
    from 5.8 to 17.4 s for F2P and 3.2 to 19.6 s for P2P.
  deviations:
  - The initial value is not defined in the paper; readings (a) mean before onset and (b) value at onset
    were run. All readings of the filter, signals, window times and trials give the same outcome.
  - The curve is followed to 60 s after onset, 10 s beyond the paper's axis, where rest was recorded.
  - References the paper does not give were added, a bootstrap over participants and time courses rotated
    by a random amount (1,000 draws each, five seeds). They do not enter the outcome.
  - A second chance level was added, with each participant's mean course over the 60 s cycle taken out
    and every trial read from a random place (1,000 draws, five seeds). It does not enter the outcome.
- claim: fig4b-p2p-faster
  outcome: partially_reproduced
  assumed: true
  notebook: reproduce_lahijanian_2024.ipynb
  output: claim:fig4b-p2p-faster
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 attempts/lahijanian-2024-01.yaml; ls -la transcripts/lahijanian-2024; for f in transcripts/lahijanian-2024/*-report.md; do case $f in *author*) ;; *) echo "=== $f"; head -c 14000 $f;; esac; done
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20dfd122-09a9-4984-a90a-3fe3dd49052e/tool-results/bqdwvrh36.txt

Preview (first 2KB):
ile reading that was run gives
      the same outcome."'
    response: No change.
  - claim: fig3-sources-overlap-dmn
    agrees: true
    outcome: partially_reproduced
    reason: '"I agree with all 27 stated outcomes. Each matches the printed main reading and the claims
      file''s rule." For the outcomes with `assumed`, "Each assumption is stated under `deviations`, and
      each is reasonable". "The named regions hold more of the responsive sources than that placement
      explains" is tested only with the narrow superior frontal region. No chance level is given for the
      wide variant''s 1.25.'
    response: No change of outcome. The chance level of the wide variant was added. A pick at random reaches
      1.25 in 26 to 27% of picks, so the conclusion now says that the excess over placement holds for
      the dorsolateral region only.
  - claim: fig3-majority-parietal
    agrees: true
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/lahijanian-2024.yaml
```

```
# Claims for Lahijanian, Aghajan & Vahabi (2024), Sci. Rep., "Auditory gamma-band entrainment
# enhances default mode network connectivity in dementia patients", doi:10.1038/s41598-024-63727-z,
# on OpenNeuro ds005048.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC11161471, open access JATS), in
# paper/10.1038-s41598-024-63727-z.txt, with Methods, legends and Discussion, and the
# supplement (MOESM1, PDF, Supplementary Tables 1 and 2). No PDF of the paper was supplied, so
# Figures 1 to 4 were read from the image files on the publisher's site. Values said below to be
# read from a figure are approximate and are never used as expected values.
#
# Code read. None. The paper links no analysis code. It names EEGLAB with DIPFIT (Methods, EEG
# recording and preprocessing; Source (dipole) localization), BrainNet Viewer, and "Makoto's
# preprocessing pipeline" (its reference 62), a public wiki page
# (eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline). About the first 200,000 of its 251,513
# characters were consulted, through a page summary, for the values in O1; the page is a living
# document and may differ from the version the authors used.
#
# Seen of the dataset. Its title ("40Hz Auditory Entrainment") and the registry's own archive
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20dfd122-09a9-4984-a90a-3fe3dd49052e/tool-results/bqdwvrh36.txt; tail -c +2000 $f | head -c 20000
```

```
stated outcomes. Each matches the printed main reading and the claims
      file''s rule." For the outcomes with `assumed`, "Each assumption is stated under `deviations`, and
      each is reasonable".'
    response: No change of outcome. The deviation on the signals now says that O1 names rejection as the
      reading the paper's wording favours.
  - claim: fig4a-no-cumulative-effect
    agrees: true
    outcome: reproduced
    reason: '"I agree with all 27 stated outcomes. Each matches the printed main reading and the claims
      file''s rule." For the outcomes with `assumed`, "Each assumption is stated under `deviations`, and
      each is reasonable". "No reading finds a rise" should read "no significant rise". Some F2P slopes
      are slightly positive after rejection (0.0002 to 0.0004, p of 0.79 or more). The verifier says of
      its own round-1 reason that "No positive slope in any reading" should have been "no significant
      positive slope".'
    response: No change of outcome. The conclusion and the note now say "no significant rise" and give
      the positive slopes. The round-1 reason is left as it was given.
  - claim: fig4b-onset-latency
    agrees: true
    outcome: not_reproduced
    reason: '"I agree with all 27 stated outcomes. Each matches the printed main reading and the claims
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20dfd122-09a9-4984-a90a-3fe3dd49052e/tool-results/bqdwvrh36.txt; tail -c +22000 $f
```

```
| partially_reproduced | [40] 40 Hz is the largest for both sets. The ratio is 4.52 for F2P but 1.36 for P2P, below the required 2. |
| fig2c-rest-f2p-all-bins | reproduced | [42] 89 of 89 bins, in every row run. |
| fig2c-theta-alpha-peaks | reproduced | [44] 6 of 6 peaks in band. F2F in the stimulus sits on the 8 Hz edge. `rejected` gives 4 of 6. |
| fig2d-er-f2p-correlation | reproduced | [48] r = 0.845, within 0.894 ± 0.0894. 24 of 40 linear readings give partial. |
| fig2d-er-p2p-correlation | reproduced | [50] r = 0.544, just inside the lower limit of 0.5355. Only 10 of 40 linear readings agree, so this is fragile. |
| fig2d-er-f2f-no-correlation | reproduced | [52] r = 0.017, p = 0.92. The smallest p in any variant is 0.12. |
| fig3-sources-overlap-dmn | partially_reproduced | [56] Six named regions over the rest of cortex 1.63; DMN over the other networks 0.75. The DMN part fails in all 72 rows. Superior frontal is 0.28 of the cortical mean. |
| fig3-majority-parietal | reproduced | [58] Parietal has 12 of 33 ICs, the largest lobe, so only reading (b) holds. Reading (a) fails everywhere (largest share 0.39). 16 of 48 readings give not reproduced. |
| fig4a-stimulus-above-rest-each-trial | reproduced | [62] 6 of 6 trials and 10 of 10 neighbouring pairs, for both sets. |
| fig4a-f2p-highest-throughout | reproduced | [64] 1701 of 1701 windows, smallest margin 0.014. 4 of 10 readings give partial. |
| fig4a-no-cumulative-effect | reproduced | [66] No positive slope in any reading. The ten-trial variant shows a significant F2P decline (p = 0.0024). |
| fig4b-onset-latency | **not_reproduced** | [70] (a) 2.8 s and 2.6 s; (b) 6.2 s and 15.4 s. None is within 5 ± 1 or 4 ± 1. F2P (b) misses by one 0.2 s sample. The 40 readings split 13 not, 18 partial, 9 reproduced. |
| fig4b-offset-decay | partially_reproduced | [72] Both sets undershoot. Returns are 6.6 s and 14.6 s, against 10 s and 5 s. This partial carries little evidence (B3). |
| fig4b-p2p-faster | partially_r
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la transcripts/lahijanian-2024; tail -c +28001 claims/lahijanian-2024.yaml; for f in transcripts/lahijanian-2024/*-report.md; do wc -c $f; done
```

```
total 576
drwxr-xr-x   2 runner runner   4096 Dec 30 12:20 .
drwxr-xr-x 707 runner runner  24576 Dec 30 12:20 ..
-rw-r--r--   1 runner runner   5856 Dec 30 12:20 author-report.md
-rw-r--r--   1 runner runner   2714 Dec 30 12:20 author-revise-1-report.md
-rw-r--r--   1 runner runner  97324 Dec 30 12:20 author-revise-1.md
-rw-r--r--   1 runner runner   2447 Dec 30 12:20 author-revise-2-report.md
-rw-r--r--   1 runner runner  64569 Dec 30 12:20 author-revise-2.md
-rw-r--r--   1 runner runner 205622 Dec 30 12:20 author.md
-rw-r--r--   1 runner runner   2600 Dec 30 12:20 claims-check-report.md
-rw-r--r--   1 runner runner  19008 Dec 30 12:20 claims-check.md
-rw-r--r--   1 runner runner   2949 Dec 30 12:20 claims-report.md
-rw-r--r--   1 runner runner  50052 Dec 30 12:20 claims.md
-rw-r--r--   1 runner runner  11784 Dec 30 12:20 verifier-1-report.md
-rw-r--r--   1 runner runner  36129 Dec 30 12:20 verifier-1.md
-rw-r--r--   1 runner runner   8121 Dec 30 12:20 verifier-2-report.md
-rw-r--r--   1 runner runner  26628 Dec 30 12:20 verifier-2.md
the rest intervals for F2P and P2P sites.
  source: Results, Connectivity over time, paragraph 2; Figure 4a
  quote: Despite its variability in time, the mean PLV during each stimulus trial consistently
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds005048' in v for v in o.values()): print(p,json.dumps(o,indent=1)[:4000])
        for k,v in o.items():
            if 'ds005048' in k: print(p,k,json.dumps(v,indent=1)[:4000])
            w(v,p+'/'+str(k)[:30])
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+f'[{i}]')
w(d)
E
ls summaries | tail -5; ls -t summaries | head -3 | while read f; do cat summaries/$f; echo; done; git status --short
```

```
zhu-2022-01.md
zhu-2023-02.md
zhu-2026-01.md
zhuang-2025-01.md
zynudheen-2026-01.md
The paper's main findings on the default mode network (DMN) of tree shrews held up in this data, which holds the authors' per-session values and no recordings. Gamma power in ventral pallidum, mediodorsal thalamus and anterior cingulate was higher in the DMN state than in exploration, and delta-gamma coupling was strongest in that state and in thalamus. The leading Granger influences from thalamus reproduced only if one of two contradictory direction lists in the README is right. Whether these influences exceed those with visual cortex could not be tested, as per-session values are missing. Mean state durations did not reproduce, as the paper does not say how they were computed, nor did similar coupling strength across areas in sleep.

The central finding, that a classifier on selected gastric features separates vagus nerve stimulation from baseline, held up on the deposited features (mean AUC 0.69 at 10 Hz, 0.67 at 30 Hz), though the 30 Hz result depends on the seed. Those features were computed with a wider filter than the paper states, which lets in the stimulation frequencies. The advantages of feature selection and of frequency-specific feature sets matched, but disappeared when selection excluded the test samples. Petrosian Fractal Dimension ranked first at 30 Hz, as reported. At 10 Hz, Sample Entropy and RMS did not lead and amplitude features were a minority, probably because the authors' code uses selection steps the paper does not describe.

None of the paper's main findings could be tested in this data. The deposit holds only z-scored high-gamma activity. It has no event times, condition labels, electrode locations or other frequency bands, so the IFG electrode selection, the violation electrode types, their spatial layout and their latencies were all blocked. The subject and electrode counts match, but sex, age and task groups cannot be checked. Only a stimulus control re
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/lahijanian-2024/author-revise-*-report.md; grep -ln ds005048 targets/* ; grep -n -A25 'ds005048' targets/dandisets.json | head -60; grep -c catalystneuro targets/dandisets.json; python tools/readme_row.py --help | head -20; grep -n -i "with_inputs\|+1\|(+" tools/readme_row.py | head
```

```
The round 1 revision of `lahijanian-2024-01` is done. The entry re-ran from a clean environment in 516 s and its checks pass with 0 errors. Nothing is committed.

## Outcomes
No outcome changed: 18 reproduced, 7 partially reproduced, 2 not reproduced, 0 blocked. The verifier gave the same outcome on all 27 claims, and the round is recorded under `verifications`.

## Added or corrected
- **Filter and cleaning (B1, B2):**
  - A new table gives each phase locking claim under all ten filter and cleaning combinations. 8 of the 20 claims keep the same outcome throughout.
  - The two "not reproduced" results are now described as failures under assumed settings, not plain failures.
  - The narrower band fits most of the paper's printed statistics best, but the comparisons between sets at rest fit better after dipole rejection. No combination matches everything.
  - Removing the same number of ICs at random also raises phase locking at rest, so part of the change after rejection comes from reduced rank.
- **Undershoot after the stimulus (B3):** time courses not tied to the stimulus "undershoot" in all 5,000 draws. The conclusion now says this "partial" is what the criterion gives by chance.
- **Latencies (B4):** I added a bootstrap and chance levels. The rise times are poorly fixed, and the data do not settle which set returns faster.
- **Missing spectra (B5):** the four missing filters were run after rejection. The three adopted outcomes stand.
- **Reading counts and score limits (B6–B8):** dB variants are now counted apart for every claim. The notebook also states the forced "partial" readings and the unequal spectral resolution.
- **Sources (B9, B10):**
  - An IC picked at random in each participant matches the named-region excess in about 2% of picks, and the parietal count in about 2.6%.
  - The low density in the default network is not clearly below chance.
  - A wider superior frontal region gives the same outcome.
- **Dataset checks (B11 and section C):**
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,glob
for f in glob.glob('targets/*.json'):
    s=open(f).read()
    i=s.find('ds005048')
    if i>=0: print(f, s[max(0,i-600):i+900])
E
git log -3 --format='%h %s' -- docs/pilot-notes; grep -lE 'ds00[0-9]{4}|OpenNeuro' docs/pilot-notes/*.md | head -5; grep -il "surname\|identif.*participant\|personal data" docs/pilot-notes/*.md | head
```

```
targets/openneuro.json e03725c95ce54f700794257db7979929e0a0da9",
     "git_sha1": "fe03725c95ce54f700794257db7979929e0a0da9"
    }
   ],
   "readme": true,
   "species": [
    "Human"
   ],
   "approaches": [],
   "keywords": [],
   "papers": [
    {
     "doi": "10.3390/brainsci12060702",
     "title": "Cardiac–Brain Dynamics Depend on Context Familiarity and Their Interaction Predicts Experience of Emotional Arousal",
     "relation": "metadata",
     "resource_type": "JournalArticle",
     "preprint": false,
     "pmid": "35741588",
     "pmcid": "PMC9220998"
    }
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
l=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list) and v and isinstance(v[0],dict))
print([ (x['id'],x.get('catalystneuro'),x.get('papers')) for x in l if x['id']=='ds005048'])
E
grep -o "ds005048" targets/dandisets.json | wc -l
grep -n -i -B2 -A2 "surname\|personal data" docs/pilot-notes/braunwarth-2026-01.md docs/pilot-notes/yuan-2025-01.md
head -20 docs/pilot-notes/grootswagers-2024-01.md
```

```
[('ds005048', [], [{'doi': '10.1038/s41598-024-63727-z', 'title': 'Auditory gamma-band entrainment enhances default mode network connectivity in dementia patients', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '38849418', 'pmcid': 'PMC11161471'}])]
0
docs/pilot-notes/yuan-2025-01.md-139-was flagged in each claim's notes and deviations; outside services cannot be
docs/pilot-notes/yuan-2025-01.md-140-pinned by a DOI or a commit, so the release each printed was recorded; there
docs/pilot-notes/yuan-2025-01.md:141:is no guidance for personal data found in a dataset, so it was kept out of the
docs/pilot-notes/yuan-2025-01.md-142-outputs and reported as a finding; the ten-minute target could not be met, as
docs/pilot-notes/yuan-2025-01.md-143-the notebook takes 13 to 15 minutes, almost all of it waiting for VEP; one
# grootswagers-2024, Grootswagers et al. 2024

Thirty claims reproduced on the dataset, none partially, none not reproduced
and none blocked; the two claims that correlate the EEG with the online
odd-one-out judgements, read from the paper's code repository (`with_inputs`),
are counted apart and both reproduced, and `fig6b-behaviour-feature-models`,
tested on those judgements alone (`data: elsewhere`), reproduced as well. No
outcome rests on an assumption: `fig4-no-orientation-interactions` was first
recorded as resting on the EEG reference, and this was dropped after round 1.
Both verification rounds agreed with all 33 outcomes and nothing was proposed
after the second, so there was no third round. It pins version 1.0.1. The paper,
Grootswagers, Robinson, Shatek and Carlson, "Mapping the dynamics of visual
feature coding: Insights into perception and integration" (PLoS Computational
[... 7 more lines not kept]
```

**Agent**

The dataset is listed in `targets/openneuro.json`, not `targets/dandisets.json`, and its `catalystneuro` field is empty, so the notes won't have a conversion line. I'm writing both files now.

**Agent calls Bash**

```bash
cat > docs/pilot-notes/lahijanian-2024-01.md <<'E'
# lahijanian-2024, Lahijanian et al. 2024

Seventeen claims reproduced on the dataset, six partially and two not
reproduced; none is blocked. The two claims on Figure 3, which also use an
atlas and a network map from outside (`with_inputs`), are counted apart, with
`fig3-majority-parietal` reproduced and `fig3-sources-overlap-dmn` partially
reproduced. Seventeen of the 27 outcomes rest on an assumption, most often that
the signals are used as deposited and that the 40 Hz filter passes 0.5 Hz on
each side. Both verification rounds agreed with all 27 outcomes and nothing was
proposed after the second, so there was no third round. It pins version 1.0.1,
where the paper cites 1.0.0; only `CHANGES` and `dataset_description.json`
differ. The paper, Lahijanian, Aghajan and Vahabi, "Auditory gamma-band
entrainment enhances default mode network connectivity in dementia patients"
(Scientific Reports, doi:10.1038/s41598-024-63727-z), plays a 40 Hz sound to
participants with memory complaints during 19-channel EEG, analyses 33 of 35,
and reports that 40 Hz phase locking rises between frontal and parietal sites
(F2P) and among parietal sites (P2P) but not among frontal sites (F2F), that
the rise follows the strength of entrainment, and that the responsive sources
overlap the default mode network. The claims were written from the full text,
the supplement and the figure images; the paper links no code. Every claim
could be tested. Power at 40 Hz is 3.94 dB higher in the stimulus, and the
entrainment score at Fz rises with t(32) = 6.39 (paper 6.95). F2P phase locking
rises with t(32) = 4.35 (paper 4.90), and its correlation with the entrainment
response is 0.845 (paper 0.894); the P2P correlation, 0.544 against 0.595, is
just within tolerance and fragile. `fig2b-p2p-increase` is not reproduced, with
t(32) = 1.97 and p = 0.057 against 3.53 and 0.0013. With a passband of 0.25 Hz
on each side it would be (t(32) = 3.42, p = 0.0017), and most printed statistics
are then closer, but the claims file makes the wider band the main reading; the
record calls this a failure under assumed settings, not a plain one.
`fig4b-onset-latency` is not reproduced, with maxima at 2.8 s (F2P) and 2.6 s
(P2P) against about 5 and 4 s, times that these data fix poorly. The density of
responsive sources in the six named regions is 1.63 times that in the rest of
the cortex, but inside the default network map 0.75 of that in the other
networks. The three claims on diagnostic groups in Figure 4b hold in part, and
no pair of groups differs significantly in mean phase locking (smallest p
0.093). Round 1 found that the passband and the rejection of bad dipoles decide
several outcomes, that the undershoot test of `fig4b-offset-decay` barely
discriminates, that latencies were given without uncertainty and that the
source claims had no baseline; in reply bootstraps, chance levels and randomly
picked sources were added, and the record now says that the partial outcome of
`fig4b-offset-decay` is what its criterion gives by chance. Round 2 found the
assumption on the signals described too favourably, as the paper's wording
favours rejecting bad dipoles, and some sentences the outputs did not support,
which were corrected; with the main filter the rejection changes 7 of the 20
phase locking outcomes. The author asked a reader no questions. The notebook
took about 5.3 minutes at first and 585 s at the end, and about an hour of the
author's session was lost to a faulty wait loop around a background run, which
was repeated.

The README describes a pipeline that ends with rejecting bad dipoles, but no
independent component (IC) has been removed from the deposited signals (major):
152 of the 619 ICs in the 35 files have a residual variance of 15% or more, and
in every file summing all ICs gives back the signals. Rejecting them lowers the
t of the P2P rise from 1.97 to 0.81, though part of the drop may come from the
loss of rank, as removing as many ICs at random gives t between -1.34 and 2.37.
The other findings on the data are minor. The README and the paper say all
participants were preprocessed identically, but the ASR burst cutoff is 3 in 2
participants, 5 in 15, 7 in 10 and 10 in 8, and a 70 Hz low-pass appears in the
histories of 4 of the 35 only; the cutoff goes with neither the groups (p =
0.58) nor any of six measures. All 35 recordings are low-passed near 45 Hz,
which the `eeg.json` files do not say. The `.set` file of sub-06, a participant
the paper excluded, gives the group as MCI where `participants.tsv` leaves it
blank. The minute of rest recorded before the task and the raw recordings are
not deposited, so the preprocessing cannot be checked or repeated. The
`channels.tsv` files give n/a for the units and type of every channel, and the
signals of sub-02 are several times smaller than most others. In the paper, the
Introduction says synchrony rises in all three sets of sites and correlates with
entrainment within each, while the Results find neither for F2F (p = 0.2016 and
p = 0.1667). Five questions are put to the paper's authors: which passband and
filter direction were used, whether bad dipoles were rejected before the scores
and phase locking were computed and by which rule, how the spectrum behind the
entrainment score was computed and whether the score was taken per trial, which
trials enter Figure 4b and how its times were found, and how the sources of
Figure 3 were chosen, with which density kernel, atlas and network map.

The author's points on the protocol: it says to pin the version the paper cites
while the task pins 1.0.1, which was used; it does not say what to do when a
cleaning step the paper describes was never applied to preprocessed files, which
were used as deposited with the rejection run as a second reading; it does not
say what to do when a reading other than the favoured one matches the printed
numbers, and the favoured one was kept; it is unclear whether all combinations
of readings must be run, and most were; the suggested check of the event clock
needs a response, which some participants do not show, and it holds for the group
and for 19 of 35 recordings; there is no rule for possible identifiers in a
public dataset; and the handover tool removes only "Result" cells and the
summary, so a conclusion in a method cell would reach the verifier, and one was
moved.
E
cat > summaries/lahijanian-2024-01.md <<'E'
Most of the paper's main findings on 40 Hz auditory entrainment held up in this data, but the overlap of its sources with the default mode network did so only in part. The sound raised 40 Hz power and frontal-to-parietal phase locking, and participants with stronger entrainment showed larger rises (r = 0.845 against the paper's 0.894). The rise among parietal sites fell just short of significance (p = 0.057), probably because the paper leaves the filter's passband unclear. Responsive sources concentrated in the named, mostly parietal regions but not in the default mode network as a whole, using an atlas and network map the paper does not specify. The reported response times did not reproduce, and differences between diagnostic groups held only in part.
E
wc -w summaries/lahijanian-2024-01.md; grep -n -i "rather\|—\|\*\*" docs/pilot-notes/lahijanian-2024-01.md summaries/lahijanian-2024-01.md; awk 'length>80' docs/pilot-notes/lahijanian-2024-01.md; git status --short docs summaries; cat docs/pilot-notes/lahijanian-2024-01.md | wc -c
```

```
125 summaries/lahijanian-2024-01.md
needs a response, which some participants do not show, and it holds for the group
?? docs/pilot-notes/lahijanian-2024-01.md
?? summaries/lahijanian-2024-01.md
6360
```

**Agent calls Bash**

```bash
cat > summaries/lahijanian-2024-01.md <<'E'
Most of the paper's main findings on 40 Hz auditory entrainment held up in this data, but the overlap of its sources with the default mode network did so only in part. The sound raised 40 Hz power and frontal-to-parietal phase locking, and participants with stronger entrainment showed larger rises (r = 0.845 against the paper's 0.894). The rise among parietal sites fell just short of significance (p = 0.057), probably because the paper leaves the filter's passband unclear. Responsive sources concentrated in the brain regions the paper names but not in the default mode network map, which the paper does not specify. The reported response times did not reproduce, and differences between diagnostic groups held only in part.
E
python - <<'E'
p='docs/pilot-notes/lahijanian-2024-01.md'
s=open(p).read()
a="""needs a response, which some participants do not show, and it holds for the group
and for 19 of 35 recordings; there is no rule for possible identifiers in a
public dataset;"""
assert a in s
s=s.replace(a,"""needs a response, which some participants do not show, and it holds for the
group and for 19 of 35 recordings; there is no rule for possible identifiers in
a public dataset;""")
open(p,'w').write(s)
E
wc -w summaries/lahijanian-2024-01.md; awk 'length>80' docs/pilot-notes/lahijanian-2024-01.md; cat docs/pilot-notes/lahijanian-2024-01.md
```

```
119 summaries/lahijanian-2024-01.md
# lahijanian-2024, Lahijanian et al. 2024

Seventeen claims reproduced on the dataset, six partially and two not
reproduced; none is blocked. The two claims on Figure 3, which also use an
atlas and a network map from outside (`with_inputs`), are counted apart, with
`fig3-majority-parietal` reproduced and `fig3-sources-overlap-dmn` partially
reproduced. Seventeen of the 27 outcomes rest on an assumption, most often that
the signals are used as deposited and that the 40 Hz filter passes 0.5 Hz on
each side. Both verification rounds agreed with all 27 outcomes and nothing was
proposed after the second, so there was no third round. It pins version 1.0.1,
where the paper cites 1.0.0; only `CHANGES` and `dataset_description.json`
differ. The paper, Lahijanian, Aghajan and Vahabi, "Auditory gamma-band
entrainment enhances default mode network connectivity in dementia patients"
(Scientific Reports, doi:10.1038/s41598-024-63727-z), plays a 40 Hz sound to
participants with memory complaints during 19-channel EEG, analyses 33 of 35,
and reports that 40 Hz phase locking rises between frontal and parietal sites
(F2P) and among parietal sites (P2P) but not among frontal sites (F2F), that
the rise follows the strength of entrainment, and that the responsive sources
overlap the default mode network. The claims were written from the full text,
[... 68 more lines not kept]
```

**Agent**

I wrote both files, `docs/pilot-notes/lahijanian-2024-01.md` and `summaries/lahijanian-2024-01.md`, and changed nothing else.

**Needs attention before the transcripts are published:** the author's report says the dataset's files hold a word that may be a participant's surname. It says the word was printed at least once in the author's session, and asks for that transcript to be cleaned and for the dataset's owners to be told privately. I didn't check whether the transcript has been cleaned. The notes mention only the general protocol point, that there is no rule for possible identifiers.

**Dataset entry:** ds005048 is not in `targets/dandisets.json`. I used its entry in `targets/openneuro.json`, where `catalystneuro` is empty, so the notes have no conversion sentence.

## Notes

# lahijanian-2024, Lahijanian et al. 2024

Seventeen claims reproduced on the dataset, six partially and two not reproduced; none is blocked. The two claims on Figure 3, which also use an atlas and a network map from outside (`with_inputs`), are counted apart, with `fig3-majority-parietal` reproduced and `fig3-sources-overlap-dmn` partially reproduced. Seventeen of the 27 outcomes rest on an assumption, most often that the signals are used as deposited and that the 40 Hz filter passes 0.5 Hz on each side. Both verification rounds agreed with all 27 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.1, where the paper cites 1.0.0; only `CHANGES` and `dataset_description.json` differ. The paper, Lahijanian, Aghajan and Vahabi, "Auditory gamma-band entrainment enhances default mode network connectivity in dementia patients" (Scientific Reports, doi:10.1038/s41598-024-63727-z), plays a 40 Hz sound to participants with memory complaints during 19-channel EEG, analyses 33 of 35, and reports that 40 Hz phase locking rises between frontal and parietal sites (F2P) and among parietal sites (P2P) but not among frontal sites (F2F), that the rise follows the strength of entrainment, and that the responsive sources overlap the default mode network. The claims were written from the full text, the supplement and the figure images; the paper links no code. Every claim could be tested. Power at 40 Hz is 3.94 dB higher in the stimulus, and the entrainment score at Fz rises with t(32) = 6.39 (paper 6.95). F2P phase locking rises with t(32) = 4.35 (paper 4.90), and its correlation with the entrainment response is 0.845 (paper 0.894); the P2P correlation, 0.544 against 0.595, is just within tolerance and fragile. `fig2b-p2p-increase` is not reproduced, with t(32) = 1.97 and p = 0.057 against 3.53 and 0.0013. With a passband of 0.25 Hz on each side it would be (t(32) = 3.42, p = 0.0017), and most printed statistics are then closer, but the claims file makes the wider band the main reading; the record calls this a failure under assumed settings, not a plain one. `fig4b-onset-latency` is not reproduced, with maxima at 2.8 s (F2P) and 2.6 s (P2P) against about 5 and 4 s, times that these data fix poorly. The density of responsive sources in the six named regions is 1.63 times that in the rest of the cortex, but inside the default network map 0.75 of that in the other networks. The three claims on diagnostic groups in Figure 4b hold in part, and no pair of groups differs significantly in mean phase locking (smallest p 0.093). Round 1 found that the passband and the rejection of bad dipoles decide several outcomes, that the undershoot test of `fig4b-offset-decay` barely discriminates, that latencies were given without uncertainty and that the source claims had no baseline; in reply bootstraps, chance levels and randomly picked sources were added, and the record now says that the partial outcome of `fig4b-offset-decay` is what its criterion gives by chance. Round 2 found the assumption on the signals described too favourably, as the paper's wording favours rejecting bad dipoles, and some sentences the outputs did not support, which were corrected; with the main filter the rejection changes 7 of the 20 phase locking outcomes. The author asked a reader no questions. The notebook took about 5.3 minutes at first and 585 s at the end, and about an hour of the author's session was lost to a faulty wait loop around a background run, which was repeated.

The README describes a pipeline that ends with rejecting bad dipoles, but no independent component (IC) has been removed from the deposited signals (major): 152 of the 619 ICs in the 35 files have a residual variance of 15% or more, and in every file summing all ICs gives back the signals. Rejecting them lowers the t of the P2P rise from 1.97 to 0.81, though part of the drop may come from the loss of rank, as removing as many ICs at random gives t between -1.34 and 2.37. The other findings on the data are minor. The README and the paper say all participants were preprocessed identically, but the ASR burst cutoff is 3 in 2 participants, 5 in 15, 7 in 10 and 10 in 8, and a 70 Hz low-pass appears in the histories of 4 of the 35 only; the cutoff goes with neither the groups (p = 0.58) nor any of six measures. All 35 recordings are low-passed near 45 Hz, which the `eeg.json` files do not say. The `.set` file of sub-06, a participant the paper excluded, gives the group as MCI where `participants.tsv` leaves it blank. The minute of rest recorded before the task and the raw recordings are not deposited, so the preprocessing cannot be checked or repeated. The `channels.tsv` files give n/a for the units and type of every channel, and the signals of sub-02 are several times smaller than most others. In the paper, the Introduction says synchrony rises in all three sets of sites and correlates with entrainment within each, while the Results find neither for F2F (p = 0.2016 and p = 0.1667). Five questions are put to the paper's authors: which passband and filter direction were used, whether bad dipoles were rejected before the scores and phase locking were computed and by which rule, how the spectrum behind the entrainment score was computed and whether the score was taken per trial, which trials enter Figure 4b and how its times were found, and how the sources of Figure 3 were chosen, with which density kernel, atlas and network map.

The author's points on the protocol: it says to pin the version the paper cites while the task pins 1.0.1, which was used; it does not say what to do when a cleaning step the paper describes was never applied to preprocessed files, which were used as deposited with the rejection run as a second reading; it does not say what to do when a reading other than the favoured one matches the printed numbers, and the favoured one was kept; it is unclear whether all combinations of readings must be run, and most were; the suggested check of the event clock needs a response, which some participants do not show, and it holds for the group and for 19 of 35 recordings; there is no rule for possible identifiers in a public dataset; and the handover tool removes only "Result" cells and the summary, so a conclusion in a method cell would reach the verifier, and one was moved.

## Summary

Most of the paper's main findings on 40 Hz auditory entrainment held up in this data, but the overlap of its sources with the default mode network did so only in part. The sound raised 40 Hz power and frontal-to-parietal phase locking, and participants with stronger entrainment showed larger rises (r = 0.845 against the paper's 0.894). The rise among parietal sites fell just short of significance (p = 0.057), probably because the paper leaves the filter's passband unclear. Responsive sources concentrated in the brain regions the paper names but not in the default mode network map, which the paper does not specify. The reported response times did not reproduce, and differences between diagnostic groups held only in part.

## End of run

20 turns, 1 minutes, $1.09 at API prices, result: success.
