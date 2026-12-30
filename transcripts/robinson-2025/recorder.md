# robinson-2025 · recorder · run 52676710883

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py robinson-2025; ls -la transcripts/robinson-2025 summaries | head -60; wc attempts/robinson-2025-01.yaml claims/robinson-2025.yaml
```

**Agent calls Bash**

```bash
cat claims/robinson-2025.yaml; grep -n -B5 -A40 'ds005087' targets/dandisets.json | head -120
```

**Agent calls Bash**

```bash
cat attempts/robinson-2025-01.yaml
```

```
<persisted-output>
Output too large (42.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04cc11eb-016b-4ba4-9fa6-6fc6c7f7db78/tool-results/bzvhk735e.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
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
cat transcripts/robinson-2025/author-report.md
```

```
# Reproduction attempt robinson-2025-01: author's report

I reproduced 45 of the 49 claims, 2 partially, and 2 not; none were blocked. The entry, attempt record, executed copy and handover are in place. Nothing is committed or pushed, and I have not verified my own work.

## 1. Outcome per claim

A = rests on an assumption (15 claims). S = changes with the random draw (16 claims).

| Claim | Outcome | Flags |
|---|---|---|
| fig2a-single-left-hemisphere | reproduced | A |
| fig2b-single-right-hemisphere | reproduced | S |
| table1-single-peak-times | reproduced | S |
| fig2-fig3-ipsilateral-above-chance | reproduced | |
| fig2c-single-right-stronger-contra | reproduced | |
| fig2c-single-right-stronger-ipsi | reproduced | A, S |
| figs6-nonface-objects-right-stronger | reproduced | |
| figs7s8-faces-words-right-numerically-stronger | partially reproduced | S |
| fig3a-dual-left-hemisphere | partially reproduced | S |
| fig3b-dual-right-hemisphere | reproduced | S |
[... 104 more lines not kept]
```

```
<persisted-output>
Output too large (70.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04cc11eb-016b-4ba4-9fa6-6fc6c7f7db78/tool-results/btjw58lyv.txt

Preview (first 2KB):
# Claims for Robinson, Grootswagers, Shatek, Behrmann & Carlson (2025), "Dynamics of visual object coding
# within and across the hemispheres: Objects in the periphery", Science Advances 11, eadq0889.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text with Methods, as served by PubMed Central (PMC11691691), and
# its supplement (PDF: Supplementary Text, Figs. S1 to S14, Table S1). The supplement is a PDF only, so
# claims that rest on it alone carry `inferred` and name the passage. The images of the main figures are
# not under paper/. Figures 2 to 6 and 8 were seen in the preprint PDF on the paper's OSF page (9us3y),
# which differs from the final paper in Figure 5D and has no Figure 8C, so the final 5D and 8C are known
# from their legends and the Results only.
#
# Code read: https://github.com/amandakrobinson/hemifield-eeg, commit
# bf4b5d6c71af2fc26306ce53baacc595896ba971 (2024-04-19), reached from the wiki of OSF 9us3y, which the data
# statement links. It holds the presentation script (runexperiment_hemiraptor.py), preprocessing, decoding,
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (117KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04cc11eb-016b-4ba4-9fa6-6fc6c7f7db78/tool-results/b1oqgzsp3.txt

Preview (first 2KB):
schema_version: 3
id: robinson-2025-01
datasets:
- archive: openneuro
  id: ds005087
  version: 1.0.1
  doi: 10.18112/openneuro.ds005087.v1.0.1
  relation: primary
paper: doi:10.1126/sciadv.adq0889
date: 2026-12-29
entry: robinson-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04cc11eb-016b-4ba4-9fa6-6fc6c7f7db78/tool-results/bzvhk735e.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/robinson-2025; wc transcripts/robinson-2025/*.md; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds005087' in json.dumps(x):
            if any(isinstance(v,str) and 'ds005087' in v for v in x.values()): print(json.dumps(x,indent=1))
            for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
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
   124   1301   8273 transcripts/robinson-2025/author-report.md
    29    449   2795 transcripts/robinson-2025/author-revise-1-report.md
  2086  16361 125955 transcripts/robinson-2025/author-revise-1.md
    26    391   2509 transcripts/robinson-2025/author-revise-2-report.md
  1335  11337  88256 transcripts/robinson-2025/author-revise-2.md
  3625  29782 230716 transcripts/robinson-2025/author.md
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 claims/robinson-2025.yaml
```

```
# Claims for Robinson, Grootswagers, Shatek, Behrmann & Carlson (2025), "Dynamics of visual object coding
# within and across the hemispheres: Objects in the periphery", Science Advances 11, eadq0889.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text with Methods, as served by PubMed Central (PMC11691691), and
# its supplement (PDF: Supplementary Text, Figs. S1 to S14, Table S1). The supplement is a PDF only, so
# claims that rest on it alone carry `inferred` and name the passage. The images of the main figures are
# not under paper/. Figures 2 to 6 and 8 were seen in the preprint PDF on the paper's OSF page (9us3y),
# which differs from the final paper in Figure 5D and has no Figure 8C, so the final 5D and 8C are known
# from their legends and the Results only.
#
# Code read: https://github.com/amandakrobinson/hemifield-eeg, commit
# bf4b5d6c71af2fc26306ce53baacc595896ba971 (2024-04-19), reached from the wiki of OSF 9us3y, which the data
# statement links. It holds the presentation script (runexperiment_hemiraptor.py), preprocessing, decoding,
# split-half decoding, statistics, RSA and plotting code in MATLAB, the behavioral triplet data and derived
# results. The files under results/ come from the dataset and were NOT opened. The code predates the
# published revision. It has nothing for the delay analysis of the final Figure 5D, for the commonality
# analysis of Figure 8C, for the larger and frontal clusters of Figures S3 to S5, or for the comparison of
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 attempts/robinson-2025-01.yaml | tail -c +1800
```

```
simple random draw is assumed, as "randomly selected" reads; an even draw, shown as a variant, gives
    a partial result.
  - Decoding starts from the authors' preprocessed continuous files in the dataset (derivatives/eeglab),
    as run_preprocessing.m does when they exist, with the CSD weights of the deposited montage (derivatives/CSD_montage.mat).
    The notebook compares three stretches of 40 s of each file with the raw recording, the interpolated
    channels with the 5 SD kurtosis rule, and the CSD epochs with the authors' own file (derivatives/cosmomvpa)
    at four channels and two times.
  - The 48 of 96 repeats of each word are drawn at random over all sequences, once per participant, condition
    and hemifield (Methods, Stimuli and design, "only 48 repeats for the word stimuli were analyzed, randomly
    selected"). All claims on the full decoding share the draw, whose seed is that of fig2a-single-left-hemisphere.
- claim: fig2b-single-right-hemisphere
  outcome: reproduced
  notebook: reproduce_robinson_2025.ipynb
  output: claim:fig2b-single-right-hemisphere
  measured:
  - 55.11
  - 52.55
  - 78
  - 104
  seed_sensitive: true
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 58500 attempts/robinson-2025-01.yaml | tail -c +29500
```

```
age (derivatives/CSD_montage.mat).
    The notebook compares three stretches of 40 s of each file with the raw recording, the interpolated
    channels with the 5 SD kurtosis rule, and the CSD epochs with the authors' own file (derivatives/cosmomvpa)
    at four channels and two times.
  - The 48 of 96 repeats of each word are drawn at random over all sequences, once per participant, condition
    and hemifield (Methods, Stimuli and design, "only 48 repeats for the word stimuli were analyzed, randomly
    selected"). All claims on the full decoding share the draw, whose seed is that of fig2a-single-left-hemisphere.
- claim: fig5b-shared-representations
  outcome: reproduced
  notebook: reproduce_robinson_2025.ipynb
  output: claim:fig5b-shared-representations
  notes: For single stimuli about 12,370 pairs of times have a positive mean correlation with BF > 3.
    Their share is 9.4% where both times are in 100 to 300 ms and 1.11% elsewhere. With the code's halves
    it is 6.0 and 0.56%. Dual stimuli give 4.5 against 0.55%. The share is higher inside the window in
    every draw under both readings (single, 0.5 to 40.6% inside, 0.02 to 6.12% outside), though its size
    varies widely with the draw. The largest mean correlation is 0.045.
  deviations:
  - Decoding starts from the authors' preprocessed continuous files in the dataset (derivatives/eeglab),
    as run_preprocessing.m does when they exist, with the CSD weights of the deposited montage (derivatives/CSD_montage.mat).
    The notebook compares three stretches of 40 s of each file with the raw recording, the interpolated
[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 88000 attempts/robinson-2025-01.yaml | tail -c +58500
```

```
k compares three stretches of 40 s of each file with the raw recording, the interpolated
    channels with the 5 SD kurtosis rule, and the CSD epochs with the authors' own file (derivatives/cosmomvpa)
    at four channels and two times.
  - Split halves use a draw of 48 word repeats with the seed of fig5b-shared-representations (plus 1 for
    the second reading of the halves), shared by all claims on split halves.
  - The triplet data come from the paper's GitHub repository, as OSF 9us3y holds the stimuli and the preprint
    only (claims file, header).
- claim: figs13-image-above-concept-each-hemisphere
  outcome: reproduced
  notebook: reproduce_robinson_2025.ipynb
  output: claim:figs13-image-above-concept-each-hemisphere
  notes: For contralateral stimuli the image minus concept difference is sustained over the left (25 ms
    from 110 ms) and the right cluster (51 ms from 93 ms), with peaks of 0.050 and 0.095, and the ipsilateral
    gap is smaller in both (0.027 and 0.024). All draws and both readings of the halves agree (left, longest
    run 10 to 32 ms with the adopted halves).
  deviations:
  - Decoding starts from the authors' preprocessed continuous files in the dataset (derivatives/eeglab),
    as run_preprocessing.m does when they exist, with the CSD weights of the deposited montage (derivatives/CSD_montage.mat).
    The notebook compares three stretches of 40 s of each file with the raw recording, the interpolated
    channels with the 5 SD kurtosis rule, and the CSD epochs with the authors' own file (derivatives/cosmomvpa)
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88000 attempts/robinson-2025-01.yaml
```

```
<persisted-output>
Output too large (31KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04cc11eb-016b-4ba4-9fa6-6fc6c7f7db78/tool-results/bbqs9bo3k.txt

Preview (first 2KB):
roblem 2).
  - claim: fig4-interference-more-robust-ipsi
    agrees: true
    outcome: reproduced
    reason: 'Cell 53: ipsilateral is larger on all three readings in all draws. The largest BF at draw
      0 is contralateral.'
    response: No change.
  - claim: figs9-interference-each-hemisphere
    agrees: true
    outcome: reproduced
    reason: 'Cell 55: four of four sustained in all draws. Two runs are exactly 10 points at draw 0.'
    response: No change.
  - claim: fig5b-shared-representations
    agrees: true
    outcome: reproduced
    reason: 'Cell 59: 9.4% of pairs inside the window against 1.1% elsewhere. Halves b agree.'
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04cc11eb-016b-4ba4-9fa6-6fc6c7f7db78/tool-results/bbqs9bo3k.txt"
}
```

```
1	roblem 2).
2	  - claim: fig4-interference-more-robust-ipsi
3	    agrees: true
4	    outcome: reproduced
5	    reason: 'Cell 53: ipsilateral is larger on all three readings in all draws. The largest BF at draw
6	      0 is contralateral.'
7	    response: No change.
8	  - claim: figs9-interference-each-hemisphere
9	    agrees: true
10	    outcome: reproduced
11	    reason: 'Cell 55: four of four sustained in all draws. Two runs are exactly 10 points at draw 0.'
12	    response: No change.
13	  - claim: fig5b-shared-representations
14	    agrees: true
15	    outcome: reproduced
16	    reason: 'Cell 59: 9.4% of pairs inside the window against 1.1% elsewhere. Halves b agree.'
17	    response: No change.
18	  - claim: fig5b-single-more-reliable-than-dual
19	    agrees: true
20	    outcome: reproduced
[... 544 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/robinson-2025; cat author-revise-1-report.md author-revise-2-report.md claims-check-report.md claims-report.md
```

```
Round 1 is answered and no outcome changed: 45 claims are reproduced, 2 partially reproduced, 2 not reproduced and none blocked. The clean run passed in 43.5 minutes. The entry check gives 0 errors, and every earlier claim number came out the same.

## Outcomes
The verifier agreed on 41 of 49 claims. It would give `partially_reproduced` for the other 8, where two readings of the method disagree. I kept all 8 and recorded each disagreement with my reason.

| Claims | Why I kept the outcome |
|---|---|
| `fig5c-contra-times-earlier`, `fig5d-single-delay-asymmetry`, `figs10-objects-only-asymmetry`, `fig8b-ipsi-concept-more-reliable` | The Methods' split halves decide for all claims alike. The Methods say sixfold; the code's halves give 7 to 11 folds with single stimuli. |
| `fig8c-concept-unique-contra-only`, `fig8c-common-share-larger-ipsi` | The regression uses the group mean RDM, which the claims file supports. |
| `fig5b-highest-correlations-contra-earlier` | The top 1% is the paper's own definition, in Figure S11. |
| `figs13-image-task-right-advantage` | Contralateral stimuli are assumed; the record says this support is modest. |

The split-halves rule was set after both sets of results had been seen, and the notebook says so.

## Added or corrected
- **Word repeats:** keeping all 96 brings every Table 1 onset within 1 ms of the paper, closer than any draw of 48. The text now says this suggests, but does not prove, that the published figures kept all 96.
- **Random draws:** the summary lists all 16 outcomes that change with the draw. For four of them, most other draws give a different outcome from the recorded one.
- **Seeds:** the header now says which claim's seed each draw uses.
- **Noise in the common variance:** with it subtracted, the ipsilateral share is larger under every reading at draw 0, though only by 1 to 3 points per participant.
- **Data checks, all 20 participants:** channel order matches the CSD montage, CSD epochs match the authors' file, and th
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/robinson-2025/verifier-1-report.md
```

```
Exit code 1
cat: transcripts/robinson-2025/verifier-1-report.md: No such file or directory
```

**Agent calls Bash**

```bash
cat transcripts/robinson-2025/verifier-2-report.md
```

```
Exit code 1
cat: transcripts/robinson-2025/verifier-2-report.md: No such file or directory
```

**Agent calls Bash**

```bash
grep -n -i 'data: \|with_inputs\|with_labels\|kind:' claims/robinson-2025.yaml | head -30; cat summaries/README.md summaries/abramson-2023-01.md summaries/aksenov-2026-01.md summaries/adams-2017-01.md; grep -n 'robinson\|ds005087' -r targets/*.json questions 2>/dev/null | cut -c1-400; sed -n '1,60p' tools/readme_row.py
```

```
Exit code 2
grep: claims/robinson-2025.yaml: No such file or directory
cat: summaries/README.md: No such file or directory
cat: summaries/abramson-2023-01.md: No such file or directory
cat: summaries/aksenov-2026-01.md: No such file or directory
cat: summaries/adams-2017-01.md: No such file or directory
sed: can't read tools/readme_row.py: No such file or directory
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
s=json.dumps(d)
import re
i=s.find('ds005087'); print(s[max(0,i-1500):i+1500])
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'targets/dandisets.json'
```

**Agent calls Bash**

```bash
tail -c +29000 claims/robinson-2025.yaml | grep -E '^- id|statement:|source:|^    [A-Z(a-z].*' | grep -v 'criterion' | head -c 28000
```

```
tail: cannot open 'claims/robinson-2025.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
cd  pwd; cat transcripts/robinson-2025/verifier-1-report.md
```

```
## A. Outcomes

I count 49 claims in the claims file: 39 reproduced, 10 partially reproduced, 0 not reproduced and 0 blocked. "Draw 0" is the draw the notebook says decides. "Halves a/b" are the two split-half readings in M6. Where readings of equal standing disagree at draw 0, I give "partially_reproduced" unless I say otherwise.

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-single-left-hemisphere | reproduced | Cell 16: 53.48% at 78 ms against 51.81% at 99 ms, all within limits. All 5 draws agree. |
| fig2b-single-right-hemisphere | reproduced | Cell 18: 55.11% at 78 ms against 52.55% at 104 ms. The 104 ms onset sits exactly on the limit; draw 3 is partial. |
| table1-single-peak-times | reproduced | Cell 20: 212 against 244 ms, and 154 against 249 ms, all within limits. Draw 1 is partial. |
| fig2-fig3-ipsilateral-above-chance | reproduced | Cell 22: all four combinations have sustained BF>10 in every draw. |
| fig2c-single-right-stronger-contra | reproduced | Cell 24: runs of 22 and 29 ms. Both rules hold in all draws. |
| fig2c-single-right-stronger-ipsi | reproduced (fragile) | Cell 26: rule a fails. Rule b, which the criterion adopts, passes with 31 points at BF>3. Draw 2 has none. |
| figs6-nonface-objects-right-stronger | reproduced | Cell 28: peaks 53.98 against 52.65%, and 51.99 against 51.43%. |
| figs7s8-faces-words-right-numerically-stronger | partially_reproduced | Cell 30: no sustained difference, but contralateral words peak lower on the right at draw 0 (51.39 against 51.56%). Three of 5 draws reproduce. |
| fig3a-dual-left-hemisphere | partially_reproduced | Cell 33: both orders hold. The ipsilateral onset (117 ms) and peak (51.03%) are outside limits. It is reproduced with all 96 word repeats (see B1). |
| fig3b-dual-right-hemisphere | reproduced | Cell 35: 54.62% at 77 ms against 51.26% at 87 ms. Draw 2 is partial. |
| table1-dual-peak-times | reproduced (fragile) | Cell 37: 115/251 and 209/257 ms, with all four orders and limits met. Draws
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/robinson-2025/verifier-2-report.md; cat summaries/README.md summaries/abramson-2023-01.md summaries/aksenov-2026-01.md summaries/adams-2017-01.md
```

```
# Verifier report, round 2: robinson-2025-01

Cell numbers are zero-based indices in the current notebook. The claims file and the record both hold 49 claims, in the same order. The record gives 45 reproduced, 2 partially reproduced, 2 not reproduced, 15 `assumed` and 16 `seed_sensitive`. The README and the Summary (cell 179) match those counts, and their tables are identical.

## 1. Outcomes and assumptions

**I agree with all 49 outcomes.** For the 41 I agreed with in round 1, the printed outcomes still support them. The 8 I disputed are acceptable now that the adopted reading is stated:

| Claim | Recorded | Agree | Assumption |
|---|---|---|---|
| `fig5b-highest-correlations-contra-earlier` | reproduced | yes | Top 1%. Stated and reasonable: it is the Figure S11 definition, and the legend uses the plural. |
| `fig5c-contra-times-earlier` | reproduced | yes | Odd/even halves. Both readings hold at draw 0 (cell 88). |
| `fig5d-single-delay-asymmetry` | not reproduced | yes, given the rule | Same halves. No delay has BF>10 in any draw (cell 92). |
| `figs10-objects-only-asymmetry` | not reproduced | yes, given the rule | Same halves (cell 98). |
| `fig8b-ipsi-concept-more-reliable` | reproduced | yes, very weak | Same halves. Holds in 3 of 5 draws at BF>3 and 4 of 5 at BF>10 (cell 143). |
| `figs13-image-task-right-advantage` | reproduced | yes | Contralateral stimuli. Reasonable, but its support is misdescribed (section 2, item 5). |
| `fig8c-concept-unique-contra-only` | reproduced | yes, weak | Group mean RDM. With labels permuted there are 6 points, the first at 42 ms, before the 78 ms contralateral onset. With cells permuted there are 63 (cell 157). |
| `fig8c-common-share-larger-ipsi` | reproduced | yes | Group mean RDM. 0.308 against 0.172, and the order holds in all draws (cell 163). |

**The halves rule.** It is reasonable. The Methods say "odd or even sequences (i.e., using sixfold cross-validation...)", and cell 76 shows six folds only under reading (a) 
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,yaml
s=json.dumps(json.load(open('targets/dandisets.json')))
i=s.find('ds005087'); print(i, s[max(0,i-700):i+1200] if i>=0 else 'none')
c=yaml.safe_load(open('claims/robinson-2025.yaml'))
print([k for k in c])
for x in c['claims']:
    print(x['id'],'|',x.get('data'),x.get('kind'),'|',x['source'][:110],'|',x['statement'])
E
sed -n '1,70p' tools/readme_row.py; git status --short; ls questions | grep robin; cat claims/robinson-2025.yaml | tail -45
```

```
-1 none
['schema_version', 'paper', 'claims', 'checks']
fig2a-single-left-hemisphere | None None | Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2; Figure 2A; Ta | With single peripheral stimuli, decoding over the left hemisphere is higher and starts earlier for contralateral (right visual field, RVF) than for ipsilateral (left visual field, LVF) stimuli.
fig2b-single-right-hemisphere | None None | Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2; Figure 2B; Ta | With single peripheral stimuli, decoding over the right hemisphere is higher and starts earlier for contralateral (LVF) than for ipsilateral (RVF) stimuli.
table1-single-peak-times | None None | Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2; Table 1, sing | With single peripheral stimuli, decoding of each hemifield's stimuli peaks earlier in the contralateral than in the ipsilateral hemisphere.
fig2-fig3-ipsilateral-above-chance | None None | Discussion, paragraph 2; Figures 2 and 3, A and B | Each hemisphere also holds information about ipsilateral stimuli, decoded above chance both when a stimulus is shown alone and when two are shown at once.
fig2c-single-right-stronger-contra | None None | Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2; Figure 2C | With single peripheral stimuli, contralateral stimuli are decoded better over the right hemisphere than over the left.
fig2c-single-right-stronger-ipsi | None None | Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2; Figure 2C | With single peripheral stimuli, ipsilateral stimuli are decoded better over the right hemisphere than over the left.
figs6-nonface-objects-right-stronger | None None | Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2; Supplementary | The right hemispher
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls targets; grep -rlis 'ds005087\|adq0889' targets docs README.md questions | head; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d)); 
x=d if isinstance(d,list) else list(d.items())
print(str(x[0])[:900])
s=json.dumps(d); print(s.count('openneuro'), s.lower().count('robinson'))
E
grep -c 'seed_sensitive: true' attempts/robinson-2025-01.yaml; grep -c 'assumed: true' attempts/robinson-2025-01.yaml; grep -l 'elsewhere' docs/pilot-notes/*.md | head; grep -ho 'CatalystNeuro[^.]*\.' docs/pilot-notes/a*.md | head -5; grep -n -i 'abstract' -A12 transcripts/robinson-2025/claims.md | head -60
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/openneuro.json
<class 'dict'> 5
('schema_version', 1)
1 0
[... 29 more lines not kept]
```

**Agent**

`targets/dandisets.json` has no entry for this dataset, because it is an OpenNeuro one. It is listed in `targets/openneuro.json`, so I'm checking its `catalystneuro` field there.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def w(x,p=''):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'ds005087' in v for v in x.values()): print(p,json.dumps(x,indent=1)[:3000])
        for k,v in x.items():
            if k=='ds005087': print(p,k,json.dumps(v,indent=1)[:3000])
            w(v,p+'/'+str(k))
    elif isinstance(x,list):
        for v in x: w(v,p)
w(d)
E
grep -c catalystneuro targets/openneuro.json; for f in alonso-2020-01 amjad-2025-01 banjac-2025-01; do echo "== $f"; head -c 2500 docs/pilot-notes/$f.md; echo; cat summaries/$f.md; done
grep -n '^ran\|minutes\|error\|fail' transcripts/robinson-2025/*-report.md | cut -c1-220 | head -20
```

```
/targets {
 "id": "ds005087",
 "name": "rapid-hemifield-object-eeg",
 "url": "https://openneuro.org/datasets/ds005087/versions/1.0.1",
 "doi": "10.18112/openneuro.ds005087.v1.0.1",
 "published_version": "1.0.1",
 "git_commit": "e8a881394310a9c3005c344257980cf3ec1a7480",
 "versions": 2,
 "latest": true,
 "published": "2025-01-23",
 "license": "CC0",
 "bids_version": "1.9.1",
 "modalities": [
  "eeg"
 ],
 "subjects": 20,
 "sessions": [],
 "tasks": [
  "rsvp"
 ],
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
t=[x for x in d['targets'] if x['id']=='ds005087'][0]
print(json.dumps({k:v for k,v in t.items() if k not in('files','layout')},indent=1)[-2500:]); print('CN:',repr(t.get('catalystneuro','ABSENT')))
E
git log --oneline -3; for f in $(ls -t summaries | head -0); do :; done; wc -w $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5)
```

```
{
 "id": "ds005087",
 "name": "rapid-hemifield-object-eeg",
 "url": "https://openneuro.org/datasets/ds005087/versions/1.0.1",
 "doi": "10.18112/openneuro.ds005087.v1.0.1",
 "published_version": "1.0.1",
 "git_commit": "e8a881394310a9c3005c344257980cf3ec1a7480",
 "versions": 2,
 "latest": true,
 "published": "2025-01-23",
 "license": "CC0",
 "bids_version": "1.9.1",
 "modalities": [
  "eeg"
 ],
 "subjects": 20,
 "sessions": [],
 "tasks": [
  "rsvp"
 ],
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/n.txt <<'E'
Thirty claims reproduced on the dataset, two partially and two not reproduced, and none blocked; the 11 claims that also use the paper's behavioral judgments (`with_inputs`) are counted apart and all reproduced, as did the four on those judgments alone (`data: elsewhere`). The judgments come from the paper's GitHub repository (commit bf4b5d6), as the OSF page the paper names holds only the stimuli and the preprint. Fifteen outcomes rest on an assumption, among them that the Methods' split halves come before the code's, that the 48 word repeats are a simple random draw and that the commonality regression uses the group mean dissimilarity matrix (RDM). Thirteen are marked seed sensitive. The first verification round agreed with 41 of the 49 outcomes and gave the other eight, where two readings of the method disagree, as partially reproduced; the author kept all eight and stated the rule behind each. The second round agreed with all 49, and nothing was proposed after it, so there was no third round. It pins version 1.0.1. The paper, Robinson, Grootswagers, Shatek, Behrmann and Carlson, "Dynamics of visual object coding within and across the hemispheres: Objects in the periphery" (Science Advances 11, eadq0889), records EEG from 20 adults who see images and words at 5 Hz in one or both visual fields, and reports that decoding is stronger and earlier over the contralateral hemisphere, stronger over the right hemisphere and weaker when a second stimulus is shown, that the contralateral hemisphere leads the ipsilateral one by 14 to 38 ms with single stimuli, that the ipsilateral hemisphere holds no unique information, and that both hemispheres reflect behavior. The claims were written from the version of record, its supplement and the linked code; the images of the final Figures 5D and 8C were not available, so those claims rest on the legends and the Results. Every claim could be tested. With single stimuli the contralateral peaks are 53.48% (left) and 55.11% (right) against 53.39 and 54.98% in the paper, with onsets of 78 ms in both hemispheres. The advantage of the right hemisphere is sustained for contralateral stimuli, and for ipsilateral ones it passes only the pointwise rule, with no effect in one of five draws. `fig3a-dual-left-hemisphere` is partial because the ipsilateral peak of 51.03% is 0.01 above its limit and the onset is 117 ms against a limit of 108.9, and `figs7s8-faces-words-right-numerically-stronger` because words peak at 51.39% on the right and 51.56% on the left, though three of five draws reproduce it. `fig5d-single-delay-asymmetry` and `figs10-objects-only-asymmetry` are not reproduced, and both rest on how the sequences are halved: with odd and even sequence numbers, as the Methods say, no delay has a Bayes factor (BF) above 3, while with the code's halves delays of 22 to 34 ms have BF > 10, and with its 96 word repeats as well delays of 13 to 15 and 17 to 39 ms do. The rule for the halves was set after both sets of results had been seen; it turns two claims against the paper and four in its favor. Three claims, `fig4-interference-after-150ms`, `table1-dual-peak-times` and `table1-onsets-contra-before-ipsi`, reproduce in the deciding draw and are partial in most of the others. Two more are weak: the concept task's stronger support in the ipsilateral hemisphere changes order between draws, and its unique contralateral variance rests on 6 time points with labels permuted, or 63 with cells permuted. Round 1 found that keeping all 96 word repeats tracks Table 1 more closely than the draws of 48, that no rule was stated for disagreeing halves, that the header was wrong about which claim's seed is used and that noise lowers the common share of variance per participant; in reply the rule was stated, the noise was subtracted in a variant and the data checks were extended to all 20 participants. Round 2 found seven wrong or overstated sentences and a list of draw-dependent outcomes that followed no single rule, which was cut from 16 to 13; numbers it took for stale differ by at most 7 between machines and are now rounded. The author asked a reader no questions. The notebook ran in 2693 s and 2699 s at first, 43.5 minutes after round 1 and 33 minutes at the end, though the copy read in round 2 took 69 minutes, over the 60-minute target. No step failed; during development the author saved files to the temporary directory against the instruction, among them the authors' code archive (1.07 GB), whose derived results were not opened and which was deleted.

The findings on the data are all minor. In the events.tsv files of all 20 participants `istarget` is blank on every trial with a target (203 to 224 trials each), where the sidecar says it gives the side; the events.csv files beside them, which .bidsignore hides from BIDS tools, have the values. The duration column is 100, in milliseconds, where BIDS defines it in seconds. The names of 12 of the 24 word codes end in _it, for italic, but the paper reports that the italics were not applied, so codes 24 and 25, 26 and 27 and so on are the same stimulus, which neither the README nor the sidecar says; the sidecar also describes condition only as "1, 2 or 3" and does not say that in the single peripheral condition each sequencenumber covers two sequences with the sides mirrored. The rest of the data is consistent: the preprocessed files match the raw recordings in three stretches of 40 s on every channel that was not interpolated, the 5 SD kurtosis rule gives exactly the interpolated channels, and the current source density epochs match the authors' own at four channels and two times. The paper and its code differ in two places that matter. The Methods analyze 48 of the 96 repeats of each word, drawn at random, while the code keeps all 96; with all 96 the eight onsets of Table 1 are recovered within 1 ms and the eight peak accuracies within 0.12 points, where draws of 48 miss an onset by up to 9 to 59 ms, which suggests, and does not prove, that the published figures come from the code. The Methods' halves are odd or even sequences with sixfold cross-validation, while the code takes alternate sequences in order of presentation, which with single stimuli gives 7 to 11 folds and puts 2 to 10 of the 12 sequence numbers in both halves. The commonality analysis of Figure 8C is in neither the Methods nor the code; with regression per participant the concept task has unique variance in the ipsilateral hemisphere too, and the common share is larger there in three of five draws. The code's Bayes factor for the image minus concept difference of Figure 8B is computed on the undifferenced correlations, so it does not test the difference, which supports the text when tested. Two of the 21 concept-task files stop after 2 and 3 trials, the Results count 18 nonface objects where the supplement has 20, and the supplement calls its larger clusters 12 electrodes and lists 13. The questions put to the paper's authors are whether 48 or 96 word repeats gave the published figures and how any draw was made, how the halves of Figure 5 were formed, which regression unit, permutation and RDMs the commonality analysis used, which Bayes factor rule backs the statements that one time course is above another, and what counts as the highest correlations in Figure 5B and whether the right hemisphere advantage in the Discussion concerns contralateral stimuli.

The author's points on the protocol: seeds are defined per claim though many claims share one costly decoding, and the seed of the first claim using each family of draws was taken; it is unclear whether `seed_sensitive` covers only the adopted reading or all of them; there is no rule for adopting a reading after results are seen, or for a code variant that recovers the published result when the Methods do not; the order of Methods before code is written for readers' claims and reaches the author only by reference; nothing says whether to start from the raw data or the authors' derivatives, and the derivatives were used and checked against the raw data; `measured` cannot express that no such value exists, which Figure 5D needs; the README is part of the run hash, so a wording fix forces a full 45 minute rerun; `entry.py lock` adds `python` to `entry.yaml`, and regenerating that file drops the line without warning; a claim of absence counts as reproduced even when the effect it is contrasted with is also absent, as with dual stimuli in Figure 5D; and a tolerance of 0.09 points makes the ipsilateral peak of Figure 3A miss by 0.01 points, which was applied as written.
E
{ echo "# robinson-2025, Robinson et al. 2025"; echo; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/robinson-2025-01.md
cat > summaries/robinson-2025-01.md <<'E'
Most of the paper's main findings held up in this data. EEG decoding of objects and words in the periphery was stronger and earlier over the contralateral hemisphere, stronger over the right hemisphere, and weaker when a second stimulus appeared in the other visual field. The ipsilateral hemisphere held no reliable information beyond what it shared with the contralateral one, and both hemispheres reflected behavioral similarity judgments. The contralateral hemisphere's lead of 14 to 38 ms over the ipsilateral one did not reproduce with the split halves the Methods describe, though the procedure in the authors' code came close to it. Some timing results, such as how late the second stimulus interferes, depend on which word trials are randomly drawn.
E
wc -w docs/pilot-notes/robinson-2025-01.md summaries/robinson-2025-01.md
grep -nP '\x{2014}|\brather\b|\*\*' docs/pilot-notes/robinson-2025-01.md summaries/robinson-2025-01.md
awk 'length>80' docs/pilot-notes/robinson-2025-01.md; git status --short docs summaries
cat docs/pilot-notes/robinson-2025-01.md
```

```
1473 docs/pilot-notes/robinson-2025-01.md
 120 summaries/robinson-2025-01.md
1593 total
?? docs/pilot-notes/robinson-2025-01.md
?? summaries/robinson-2025-01.md
# robinson-2025, Robinson et al. 2025

Thirty claims reproduced on the dataset, two partially and two not reproduced,
and none blocked; the 11 claims that also use the paper's behavioral judgments
(`with_inputs`) are counted apart and all reproduced, as did the four on those
judgments alone (`data: elsewhere`). The judgments come from the paper's
GitHub repository (commit bf4b5d6), as the OSF page the paper names holds only
the stimuli and the preprint. Fifteen outcomes rest on an assumption, among
them that the Methods' split halves come before the code's, that the 48 word
repeats are a simple random draw and that the commonality regression uses the
group mean dissimilarity matrix (RDM). Thirteen are marked seed sensitive. The
first verification round agreed with 41 of the 49 outcomes and gave the other
eight, where two readings of the method disagree, as partially reproduced; the
author kept all eight and stated the rule behind each. The second round agreed
with all 49, and nothing was proposed after it, so there was no third round.
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import os,subprocess
p=os.environ['TMPDIR']+'/n.txt'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("are counted apart and all reproduced, as did the four on those judgments alone (`data: elsewhere`)","and the four on those judgments alone (`data: elsewhere`) are counted apart, and all 15 reproduced")
r("no delay has a Bayes factor (BF) above 3, while with the code's halves delays of 22 to 34 ms have BF > 10, and with its 96 word repeats as well delays of 13 to 15 and 17 to 39 ms do.","no delay has a Bayes factor (BF) above 3, while with the code's halves the second would reproduce and the first has BF > 10 at 22 to 34 ms, or at 13 to 15 and 17 to 39 ms when all 96 word repeats are kept as in the code.")
r("No step failed; during development the author","During development the author")
r(", among them the authors' code archive (1.07 GB), whose derived results were not opened and which was deleted"," and later deleted them; one was the authors' code archive, whose derived results were not opened")
r(" The rest of the data is consistent: the preprocessed files match the raw recordings in three stretches of 40 s on every channel that was not interpolated, the 5 SD kurtosis rule gives exactly the interpolated channels, and the current source density epochs match the authors' own at four channels and two times."," The data are otherwise consistent, and the preprocessed files match the raw recordings in the three stretches of 40 s compared, on every channel that was not interpolated.")
r("; numbers it took for stale differ by at most 7 between machines and are now rounded","")if 0 else None
open(p,'w').write(s)
b=subprocess.run(['fold','-s','-w','79',p],capture_output=True,text=True).stdout
open('docs/pilot-notes/robinson-2025-01.md','w').write("# robinson-2025, Robinson et al. 2025\n\n"+"\n".join(l.rstrip() for l in b.splitlines())+"\n")
q='summaries/robinson-2025-01.md'; t=open(q).read()
a="Some timing results, such as how late the second stimulus interferes, depend on which word trials are randomly drawn."
assert a in t
open(q,'w').write(t.replace(a,"Some timing results, such as when the second stimulus starts to interfere, depend on the random draw of word trials.").replace("The ipsilateral hemisphere held no reliable information beyond what it shared with the contralateral one, and both hemispheres","The ipsilateral hemisphere held no reliable information of its own, and both hemispheres"))
E
grep -n 'deleted\|1.07' -B2 -A2 transcripts/robinson-2025/author-report.md
wc -w docs/pilot-notes/robinson-2025-01.md summaries/robinson-2025-01.md; cat summaries/robinson-2025-01.md; sed -n '1,72p' docs/pilot-notes/robinson-2025-01.md; git status --short docs summaries attempts claims entries
```

```
118-- **Runs:** `entry.py all` passed twice from a clean environment, in 2693 s and 2699 s. The second followed a README correction and an overlapping axis label, and its tagged outputs match the first. `entry.py check` gives 0 errors.
119-- **Departure from your instructions:** during development I saved files to the temporary directory although you asked for no downloads to disk.
120:  - These were one participant's continuous array, a decoding cache and the authors' code archive (1.07 GB, since deleted).
121-  - The archive contained their derived results, which I did not open.
122-  - The notebook itself streams data into memory only.
1451 docs/pilot-notes/robinson-2025-01.md
 116 summaries/robinson-2025-01.md
1567 total
Most of the paper's main findings held up in this data. EEG decoding of objects and words in the periphery was stronger and earlier over the contralateral hemisphere, stronger over the right hemisphere, and weaker when a second stimulus appeared in the other visual field. The ipsilateral hemisphere held no reliable information of its own, and both hemispheres reflected behavioral similarity judgments. The contralateral hemisphere's lead of 14 to 38 ms over the ipsilateral one did not reproduce with the split halves the Methods describe, though the procedure in the authors' code came close to it. Some timing results, such as when the second stimulus starts to interfere, depend on the random draw of word trials.
# robinson-2025, Robinson et al. 2025

Thirty claims reproduced on the dataset, two partially and two not reproduced,
and none blocked; the 11 claims that also use the paper's behavioral judgments
(`with_inputs`) and the four on those judgments alone (`data: elsewhere`) are
counted apart, and all 15 reproduced. The judgments come from the paper's
GitHub repository (commit bf4b5d6), as the OSF page the paper names holds only
the stimuli and the preprint. Fifteen outcomes rest on an assumption, among
them that the Methods' split halves come 
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
p='docs/pilot-notes/robinson-2025-01.md'; s=open(p).read()
a="""temporary directory against the instruction and later deleted them; one was
the authors' code archive, whose derived results were not opened."""
assert a in s
open(p,'w').write(s.replace(a,"""temporary directory against the instruction, among them the authors' code
archive, since deleted, whose derived results were not opened."""))
q='summaries/robinson-2025-01.md'; t=open(q).read()
assert "information of its own" in t
open(q,'w').write(t.replace("information of its own","information beyond the contralateral one's"))
E
wc -w summaries/robinson-2025-01.md; grep -nP '\x{2014}|\brather\b|\*\*' docs/pilot-notes/robinson-2025-01.md summaries/robinson-2025-01.md; cat docs/pilot-notes/robinson-2025-01.md summaries/robinson-2025-01.md | tail -75
```

```
117 summaries/robinson-2025-01.md
claims against the paper and four in its favor. Three claims,
`fig4-interference-after-150ms`, `table1-dual-peak-times` and
`table1-onsets-contra-before-ipsi`, reproduce in the deciding draw and are
partial in most of the others. Two more are weak: the concept task's stronger
support in the ipsilateral hemisphere changes order between draws, and its
unique contralateral variance rests on 6 time points with labels permuted, or
63 with cells permuted. Round 1 found that keeping all 96 word repeats tracks
Table 1 more closely than the draws of 48, that no rule was stated for
disagreeing halves, that the header was wrong about which claim's seed is used
and that noise lowers the common share of variance per participant; in reply
the rule was stated, the noise was subtracted in a variant and the data checks
were extended to all 20 participants. Round 2 found seven wrong or overstated
sentences and a list of draw-dependent outcomes that followed no single rule,
which was cut from 16 to 13; numbers it took for stale differ by at most 7
between machines and are now rounded. The author asked a reader no questions.
The notebook ran in 2693 s and 2699 s at first, 43.5 minutes after round 1 and
33 minutes at the end, though the copy read in round 2 took 69 minutes, over
the 60-minute target. During development the author saved files to the
temporary directory against the instruction, among them the authors' code
[... 56 more lines not kept]
```

**Agent**

# robinson-2025, Robinson et al. 2025

Thirty claims reproduced on the dataset, two partially and two not reproduced, and none blocked; the 11 claims that also use the paper's behavioral judgments (`with_inputs`) and the four on those judgments alone (`data: elsewhere`) are counted apart, and all 15 reproduced. The judgments come from the paper's GitHub repository (commit bf4b5d6), as the OSF page the paper names holds only the stimuli and the preprint. Fifteen outcomes rest on an assumption, among them that the Methods' split halves come before the code's, that the 48 word repeats are a simple random draw and that the commonality regression uses the group mean dissimilarity matrix (RDM). Thirteen are marked seed sensitive. The first verification round agreed with 41 of the 49 outcomes and gave the other eight, where two readings of the method disagree, as partially reproduced; the author kept all eight and stated the rule behind each. The second round agreed with all 49, and nothing was proposed after it, so there was no third round. It pins version 1.0.1. The paper, Robinson, Grootswagers, Shatek, Behrmann and Carlson, "Dynamics of visual object coding within and across the hemispheres: Objects in the periphery" (Science Advances 11, eadq0889), records EEG from 20 adults who see images and words at 5 Hz in one or both visual fields, and reports that decoding is stronger and earlier over the contralateral hemisphere, stronger over the right hemisphere and weaker when a second stimulus is shown, that the contralateral hemisphere leads the ipsilateral one by 14 to 38 ms with single stimuli, that the ipsilateral hemisphere holds no unique information, and that both hemispheres reflect behavior. The claims were written from the version of record, its supplement and the linked code; the images of the final Figures 5D and 8C were not available, so those claims rest on the legends and the Results. Every claim could be tested. With single stimuli the contralateral peaks are 53.48% (left) and 55.11% (right) against 53.39 and 54.98% in the paper, with onsets of 78 ms in both hemispheres. The advantage of the right hemisphere is sustained for contralateral stimuli, and for ipsilateral ones it passes only the pointwise rule, with no effect in one of five draws. `fig3a-dual-left-hemisphere` is partial because the ipsilateral peak of 51.03% is 0.01 above its limit and the onset is 117 ms against a limit of 108.9, and `figs7s8-faces-words-right-numerically-stronger` because words peak at 51.39% on the right and 51.56% on the left, though three of five draws reproduce it. `fig5d-single-delay-asymmetry` and `figs10-objects-only-asymmetry` are not reproduced, and both rest on how the sequences are halved: with odd and even sequence numbers, as the Methods say, no delay has a Bayes factor (BF) above 3, while with the code's halves the second would reproduce and the first has BF > 10 at 22 to 34 ms, or at 13 to 15 and 17 to 39 ms when all 96 word repeats are kept as in the code. The rule for the halves was set after both sets of results had been seen; it turns two claims against the paper and four in its favor. Three claims, `fig4-interference-after-150ms`, `table1-dual-peak-times` and `table1-onsets-contra-before-ipsi`, reproduce in the deciding draw and are partial in most of the others. Two more are weak: the concept task's stronger support in the ipsilateral hemisphere changes order between draws, and its unique contralateral variance rests on 6 time points with labels permuted, or 63 with cells permuted. Round 1 found that keeping all 96 word repeats tracks Table 1 more closely than the draws of 48, that no rule was stated for disagreeing halves, that the header was wrong about which claim's seed is used and that noise lowers the common share of variance per participant; in reply the rule was stated, the noise was subtracted in a variant and the data checks were extended to all 20 participants. Round 2 found seven wrong or overstated sentences and a list of draw-dependent outcomes that followed no single rule, which was cut from 16 to 13; numbers it took for stale differ by at most 7 between machines and are now rounded. The author asked a reader no questions. The notebook ran in 2693 s and 2699 s at first, 43.5 minutes after round 1 and 33 minutes at the end, though the copy read in round 2 took 69 minutes, over the 60-minute target. During development the author saved files to the temporary directory against the instruction, among them the authors' code archive, since deleted, whose derived results were not opened.

The findings on the data are all minor. In the events.tsv files of all 20 participants `istarget` is blank on every trial with a target (203 to 224 trials each), where the sidecar says it gives the side; the events.csv files beside them, which .bidsignore hides from BIDS tools, have the values. The duration column is 100, in milliseconds, where BIDS defines it in seconds. The names of 12 of the 24 word codes end in _it, for italic, but the paper reports that the italics were not applied, so codes 24 and 25, 26 and 27 and so on are the same stimulus, which neither the README nor the sidecar says; the sidecar also describes condition only as "1, 2 or 3" and does not say that in the single peripheral condition each sequencenumber covers two sequences with the sides mirrored. The data are otherwise consistent, and the preprocessed files match the raw recordings in the three stretches of 40 s compared, on every channel that was not interpolated. The paper and its code differ in two places that matter. The Methods analyze 48 of the 96 repeats of each word, drawn at random, while the code keeps all 96; with all 96 the eight onsets of Table 1 are recovered within 1 ms and the eight peak accuracies within 0.12 points, where draws of 48 miss an onset by up to 9 to 59 ms, which suggests, and does not prove, that the published figures come from the code. The Methods' halves are odd or even sequences with sixfold cross-validation, while the code takes alternate sequences in order of presentation, which with single stimuli gives 7 to 11 folds and puts 2 to 10 of the 12 sequence numbers in both halves. The commonality analysis of Figure 8C is in neither the Methods nor the code; with regression per participant the concept task has unique variance in the ipsilateral hemisphere too, and the common share is larger there in three of five draws. The code's Bayes factor for the image minus concept difference of Figure 8B is computed on the undifferenced correlations, so it does not test the difference, which supports the text when tested. Two of the 21 concept-task files stop after 2 and 3 trials, the Results count 18 nonface objects where the supplement has 20, and the supplement calls its larger clusters 12 electrodes and lists 13. The questions put to the paper's authors are whether 48 or 96 word repeats gave the published figures and how any draw was made, how the halves of Figure 5 were formed, which regression unit, permutation and RDMs the commonality analysis used, which Bayes factor rule backs the statements that one time course is above another, and what counts as the highest correlations in Figure 5B and whether the right hemisphere advantage in the Discussion concerns contralateral stimuli.

The author's points on the protocol: seeds are defined per claim though many claims share one costly decoding, and the seed of the first claim using each family of draws was taken; it is unclear whether `seed_sensitive` covers only the adopted reading or all of them; there is no rule for adopting a reading after results are seen, or for a code variant that recovers the published result when the Methods do not; the order of Methods before code is written for readers' claims and reaches the author only by reference; nothing says whether to start from the raw data or the authors' derivatives, and the derivatives were used and checked against the raw data; `measured` cannot express that no such value exists, which Figure 5D needs; the README is part of the run hash, so a wording fix forces a full 45 minute rerun; `entry.py lock` adds `python` to `entry.yaml`, and regenerating that file drops the line without warning; a claim of absence counts as reproduced even when the effect it is contrasted with is also absent, as with dual stimuli in Figure 5D; and a tolerance of 0.09 points makes the ipsilateral peak of Figure 3A miss by 0.01 points, which was applied as written.

---

Most of the paper's main findings held up in this data. EEG decoding of objects and words in the periphery was stronger and earlier over the contralateral hemisphere, stronger over the right hemisphere, and weaker when a second stimulus appeared in the other visual field. The ipsilateral hemisphere held no reliable information beyond the contralateral one's, and both hemispheres reflected behavioral similarity judgments. The contralateral hemisphere's lead of 14 to 38 ms over the ipsilateral one did not reproduce with the split halves the Methods describe, though the procedure in the authors' code came close to it. Some timing results, such as when the second stimulus starts to interfere, depend on the random draw of word trials.

## End of run

28 turns, 2 minutes, $1.60 at API prices, result: success.
