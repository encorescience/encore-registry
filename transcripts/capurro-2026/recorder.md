# capurro-2026 · recorder · run 52187878282

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo "=== knierim"; head -5 docs/pilot-notes/knierim-2000-02.md; echo ==== ROW; python tools/readme_row.py capurro-2026; ls -la transcripts/capurro-2026 summaries | head -60; wc attempts/capurro-2026-01.yaml claims/capurro-2026.yaml transcripts/capurro-2026/*report.md; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'sleep-edfx' in v for v in o.values()): print(json.dumps(o,indent=1)[:5000])
        else: [w(v) for v in o.values()]
    elif isinstance(o,list): [w(v) for v in o]
w(d)
E
```

**Agent calls Read**

```json
{
 "file_path": "attempts/capurro-2026-01.yaml"
}
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6afaf473-b515-4049-9b7d-d93d54fdc4fb/tool-results/blb4qjzq4.txt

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

```
1	schema_version: 3
2	id: capurro-2026-01
3	datasets:
4	- archive: physionet
5	  id: sleep-edfx
6	  version: 1.0.0
7	  doi: 10.13026/c2x676
8	  relation: primary
9	missing_datasets:
10	- name: Young adults of dataset 1 (Forcato et al. 2020, experiment 3, 15 subjects)
11	  why: Not in any open archive. The article (doi:10.1038/s42003-020-01457-4) gives the raw data of its
12	    studies 1 and 2 as supplementary files, and says that data supporting its findings are available from
13	    the corresponding author on request. The subjects needed are from its experiment 3. Its OSF project
14	    5jvun holds one demonstration recording of another experiment, and searches of OSF, Zenodo and figshare
15	    found no other copy.
16	paper: doi:10.1093/pnasnexus/pgag108
17	date: 2026-12-27
18	entry: capurro-2026
19	provenance:
20	  kind: agent
[... 1438 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/capurro-2026.yaml"
}
```

```
1	# Claims for Capurro, Radloff, Gonzalez, Gorosito, Brusco, Ramele & Forcato (2026), PNAS Nexus,
2	# doi:10.1093/pnasnexus/pgag108, on PHYSIONET:sleep-edfx.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The version of record as served by PubMed Central (PMC13091574, JATS), full text with
7	# Results, legends and Methods, and the supplement (PDF, 26 pages, Supplementary Results, Figures S1 to
8	# S4, Tables S1 to S15). There is no PDF of the main article, so no main figure image was read (Figures
9	# 2 to 4 from their legends and the Results); Figure S2 was read as an image. The stored text has an
10	# empty reference list; references 46 to 48, 61 and 62 were read from the same article's XML at Europe PMC.
11	# Quotes whose source is the Supplementary Results come from the supplement PDF, which has no .txt under
12	# paper/. To check them, extract the PDF's text (PyMuPDF, get_text(sort=True)) and give it to
13	# tools/claims_check.py with the main text.
14	#
15	# Code. The paper links no analysis code. Its OSF project (osf.io/b6afs) has two folders, "data" and
16	# "metadata", which were not opened. The Methods name YASA's slow-wave detection function; its source
17	# was read (yasa 0.6.5, detection.py, sw_detect). The paper does not give the YASA version.
18	#
19	# Data the paper used. 57 young (20 to 35 y) and 51 elderly (60 to 85 y) adults from three datasets.
20	# - Dataset 3 is PHYSIONET:sleep-edfx, cited as "Sleep-EDF Database Expanded v1.0.0" (reference 48,
[... 1799 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/capurro-2026/author-report.md"
}
```

```
1	The attempt on Capurro et al. (2026) is finished and handed over, and nothing is committed. Of the 57 claims, 9 are reproduced, 2 are partially reproduced and 46 are blocked. The final clean run passed, and `entry.py check` gives 0 errors.
2	
3	## 1. Outcomes
4	
5	| Claim | Outcome | Here (paper) |
6	|---|---|---|
7	| ds3-isolated-higher | Partially reproduced, assumed night | 0.592 and 0.849 (0.59 and 0.87); the elderly mean misses its limit by 0.0006 |
8	| ds3-shorter-trains | Reproduced, assumed night | length 2: 0.679 and 0.818 (0.679 and 0.857) |
9	| ds3-threshold-robust | Reproduced | young higher from 1 to 10 s |
10	| ds3-density-group-effect | Reproduced, assumed night | 0.082, 0.161 (0.08, 0.18) |
11	| ds3-density-group-interaction | Reproduced, assumed night | -0.037, p = 0.034 (-0.03, p = 0.011) |
12	| ds3-density-matched-epochs | Reproduced | young higher at 2 to 7 slow oscillations (SOs) per epoch |
13	| ds2-isolated-higher | Reproduced, assumed channel (C4) | 0.557 and 0.770 (0.57 and 0.80) |
14	| ds2-shorter-trains | Reproduced, assumed channel (C3) | length 2: 0.668 and 0.859 (0.685 and 0.854) |
15	| ds2-threshold-robust | Reproduced | young higher from 1 to 10 s |
16	| ds2-density-regression | Partially reproduced | 0.093, 0.122, -0.038 (0.094, 0.11, -0.023) |
17	| ds2-density-matched-epochs | Reproduced, assumed channel (C4) | young higher at 3 to 8 SOs per epoch |
18	| ds1-* (5 claims) | Blocked, `dataset_missing` | |
19	| Pooled datasets (41 claims) | Blocked, `dataset_missing` | |
20	
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6afaf473-b515-4049-9b7d-d93d54fdc4fb/tool-results/blb4qjzq4.txt; head -c 21000 $f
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
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6afaf473-b515-4049-9b7d-d93d54fdc4fb/tool-results/blb4qjzq4.txt; tail -c +21000 $f
```

```
e, rated minor; 116 SHA-256 values do not fit in the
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
the first, and with saved checkpoint copies of the turning notebooks that
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/capurro-2026; ls; for f in *-report.md; do [ $f = author-report.md ] || { echo "=== $f"; cat $f; }; done | cut -c1-1500
```

```
<persisted-output>
Output too large (36.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6afaf473-b515-4049-9b7d-d93d54fdc4fb/tool-results/bkffnu0vk.txt

Preview (first 2KB):
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6afaf473-b515-4049-9b7d-d93d54fdc4fb/tool-results/bkffnu0vk.txt; head -c 19000 $f | tail -c +1500
```

```
th outcomes. Round 2 should look at this choice first.
- **Artifacts in C3:** they do not explain the length 2 result, contrary to what the verifier suspected. Without the noisy recordings, length 2 stays significant (p = 0.016 and 0.024) and only length 7 fails.

## Corrected
- **My error in the sleep stages:** dataset 1 epochs marked as artifacts were dropped before stage minutes were counted. Elderly stage minutes now equal the paper's to within rounding, and awakenings go from 11.3 to 11.8 (paper 13.5).
- **Band power finding:** it no longer blames a missing bin width. The ratio of the paper's value to ours differs by stage (15.7, 5.8 and 22.3).
- **Text:** I fixed the mislabelled confidence intervals and the incomplete statement on Forcato et al. 2020.

## Added
- **SC458:** the raw trace and spectrum of the odd run, which looks like an artifact. Without it, the dataset 3 regression nearly matches the paper.
- **Tables:** per-subject density, consecutive proportion and train counts for every reading, plus trains of over 11 slow oscillations by recording.
- **Tests and versions:** the group test with an intercept per person, and the installed YASA and MNE versions.
- **Verification record:** round 1 is recorded for all 57 claims. I marked one disagreement, on `isolated-consecutive-morphology`. The verifier listed it as blocked but said it was blocked too broadly.

## Not done
- **Check against R:** the beta and Dirichlet regressions are still not compared with glmmTMB or DirichletReg, because R is not available here.
- **Remaining mismatches:** elderly awakenings, band power and the randomized results still differ from the paper without an explanation. The notebook summary lists them.
- **Block reason:** I kept `dataset_missing` where the verifier wrote `data_missing`, because a whole part of one of the paper's datasets is not public.
- **Reader questions:** none, as the verifier found no misreading in the claims file.
- **Critical findings:** none are rated cri
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6afaf473-b515-4049-9b7d-d93d54fdc4fb/tool-results/bkffnu0vk.txt; tail -c +19000 $f
```

```
(paper 7.937), interaction t = −2.70 (−2.69), p = 0.011 (0.011).
   - The paper probably excluded this run by eye. The variant is post hoc and O3 makes it non-deciding, so "partial" stands, but the cause should be reported.

5. **[does not affect a conclusion] ds005555 has repeated people (cell 7).** The 16 elderly recordings come from 10 people, and T1 treats recordings as independent. I refitted T1 from the printed proportions with an intercept per person, and the group effect stays (z = 4.1 to 5.9). Length 2 stays non-significant with one recording per person.

6. **[does not affect a conclusion] A label is wrong in cell 38.** The "Main reading" confidence intervals for ds2 are those of C3, although cell 0 says neither channel is preferred.

7. **[does not affect a conclusion] LightsOff for SC4121 contradicts the scoring (cell 6).** Stage 2 runs up to and past the mark. This is a night 1 recording only.

8. **[does not affect a conclusion] The blocked pooled values show unexplained mismatches (cells 40 to 42).**
   - Elderly band power is far from Table S10 (stage 2 SO 67 against 1058 µV²).
   - Elderly awakenings (11.3 against 13.5) and SFI (3.2 against 3.7) are out of tolerance.
   - Randomization within stages gives a group effect at mean density (p = 3.7e-8) where the paper finds none. Randomization over all NREM gives p = 0.54.
   - The elderly group is complete, so these are not caused by the missing young adults.

9. **[does not affect a conclusion] The statement on Forcato 2020 is incomplete (cell 0).** That article also says raw data of studies 1 and 2 are in Supplementary Data 1 and 2. The needed subjects are from experiment 3, so the block stands.

**Code checks that passed**
- `structure` matched a brute-force version on 500 random inputs.
- `detect` found 83 of 83 injected waves and respected the stage mask.
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -A25 'sleep-edfx' targets/dandisets.json | head -80; cat summaries/README.md summaries/{adams-2017,aimon-2019,alasfour-2024,bech-2026,abramson-2023}-01.md; ls questions | grep capurro; git status --short; grep -n 'with_inputs\|elsewhere' tools/readme_row.py | head; grep -l 'PhysioNet\|physionet' docs/pilot-notes/*.md | head
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions an
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/capurro-2026-01.md <<'E'
# capurro-2026, Capurro et al. 2026

Five claims reproduced on the dataset and one partially; none is not
reproduced and none is blocked. The 41 claims that pool all three of the
paper's datasets (`with_inputs`) are counted apart, with one partially
reproduced and 40 blocked, and so are the ten on datasets 1 and 2 alone (`data:
elsewhere`), with three reproduced, two partially and five blocked. All 45
blocks are `dataset_missing`: the 15 young adults of dataset 1 are not in any
open archive. Eight outcomes rest on an assumption, four on the second night of
each Sleep-EDF subject and four on the channel of each dataset 2 recording,
neither of which the paper gives. The first verification round agreed with 56
of the 57 outcomes and held that `isolated-consecutive-morphology` was blocked
too broadly, as its elderly group is complete; the author changed it to
partially reproduced. That round accepted `ds2-shorter-trains` as reproduced
only by the letter of the claims file, and the author changed it to not
reproduced; the second round agreed with the other 56 outcomes and graded this
one partially reproduced, the author proposed that, and a third round reviewed
that one claim and agreed. The attempt pins version 1.0.0. The paper, Capurro,
Radloff, Gonzalez, Gorosito, Brusco, Ramele and Forcato (PNAS Nexus,
doi:10.1093/pnasnexus/pgag108), detects slow oscillations (SOs) in the sleep
EEG of 57 young and 51 elderly adults and reports that elderly adults have more
isolated SOs and shorter SO trains, and that SO density alone does not explain
the difference. Its dataset 3 is Sleep-EDF, with 19 young and 21 elderly
adults. The claims were written from the version of record and the supplement,
without the images of Figures 2 to 4, and the paper links no analysis code. The
six claims on dataset 3 and the five on dataset 2 (OpenNeuro ds005555) could be
tested; the randomization, single-stage, sleep architecture and power claims
could not. The isolated proportion in dataset 3 is 0.592 in young and 0.8494 in
elderly adults against 0.59 and 0.87, and the claim is partial because the
elderly mean is 0.0006 below its tolerance; on the first night it would be
reproduced. Trains of length 2 are 0.679 and 0.818 of all trains, young adults
have more consecutive SOs at every threshold from 1 to 10 s and at 2 to 7 SOs
per epoch, and the group effect at mean density is 0.161 (paper 0.18). The
density by group interaction (-0.037, p = 0.034) is fragile: it is absent on
the first night (p = 0.94) and without subject SC408 (p = 0.35). In dataset 2
the isolated proportions are 0.577 and 0.806, `ds2-density-regression` is
partial because its interaction depends on the channel, and `ds2-shorter-trains`
fails only at length 7 (p = 0.073 and 0.060). That grade depends on the cutoff
of 60 noisy epochs for leaving C3, chosen after seeing the data: any cutoff from
78 to 143 keeps one recording, sub-5, on C3 and gives the full claim. The
morphology claim holds in the elderly adults, with consecutive SOs 12.3 uV
larger (paper 14.9). As a variant that decides nothing, the pooled analysis was
run on the 93 of 108 subjects whose data are public; most values are close to
the paper's, but the randomized results and the elderly awakenings are not.
Round 1 also found that the rule for readings was applied differently to the two
datasets and that one odd run in SC458 decides `ds3-isolated-higher`; its
question on the elderly awakenings exposed an error in the notebook, which had
dropped dataset 1 epochs marked as artifacts from the hypnogram, and fixing it
moved them from 11.3 to 11.8 (paper 13.5). Round 2 found that the paper's Table
S7 speaks against the cleaner channel of each recording, which the first
revision had assumed, and the author replaced it with C3, and C4 where C3 is
noisy, grading the elderly adults over all 65,536 channel choices. The beta and
Dirichlet regressions were rewritten in Python and not checked against
glmmTMB and DirichletReg, as R is not in the environment. The author asked a
reader no questions. The author's session took about 1 h, and the notebook ran
in 237 s at first and 410 s at the end. A DataCite search for the missing
recordings failed (timeout and 503), so the search covered OSF, Zenodo and
figshare only, and physionet.org timed out in round 2, so the files are now read
from PhysioNet's public S3 bucket with the same checksums.

SC4582 (subject 58, night 2) has a run of 6 minutes scored as stage 2 that holds
205 of the 412 SOs detected in the night and looks like an artifact, which the
hypnogram does not mark (major): 78% of its Fpz-Cz power lies at 0.8 to 1.2 Hz,
against 21% in the night's other stage 2 epochs, while Pz-Oz and the EOG are not
larger than usual. It moves the mean isolated proportion of the 21 elderly
adults from 0.866 to 0.849. For SC4121 (subject 12, night 1) `SC-subjects.xls`
gives a lights-off time 8.80 h after the recording starts, but the hypnogram
scores 47 minutes of sleep running up to that time without a break and on after
it, so an analysis that starts at lights off loses them (minor). The paper says
the young adults of dataset 1 are publicly available but gives no repository;
the article it cites gives raw data of its studies 1 and 2 only, and these
subjects are from its experiment 3. The 23 young and 16 elderly recordings of
dataset 2 come from 22 and 10 people, and the paper's tests treat them as
independent; the main group difference stays with one recording per person. In
the paper, the log-normal values for the randomized data are the same, digit for
digit, as those of the observed data; the Results say that the randomized data
differ for trains of length 2 and 3, where Table S3 has lengths 3 and 4; and two
printed p-values do not fit their statistics (z = 4.10 with p = 0.035, and t(25)
= 3.96 with p = 0.008). On the complete elderly group the paper's SO power is
15.7 times the value found here in stage 2, 5.8 times in SWS and 22.3 times in
REM, which is unexplained. The questions put to the paper's authors are which
night was used for each Sleep-EDF subject, which channel for each recording of
datasets 1 and 2, which epochs were excluded as artifacts and by what rule,
where the night ends, whether SO times were randomized within each stage or over
all NREM sleep, how awakenings were counted and band power computed, and how the
beta and Dirichlet regressions were set up.

The author's points on the protocol: step 1.6 adopts the best supported reading
while the claims file accepts a match under any one, and one night was used for
all dataset 3 claims; the text supports either `data_missing` or
`dataset_missing` when one of a paper's several datasets is not public, and the
second was used; `papers/datasets/capurro-2026.yaml` lists only sleep-edfx, so
ds005555 and OSF b6afs were recorded as `inputs`; the locked environment has no
R, so the two regressions were rewritten in Python and checked on simulated data
only; the task mentions wfdb but the files are EDF, so a small reader was
written; OSF has no version of a project, so version 1 of each file was used and
its SHA-256 printed; and the severity scale does not clearly cover a possible
artifact that the data cannot confirm, which was rated major.
E
cat > summaries/capurro-2026-01.md <<'E'
The paper's main findings on aging largely held up in the Sleep-EDF recordings: elderly adults had more isolated slow oscillations and shorter trains than young adults, and the difference remained at equal slow-oscillation density. The elderly share of isolated slow oscillations fell just short of the reported value (0.849 against 0.87), most likely because of one apparent artifact that the sleep scoring does not mark. The paper's second dataset gave a similar picture, though some results there depend on an EEG channel choice the paper does not list. The findings pooled over three datasets, including the comparison with randomized slow-oscillation times, could not be tested because the young adults of the first dataset are not public.
E
wc -w summaries/capurro-2026-01.md; awk 'length>80' docs/pilot-notes/capurro-2026-01.md; grep -nE '—|rather|\*\*' docs/pilot-notes/capurro-2026-01.md summaries/capurro-2026-01.md
grep -ci 'sleep-edf' targets/dandisets.json; git status --short docs summaries attempts claims entries
```

```
116 summaries/capurro-2026-01.md
0
?? docs/pilot-notes/capurro-2026-01.md
?? summaries/capurro-2026-01.md
```

**Agent**

# capurro-2026, Capurro et al. 2026

Five claims reproduced on the dataset and one partially; none is not
reproduced and none is blocked. The 41 claims that pool all three of the
paper's datasets (`with_inputs`) are counted apart, with one partially
reproduced and 40 blocked, and so are the ten on datasets 1 and 2 alone (`data:
elsewhere`), with three reproduced, two partially and five blocked. All 45
blocks are `dataset_missing`: the 15 young adults of dataset 1 are not in any
open archive. Eight outcomes rest on an assumption, four on the second night of
each Sleep-EDF subject and four on the channel of each dataset 2 recording,
neither of which the paper gives. The first verification round agreed with 56
of the 57 outcomes and held that `isolated-consecutive-morphology` was blocked
too broadly, as its elderly group is complete; the author changed it to
partially reproduced. That round accepted `ds2-shorter-trains` as reproduced
only by the letter of the claims file, and the author changed it to not
reproduced; the second round agreed with the other 56 outcomes and graded this
one partially reproduced, the author proposed that, and a third round reviewed
that one claim and agreed. The attempt pins version 1.0.0. The paper, Capurro,
Radloff, Gonzalez, Gorosito, Brusco, Ramele and Forcato (PNAS Nexus,
doi:10.1093/pnasnexus/pgag108), detects slow oscillations (SOs) in the sleep
EEG of 57 young and 51 elderly adults and reports that elderly adults have more
isolated SOs and shorter SO trains, and that SO density alone does not explain
the difference. Its dataset 3 is Sleep-EDF, with 19 young and 21 elderly
adults. The claims were written from the version of record and the supplement,
without the images of Figures 2 to 4, and the paper links no analysis code. The
six claims on dataset 3 and the five on dataset 2 (OpenNeuro ds005555) could be
tested; the randomization, single-stage, sleep architecture and power claims
could not. The isolated proportion in dataset 3 is 0.592 in young and 0.8494 in
elderly adults against 0.59 and 0.87, and the claim is partial because the
elderly mean is 0.0006 below its tolerance; on the first night it would be
reproduced. Trains of length 2 are 0.679 and 0.818 of all trains, young adults
have more consecutive SOs at every threshold from 1 to 10 s and at 2 to 7 SOs
per epoch, and the group effect at mean density is 0.161 (paper 0.18). The
density by group interaction (-0.037, p = 0.034) is fragile: it is absent on
the first night (p = 0.94) and without subject SC408 (p = 0.35). In dataset 2
the isolated proportions are 0.577 and 0.806, `ds2-density-regression` is
partial because its interaction depends on the channel, and `ds2-shorter-trains`
fails only at length 7 (p = 0.073 and 0.060). That grade depends on the cutoff
of 60 noisy epochs for leaving C3, chosen after seeing the data: any cutoff from
78 to 143 keeps one recording, sub-5, on C3 and gives the full claim. The
morphology claim holds in the elderly adults, with consecutive SOs 12.3 uV
larger (paper 14.9). As a variant that decides nothing, the pooled analysis was
run on the 93 of 108 subjects whose data are public; most values are close to
the paper's, but the randomized results and the elderly awakenings are not.
Round 1 also found that the rule for readings was applied differently to the two
datasets and that one odd run in SC458 decides `ds3-isolated-higher`; its
question on the elderly awakenings exposed an error in the notebook, which had
dropped dataset 1 epochs marked as artifacts from the hypnogram, and fixing it
moved them from 11.3 to 11.8 (paper 13.5). Round 2 found that the paper's Table
S7 speaks against the cleaner channel of each recording, which the first
revision had assumed, and the author replaced it with C3, and C4 where C3 is
noisy, grading the elderly adults over all 65,536 channel choices. The beta and
Dirichlet regressions were rewritten in Python and not checked against
glmmTMB and DirichletReg, as R is not in the environment. The author asked a
reader no questions. The author's session took about 1 h, and the notebook ran
in 237 s at first and 410 s at the end. A DataCite search for the missing
recordings failed (timeout and 503), so the search covered OSF, Zenodo and
figshare only, and physionet.org timed out in round 2, so the files are now read
from PhysioNet's public S3 bucket with the same checksums.

SC4582 (subject 58, night 2) has a run of 6 minutes scored as stage 2 that holds
205 of the 412 SOs detected in the night and looks like an artifact, which the
hypnogram does not mark (major): 78% of its Fpz-Cz power lies at 0.8 to 1.2 Hz,
against 21% in the night's other stage 2 epochs, while Pz-Oz and the EOG are not
larger than usual. It moves the mean isolated proportion of the 21 elderly
adults from 0.866 to 0.849. For SC4121 (subject 12, night 1) `SC-subjects.xls`
gives a lights-off time 8.80 h after the recording starts, but the hypnogram
scores 47 minutes of sleep running up to that time without a break and on after
it, so an analysis that starts at lights off loses them (minor). The paper says
the young adults of dataset 1 are publicly available but gives no repository;
the article it cites gives raw data of its studies 1 and 2 only, and these
subjects are from its experiment 3. The 23 young and 16 elderly recordings of
dataset 2 come from 22 and 10 people, and the paper's tests treat them as
independent; the main group difference stays with one recording per person. In
the paper, the log-normal values for the randomized data are the same, digit for
digit, as those of the observed data; the Results say that the randomized data
differ for trains of length 2 and 3, where Table S3 has lengths 3 and 4; and two
printed p-values do not fit their statistics (z = 4.10 with p = 0.035, and t(25)
= 3.96 with p = 0.008). On the complete elderly group the paper's SO power is
15.7 times the value found here in stage 2, 5.8 times in SWS and 22.3 times in
REM, which is unexplained. The questions put to the paper's authors are which
night was used for each Sleep-EDF subject, which channel for each recording of
datasets 1 and 2, which epochs were excluded as artifacts and by what rule,
where the night ends, whether SO times were randomized within each stage or over
all NREM sleep, how awakenings were counted and band power computed, and how the
beta and Dirichlet regressions were set up.

The author's points on the protocol: step 1.6 adopts the best supported reading
while the claims file accepts a match under any one, and one night was used for
all dataset 3 claims; the text supports either `data_missing` or
`dataset_missing` when one of a paper's several datasets is not public, and the
second was used; `papers/datasets/capurro-2026.yaml` lists only sleep-edfx, so
ds005555 and OSF b6afs were recorded as `inputs`; the locked environment has no
R, so the two regressions were rewritten in Python and checked on simulated data
only; the task mentions wfdb but the files are EDF, so a small reader was
written; OSF has no version of a project, so version 1 of each file was used and
its SHA-256 printed; and the severity scale does not clearly cover a possible
artifact that the data cannot confirm, which was rated major.

---

The paper's main findings on aging largely held up in the Sleep-EDF recordings: elderly adults had more isolated slow oscillations and shorter trains than young adults, and the difference remained at equal slow-oscillation density. The elderly share of isolated slow oscillations fell just short of the reported value (0.849 against 0.87), most likely because of one apparent artifact that the sleep scoring does not mark. The paper's second dataset gave a similar picture, though some results there depend on an EEG channel choice the paper does not list. The findings pooled over three datasets, including the comparison with randomized slow-oscillation times, could not be tested because the young adults of the first dataset are not public.

## End of run

12 turns, 1 minutes, $1.27 at API prices, result: success.
