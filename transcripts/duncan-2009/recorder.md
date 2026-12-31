# duncan-2009 · recorder · run 52890117026

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo === ROW; python tools/readme_row.py duncan-2009; ls transcripts/duncan-2009 summaries | head -50; wc attempts/duncan-2009-01.yaml claims/duncan-2009.yaml transcripts/duncan-2009/*-report.md; grep -n -B3 -A25 'ds000107' targets/dandisets.json | head -80
```

**Agent calls Bash**

```bash
cat attempts/duncan-2009-01.yaml
```

**Agent calls Bash**

```bash
cat claims/duncan-2009.yaml
```

```
<persisted-output>
Output too large (37.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2c8cd7f-d144-4052-9596-382d604af46f/tool-results/bz7mdoodj.txt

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
<persisted-output>
Output too large (44.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2c8cd7f-d144-4052-9596-382d604af46f/tool-results/bqtkcav8b.txt

Preview (first 2KB):
# Claims for Duncan et al. (2009), "Consistency and variability in
# functional localisers", NeuroImage, doi:10.1016/j.neuroimage.2009.03.014.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC2686646, JATS flattened), with the
# Methods, Tables 1 to 3 and all figure legends. The text cites no supplement. No PDF was
# supplied and the figure images could not be fetched, so what only the images show was not
# read: the bar heights of Figure 2D and which pairs carry its asterisk, and in Figure 3 the
# mean ratios at Z > 2.3 and Z > 3.09 and the white numbers of included subjects. No claim
# gives a value for these. The dataset was not looked at beyond its title on OpenNeuro, "Word
# and object processing".
#
# Code: the paper links no analysis code. It names FSL 4.0 and Freesurfer, third-party tools.
# None was read, so nothing below is settled by code.
[... 16 more lines not kept]
```

```
<persisted-output>
Output too large (81.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2c8cd7f-d144-4052-9596-382d604af46f/tool-results/bwa9xmdwf.txt

Preview (first 2KB):
schema_version: 3
id: duncan-2009-01
datasets:
- archive: openneuro
  id: ds000107
  version: '00001'
  doi: 10.18112/openneuro.ds000107.v00001
  relation: primary
paper: doi:10.1016/j.neuroimage.2009.03.014
date: '2026-12-30'
entry: duncan-2009
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/duncan-2009/author-report.md; head -5 docs/pilot-notes/knierim-2000-02.md | cut -c1-300
```

```
The attempt on Duncan et al. (2009) is finished: 17 claims reproduced, 13 partially reproduced, 1 not reproduced and 1 blocked. `entry.py check` gives 0 errors, the final clean run passed, and the handover files are built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes
(A) means the outcome rests on a stated assumption.

| Claim | Outcome | Main numbers (paper in brackets) |
|---|---|---|
| behav-accuracy | reproduced | hits 0.833 (0.791), false alarms 0.0110 (0.011) |
| behav-dprime-category | reproduced (A) | F(3,132) = 156.9; words against objects p = 0.756 |
| behav-dprime-no-run-effect | reproduced (A) | p = 0.841; interaction p = 0.813 |
| behav-rt-category | reproduced | F(3,123) = 6.50, p = 0.0004 |
| behav-rt-no-run-effect | reproduced (A) | p = 0.870; interaction p = 0.364 |
| group-words-ventral-peak | reproduced | (-43, -51, -15), Z 8.41 (-42, -50, -20; 7.7) |
| group-objects-ventral-peak | partial | (-39, -48, -19), Z 9.54 (-40, -58, -20; 7.9) |
| group-ventral-objects-words-equal | reproduced (A) | Z 2.67; 3.50 to 3.62 without a high-pass filter, which would fail |
| group-objects-lateral-peak | partial | place matches, Z 8.67 (7.5) |
| group-words-lateral-peak | partial | place matches, Z 8.56 (6.9) |
| group-lateral-objects-over-words | partial | Z 7.93 (5.9) |
| words-over-consonants-group-only | reproduced (A) | group Z 5.23; 20 of 49 subjects have no active voxel |
| inter-words-all-have-peak | reproduced | lowest Z 3.24 (3.5) |
[... 75 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2c8cd7f-d144-4052-9596-382d604af46f/tool-results/bz7mdoodj.txt"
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
[... 558 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p attempts/duncan-2009-01.yaml
```

```
- 0.011
  notes: The hit rate is 0.833 (0.791 +/- 0.079) and the false alarm rate 0.0110 (0.011 +/- 0.0011), over 45
    subjects. The two readings of which press belongs to which trial give the same assignment for every trial,
    and could not differ, as no recorded time is later than 999 ms. Hit rates run from 0.51 to 0.98 over subjects.
  deviations:
  - The 45 subjects with responses in both runs are used. The paper had 39. sub-41's second run is cut off
    after 339 of 384 trials.
- claim: behav-dprime-category
  outcome: reproduced
  notebook: reproduce_duncan_2009.ipynb
  output: claim:behav-dprime-category
  assumed: true
  notes: 'Category has F(3,132) = 156.9, p = 2.4e-43, and scrambled objects have the lowest d'' (2.35 and 2.37).
    Words and objects do not differ (difference -0.019, t(44) = -0.31, p = 0.756). The other two treatments
    of rates of 0 and 1 give the same (p = 0.586 and 0.967 for words against objects). Question for the authors:
    how were hit and false alarm rates of 0 and 1 treated before d'' was computed?'
  deviations:
  - The 45 subjects with responses in both runs are used. The paper had 39. sub-41's second run is cut off
    after 339 of 384 trials.
  - Assumed that rates of 0 and 1 are replaced by 1/(2N) and 1 - 1/(2N), as the criterion says. The paper does
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,1000p attempts/duncan-2009-01.yaml
```

```
<persisted-output>
Output too large (38.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2c8cd7f-d144-4052-9596-382d604af46f/tool-results/bejl1674i.txt

Preview (first 2KB):
    Z brought down for this.
  - All 49 subjects of the dataset are used. The paper reports 45 and does not say which. For sub-43, whose
    events files hold two passes, the pass that fits the images better is used, set to its own start.
  - 'Assumed where the readings of M1, M2 and M4 disagree: a 100 s high-pass filter, FSL''s default, as "Data
    processing was carried out using FSL 4.0" (Methods, Functional imaging, paragraph 2); 1 mm voxels, as the
    printed peaks have odd coordinates; the gyri named under Regions-of-interest; grey matter from the standard
    template, as the masks "were drawn in standard space". The choice was made on the paper''s text. The first
    author run reported making it before scoring, and no dated record shows that. All 24 combinations are shown.'
- claim: intra-peaks-same-place
  outcome: partially_reproduced
  notebook: reproduce_duncan_2009.ipynb
  output: claim:intra-peaks-same-place
  measured:
  - 16.5
  - 16.5
  assumed: true
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1000,1600p attempts/duncan-2009-01.yaml; ls -la transcripts/duncan-2009
```

```
kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 2. The full executed notebook with its conclusions, the README and the attempt record after
    the first revision. The report is transcripts/duncan-2009/verifier-2-report.md, and its cell numbers are
    those of the notebook it was given. It agreed with all 32 outcomes and with the three critical ratings,
    and found no misreading of the paper in the claims file, so no question was added for a reader. No outcome
    changed in reply and none is proposed to change. In reply to its list of sentences the outputs did not
    support, the text was corrected (cells 0, 50, 70, 89 and 126 of that notebook, and findings 9 and 11),
    and output was added. The checks of round 1 (Z corrected, label 23, choices of 45 subjects) now cover every
    imaging claim. The choices of 45 are approximate for the group maps, where FLAME was run at the eight voxels
    that least squares ranks highest. For the ventral peak for objects this matched FLAME over the whole mask
    in 11 of 12 choices checked. The notebook also prints a comparison of the two passes of sub-43's events,
    the steps at which the overlap rises, the start of each pass and the memory used. Not done, as no file
    can show it, were the order of the runs, the 45 subjects the paper used and the time at which the adopted
    reading was chosen.
  results:
  - claim: behav-accuracy
    agrees: true
    outcome: reproduced
    reason: I agree with all 32 outcomes, applying the claims file's criteria to the printed values.
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(ls transcripts/duncan-2009/*-report.md | grep -v author-report); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (30.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2c8cd7f-d144-4052-9596-382d604af46f/tool-results/bi4xc3lzt.txt

Preview (first 2KB):
=== transcripts/duncan-2009/author-revise-1-report.md
The round 1 revision of `duncan-2009-01` is finished. The count is now 18 claims reproduced, 12 partially reproduced, 1 not reproduced and 1 blocked. The clean run of the entry passed in 37 minutes, `entry.py check` gives 0 errors, and nothing is committed.

## Outcomes that changed
The verifier agreed with all 32 outcomes. Following up its question about sub-43's event timing (problem 8) showed an error of mine: that subject's events files hold two overlapping passes, and I had used the wrong one. The other pass explains the images better in both runs (0.53 against 0.44, and 0.52 against 0.36). Correcting it shifted most imaging numbers slightly and moved two borderline claims:

| Claim | Before | Now | Why |
|---|---|---|---|
| `inter-words-distance-to-group` | not reproduced | reproduced | 13.736 mm, where the lower limit is 13.7; all 24 readings agree |
| `intra-peak-distance` | partially reproduced | not reproduced | 8.57 and 7.43 mm, both just outside tolerance |

Neither is robust. For `intra-peak-distance`, 21 of the 24 readings reproduce the claim. I kept the reading adopted at the start so as not to pick one after seeing the results.

## Added or corrected
- **Inflated Z values:** each imaging claim is also shown with Z corrected for its excess spread on noise. This would make `inter-words-all-have-peak` and `fig3b-contiguous-highest-threshold` partial, and `froi-missing-at-highest-threshold` reproduced.
- **Objects against words in the ventral region:** the contrast at the printed peak is Z = 4.56, and only 6 of 24 readings now reproduce the claim. The outcome stays reproduced because the criterion tests it at the peak found here, but the text calls it fragile.
[... 4 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2c8cd7f-d144-4052-9596-382d604af46f/tool-results/bejl1674i.txt"
}
```

```
1	    Z brought down for this.
2	  - All 49 subjects of the dataset are used. The paper reports 45 and does not say which. For sub-43, whose
3	    events files hold two passes, the pass that fits the images better is used, set to its own start.
4	  - 'Assumed where the readings of M1, M2 and M4 disagree: a 100 s high-pass filter, FSL''s default, as "Data
5	    processing was carried out using FSL 4.0" (Methods, Functional imaging, paragraph 2); 1 mm voxels, as the
6	    printed peaks have odd coordinates; the gyri named under Regions-of-interest; grey matter from the standard
7	    template, as the masks "were drawn in standard space". The choice was made on the paper''s text. The first
8	    author run reported making it before scoring, and no dated record shows that. All 24 combinations are shown.'
9	- claim: intra-peaks-same-place
10	  outcome: partially_reproduced
11	  notebook: reproduce_duncan_2009.ipynb
12	  output: claim:intra-peaks-same-place
13	  measured:
14	  - 16.5
15	  - 16.5
16	  assumed: true
17	  notes: 'Per 45 subjects, 16.5 for words and 16.5 for objects have run peaks within 3 mm on each axis (reading
18	    b), against 17 +/- 1.7 and 11 +/- 1.1. By distance (reading a) the counts are 9.2 and 8.3. The readings
19	    divide: 4 reproduce the claim, 9 do so in part and 11 do not. With label 23 in the ventral outline and
20	    the rest as adopted the claim is not reproduced (20.2 for words and 16.5 for objects). The open details
[... 562 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2c8cd7f-d144-4052-9596-382d604af46f/tool-results/bi4xc3lzt.txt"
}
```

```
1	=== transcripts/duncan-2009/author-revise-1-report.md
2	The round 1 revision of `duncan-2009-01` is finished. The count is now 18 claims reproduced, 12 partially reproduced, 1 not reproduced and 1 blocked. The clean run of the entry passed in 37 minutes, `entry.py check` gives 0 errors, and nothing is committed.
3	
4	## Outcomes that changed
5	The verifier agreed with all 32 outcomes. Following up its question about sub-43's event timing (problem 8) showed an error of mine: that subject's events files hold two overlapping passes, and I had used the wrong one. The other pass explains the images better in both runs (0.53 against 0.44, and 0.52 against 0.36). Correcting it shifted most imaging numbers slightly and moved two borderline claims:
6	
7	| Claim | Before | Now | Why |
8	|---|---|---|---|
9	| `inter-words-distance-to-group` | not reproduced | reproduced | 13.736 mm, where the lower limit is 13.7; all 24 readings agree |
10	| `intra-peak-distance` | partially reproduced | not reproduced | 8.57 and 7.43 mm, both just outside tolerance |
11	
12	Neither is robust. For `intra-peak-distance`, 21 of the 24 readings reproduce the claim. I kept the reading adopted at the start so as not to pick one after seeing the results.
13	
14	## Added or corrected
15	- **Inflated Z values:** each imaging claim is also shown with Z corrected for its excess spread on noise. This would make `inter-words-all-have-peak` and `fig3b-contiguous-highest-threshold` partial, and `froi-missing-at-highest-threshold` reproduced.
16	- **Objects against words in the ventral region:** the contrast at the printed peak is Z = 4.56, and only 6 of 24 readings now reproduce the claim. The outcome stays reproduced because the criterion tests it at the peak found here, but the text calls it fragile.
17	- **Peak anatomy for words:** I ran the approximate sulcal atlas test the verifier pointed to. The atlas surface did not follow the subjects' own folds well enough, so the claim stays blocked, with the c
[... 288 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2c8cd7f-d144-4052-9596-382d604af46f/tool-results/bqtkcav8b.txt"
}
```

```
1	# Claims for Duncan et al. (2009), "Consistency and variability in
2	# functional localisers", NeuroImage, doi:10.1016/j.neuroimage.2009.03.014.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC2686646, JATS flattened), with the
8	# Methods, Tables 1 to 3 and all figure legends. The text cites no supplement. No PDF was
9	# supplied and the figure images could not be fetched, so what only the images show was not
10	# read: the bar heights of Figure 2D and which pairs carry its asterisk, and in Figure 3 the
11	# mean ratios at Z > 2.3 and Z > 3.09 and the white numbers of included subjects. No claim
12	# gives a value for these. The dataset was not looked at beyond its title on OpenNeuro, "Word
13	# and object processing".
14	#
15	# Code: the paper links no analysis code. It names FSL 4.0 and Freesurfer, third-party tools.
16	# None was read, so nothing below is settled by code.
17	#
18	# Data the paper used
19	# - 45 healthy, right-handed, monolingual English speakers (23 M, 22 F; 19 to 38 years, mean 25).
20	#   The paper reports no exclusions from the imaging analyses. If the dataset holds another
[... 764 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if 'ds000107' in [str(v) for v in o.values()] or any('ds000107' in str(v) for v in o.values() if isinstance(v,str)): print(json.dumps(o,indent=1)[:3000]); return
        for k,v in o.items():
            if 'ds000107' in k: print(k,json.dumps(v,indent=1)[:3000])
            else: w(v)
    elif isinstance(o,list):
        for x in o:w(x)
w(d)
E
for f in aksenov-2026-01 abramson-2023-01 aminoff-2015-01; do echo "== $f"; cat summaries/$f.md; done; cat summaries/README.md; grep -n "^ *- claim: \|^  outcome\|assumed: true" attempts/duncan-2009-01.yaml | grep -c "assumed: true"
```

```
== aksenov-2026-01
The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delta result needed each LFP file's bands paired with their own recording's PO2, as the deposited files pair them with another experiment's. The single-neuron counts match only in part, as the paper leaves the defining time window open, and the cluster result cannot separate participation from cluster size. The model of how much synchrony multi-unit activity needs did not reproduce under the reading taken. Bulk activity was tested without multi-unit data, which is not deposited.
== abramson-2023-01
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
== aminoff-2015-01
The paper's central finding largely holds up in this data: learned associations between shapes raise activity in scene-selective brain regions, and their activity patterns resemble those for scenes. Identity associations also raised activity in some regions, where the paper found no significant effect, but this depends on region borders the paper does not specify. The whole-brain overlap with scenes did not reproduce, as the association map was empty at the pap
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "ds000107\|duncan-2009\|2009.03.014" targets/dandisets.json | cut -c1-500; python3 -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d), list(d)[:8] if isinstance(d,dict) else d[0])"; grep -rln "ds000107" targets docs README.md | head; grep -n "openneuro\|OPENNEURO" targets/dandisets.json | head -3; git status --short | head; sed -n 1,30p docs/agents/recorder.md; grep -n -i "Duncan.*Devlin\|Pattamadilok" transcripts/duncan-2009/*-report.md attempts/duncan-2009-01.yaml claims/duncan-2009.yaml | head -3
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
targets/openneuro.json
3725:     "doi": "10.18112/openneuro.ds003374.v1.1.1",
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
You record a finished attempt in the reproduction registry, checked out in the current directory. The attempt on paper `{key}` (data: {dataset}) is `{attempt}` (entry `entries/{entry}`), and it has been through its verification rounds. Do not change the attempt, its claims or its entry.

1. Write the attempt's notes in a new file, `docs/pilot-notes/{attempt}.md`, headed `# {folder}, <first author's surname> et al. <year>` (for a repeat attempt, say so in the heading, as `docs/pilot-notes/knierim-2000-02.md` does). Change no other file but the summary of step 2. First read the five notes added most recently (`git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5`): yours follows their shape, length and tone. Write it from these sources only: `attempts/{attempt}.yaml`, the claims file in `{claims}`, the reports in `transcripts/{folder}/` (`author-report.md` and the `-report.md` files after it), and the entry for this dataset in `targets/dandisets.json`, whose `catalystneuro` field says whether CatalystNeuro converted it.
   - First paragraph: the outcome counts as `python tools/readme_row.py {folder}` prints them (it changes nothing), whether the verification rounds agreed, and in a sentence or two what the paper is and which claims could and could not be tested.
   - Second paragraph: the findings about the dataset, the most consequential first. If the `catalystneuro` field is not empty, open with "The dataset was converted by CatalystNeuro (<repository>)." Keep every number you give exactly as the record states it.
   - Last paragraph: the author's points on the protocol, from the author's report, as one sentence listing them.
   - Anything unusual about how the run w
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 36,46p attempts/duncan-2009-01.yaml; for i in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -60 | xargs grep -l -i openneuro | head -3); do echo "== $i"; head -c 900 $i; echo; grep -n -i "catalystneuro" $i; done
```

```
Exit code 1
    (version id AA_medONXBi0Hdml4a6rvtCcbwgkO5p1), _pial.surf.gii (MypxH_gR5jc8Wxr0Ird.LfegEiTWP207), _atlas-Destrieux2009_dseg.label.gii
    (EtkuI3BUzlhTtYD7QgvLEEU66BSAUexm) and _atlas-Desikan2006_seg-aparc_desc-original_dseg.label.gii (2imFnYak.24iOxhT3.MIDo2USOv9aXKK)
outcomes:
- claim: behav-accuracy
  outcome: reproduced
  notebook: reproduce_duncan_2009.ipynb
  output: claim:behav-accuracy
  measured:
  - 0.833
  - 0.011
  notes: The hit rate is 0.833 (0.791 +/- 0.079) and the false alarm rate 0.0110 (0.011 +/- 0.0011), over 45
== docs/pilot-notes/anjum-2024-01.md
# anjum-2024, Anjum et al. 2024

Seventeen claims reproduced on the dataset, nine partially and three not
reproduced, and nine are blocked for missing data. Four outcomes rest on an
assumption: `fig2a-beta-power` and `fig2a-theta-power`, that band power is not
divided by the total power of the spectrum (S-a), and `fig2d-frequency-ranges`
and `table2-moca-pd-and-controls`, that the parameter search maximizes the
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/duncan-2009-01.md <<'E'
# duncan-2009, Duncan et al. 2009

Eighteen claims reproduced on the dataset, twelve partially and one not
reproduced, and one is blocked as `not_runnable`. Fifteen outcomes rest on an
assumption: for six it is the adopted reading of the imaging details the paper
leaves open (a 100 s high-pass filter, 1 mm voxels, a mask of the named gyri,
grey matter from the template), run in all 24 combinations, and for three it is
that run 1 was acquired first. Both verification rounds agreed with all 32
outcomes the record had at the time; two changed between them, and nothing was
proposed after the second, so there was no third round. It pins version 00001.
The paper, Duncan et al., "Consistency and variability in functional
localisers" (NeuroImage, doi:10.1016/j.neuroimage.2009.03.014), scans 45
subjects twice in one session on a one-back task with words, objects, scrambled
objects and consonant strings, and reports how far the peaks for words in left
ventral and for objects in left lateral occipito-temporal cortex vary between
subjects and between runs, and that the overlap of active voxels between runs
falls as the threshold rises. The claims were written from the full text without
the figure images, and the paper links no code. Every claim could be tested but
`inter-words-peak-anatomy`, which needs sulcal labels by eye or from FreeSurfer;
an approximation with an average surface fitted its place better than 6 mm to
either side in only 30 of 48 subjects, where 80% was asked, and was not taken as
a test. All 49 subjects of the dataset are used in the imaging claims, and FSL
4.0 is replaced by its algorithms written in Python with ANTs for registration,
which leaves first-level Z values on simulated noise 11 to 15% too spread with
the filter. The five behavioural claims reproduce (hit rate 0.833 against 0.791,
false alarms 0.0110 against 0.011). The group peak for words is at (-43, -51,
-15) with Z = 8.38, within tolerance; the ventral peak for objects lies 10 mm in
front of the printed one, and the lateral peaks are in place but with Z of 8.86
and 8.56 against 7.5 and 6.9. That objects and words do not differ in the
ventral region is fragile: Z is 2.71 at the peak found here, but 4.56 at the
printed peak, and only 6 of 24 readings give the outcome. Overlap falls at every
threshold step, from 0.706 to 0.284 for words and from 0.750 to 0.280 for
objects, but at the lowest threshold it is above the paper's 0.64 and 0.60.
`intra-peak-distance` is not reproduced, with run peaks 8.57 mm apart for words
and 7.43 mm for objects against 7.4 and 8.3; the adopted reading is the only one
of the 24 that gives this, and 21 reproduce both values. The scale of
first-level Z decides three outcomes: with Z divided by its spread on noise,
`inter-words-all-have-peak` and `fig3b-contiguous-highest-threshold` would be
partial and `froi-missing-at-highest-threshold` reproduced. Round 1 asked for a
check of the event timing of sub-43, which showed that the author had used the
wrong one of two passes; correcting it moved `inter-words-distance-to-group`
from not reproduced to reproduced (13.736 mm, where the lower limit is 13.7) and
`intra-peak-distance` from partial to not reproduced. It also found that run
order is unverified and that the inflated Z had not been carried into any claim.
Round 2 found sentences the outputs did not support, among them that objects
exceed words in most other places of the ventral mask, which were corrected, and
in reply the choices of 45 of the 49 subjects were extended to every imaging
claim; in 34% of them the run by threshold interaction for objects in
`active-voxels-no-run-effect` falls below 0.05. The author asked a reader no
questions. The final run took 35 minutes on four cores at first, over the
ten-minute aim, and 43 minutes at the end. During development some registrations
were off by up to 13 mm and two damaged BOLD files would not load, both handled.

In every events file with stimulus names, three of the four `trial_type` labels
are on the wrong condition (critical): trials labelled Objects show consonant
strings, those labelled Scrambled objects show names of objects and those
labelled Consonant strings show scrambled pictures, so an analysis that uses
`trial_type` gets the wrong contrasts; only the stimulus column shows the error,
and its header is "0" with no description. In sub-42 and sub-49 the events files
of runs 1 and 2 are exchanged with respect to the images, as the other run's
events explain 0.51 to 0.59 of the variance of the best voxels against 0.23 to
0.34 (critical). sub-16 and sub-21 have the same T1 file, which fits sub-16's
functional images, so sub-21's own scan is missing (critical). The two events
files of sub-43 hold 768 rows each, two overlapping passes of the list with
onsets from -75.1 to 815.7 s and no stimulus or response columns, and the pass
that starts at 0 is not the one that fits the images; sub-41's run 2 events file
stops after 339 of 384 trials (major). The BOLD files of sub-13 run 1 and sub-18
run 2 fail their gzip checksum, though they match the archive's own checksums,
and 13 voxel values in the first are impossible (major). Run 1 has the same
stimulus list in the same order in all 48 subjects with stimulus names, where
the paper says half saw it in run 2, and no file gives acquisition times, so
effects of run order cannot be told from effects of the list (major). The
dataset holds 49 subjects against the paper's 45, with nothing to say which 45
and no `participants.tsv`; 45 subjects have responses in both runs, where the
paper has 39 with usable ones (minor). The events columns named 0, 1, 2 and 3
are not described, and runs have 163 to 166 volumes where the paper says 164
(minor). In the paper, 16 s of fixation is said to come between blocks, while
the recorded onsets have four blocks back to back and then about 16 s of
fixation, the only timing that fits the printed run length. The questions put to
the paper's authors are which filter, voxel size, mask outline and segmented
image were used, how hit and false alarm rates of 0 and 1 were treated, when a
subject was excluded for lack of activation and how the contiguous region was
built, what test, and where, showed no difference between objects and words, how
peaks were given anatomical labels, and whether the lists were counterbalanced
and which run came first.

The author's points on the protocol: it does not say what to do when the paper's
software (FSL) cannot be locked, and its steps were rewritten and recorded as a
deviation; it does not say how to weigh many crossed readings, here 24, or 48
with the exclusion rule, so one adopted reading decides even when 22 of 24
disagree with it, as they did for the words distance in the first version; there
is no flag for results at a tolerance limit, and the notes say it; the criterion
of the words distance has no partial grade; it does not say which subjects to
use when the dataset has more than the paper, and all 49 were used, with the 45
that have responses in both runs as a check; the seed rule covers generators but
not registration software, so ANTs' seed was fixed and a deterministic
segmentation written; and `not_runnable` does not clearly cover labelling by
eye, and was used with an explanation.
E
cat > summaries/duncan-2009-01.md <<'E'
The paper's main findings hold up in part in this data: words and objects activate left occipito-temporal cortex in every subject, and the overlap between two runs of the same localiser falls steadily as the statistical threshold rises. Overlap at the most lenient threshold was higher than reported, about 0.7 against 0.6. The reported distances between a subject's peaks in the two runs did not reproduce, most likely because the paper does not state its filter and voxel size; most other plausible settings did match. Individual peaks for words were as far from the group peak as reported, by a narrow margin. Which sulcus or gyrus those peaks fall in could not be tested, as it needs labelling by eye or FreeSurfer.
E
wc -w summaries/duncan-2009-01.md; grep -n -i "rather\|—\|–\|\*\*" docs/pilot-notes/duncan-2009-01.md summaries/duncan-2009-01.md; awk 'length>80' docs/pilot-notes/duncan-2009-01.md; git status --short docs summaries
grep -n "assumed: true" -B12 attempts/duncan-2009-01.yaml | grep "claim:"; grep -c "Assumed where the readings of M1" attempts/duncan-2009-01.yaml
```

```
122 summaries/duncan-2009-01.md
?? docs/pilot-notes/duncan-2009-01.md
?? summaries/duncan-2009-01.md
52-- claim: behav-dprime-category
55-  output: claim:behav-dprime-category
66-- claim: behav-dprime-no-run-effect
69-  output: claim:behav-dprime-no-run-effect
84-  output: claim:behav-rt-category
92-- claim: behav-rt-no-run-effect
95-  output: claim:behav-rt-no-run-effect
145-- claim: group-ventral-objects-words-equal
148-  output: claim:group-ventral-objects-words-equal
233-- claim: words-over-consonants-group-only
236-  output: claim:words-over-consonants-group-only
270-- claim: inter-words-rostrocaudal-spread
273-  output: claim:inter-words-rostrocaudal-spread
354-- claim: inter-objects-peak-anatomy
357-  output: claim:inter-objects-peak-anatomy
379-- claim: inter-objects-distance-to-group
382-  output: claim:inter-objects-distance-to-group
[... 15 more lines not kept]
```

**Agent**

The notes are written. The summary is a few words over the 120-word limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/duncan-2009-01.md <<'E'
The paper's main findings hold up in part in this data: every subject has a peak for words and for objects in left occipito-temporal cortex, and the overlap between two runs of the same localiser falls steadily as the statistical threshold rises. Overlap at the most lenient threshold was higher than reported. The reported distances between a subject's peaks in the two runs did not reproduce, most likely because the paper does not state its filter and voxel size; 21 of 24 plausible settings did match. Individual peaks for words lay about as far from the group peak as reported, by a narrow margin. Which sulcus or gyrus they fall in could not be tested, as it needs labelling by eye or FreeSurfer.
E
wc -w summaries/duncan-2009-01.md; cat docs/pilot-notes/duncan-2009-01.md
```

```
123 summaries/duncan-2009-01.md
# duncan-2009, Duncan et al. 2009

Eighteen claims reproduced on the dataset, twelve partially and one not
reproduced, and one is blocked as `not_runnable`. Fifteen outcomes rest on an
assumption: for six it is the adopted reading of the imaging details the paper
leaves open (a 100 s high-pass filter, 1 mm voxels, a mask of the named gyri,
grey matter from the template), run in all 24 combinations, and for three it is
that run 1 was acquired first. Both verification rounds agreed with all 32
outcomes the record had at the time; two changed between them, and nothing was
proposed after the second, so there was no third round. It pins version 00001.
The paper, Duncan et al., "Consistency and variability in functional
localisers" (NeuroImage, doi:10.1016/j.neuroimage.2009.03.014), scans 45
subjects twice in one session on a one-back task with words, objects, scrambled
objects and consonant strings, and reports how far the peaks for words in left
ventral and for objects in left lateral occipito-temporal cortex vary between
subjects and between runs, and that the overlap of active voxels between runs
falls as the threshold rises. The claims were written from the full text without
the figure images, and the paper links no code. Every claim could be tested but
`inter-words-peak-anatomy`, which needs sulcal labels by eye or from FreeSurfer;
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/duncan-2009-01.md <<'E'
The paper's main findings hold up in part in this data: every subject has a peak for words and for objects in left occipito-temporal cortex, and overlap between two runs of the same localiser falls steadily as the statistical threshold rises. Overlap at the most lenient threshold was higher than reported. The reported distances between a subject's peaks in the two runs did not reproduce, most likely because the paper does not state its filter and voxel size; 21 of 24 plausible settings did match. Individual peaks for words lay about as far from the group peak as reported, by a narrow margin. Their sulcus or gyrus could not be tested, as that needs labelling by eye or FreeSurfer.
E
wc -w summaries/duncan-2009-01.md; git status --short docs summaries
```

```
119 summaries/duncan-2009-01.md
?? docs/pilot-notes/duncan-2009-01.md
?? summaries/duncan-2009-01.md
```

**Agent**

`ds000107` has no entry in `targets/dandisets.json`, so there is no `catalystneuro` field to read, and the notes say nothing about who converted the dataset. Both files are written, and nothing is committed.

**`docs/pilot-notes/duncan-2009-01.md`**

# duncan-2009, Duncan et al. 2009

Eighteen claims reproduced on the dataset, twelve partially and one not reproduced, and one is blocked as `not_runnable`. Fifteen outcomes rest on an assumption: for six it is the adopted reading of the imaging details the paper leaves open (a 100 s high-pass filter, 1 mm voxels, a mask of the named gyri, grey matter from the template), run in all 24 combinations, and for three it is that run 1 was acquired first. Both verification rounds agreed with all 32 outcomes the record had at the time; two changed between them, and nothing was proposed after the second, so there was no third round. It pins version 00001. The paper, Duncan et al., "Consistency and variability in functional localisers" (NeuroImage, doi:10.1016/j.neuroimage.2009.03.014), scans 45 subjects twice in one session on a one-back task with words, objects, scrambled objects and consonant strings, and reports how far the peaks for words in left ventral and for objects in left lateral occipito-temporal cortex vary between subjects and between runs, and that the overlap of active voxels between runs falls as the threshold rises. The claims were written from the full text without the figure images, and the paper links no code. Every claim could be tested but `inter-words-peak-anatomy`, which needs sulcal labels by eye or from FreeSurfer; an approximation with an average surface fitted its place better than 6 mm to either side in only 30 of 48 subjects, where 80% was asked, and was not taken as a test. All 49 subjects of the dataset are used in the imaging claims, and FSL 4.0 is replaced by its algorithms written in Python with ANTs for registration, which leaves first-level Z values on simulated noise 11 to 15% too spread with the filter. The five behavioural claims reproduce (hit rate 0.833 against 0.791, false alarms 0.0110 against 0.011). The group peak for words is at (-43, -51, -15) with Z = 8.38, within tolerance; the ventral peak for objects lies 10 mm in front of the printed one, and the lateral peaks are in place but with Z of 8.86 and 8.56 against 7.5 and 6.9. That objects and words do not differ in the ventral region is fragile: Z is 2.71 at the peak found here, but 4.56 at the printed peak, and only 6 of 24 readings give the outcome. Overlap falls at every threshold step, from 0.706 to 0.284 for words and from 0.750 to 0.280 for objects, but at the lowest threshold it is above the paper's 0.64 and 0.60. `intra-peak-distance` is not reproduced, with run peaks 8.57 mm apart for words and 7.43 mm for objects against 7.4 and 8.3; the adopted reading is the only one of the 24 that gives this, and 21 reproduce both values. The scale of first-level Z decides three outcomes: with Z divided by its spread on noise, `inter-words-all-have-peak` and `fig3b-contiguous-highest-threshold` would be partial and `froi-missing-at-highest-threshold` reproduced. Round 1 asked for a check of the event timing of sub-43, which showed that the author had used the wrong one of two passes; correcting it moved `inter-words-distance-to-group` from not reproduced to reproduced (13.736 mm, where the lower limit is 13.7) and `intra-peak-distance` from partial to not reproduced. It also found that run order is unverified and that the inflated Z had not been carried into any claim. Round 2 found sentences the outputs did not support, among them that objects exceed words in most other places of the ventral mask, which were corrected, and in reply the choices of 45 of the 49 subjects were extended to every imaging claim; in 34% of them the run by threshold interaction for objects in `active-voxels-no-run-effect` falls below 0.05. The author asked a reader no questions. The final run took 35 minutes on four cores at first, over the ten-minute aim, and 43 minutes at the end. During development some registrations were off by up to 13 mm and two damaged BOLD files would not load, both handled.

In every events file with stimulus names, three of the four `trial_type` labels are on the wrong condition (critical): trials labelled Objects show consonant strings, those labelled Scrambled objects show names of objects and those labelled Consonant strings show scrambled pictures, so an analysis that uses `trial_type` gets the wrong contrasts; only the stimulus column shows the error, and its header is "0" with no description. In sub-42 and sub-49 the events files of runs 1 and 2 are exchanged with respect to the images, as the other run's events explain 0.51 to 0.59 of the variance of the best voxels against 0.23 to 0.34 (critical). sub-16 and sub-21 have the same T1 file, which fits sub-16's functional images, so sub-21's own scan is missing (critical). The two events files of sub-43 hold 768 rows each, two overlapping passes of the list with onsets from -75.1 to 815.7 s and no stimulus or response columns, and the pass that starts at 0 is not the one that fits the images; sub-41's run 2 events file stops after 339 of 384 trials (major). The BOLD files of sub-13 run 1 and sub-18 run 2 fail their gzip checksum, though they match the archive's own checksums, and 13 voxel values in the first are impossible (major). Run 1 has the same stimulus list in the same order in all 48 subjects with stimulus names, where the paper says half saw it in run 2, and no file gives acquisition times, so effects of run order cannot be told from effects of the list (major). The dataset holds 49 subjects against the paper's 45, with nothing to say which 45 and no `participants.tsv`; 45 subjects have responses in both runs, where the paper has 39 with usable ones (minor). The events columns named 0, 1, 2 and 3 are not described, and runs have 163 to 166 volumes where the paper says 164 (minor). In the paper, 16 s of fixation is said to come between blocks, while the recorded onsets have four blocks back to back and then about 16 s of fixation, the only timing that fits the printed run length. The questions put to the paper's authors are which filter, voxel size, mask outline and segmented image were used, how hit and false alarm rates of 0 and 1 were treated, when a subject was excluded for lack of activation and how the contiguous region was built, what test, and where, showed no difference between objects and words, how peaks were given anatomical labels, and whether the lists were counterbalanced and which run came first.

The author's points on the protocol: it does not say what to do when the paper's software (FSL) cannot be locked, and its steps were rewritten and recorded as a deviation; it does not say how to weigh many crossed readings, here 24, or 48 with the exclusion rule, so one adopted reading decides even when 22 of 24 disagree with it, as they did for the words distance in the first version; there is no flag for results at a tolerance limit, and the notes say it; the criterion of the words distance has no partial grade; it does not say which subjects to use when the dataset has more than the paper, and all 49 were used, with the 45 that have responses in both runs as a check; the seed rule covers generators but not registration software, so ANTs' seed was fixed and a deterministic segmentation written; and `not_runnable` does not clearly cover labelling by eye, and was used with an explanation.

**`summaries/duncan-2009-01.md`**

The paper's main findings hold up in part in this data: every subject has a peak for words and for objects in left occipito-temporal cortex, and overlap between two runs of the same localiser falls steadily as the statistical threshold rises. Overlap at the most lenient threshold was higher than reported. The reported distances between a subject's peaks in the two runs did not reproduce, most likely because the paper does not state its filter and voxel size; 21 of 24 plausible settings did match. Individual peaks for words lay about as far from the group peak as reported, by a narrow margin. Their sulcus or gyrus could not be tested, as that needs labelling by eye or FreeSurfer.

## End of run

19 turns, 1 minutes, $1.18 at API prices, result: success.
