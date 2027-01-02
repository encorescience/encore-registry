# lopezcaballero-2023 · recorder · run 53285731987

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; head -3 docs/pilot-notes/knierim-2000-02.md; ls summaries | tail -5; ls -la transcripts/lopezcaballero-2023 entries/lopezcaballero-2023; python tools/readme_row.py lopezcaballero-2023; wc attempts/lopezcaballero-2023-01.yaml claims/lopezcaballero-2023.yaml
```

```
<persisted-output>
Output too large (38.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d59cc3f-7a16-4182-8837-5d844983baa2/tool-results/b8y0lheil.txt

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
cat claims/lopezcaballero-2023.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds004837' in v for v in o.values()): print(json.dumps(o,indent=1))
        for k,v in o.items():
            if 'ds004837' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (58.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d59cc3f-7a16-4182-8837-5d844983baa2/tool-results/b2ipk2g2g.txt

Preview (first 2KB):
# Claims for Lopez-Caballero et al. (2023), European Journal of Neuroscience,
# doi:10.1111/ejn.16107, "Is source-resolved magnetoencephalographic mismatch negativity a viable
# biomarker for early psychosis?". Data in OPENNEURO:ds004837.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md. The dataset's data and files were not
# opened.
#
# Text read: the full text as served by PubMed Central (PMC10837325, JATS flattened), with its
# Method, Tables 1 to 4 and figure legends. No PDF or figure image was supplied, so values shown
# only in the plots are not given here.
# NOT READ: the supplement (Figure S1 and Tables S1 to S4), which is cited but not supplied. Figure
# S1 shows the A1 values of Figure 4b before the log transform. Tables S1 to S4 hold the grey
# matter volumes and their tests. Only the two volume claims rest on it (volumes-no-difference-fesz
# and volumes-no-difference-fep). The main text states their result, test threshold and correction,
# but not the test's name or the means.
# Code: the paper links none, so none was read. The analyses used MaxFilter, EEGLAB, Brainstorm,
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/lopezcaballero-2023-01.yaml"
}
```

```
1	schema_version: 3
2	id: lopezcaballero-2023-01
3	datasets:
4	- archive: openneuro
5	  id: ds004837
6	  version: 1.0.2
7	  doi: 10.18112/openneuro.ds004837.v1.0.2
8	  relation: primary
9	paper: doi:10.1111/ejn.16107
10	date: 2027-01-01
11	entry: lopezcaballero-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1507 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/lopezcaballero-2023/*report.md
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d59cc3f-7a16-4182-8837-5d844983baa2/tool-results/b5pbmb30a.txt

Preview (first 2KB):
The reproduction attempt is finished. Of the paper's 34 claims, 21 reproduced, 4 partially reproduced, 6 did not reproduce and 3 are blocked. The entry passes `check` and the full run, and the handover package is built. Nothing was committed or pushed.

C is controls, FEsz is schizophrenia spectrum patients, FEAff is affective psychosis patients, and FEP is all patients.

## 1. Outcomes

| Claim | Outcome | Main result (paper) |
|---|---|---|
| table2-groups-matched | reproduced | 0 of 8 tests significant |
| table2-patients-lower-ses-cognition | reproduced | all p < 0.002 |
| cpz-no-correlation | reproduced | all p > 0.78 |
| fig2-mmn-in-both-groups | reproduced | 5.9 to 10.3 times the baseline |
| fig2-mmn-peak-latencies | reproduced | 116 and 172 ms (110, 160) |
| fig3-sources-in-auditory-cortex | partially reproduced | 5 of 8 maps by peak vertex, 4 of 8 by parcel |
| sources-same-location | not reproduced | right-hemisphere peaks fall just across the Sylvian fissure |
| no-frontal-sources | reproduced | 8 of 8 maps |
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/lopezcaballero-2023-01.yaml",
 "offset": 1528
}
```

```
1528	  - claim: fig5-affective-like-controls
1529	    agrees: true
1530	    outcome: partially_reproduced
1531	    reason: 'Cell 58: only 1 of 4 d values is within tolerance, but FEAff is closer to C than to FEsz
1532	      in all four comparisons.'
1533	    response: No change.
1534	  - claim: fig5-fesz-below-affective
1535	    agrees: true
1536	    outcome: partially_reproduced
1537	    reason: 'Cell 60: FEsz is lowest in 4 of 4, but only 1 of 4 d values is within tolerance.'
1538	    response: No change.
1539	  - claim: fep-a1-pmmn-trend
1540	    agrees: true
1541	    outcome: reproduced
1542	    reason: 'Cell 63: p = .405, .390 and .641. There is no trend.'
1543	    response: No change.
1544	  - claim: fep-a1-dmmn-reduced
1545	    agrees: true
1546	    outcome: not_reproduced
1547	    reason: 'Cell 65: p = .082, and .058 to .099 across log readings. Seven participants are absent. The
[... 313 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d59cc3f-7a16-4182-8837-5d844983baa2/tool-results/b8y0lheil.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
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
[... 536 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d59cc3f-7a16-4182-8837-5d844983baa2/tool-results/b5pbmb30a.txt"
}
```

```
1	The reproduction attempt is finished. Of the paper's 34 claims, 21 reproduced, 4 partially reproduced, 6 did not reproduce and 3 are blocked. The entry passes `check` and the full run, and the handover package is built. Nothing was committed or pushed.
2	
3	C is controls, FEsz is schizophrenia spectrum patients, FEAff is affective psychosis patients, and FEP is all patients.
4	
5	## 1. Outcomes
6	
7	| Claim | Outcome | Main result (paper) |
8	|---|---|---|
9	| table2-groups-matched | reproduced | 0 of 8 tests significant |
10	| table2-patients-lower-ses-cognition | reproduced | all p < 0.002 |
11	| cpz-no-correlation | reproduced | all p > 0.78 |
12	| fig2-mmn-in-both-groups | reproduced | 5.9 to 10.3 times the baseline |
13	| fig2-mmn-peak-latencies | reproduced | 116 and 172 ms (110, 160) |
14	| fig3-sources-in-auditory-cortex | partially reproduced | 5 of 8 maps by peak vertex, 4 of 8 by parcel |
15	| sources-same-location | not reproduced | right-hemisphere peaks fall just across the Sylvian fissure |
16	| no-frontal-sources | reproduced | 8 of 8 maps |
17	| a1-largest-source-activity | reproduced | A1 0.56, next LBelt 0.52 |
18	| fig4a-a1-source-peaks | reproduced | 8 of 8 peaks in the window |
19	| table3-a1-means | not reproduced | 0 of 8; values about 1.5 times the paper's |
20	| table3-belt-means | not reproduced | 0 of 22; group order holds in 11 of 12 |
[... 463 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d59cc3f-7a16-4182-8837-5d844983baa2/tool-results/b2ipk2g2g.txt"
}
```

```
1	# Claims for Lopez-Caballero et al. (2023), European Journal of Neuroscience,
2	# doi:10.1111/ejn.16107, "Is source-resolved magnetoencephalographic mismatch negativity a viable
3	# biomarker for early psychosis?". Data in OPENNEURO:ds004837.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2027-01-01, protocol as stated in docs/protocol.md. The dataset's data and files were not
6	# opened.
7	#
8	# Text read: the full text as served by PubMed Central (PMC10837325, JATS flattened), with its
9	# Method, Tables 1 to 4 and figure legends. No PDF or figure image was supplied, so values shown
10	# only in the plots are not given here.
11	# NOT READ: the supplement (Figure S1 and Tables S1 to S4), which is cited but not supplied. Figure
12	# S1 shows the A1 values of Figure 4b before the log transform. Tables S1 to S4 hold the grey
13	# matter volumes and their tests. Only the two volume claims rest on it (volumes-no-difference-fesz
14	# and volumes-no-difference-fep). The main text states their result, test threshold and correction,
15	# but not the test's name or the means.
16	# Code: the paper links none, so none was read. The analyses used MaxFilter, EEGLAB, Brainstorm,
17	# DUNEuro, FreeSurfer, the HCP pipelines and SPSS 26. Of these only the version of SPSS is given.
18	#
19	# Data the paper used: 32 healthy controls (C) and 35 first-episode psychosis patients (FEP), of
20	# whom 27 have a schizophrenia spectrum diagnosis (FEsz: schizophrenia 17, schizoaffective 1,
[... 1226 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c "assumed: true" attempts/lopezcaballero-2023-01.yaml; grep -n -i -B3 -A25 "ds004837" targets/dandisets.json | cut -c1-600; ls targets; grep -rl "ds004837" targets | head; git status --short | head; for s in abramson-2023-01 adams-2017-01 aerts-2018-01; do cat summaries/$s.md; echo; done
```

```
29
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
?? .bash_profile
?? .bashrc
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def w(o):
    if isinstance(o,dict):
        if any(v=='ds004837' for v in o.values()): print(json.dumps(o,indent=1)[:2500]); return
        for k,v in o.items():
            if k=='ds004837': print(json.dumps(v,indent=1)[:2500])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
grep -c '"catalystneuro"' targets/*.json; grep -n -i "sensitiv" attempts/lopezcaballero-2023-01.yaml | head -4; grep -n -i "minutes\|assum" entries/lopezcaballero-2023/README.md | head
```

```
{
 "id": "ds004837",
 "name": "Magnetoencephalographic (MEG) Pitch and Duration Mismatch Negativity (MMN) in First-Episode Psychosis",
 "url": "https://openneuro.org/datasets/ds004837/versions/1.0.2",
 "doi": "10.18112/openneuro.ds004837.v1.0.2",
 "published_version": "1.0.2",
 "git_commit": "2b535485d8f69edd784f08f2ba5d31cd4dc13989",
 "versions": 3,
 "latest": true,
 "published": "2025-05-27",
 "license": "CC0",
 "bids_version": "1.1.1",
 "modalities": [
  "meg",
  "mri"
 ],
 "subjects": 60,
 "sessions": [
  "0001"
 ],
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Twenty-one claims reproduced on the dataset, four partially and six not reproduced, and three are blocked for missing data. Twenty-nine outcomes rest on an assumption, for most of them the readings of the source analysis that the paper leaves open: all 306 sensors, the magnitude of the source of the deviant minus standard average, and the log10 of the window mean. Both verification rounds agreed with all 34 outcomes and nothing was proposed after the second, so there was no third round; the author's summary had been left in the notebook given to the first verifier, so that round was not fully blind. It pins version 1.0.2. The paper, Lopez-Caballero et al., "Is source-resolved magnetoencephalographic mismatch negativity a viable biomarker for early psychosis?" (European Journal of Neuroscience, doi:10.1111/ejn.16107), records MEG during a passive oddball task in first-episode psychosis patients and controls, and reports that the mismatch negativity (MMN) to duration deviants is reduced in left primary auditory cortex (A1) in the 26 patients with a schizophrenia spectrum diagnosis (FEsz) against 26 matched controls, that the MMN to pitch deviants is not, and that a smaller duration MMN in right A1 goes with longer illness. The claims were written from the full text, without the supplement or the figure images, and the paper links no code. The three claims on grey matter volumes could not be tested; all others could, those on the full sample with 60 of the paper's 67 participants. The source analysis is an approximation, as a template cortex warped into each T1w image stands in for the participants' own surfaces and parcels. The matched sample gives the means and tests of Table 2. Duration MMN in A1 is lower in FEsz (F(1,50) = 5.56, p = 0.022; paper 4.11, .04), and in left A1 d is 0.577 (p = 0.043) against 0.61, which is fragile, as only the adopted reading of four meets the whole criterion. The right side does not differ significantly (p = 0.070), but its effect is nearly as large (d = 0.513, against 0.28 in the paper), so the data do not support a reduction confined to the left. Pitch MMN in A1 does not differ (p = 0.175), but with magnetometers alone it does (p = 0.032 and 0.024), and that claim would be not reproduced. `belt-dmmn-no-difference` is not reproduced because duration MMN is significantly lower in MBelt and PBelt (p = 0.044 in both), where the paper has .07 and .06. In all patients against controls the reduction is not significant (p = 0.086, and 0.169 on the left), which the absent participants may explain. None of the source means of Table 3 is within tolerance, as they are 1.2 to 1.6 times the paper's; with magnetometers alone 11 of the 22 belt means are, which would be partial. The largest source lies in the four auditory parcels in 5 of 8 maps, and in the right hemisphere it mostly falls in the neighbouring operculum, which a template cortex may not resolve, so the record does not hold these failures against the paper. The two claims on affective psychosis are partial, as the pattern holds but only two and one of the four effect sizes are within tolerance. The correlation of right A1 with the duration of illness is negative and significant in both groups, and partial because rho in FEsz is -0.53 against -0.447. Round 1 found that the choice of sensors decides the pitch claim, that the adopted reading had not been chosen blind, and that seeds, artefact removal and scan dates needed checks at group level; in reply all 60 participants were registered under five seeds, which changes no outcome, and the other checks were added. These showed ten participants, seven of them FEsz, with an eye or heart electrode that no component matches; without them five outcomes would change, among them the A1 duration reduction (p = 0.157), a selection made after the results were known that decides nothing. Round 2 found that much of the text quoted an earlier execution, which was corrected, and that results varied between runs under the same seed; the author traced this to linear algebra routines that round differently by processor type and fixed them. Agreement with Brainstorm, the paper's software, is untested. The author asked a reader no questions. In a first version four participants failed Maxwell filtering with a fitted origin, so the default origin was used for all after group results of the other 56 had been seen, and the first official run ignored its registration seed, which was fixed with the same outcomes. The author's final run took 2629 s; at the end the three notebooks took 59, 65 and 65 minutes and were run one by one, as together they exceed the two-hour limit on a command.

The dataset holds 26 controls, 26 FEsz and 8 patients with affective psychosis, where the paper studied 32, 27 and 8; the six controls and one FEsz patient it left out for matching are missing, so its analyses of the full sample cannot be repeated on the same participants (major). There are no T2w or BOLD images, cortical surfaces, HCP-MMP parcellations or grey matter volumes, so the source analysis can only be approximated and the volume results cannot be tested (major); the T1w images are on three grids (0.7 mm in 43, 1 mm in 16, 0.8 mm in one), and no file says how they were resampled. In snapshots 1.0.0 and 1.0.1 the continuation files of the recordings split at 2 GB are missing (none of 46 in 1.0.0, one in 1.0.1), so the end of most recordings is absent there, which 1.0.2 fixes (major). The other findings on the data are minor. The 46 files named run-02 are not second runs but continuations of run-01, which BIDS would name split-01 and split-02. The recording of 2268A stops after 1324 tones (442 s), as its continuation file is not in the snapshot. For 11 of 60 participants the MEG date in `derivatives/participants.csv` is 1 to 44 days earlier than in `scans.tsv` and the recording's header, so the durations of illness and medication of the 9 patients among them may be too short; with the days corrected, the correlation with the duration of illness in FEsz is -0.46 and that claim would be reproduced. There are no `events.tsv` or `channels.tsv` files, the trigger codes are given only in the README, and the electrodes for eye movements and heart beat are typed in some recordings and not in others. Recordings have 1500 tones, six of them 1324 to 1489, where the paper states 1600, and 52 of 60 are sampled at 3000 Hz, where it states 1000. `VariableKey.csv` describes the positive and negative PANSS scores as the scales of Shafer (2019), but in all 34 patients they are the sums of the original scales that the paper cites. In the paper, the t tests of duration MMN per hemisphere are printed with 56 degrees of freedom where 50 is expected, Table 3 prints the same right PBelt values for duration as for pitch MMN, and the Discussion gives pitch effect sizes of .03 and .04 where the Results give .33 and .43. The questions put to the paper's authors are which sensors entered the inverse solution, whether the standard was subtracted before or after it, which value of a vertex was averaged, whether the log10 was taken of the window mean or of the time course, which regularisation, depth weighting and dSPM scaling were used, and whether the dataset's 26 and 26 are the matched sample.

The author's points on the protocol: the five-seed rule is not feasible when the randomness sits in a 45-minute preprocessing step, and five seeds were first run on three participants only; it has no check that a seed takes effect, such as running twice and comparing, which would have caught the ignored seed; file identifiers in the header are impractical for 167 files, and the checksums were printed in a data-check cell; it has no rule for fixing the pipeline after seeing results, and both cases were disclosed; it does not cover readings that cannot be the paper's but match some of its values, and they were shown without deciding an outcome; it is unclear whether full-sample claims should be tested or blocked when a few participants are missing, and they were tested with the deviation stated; it gives no guidance on a missing supplement, which the notebook says was not available; it is unclear how to record problems found only in older dataset versions, and `versions` and `fixed_in` were used; and conclusions inside the hashed notebook mean that correcting one sentence forces another full 45-minute run.
E
cat > summaries/lopezcaballero-2023-01.md <<'E'
The paper's central finding held up in this data, though narrowly: the mismatch negativity to duration changes was reduced in left auditory cortex in early schizophrenia-spectrum psychosis, with a moderate effect (d = 0.58 against 0.61). The response to pitch changes was not significantly reduced, as reported, but this depends on which sensors are used, which the paper does not state. The right hemisphere showed a nearly equal effect and neighbouring auditory areas were also reduced, so the deficit looks less confined than reported. The reduction across all first-episode patients was not significant, possibly because seven participants are missing from the dataset. Longer illness went with smaller right-hemisphere responses, as reported, and the grey matter results could not be tested without the volumes.
E
python - <<'E'
import os,textwrap,re
t=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
o='# lopezcaballero-2023, Lopez-Caballero et al. 2023\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in t)+'\n'
open('docs/pilot-notes/lopezcaballero-2023-01.md','w').write(o)
s=open('summaries/lopezcaballero-2023-01.md').read()
print(len(o.split()),len(s.split()),[w for w in('—','–','rather','**') if w in o+s])
E
wc -w docs/pilot-notes/a{bramson-2023,dams-2017,erts-2018,garwal-2018,imon-2019}-01.md; git status --short docs summaries
```

```
1459 123 []
 1312 docs/pilot-notes/abramson-2023-01.md
 1134 docs/pilot-notes/adams-2017-01.md
 1423 docs/pilot-notes/aerts-2018-01.md
 1227 docs/pilot-notes/agarwal-2018-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 6326 total
?? docs/pilot-notes/lopezcaballero-2023-01.md
?? summaries/lopezcaballero-2023-01.md
```

**Agent**

The notes are written. The summary came out at 123 words, over the 120 limit, so I'm tightening it.

**Agent calls Bash**

```bash
cat > summaries/lopezcaballero-2023-01.md <<'E'
The paper's central finding held up in this data, though narrowly: the mismatch negativity to duration changes was reduced in left auditory cortex in early schizophrenia-spectrum psychosis, with a moderate effect (d = 0.577 against 0.61). The response to pitch changes was not significantly reduced, as reported, but this depends on which sensors are used, which the paper does not state. The right hemisphere showed a nearly equal effect and neighbouring auditory areas were also reduced, so the deficit looks less confined than reported. The reduction across all first-episode patients was not significant, possibly because seven participants are missing from the dataset. Longer illness went with smaller right-hemisphere responses, as reported; grey matter results could not be tested without the volumes.
E
wc -w summaries/lopezcaballero-2023-01.md; cat docs/pilot-notes/lopezcaballero-2023-01.md; git status --short docs summaries attempts claims entries
```

```
121 summaries/lopezcaballero-2023-01.md
# lopezcaballero-2023, Lopez-Caballero et al. 2023

Twenty-one claims reproduced on the dataset, four partially and six not
reproduced, and three are blocked for missing data. Twenty-nine outcomes rest
on an assumption, for most of them the readings of the source analysis that the
paper leaves open: all 306 sensors, the magnitude of the source of the deviant
minus standard average, and the log10 of the window mean. Both verification
rounds agreed with all 34 outcomes and nothing was proposed after the second,
so there was no third round; the author's summary had been left in the notebook
given to the first verifier, so that round was not fully blind. It pins version
1.0.2. The paper, Lopez-Caballero et al., "Is source-resolved
magnetoencephalographic mismatch negativity a viable biomarker for early
psychosis?" (European Journal of Neuroscience, doi:10.1111/ejn.16107), records
MEG during a passive oddball task in first-episode psychosis patients and
controls, and reports that the mismatch negativity (MMN) to duration deviants
is reduced in left primary auditory cortex (A1) in the 26 patients with a
schizophrenia spectrum diagnosis (FEsz) against 26 matched controls, that the
MMN to pitch deviants is not, and that a smaller duration MMN in right A1 goes
with longer illness. The claims were written from the full text, without the
[... 98 more lines not kept]
```

**Agent**

Still two words over the limit; one last trim.

**Agent calls Bash**

```bash
sed -i 's/so the deficit looks less confined than reported/so the deficit looks less confined/; s/, possibly because seven participants are missing from the dataset/, possibly because the dataset lacks seven participants/' summaries/lopezcaballero-2023-01.md; wc -w summaries/lopezcaballero-2023-01.md; cat summaries/lopezcaballero-2023-01.md
```

```
117 summaries/lopezcaballero-2023-01.md
The paper's central finding held up in this data, though narrowly: the mismatch negativity to duration changes was reduced in left auditory cortex in early schizophrenia-spectrum psychosis, with a moderate effect (d = 0.577 against 0.61). The response to pitch changes was not significantly reduced, as reported, but this depends on which sensors are used, which the paper does not state. The right hemisphere showed a nearly equal effect and neighbouring auditory areas were also reduced, so the deficit looks less confined. The reduction across all first-episode patients was not significant, possibly because the dataset lacks seven participants. Longer illness went with smaller right-hemisphere responses, as reported; grey matter results could not be tested without the volumes.
```

**Agent**

One thing differed from your instructions. `targets/dandisets.json` has no entry for ds004837, so I took the `catalystneuro` field from the dataset's entry in `targets/openneuro.json`. It is empty, so the notes don't mention a conversion.

The notes, `docs/pilot-notes/lopezcaballero-2023-01.md`:

# lopezcaballero-2023, Lopez-Caballero et al. 2023

Twenty-one claims reproduced on the dataset, four partially and six not reproduced, and three are blocked for missing data. Twenty-nine outcomes rest on an assumption, for most of them the readings of the source analysis that the paper leaves open: all 306 sensors, the magnitude of the source of the deviant minus standard average, and the log10 of the window mean. Both verification rounds agreed with all 34 outcomes and nothing was proposed after the second, so there was no third round; the author's summary had been left in the notebook given to the first verifier, so that round was not fully blind. It pins version 1.0.2. The paper, Lopez-Caballero et al., "Is source-resolved magnetoencephalographic mismatch negativity a viable biomarker for early psychosis?" (European Journal of Neuroscience, doi:10.1111/ejn.16107), records MEG during a passive oddball task in first-episode psychosis patients and controls, and reports that the mismatch negativity (MMN) to duration deviants is reduced in left primary auditory cortex (A1) in the 26 patients with a schizophrenia spectrum diagnosis (FEsz) against 26 matched controls, that the MMN to pitch deviants is not, and that a smaller duration MMN in right A1 goes with longer illness. The claims were written from the full text, without the supplement or the figure images, and the paper links no code. The three claims on grey matter volumes could not be tested; all others could, those on the full sample with 60 of the paper's 67 participants. The source analysis is an approximation, as a template cortex warped into each T1w image stands in for the participants' own surfaces and parcels. The matched sample gives the means and tests of Table 2. Duration MMN in A1 is lower in FEsz (F(1,50) = 5.56, p = 0.022; paper 4.11, .04), and in left A1 d is 0.577 (p = 0.043) against 0.61, which is fragile, as only the adopted reading of four meets the whole criterion. The right side does not differ significantly (p = 0.070), but its effect is nearly as large (d = 0.513, against 0.28 in the paper), so the data do not support a reduction confined to the left. Pitch MMN in A1 does not differ (p = 0.175), but with magnetometers alone it does (p = 0.032 and 0.024), and that claim would be not reproduced. `belt-dmmn-no-difference` is not reproduced because duration MMN is significantly lower in MBelt and PBelt (p = 0.044 in both), where the paper has .07 and .06. In all patients against controls the reduction is not significant (p = 0.086, and 0.169 on the left), which the absent participants may explain. None of the source means of Table 3 is within tolerance, as they are 1.2 to 1.6 times the paper's; with magnetometers alone 11 of the 22 belt means are, which would be partial. The largest source lies in the four auditory parcels in 5 of 8 maps, and in the right hemisphere it mostly falls in the neighbouring operculum, which a template cortex may not resolve, so the record does not hold these failures against the paper. The two claims on affective psychosis are partial, as the pattern holds but only two and one of the four effect sizes are within tolerance. The correlation of right A1 with the duration of illness is negative and significant in both groups, and partial because rho in FEsz is -0.53 against -0.447. Round 1 found that the choice of sensors decides the pitch claim, that the adopted reading had not been chosen blind, and that seeds, artefact removal and scan dates needed checks at group level; in reply all 60 participants were registered under five seeds, which changes no outcome, and the other checks were added. These showed ten participants, seven of them FEsz, with an eye or heart electrode that no component matches; without them five outcomes would change, among them the A1 duration reduction (p = 0.157), a selection made after the results were known that decides nothing. Round 2 found that much of the text quoted an earlier execution, which was corrected, and that results varied between runs under the same seed; the author traced this to linear algebra routines that round differently by processor type and fixed them. Agreement with Brainstorm, the paper's software, is untested. The author asked a reader no questions. In a first version four participants failed Maxwell filtering with a fitted origin, so the default origin was used for all after group results of the other 56 had been seen, and the first official run ignored its registration seed, which was fixed with the same outcomes. The author's final run took 2629 s; at the end the three notebooks took 59, 65 and 65 minutes and were run one by one, as together they exceed the two-hour limit on a command.

The dataset holds 26 controls, 26 FEsz and 8 patients with affective psychosis, where the paper studied 32, 27 and 8; the six controls and one FEsz patient it left out for matching are missing, so its analyses of the full sample cannot be repeated on the same participants (major). There are no T2w or BOLD images, cortical surfaces, HCP-MMP parcellations or grey matter volumes, so the source analysis can only be approximated and the volume results cannot be tested (major); the T1w images are on three grids (0.7 mm in 43, 1 mm in 16, 0.8 mm in one), and no file says how they were resampled. In snapshots 1.0.0 and 1.0.1 the continuation files of the recordings split at 2 GB are missing (none of 46 in 1.0.0, one in 1.0.1), so the end of most recordings is absent there, which 1.0.2 fixes (major). The other findings on the data are minor. The 46 files named run-02 are not second runs but continuations of run-01, which BIDS would name split-01 and split-02. The recording of 2268A stops after 1324 tones (442 s), as its continuation file is not in the snapshot. For 11 of 60 participants the MEG date in `derivatives/participants.csv` is 1 to 44 days earlier than in `scans.tsv` and the recording's header, so the durations of illness and medication of the 9 patients among them may be too short; with the days corrected, the correlation with the duration of illness in FEsz is -0.46 and that claim would be reproduced. There are no `events.tsv` or `channels.tsv` files, the trigger codes are given only in the README, and the electrodes for eye movements and heart beat are typed in some recordings and not in others. Recordings have 1500 tones, six of them 1324 to 1489, where the paper states 1600, and 52 of 60 are sampled at 3000 Hz, where it states 1000. `VariableKey.csv` describes the positive and negative PANSS scores as the scales of Shafer (2019), but in all 34 patients they are the sums of the original scales that the paper cites. In the paper, the t tests of duration MMN per hemisphere are printed with 56 degrees of freedom where 50 is expected, Table 3 prints the same right PBelt values for duration as for pitch MMN, and the Discussion gives pitch effect sizes of .03 and .04 where the Results give .33 and .43. The questions put to the paper's authors are which sensors entered the inverse solution, whether the standard was subtracted before or after it, which value of a vertex was averaged, whether the log10 was taken of the window mean or of the time course, which regularisation, depth weighting and dSPM scaling were used, and whether the dataset's 26 and 26 are the matched sample.

The author's points on the protocol: the five-seed rule is not feasible when the randomness sits in a 45-minute preprocessing step, and five seeds were first run on three participants only; it has no check that a seed takes effect, such as running twice and comparing, which would have caught the ignored seed; file identifiers in the header are impractical for 167 files, and the checksums were printed in a data-check cell; it has no rule for fixing the pipeline after seeing results, and both cases were disclosed; it does not cover readings that cannot be the paper's but match some of its values, and they were shown without deciding an outcome; it is unclear whether full-sample claims should be tested or blocked when a few participants are missing, and they were tested with the deviation stated; it gives no guidance on a missing supplement, which the notebook says was not available; it is unclear how to record problems found only in older dataset versions, and `versions` and `fixed_in` were used; and conclusions inside the hashed notebook mean that correcting one sentence forces another full 45-minute run.

The summary, `summaries/lopezcaballero-2023-01.md`:

The paper's central finding held up in this data, though narrowly: the mismatch negativity to duration changes was reduced in left auditory cortex in early schizophrenia-spectrum psychosis, with a moderate effect (d = 0.577 against 0.61). The response to pitch changes was not significantly reduced, as reported, but this depends on which sensors are used, which the paper does not state. The right hemisphere showed a nearly equal effect and neighbouring auditory areas were also reduced, so the deficit looks less confined. The reduction across all first-episode patients was not significant, possibly because the dataset lacks seven participants. Longer illness went with smaller right-hemisphere responses, as reported; grey matter results could not be tested without the volumes.

## End of run

14 turns, 1 minutes, $1.51 at API prices, result: success.
