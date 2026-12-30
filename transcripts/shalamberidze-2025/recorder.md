# shalamberidze-2025 · recorder · run 52701136687

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; python tools/readme_row.py shalamberidze-2025; ls -la transcripts/shalamberidze-2025 summaries | head -60; wc attempts/shalamberidze-2025-01.yaml claims/shalamberidze-2025.yaml transcripts/shalamberidze-2025/*report.md; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any('ds007609' in str(v) for v in x.values() if not isinstance(v,(dict,list))): print(json.dumps(x,indent=1))
        for k,v in x.items():
            if 'ds007609' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

**Agent calls Read**

```json
{
 "file_path": "attempts/shalamberidze-2025-01.yaml"
}
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4166d134-f01a-4a12-8972-594a39f30b7c/tool-results/bnd9dymyd.txt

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

**Agent calls Read**

```json
{
 "file_path": "claims/shalamberidze-2025.yaml"
}
```

```
1	# Claims for Shalamberidze, Nash & Caplan (2025), "Rhythmic activity in resting-state EEG predicts
2	# trait anxiety", Imaging Neuroscience, doi:10.1162/imag.a.44, on OPENNEURO:ds007609.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md (version pilot-20).
5	#
6	# Text read: the full text as served by PubMed Central (PMC12319729, open access JATS), in
7	# paper/10.1162-imag.a.44.txt: abstract, introduction, Methods, Results, legends, Tables 1 to 5,
8	# Discussion and the two footnotes. No PDF was supplied, so the figures were not seen. The text
9	# cites no supplement.
10	# Code read: none. The paper links no code ("available from the authors upon reasonable request").
11	# The dataset's files were not looked at, only its archive description.
12	#
13	# DATA THE PAPER USED. 69 undergraduates (36 female, 17 to 51 years, all right-handed); 17 are said
14	# to be excluded for EEG artifacts (more than 20% bad electrodes or bad ICA components). 51 remain
15	# for STAI and TIPI, and 46 for BIS (five with incomplete BIS). 256-channel EGI Geodesic Sensor
16	# Net, 500 Hz, recorded against Cz. Four 1-minute phases in one order, eyes open (EO), eyes closed
17	# (EC), EO, EC, each started by a beep. Scores: BIS, seven items (2, 3, 6, 9, 12, 15, 18) on a
18	# 7-point scale, 12 and 18 reverse scored, range 7 to 49, mean 37.5; J-BIS, items 2, 3, 6, 9, 15;
19	# J-FFFS, items 12 and 18; STAI trait, 20 items, range 20 to 80, mean 51.7; TIPI neuroticism,
20	# items 4 and 9 with 9 reverse scored, range 2 to 14, mean 8. The archive description names another
[... 809 more lines not kept]
```

```
1	schema_version: 3
2	id: shalamberidze-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds007609
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds007609.v1.0.0
8	  relation: primary
9	paper: doi:10.1162/imag.a.44
10	date: '2026-12-30'
11	entry: shalamberidze-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1425 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/shalamberidze-2025/author-report.md"
}
```

```
1	The reproduction attempt on Shalamberidze et al. (2025) is finished through step 6. Of its 30 claims, 28 are reproduced, 2 partially, and none are blocked. The entry passes its checks and a clean run, and the handover package for the verifier is built. Nothing is committed, and I did not verify my own work.
2	
3	## 1. Outcomes
4	
5	| Claim | Paper | Here | Outcome |
6	|---|---|---|---|
7	| fz-osc-model (R², adjusted) | 0.32, 0.26 | 0.330, 0.265 | reproduced* |
8	| fz-osc-theta-eo | 0.33 | 0.331 | reproduced* |
9	| fz-osc-alpha-eo | -0.46 | -0.458 | reproduced* |
10	| fz-osc-eyes-open-not-closed | only eyes-open significant | same | reproduced* |
11	| fz-power-model | 0.28, 0.21 | 0.279, 0.208 | reproduced* |
12	| fz-power-theta-eo | 0.93 | 0.930 | reproduced* |
13	| fz-power-alpha-eo | -0.94 | -0.945 | reproduced* |
14	| pz-osc-model-not-significant | p = 0.055 | p = 0.060 | reproduced* |
15	| pz-osc-alpha-eo | -0.4 | -0.394 | reproduced* |
16	| pz-power-model | 0.22, 0.14 | 0.216, 0.139 | reproduced* |
17	| pz-power-alpha-eo | -1.04 | -1.039 | reproduced* |
18	| pz-alpha-eo-bayes-inconclusive | 2.44, 2.75 | 2.30, 2.76 | reproduced* |
19	| pz-less-variance-than-fz | 14% below 21% and 26% | 13.9% below 20.8% and 26.5% | reproduced |
20	| combined-osc-model | 0.37, 0.23 | 0.378, 0.244 | reproduced* |
[... 57 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4166d134-f01a-4a12-8972-594a39f30b7c/tool-results/bnd9dymyd.txt"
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
[... 567 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/shalamberidze-2025; for f in transcripts/shalamberidze-2025/*-report.md; do case $f in *author-report.md) ;; *) echo "=== $f"; cut -c1-1500 $f;; esac; done | head -c 28000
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
=== transcripts/shalamberidze-2025/author-revise-1-report.md
## Round 1 revision of `shalamberidze-2025-01`

**No outcome changed.** The verifier agreed with all 30: 28 are reproduced and 2 partially reproduced. The full re-run passed with 0 check errors, and the conclusions match the new numbers. Nothing is committed.

### What the added checks showed
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(ls -t summaries/*.md | head -4); do echo "== $f"; cat $f; done; head -5 docs/pilot-notes/knierim-2000-02.md
```

```
== summaries/zheng-2024-01.md
Most of the paper's main findings held up in this data: CA1 population activity drifts within a session, faster in a novel environment, place fields switch on and off abruptly, switching is more common in novel sessions and drives the drift, and a neuron's tendency to switch does not carry across environments. Fewer fields switched than reported, for reasons the attempt did not find. Switching was not most common in the delay zone, it was predicted by the previous trial's outcome, its decrease over trials held only under one reading of which trials count, and co-switching was more common than reported. The cross-day imaging result could not be tested, as the imaging data are not deposited.
== summaries/zynudheen-2026-01.md
Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with odours was not seen. The circuit model, simulated from the printed equations, behaved as described.
== summaries/zhuang-2025-01.md
Most of the behavioural findings held up, the firing findings could not be tested, and one correlation did not reproduce. Pramipexole and A77636 shifted parkinsonian mice toward smaller immediate rewards, and the chemogenetic shift held, though the K rise with hM4Di inhibition did not. Pramipexole lowered A and AUC, but the rise in K was not significant. The link between A and residual DMS dopamine did not reproduce (r = 0.32 against 0.51), and only 24 of the paper's 28 mice could be matched. All 14 dMSN and iMSN firin
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B12 -A25 'ds007609\|shalamberidze' targets/dandisets.json | cut -c1-1500 | head -120; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), len(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
grep -rln 'ds007609' targets docs | head; grep -n -A45 '## 3. Round-1' transcripts/shalamberidze-2025/verifier-2-report.md; wc -w docs/pilot-notes/*.md | sort -n | awk 'NR%60==0'; grep -L 'converted by CatalystNeuro' $(grep -l 'OpenNeuro\|openneuro' docs/pilot-notes/*.md) | tail -3; git status --short
```

```
<class 'dict'> 5 ['schema_version', 'generated', 'source', 'counts', 'targets']
targets/openneuro.json
45:## 3. Round-1 points
46-
47-| Point | Status |
48-|---|---|
49-| 1. Asymmetry formula | Resolved. Both Table 5 conclusions open with it, and the nine correlations without the tested pair give the same answer (0.011 against 0.139). |
50-| 2. Power reading chosen by fit | Resolved. Disclosed, checked on Table 4, and the first-reading outcomes are given (cell 126). |
51-| 3. Different rule for the two measures | Resolved. One rule is stated and eight fits are compared. The authors' exact fit remains unknown, which is stated. |
52-| 4. Plateau test | Resolved. Segment lengths, open details, start points and shuffled scores were run. All 200 shuffles pass from 30% or 50% (cell 89). |
53-| 5. One influential participant | Resolved. sub-1033 is named and its effect given in each theta model. |
54-| 6. Pz interpolated | Resolved as far as the data allow. |
55-| 7. Exclusion rule | Partly resolved. The component part has a result that is not discussed (below). |
56-| 8. Unstandardised coefficients | Resolved (cells 45, 46). |
57-| 9. Intermediate power reading | Resolved (D1''). |
58-| 10. BIS items | No change was needed. |
59-| 11. Number excluded | Resolved. |
60-| 12. Large amplitudes | Resolved, apart from the overstated sentence in cell 25. |
61-
62-**What remains that bears on a conclusion**
[... 40 more lines not kept]
```

**Agent**

The dataset isn't in `targets/dandisets.json`; its entry is in the sibling `targets/openneuro.json`, so I'll check that one.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for t in d['targets']:
    if 'ds007609' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
print(sum('catalystneuro' in t for t in d['targets']), len(d['targets']))
D=json.load(open('targets/dandisets.json'))
print([t.get('catalystneuro') for t in D['targets'] if t.get('catalystneuro')][:3])
E
head -45 docs/pilot-notes/rose-2025-01.md
```

```
{
 "id": "ds007609",
 "name": "Resting-State EEG and Trait Anxiety",
 "url": "https://openneuro.org/datasets/ds007609/versions/1.0.0",
 "doi": "10.18112/openneuro.ds007609.v1.0.0",
 "published_version": "1.0.0",
 "git_commit": "8c9d83451d33db02089d92b25a6207ffb7a93755",
 "versions": 1,
 "latest": true,
 "published": "2026-03-31",
 "license": "CC0",
 "bids_version": "1.9.0",
 "modalities": [
  "eeg"
 ],
 "subjects": 51,
 "sessions": [],
 "tasks": [
  "rest"
 ],
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
print([(t['catalystneuro'],t.get('papers') or t.get('paper')) for t in d['targets'] if t['id']=='ds007609'])
E
grep -c '^  assumed: true' attempts/shalamberidze-2025-01.yaml
```

```
[([], [{'doi': '10.1162/imag.a.44', 'title': 'Rhythmic activity in resting-state EEG predicts trait anxiety', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '40800819', 'pmcid': 'PMC12319729'}])]
26
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/shalamberidze-2025-01.md <<'E'
# shalamberidze-2025, Shalamberidze et al. 2025

Twenty-eight claims reproduced on the dataset and two partially; none is not
reproduced and none blocked. Twenty-six outcomes rest on an assumption, because
the paper leaves open how power and Pepisode were computed, which sensors stand
for Fz, Pz and the frontal pairs, and which priors its Bayes factors use, and
the possible readings give different outcomes. Both verification rounds agreed
with all 30 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 1.0.0; 1.1.0 was read only to see which problems it
fixes. The paper, Shalamberidze, Nash and Caplan, "Rhythmic activity in
resting-state EEG predicts trait anxiety" (Imaging Neuroscience,
doi:10.1162/imag.a.44), records four one-minute phases of rest, eyes open and
eyes closed in turn, with a 256-channel net, and reports that more theta and
less alpha at Fz with eyes open predict higher BIS scores, both as oscillations
(Pepisode) and as power, that parietal alpha power explains less of the
variance, and that lateral frontal alpha asymmetry goes with lower BIS scores.
The claims were written from the full text without the figures, and the paper
links no code. Every claim could be tested, on the authors' cleaned recordings
of 51 participants, 46 of them with BIS. The Fz oscillation model has R2 = 0.330
and adjusted R2 = 0.265 against 0.32 and 0.26, with beta 0.331 for theta and
-0.458 for alpha with eyes open against 0.33 and -0.46. Power is taken as log10
power averaged over the whole 60 s, which is not the first reading of the claims
file; it was chosen because it gives nine printed betas that no claim tests
within 0.003, and it also gives the four power betas of Table 4, which took no
part in the choice. Under the first reading five claims would be partial and
two, `pz-power-model` and `combined-theta-fz-bayes`, not reproduced. No reading
of the Pepisode background fit gives the printed values to rounding, so the
first was kept. `combined-theta-fz-bayes` is partial because theta at Fz is the
only predictor with a Bayes factor above 3, as in the paper, but at 3.77 against
3.26 with a tolerance of 0.326, and `table3-alpha-eo-pz-correlations` because
the correlation with STAI trait has p = 0.051. Both Table 5 claims reproduce
only with asymmetry as the plain difference, right minus left; with the
Methods' formula the correlation with BIS is -0.004. `fig3-reliability-plateau`
meets its criterion, but so do all 200 shuffles of the BIS scores between
participants, from 30% or 50% of the data. Round 1 found that the power reading
was chosen by its fit to coefficients of the tested models, that the plateau
test hardly discriminates and that eyes-open theta at Fz rests heavily on one
participant; in reply the Table 4 check, the shuffles and the models with each
participant left out were added. Round 2 found that the conclusions did not say
what happens without the four participants with BIS who exceed the paper's own
limit of 20% of components removed, and that some sentences were unsupported or
incomplete; these were corrected, and the notebook now shows that five claims
would not be reproduced without the four, among them
`fz-osc-eyes-open-not-closed` and `pz-osc-model-not-significant`. The outcomes
stand, as the paper's 46 participants include them. The author asked a reader no
questions. The clean run took about 5 minutes and streams 15 GB, and nothing
failed in it; during development the check of the raw against the cleaned files
failed for five participants, which is how the cut recordings below were found.

In five participants (sub-1033, sub-1034, sub-1052, sub-1061 and sub-1075) the
cleaned recording lacks the first 6.0 to 31.3 s of the raw one and nothing says
so, so the onsets in `events.tsv`, which fit only the raw files, place their
phases up to 31.3 s too late in the cleaned data; the beeps stored in the
cleaned `.set` headers are right, and the analysis uses them (major). The
cleaned files do not say which sensors were interpolated (major). The headers
show it indirectly: a median of 30% of the 256 sensors were filled in, and more
than 20% in 49 of the 51 participants, where the paper says participants with
more than 20% bad electrodes were excluded. Pz is interpolated in 41
participants and Fz in 16, so the Pz results rest mostly on signals estimated
from other sensors. `phenotype/bis.json` and the README describe the BIS scores
as coming from the RST-PQ, but they are those of the seven BIS items of the
BIS/BAS scales, as the paper says (major, fixed in 1.1.0). The other findings on
the data are minor. `phenotype/tipi.tsv` holds emotional stability, the mirror
image of the paper's neuroticism, without giving the direction, which 1.1.0
adds. The licence is CC0 in `dataset_description.json` and CC BY 4.0 in the
README. The README does not say that the paper recorded 69 participants and left
some out. Five of the 51 are above the paper's limit of 20% of components (20.2
to 31.4%) when each sensor in the ICA counts as one component, and three if
there was one component fewer. In the paper, the theta results rest on one
participant, sub-1033, whose eyes-open theta Pepisode at Fz is 0.242 where the
next highest is 0.107; without this participant eyes-open theta at Fz is not
significant in the Fz or the combined models (p from 0.080 to 0.138), its Bayes
factor in the combined oscillation model falls from 3.77 to 1.06, and the paper
reports no check of influential participants. The Methods define asymmetry as
ln[R] - ln[L], while the oscillation values of Tables 4 and 5 match the plain
difference. The unstandardised coefficients printed for the Fz power model
(17.26 and -15.26) do not fit Table 1, where the computation that gives the
table gives 15.26 and -16.86. The notes of Tables 1 and 2 give p = 0.013 for the
Pz power model and the text 0.037, which the data support. The Methods list BIS
item 2, but the items in 1.1.0 show that the scores use item 1 in its place. The
questions put to the paper's authors are whether power was averaged as log power
over the whole 60 s, which frequencies, shoulders, background fit, reference and
sensors were used, whether the asymmetry of oscillations was the plain
difference, how the segments of Figure 3 were drawn and its plateau judged,
which priors were set in JASP, and how the 20% of components was counted.

The author's points on the protocol: it does not say whether printed values that
no claim tests may be used to choose between open readings, which was done with
the result shown under every reading; adopting the best-supported choice can
conflict with the order of readings in the claims file, and the evidence was
followed with both results recorded; it does not say how to combine readings
when several details are open at once, and they were varied one at a time, with
a full grid to identify the power reading; the severity table lists events on
different clocks as critical, but the cut recordings were rated major because
the cleaned headers hold the right times; it asks for the checksum of every file
read in the notebook header, and with several hundred files they are printed in
the data check; pinning the newest version conflicts with this run's instruction
to use 1.0.0, which was pinned; and it has no rule for a claim that rests mostly
on interpolated signals, and those claims were tested with this noted in their
deviations.
E
cat > summaries/shalamberidze-2025-01.md <<'E'
The paper's main findings held up in this data, but the theta result rests on one participant. More theta and less alpha at the frontal midline during eyes-open rest predicted higher trait anxiety (BIS) scores, both as oscillations and as power, and parietal alpha power explained less of the variance. Without that participant, frontal theta is no longer a significant predictor, while the frontal alpha oscillation result survives leaving out any one person. The link between lateral frontal alpha asymmetry and lower BIS scores appears only with a plain right-minus-left difference, not with the formula in the paper's Methods. Many outcomes depend on analysis details the paper does not give, and the parietal signal was mostly interpolated from other sensors.
E
wc -w summaries/shalamberidze-2025-01.md docs/pilot-notes/shalamberidze-2025-01.md; grep -niE '—|–|\brather\b|\*\*' summaries/shalamberidze-2025-01.md docs/pilot-notes/shalamberidze-2025-01.md; awk 'length>80' docs/pilot-notes/shalamberidze-2025-01.md; git status --short docs summaries; cat summaries/README.md
```

```
120 summaries/shalamberidze-2025-01.md
1263 docs/pilot-notes/shalamberidze-2025-01.md
1383 total
?? docs/pilot-notes/shalamberidze-2025-01.md
?? summaries/shalamberidze-2025-01.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
```

**Agent calls Bash**

```bash
python - <<'E'
p='summaries/shalamberidze-2025-01.md'
s=open(p).read()
s2=s.replace("while the frontal alpha oscillation result survives leaving out any one person","while the frontal alpha result survives leaving out any one person").replace("The link between lateral frontal alpha asymmetry and lower BIS scores","The link between greater lateral frontal alpha asymmetry and lower BIS scores").replace("Many outcomes depend on analysis details the paper does not give, and the parietal signal was mostly interpolated from other sensors.","Many outcomes depend on analysis details the paper omits, and the parietal signal was mostly interpolated.")
open(p,'w').write(s2)
p='docs/pilot-notes/shalamberidze-2025-01.md'
s=open(p).read()
a="variance, and that lateral frontal alpha asymmetry goes with lower BIS scores.\n"
assert a in s
s=s.replace(a,"variance, and that greater lateral frontal alpha asymmetry (F8-F7) in\noscillations goes with lower BIS scores.\n")
open(p,'w').write(s)
E
wc -w summaries/shalamberidze-2025-01.md; cat summaries/shalamberidze-2025-01.md; awk 'length>80' docs/pilot-notes/shalamberidze-2025-01.md
```

```
115 summaries/shalamberidze-2025-01.md
The paper's main findings held up in this data, but the theta result rests on one participant. More theta and less alpha at the frontal midline during eyes-open rest predicted higher trait anxiety (BIS) scores, both as oscillations and as power, and parietal alpha power explained less of the variance. Without that participant, frontal theta is no longer a significant predictor, while the frontal alpha result survives leaving out any one person. The link between greater lateral frontal alpha asymmetry and lower BIS scores appears only with a plain right-minus-left difference, not with the formula in the paper's Methods. Many outcomes depend on analysis details the paper omits, and the parietal signal was mostly interpolated.
```

**Agent**

I wrote both files and changed nothing else. This dataset has no entry in `targets/dandisets.json`. Its entry is in `targets/openneuro.json`, so I read the `catalystneuro` field there. The field is empty, so the notes leave out the conversion sentence.

## `docs/pilot-notes/shalamberidze-2025-01.md`

# shalamberidze-2025, Shalamberidze et al. 2025

Twenty-eight claims reproduced on the dataset and two partially; none is not reproduced and none blocked. Twenty-six outcomes rest on an assumption, because the paper leaves open how power and Pepisode were computed, which sensors stand for Fz, Pz and the frontal pairs, and which priors its Bayes factors use, and the possible readings give different outcomes. Both verification rounds agreed with all 30 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.0; 1.1.0 was read only to see which problems it fixes. The paper, Shalamberidze, Nash and Caplan, "Rhythmic activity in resting-state EEG predicts trait anxiety" (Imaging Neuroscience, doi:10.1162/imag.a.44), records four one-minute phases of rest, eyes open and eyes closed in turn, with a 256-channel net, and reports that more theta and less alpha at Fz with eyes open predict higher BIS scores, both as oscillations (Pepisode) and as power, that parietal alpha power explains less of the variance, and that greater lateral frontal alpha asymmetry (F8-F7) in oscillations goes with lower BIS scores. The claims were written from the full text without the figures, and the paper links no code. Every claim could be tested, on the authors' cleaned recordings of 51 participants, 46 of them with BIS. The Fz oscillation model has R2 = 0.330 and adjusted R2 = 0.265 against 0.32 and 0.26, with beta 0.331 for theta and -0.458 for alpha with eyes open against 0.33 and -0.46. Power is taken as log10 power averaged over the whole 60 s, which is not the first reading of the claims file; it was chosen because it gives nine printed betas that no claim tests within 0.003, and it also gives the four power betas of Table 4, which took no part in the choice. Under the first reading five claims would be partial and two, `pz-power-model` and `combined-theta-fz-bayes`, not reproduced. No reading of the Pepisode background fit gives the printed values to rounding, so the first was kept. `combined-theta-fz-bayes` is partial because theta at Fz is the only predictor with a Bayes factor above 3, as in the paper, but at 3.77 against 3.26 with a tolerance of 0.326, and `table3-alpha-eo-pz-correlations` because the correlation with STAI trait has p = 0.051. Both Table 5 claims reproduce only with asymmetry as the plain difference, right minus left; with the Methods' formula the correlation with BIS is -0.004. `fig3-reliability-plateau` meets its criterion, but so do all 200 shuffles of the BIS scores between participants, from 30% or 50% of the data. Round 1 found that the power reading was chosen by its fit to coefficients of the tested models, that the plateau test hardly discriminates and that eyes-open theta at Fz rests heavily on one participant; in reply the Table 4 check, the shuffles and the models with each participant left out were added. Round 2 found that the conclusions did not say what happens without the four participants with BIS who exceed the paper's own limit of 20% of components removed, and that some sentences were unsupported or incomplete; these were corrected, and the notebook now shows that five claims would not be reproduced without the four, among them `fz-osc-eyes-open-not-closed` and `pz-osc-model-not-significant`. The outcomes stand, as the paper's 46 participants include them. The author asked a reader no questions. The clean run took about 5 minutes and streams 15 GB, and nothing failed in it; during development the check of the raw against the cleaned files failed for five participants, which is how the cut recordings below were found.

In five participants (sub-1033, sub-1034, sub-1052, sub-1061 and sub-1075) the cleaned recording lacks the first 6.0 to 31.3 s of the raw one and nothing says so, so the onsets in `events.tsv`, which fit only the raw files, place their phases up to 31.3 s too late in the cleaned data; the beeps stored in the cleaned `.set` headers are right, and the analysis uses them (major). The cleaned files do not say which sensors were interpolated (major). The headers show it indirectly: a median of 30% of the 256 sensors were filled in, and more than 20% in 49 of the 51 participants, where the paper says participants with more than 20% bad electrodes were excluded. Pz is interpolated in 41 participants and Fz in 16, so the Pz results rest mostly on signals estimated from other sensors. `phenotype/bis.json` and the README describe the BIS scores as coming from the RST-PQ, but they are those of the seven BIS items of the BIS/BAS scales, as the paper says (major, fixed in 1.1.0). The other findings on the data are minor. `phenotype/tipi.tsv` holds emotional stability, the mirror image of the paper's neuroticism, without giving the direction, which 1.1.0 adds. The licence is CC0 in `dataset_description.json` and CC BY 4.0 in the README. The README does not say that the paper recorded 69 participants and left some out. Five of the 51 are above the paper's limit of 20% of components (20.2 to 31.4%) when each sensor in the ICA counts as one component, and three if there was one component fewer. In the paper, the theta results rest on one participant, sub-1033, whose eyes-open theta Pepisode at Fz is 0.242 where the next highest is 0.107; without this participant eyes-open theta at Fz is not significant in the Fz or the combined models (p from 0.080 to 0.138), its Bayes factor in the combined oscillation model falls from 3.77 to 1.06, and the paper reports no check of influential participants. The Methods define asymmetry as ln[R] - ln[L], while the oscillation values of Tables 4 and 5 match the plain difference. The unstandardised coefficients printed for the Fz power model (17.26 and -15.26) do not fit Table 1, where the computation that gives the table gives 15.26 and -16.86. The notes of Tables 1 and 2 give p = 0.013 for the Pz power model and the text 0.037, which the data support. The Methods list BIS item 2, but the items in 1.1.0 show that the scores use item 1 in its place. The questions put to the paper's authors are whether power was averaged as log power over the whole 60 s, which frequencies, shoulders, background fit, reference and sensors were used, whether the asymmetry of oscillations was the plain difference, how the segments of Figure 3 were drawn and its plateau judged, which priors were set in JASP, and how the 20% of components was counted.

The author's points on the protocol: it does not say whether printed values that no claim tests may be used to choose between open readings, which was done with the result shown under every reading; adopting the best-supported choice can conflict with the order of readings in the claims file, and the evidence was followed with both results recorded; it does not say how to combine readings when several details are open at once, and they were varied one at a time, with a full grid to identify the power reading; the severity table lists events on different clocks as critical, but the cut recordings were rated major because the cleaned headers hold the right times; it asks for the checksum of every file read in the notebook header, and with several hundred files they are printed in the data check; pinning the newest version conflicts with this run's instruction to use 1.0.0, which was pinned; and it has no rule for a claim that rests mostly on interpolated signals, and those claims were tested with this noted in their deviations.

## `summaries/shalamberidze-2025-01.md`

The paper's main findings held up in this data, but the theta result rests on one participant. More theta and less alpha at the frontal midline during eyes-open rest predicted higher trait anxiety (BIS) scores, both as oscillations and as power, and parietal alpha power explained less of the variance. Without that participant, frontal theta is no longer a significant predictor, while the frontal alpha result survives leaving out any one person. The link between greater lateral frontal alpha asymmetry and lower BIS scores appears only with a plain right-minus-left difference, not with the formula in the paper's Methods. Many outcomes depend on analysis details the paper omits, and the parietal signal was mostly interpolated.

## End of run

13 turns, 1 minutes, $1.25 at API prices, result: success.
