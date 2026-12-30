# rockhill-2024 · recorder · run 52761904435

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "== $f"; cat "$f"; done; echo; cat docs/pilot-notes/knierim-2000-02.md | head -3; ls transcripts/rockhill-2024 summaries | head -40; python tools/readme_row.py rockhill-2024
```

**Agent calls Bash**

```bash
cat attempts/rockhill-2024-01.yaml
```

**Agent calls Bash**

```bash
cat claims/rockhill-2024.yaml; grep -n -B12 -A25 'ds005415' targets/dandisets.json
```

```
<persisted-output>
Output too large (37.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4690f97c-51cc-4895-be98-d3ffa798c2ba/tool-results/bshvnabt6.txt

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

```
<persisted-output>
Output too large (87.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4690f97c-51cc-4895-be98-d3ffa798c2ba/tool-results/btcbkiq0t.txt

Preview (first 2KB):
schema_version: 3
id: rockhill-2024-01
datasets:
- archive: openneuro
  id: ds005415
  version: 1.0.0
  doi: 10.18112/openneuro.ds005415.v1.0.0
  relation: primary
paper: doi:10.1371/journal.pone.0313155
date: 2026-12-30
entry: rockhill-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

```
<persisted-output>
Output too large (42.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4690f97c-51cc-4895-be98-d3ffa798c2ba/tool-results/bpybquujn.txt

Preview (first 2KB):
# Claims for Rockhill et al. (2024), PLOS ONE, "Investigating the Triple Code Model in numerical
# cognition using stereotactic electroencephalography", on OpenNeuro ds005415.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11614211), in
# paper/10.1371-journal.pone.0313155.txt: abstract, Introduction, Methods, Results, legends of
# Figures 1 to 9, Table 1, Discussion. The one supporting file (s001.docx) is the response to
# reviewers, with small copies of earlier figures; it was read for method details only and no
# claim comes from it. No PDF was supplied, so the published figures were not seen. What only
# they show (the names and accuracies of the best contacts, the per-region colours) is not known
# here, and every claim rests on the text and the legends.
#
# Code read. github.com/alexrockhill/numbers, commit ccbf7103c0feff096f03bf6c2566906398e47948
# (2024-08-19), which the Methods link for the task. It holds the jsPsych task (tasks/numbers) and
# also the analysis: params.py, utils.py (loading, rejection, spectrograms), 02_find_ch_pos.py
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/rockhill-2024 && for f in *-report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (41.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4690f97c-51cc-4895-be98-d3ffa798c2ba/tool-results/bbjlzks84.txt

Preview (first 2KB):
=== answer-report.md
There was one question. It is answered, and the claims file did not change.

**`fig3-significant-contact-counts`** (should sound onset be time zero for spoken numbers and beeps?): the claim stands, and onset stays a variant.
- **Methods:** "-1 s prior to number stimulus presentation to 1 s afterward" does not say whether a sound is timed from its start or its end.
- **Results:** for beeps, the text settles it with "before the end of the audio presentation at 0 s".
- **Spoken numbers:** the text gives no time zero, so this rests on the linked code. `00_ieeg_preprocessing.py` moves the "Cue" event to the end of the sound for both formats, and the classifier uses "Cue".
- **The attempt's counts:** onset giving counts closer to the printed ones is a result from the data, not evidence of what the paper says. The attempt can show the onset variant and raise the difference with the paper's authors.

The same answer covers the other claims on spoken numbers and beeps, including `fig5a-6a-left-putamen-best-subcortical`.

`tools/claims_check.py` reports 28 claims, 28 quotes and 0 problems. Only `questions/rockhill-2024.yaml` was edited, and nothing was committed.
=== author-answers-report.md
The reader's answer changed no outcome. The claims file stands as it was, and all 28 claims have the same outcome as before.

I re-ran the full entry. The run and the entry's checks pass with 0 errors, and the handover is built in `executed/rockhill-2024/handover/`. Nothing is committed or pushed, and I did not verify my own work.
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4690f97c-51cc-4895-be98-d3ffa798c2ba/tool-results/bshvnabt6.txt"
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
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4690f97c-51cc-4895-be98-d3ffa798c2ba/tool-results/btcbkiq0t.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: rockhill-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds005415
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds005415.v1.0.0
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0313155
10	date: 2026-12-30
11	entry: rockhill-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1307 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4690f97c-51cc-4895-be98-d3ffa798c2ba/tool-results/bpybquujn.txt",
 "allow_large": true
}
```

```
1	# Claims for Rockhill et al. (2024), PLOS ONE, "Investigating the Triple Code Model in numerical
2	# cognition using stereotactic electroencephalography", on OpenNeuro ds005415.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The version of record from PubMed Central (PMC11614211), in
7	# paper/10.1371-journal.pone.0313155.txt: abstract, Introduction, Methods, Results, legends of
8	# Figures 1 to 9, Table 1, Discussion. The one supporting file (s001.docx) is the response to
9	# reviewers, with small copies of earlier figures; it was read for method details only and no
10	# claim comes from it. No PDF was supplied, so the published figures were not seen. What only
11	# they show (the names and accuracies of the best contacts, the per-region colours) is not known
12	# here, and every claim rests on the text and the legends.
13	#
14	# Code read. github.com/alexrockhill/numbers, commit ccbf7103c0feff096f03bf6c2566906398e47948
15	# (2024-08-19), which the Methods link for the task. It holds the jsPsych task (tasks/numbers) and
16	# also the analysis: params.py, utils.py (loading, rejection, spectrograms), 02_find_ch_pos.py
17	# (contact labels), 08_PCA_SVM_classifier.py (classification), 09_plot_classifier.py (Figure 3
18	# counts, region maps, feature maps, best contacts). The history before the commit cf10e1d
19	# ("publication version") was read where the final code and the text disagree.
20	#
[... 573 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4690f97c-51cc-4895-be98-d3ffa798c2ba/tool-results/bbjlzks84.txt",
 "allow_large": true
}
```

```
1	=== answer-report.md
2	There was one question. It is answered, and the claims file did not change.
3	
4	**`fig3-significant-contact-counts`** (should sound onset be time zero for spoken numbers and beeps?): the claim stands, and onset stays a variant.
5	- **Methods:** "-1 s prior to number stimulus presentation to 1 s afterward" does not say whether a sound is timed from its start or its end.
6	- **Results:** for beeps, the text settles it with "before the end of the audio presentation at 0 s".
7	- **Spoken numbers:** the text gives no time zero, so this rests on the linked code. `00_ieeg_preprocessing.py` moves the "Cue" event to the end of the sound for both formats, and the classifier uses "Cue".
8	- **The attempt's counts:** onset giving counts closer to the printed ones is a result from the data, not evidence of what the paper says. The attempt can show the onset variant and raise the difference with the paper's authors.
9	
10	The same answer covers the other claims on spoken numbers and beeps, including `fig5a-6a-left-putamen-best-subcortical`.
11	
12	`tools/claims_check.py` reports 28 claims, 28 quotes and 0 problems. Only `questions/rockhill-2024.yaml` was edited, and nothing was committed.
13	=== author-answers-report.md
14	The reader's answer changed no outcome. The claims file stands as it was, and all 28 claims have the same outcome as before.
15	
16	I re-ran the full entry. The run and the entry's checks pass with 0 errors, and the handover is built in `executed/rockhill-2024/handover/`. Nothing is committed or pushed, and I did not verify my own work.
17	
18	## The question and its answer
19	
20	**Question (`fig3-significant-contact-counts`):** should the start of a sound count as time zero for spoken numbers and beeps, either as a separate reading or as the adopted one?
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -n 45 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4690f97c-51cc-4895-be98-d3ffa798c2ba/tool-results/bpybquujn.txt | grep -n -A40 'catalystneuro\|ds005415' ; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds005415' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(json.dumps(x,indent=1)[:3000]); return
        for k,v in x.items():
            if 'ds005415' in k: print(k,json.dumps(v,indent=1)[:3000])
            else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
cat summaries/README.md summaries/a[bdgik]*-01.md; git status --short; head -3 docs/pilot-notes/knierim-2000-02.md
tail -n 5 attempts/rockhill-2024-01.yaml
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
None of the paper's main findings could be tested in this data, because the dataset lacks the recordings behind them. That covers the larger cAMP responses to PGE1 and forskolin in non-raft membrane, the higher basal cAMP there, and the stronger effects of PDE2 and PDE4 inhibition near the membrane than i
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -l '5415' targets | head; grep -n -i -A25 '5415"' targets/dandisets.json | head -60; head -c 1500 targets/dandisets.json; grep -rn 'catalystneuro' docs/agents/recorder.md tools/*.py | head; tail -n 25 questions/rockhill-2024.yaml; ls attempts | grep rockhill; grep -n "not listed\|no entry\|CatalystNeuro" docs/pilot-notes/a*.md | head -5; awk '{print length}' docs/pilot-notes/abramson-2023-01.md | sort -n | tail -1
```

```
targets/openneuro.json
targets/dryad.json
targets/zenodo.json
targets/sparc.json
targets/ebrains.json
targets/physionet.json
targets/osf.json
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
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
for t in json.load(open('targets/openneuro.json'))['targets']:
    if 'ds005415' in json.dumps(t): print(json.dumps(t,indent=1))
E
cat > $TMPDIR/n.txt <<'E'
Fourteen claims reproduced on the dataset, five partially and nine not reproduced; none is blocked. Seventeen outcomes rest on an assumption, among them that the inter-trial window is 0.5 s mirrored to 2 s, that an area's value is that of its best label, that a contact's value for all formats is the lowest of its four accuracies and that a significant time-frequency point comes from the one-sample cluster test, and six are marked seed sensitive. The first verification round agreed with 27 of the 28 outcomes and gave `fig7b-arabic-spectral-features` as partially reproduced; the author kept reproduced, as the protocol takes the outcome under the claim's own seed. The second round agreed with all 28, and nothing was proposed after it, so there was no third round. It pins version 1.0.0, the only published snapshot. The paper, Rockhill et al., "Investigating the Triple Code Model in numerical cognition using stereotactic electroencephalography" (PLOS ONE, doi:10.1371/journal.pone.0313155), records sEEG in 13 adults with epilepsy who passively see or hear numbers as Arabic numerals, dots, spoken numbers and beeps, classifies stimulus against inter-trial spectrograms at each contact with PCA and a linear SVM, and reports 74 contacts significant for all four formats in a fronto-parietal-temporal network that matches the Triple Code Model. The claims were written from the version of record and the linked code (alexrockhill/numbers at commit ccbf710), without the published figures, so the names and accuracies of the best contacts and the region colours could not be compared. Every claim could be tested, but on 12 of the 13 participants and 2,403 of 2,567 contacts, after three corrections to the event times. Mean accuracies are above chance in every format (0.5476 to 0.6429), but the counts of significant contacts are 337 for Arabic numerals, 269 for beeps, 792 for spoken numbers and 215 for dots against 360, 781, 962 and 342, and only Arabic numerals match. 22 contacts are significant for all four formats against 74, 16 of them in sub-83; with the other inter-trial window, an unrepeated 2 s, there are 66, which matches as a fraction. The network claim reproduces, with 7 frontal, 7 parietal and 7 temporal contacts of the 22, and would be partial without sub-83. No left lingual and no right parietal contact is significant for all four formats, so the two claims on the regions of Figure 4A fail, and the three best contacts are all in sub-83, in left supramarginal and superior temporal cortex. The left putamen has no significant contact of 13 for beeps and ranks third among subcortical structures for spoken numbers. Theta and beta do not generally increase as the paper says, and beta for spoken numbers goes from decreases to increases, the opposite of the paper. Among the claims that reproduce, `fig6b-spoken-top-three-contacts` does so only through ties, by 455 of 3,276 choices among 28 contacts at an accuracy of 1.000, the frontal and parietal lobes in the Arabic numeral and dots region claims pass almost by construction, as an area counts by its best label, `fig8a-dots-right-parietal-lower` rests over all contacts on a negligible difference (0.572 against 0.575) and `fig9-below-30hz-above-chance` cannot fail once significant contacts have points in these bands. The author asked a reader one question, in `questions/rockhill-2024.yaml`, whether the onset of a sound should be time zero; the answer kept the end of the sound, and no outcome changed. Timed from the onset, spoken numbers reach 973 contacts and beeps 681, and five outcomes would change, all towards the paper. Round 1 found that the lobe comparison for dots set the left parietal lobe's best label against the pooled means of the other lobes, that the choice of cluster test had to be stated as an assumption and that the contacts the paper's code lists as epileptogenic were not mentioned; in reply these were corrected or disclosed, and every claim was also run without sub-83 and without the listed contacts, the latter changing no outcome. In the same revision the author found that rounding decided whether trials exactly at the rejection threshold were kept; they are now always kept, which changed `fig7b-arabic-top-three-contacts` from not reproduced to partially reproduced. Round 2 found nine statements to correct, among them that no single best contact for dots shows all three spectral features, when sub-92 LOLES2 does, and none changed an outcome. The first full run took 48.4 minutes, with peak memory of about 3.8 GB in development, and the re-run after round 1 took 45 minutes. No run failed, but counts of significant contacts shifted by at most two between machines, which the author puts down to rounding that depends on the processor.

The event times in events.tsv are not on the clock of the EDF recordings in 11 of the 12 participants whose recording can be read, all but sub-84 (critical): the first fixation is filed at 5.0 s, while the photodiode channel shows it 10.2 to 487.6 s later, and the times appear to come from a cropped copy of each recording. With the times as filed 1.2% to 4.3% of contacts classify a format, against 8.9% to 33.0% with them corrected. In sub-82, 83, 84, 85, 86, 90 and 91 the event named as the fixation's onset is at the onset of the stimulus, so every event of these participants is about 1.1 s late once the clock is corrected (critical). In sub-84 the events are one trial out of step with the behaviour table (critical): none of 175 fixation events agrees with the row of the same rank and 174 agree with the next row, and as 137 of the 174 rows change format, formats, sounds and responses are given to the wrong trials. The EDF recording of sub-80 is truncated, with 99 s of the 1,141 s its header gives, so the participant's 164 contacts cannot be analysed (major). The other findings on the data are minor. The sample column of sub-92's events counts at 1000 Hz while its recording is at 2000 Hz, units in channels.tsv are n/a or V for seven participants where the EDF headers say microvolts, EKG and reserve channels are typed as SEEG and the one that carries the photodiode is not named, there is no participants.tsv with age and sex and no description of the columns of the events and behaviour tables, and a format of written number words and, in sub-90, 91 and 92, a letter format are described in neither the README nor the paper. The stimulus follows the fixation by 1.09 to 1.12 s, where the paper has a uniform 0.5 to 1.5 s, the next fixation follows the stimulus's end by a median of 2.43 s with little spread, where the paper has 1.5 to 3.5 s, and there are 20 to 39 trials per format in every participant, where the paper has 40. The final version of the published code uses 20 principal components, a window of -0.25 to 0.75 s and five formats, where the Methods have 50 components, -1 to 1 s and four formats. The Methods give 2,482 contacts and the Results 2,567, and the files hold exactly 2,567 usable contacts. The questions put to the paper's authors are how the inter-trial window was made as long as the 2 s stimulus window, whether the figures for spoken numbers and beeps have time zero at the end of the sound, whether the deposited event times were the ones analysed, what the maps for all formats show, how an area's value is taken from the map and which test marks a point as significant, whether the contacts listed as epileptogenic were part of the analysis, and whether the parietal lobe in the results on dots includes the postcentral gyrus.

The author's points on the protocol: it says to trust the data but not whether a correction of event times this large is a deviation, and it was recorded as a deviation and a finding with the result on the filed times shown; it has no general rule for outcomes reached only through ties, and the claims file was followed, with the number of agreeing choices reported; seeds are defined per claim, though many claims share one computation, and the seeds of one Figure 3 claim and one Figure 9 claim were used; five seeds for every reading do not fit in 60 minutes, so the alternative inter-trial window and the pooled-formats reading were run under the first seed only; the claims file gives two forms of one reading for `fig8a-dots-left-parietal-best` that disagree, and both were run and the outcome marked as assumed; finding cells are to load only what they need, but showing a clock error means streaming a whole recording, so those cells show two participants and the `sanity` cell covers all; and it does not cover claims true by construction, such as `fig9-below-30hz-above-chance`, whose outcome was kept and the weakness stated in the notes.
E
python3 - <<'E'
import os,textwrap
p=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
out='# rockhill-2024, Rockhill et al. 2024\n\n'+'\n\n'.join(textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in p)+'\n'
open('docs/pilot-notes/rockhill-2024-01.md','w').write(out)
s="""The paper's main findings hold up only in part in this data. Number trials could be told from the periods between them in all four formats, and contacts responding to every format lay in the reported fronto-parietal-temporal network, though most came from one patient. The engagement of both parietal lobes across formats, the lead of left parietal and lingual cortex, and the left putamen's strong response to spoken numbers and beeps did not reproduce. The most likely reason is that the paper leaves open how it built its between-trial comparison window and timed its sounds. Increases in high-frequency power gave the highest accuracy, as reported, but only 22 contacts responded to all formats, against 74 in the paper."""
open('summaries/rockhill-2024-01.md','w').write(s+'\n')
print(len(s.split()))
t=(out+s).lower()
print('rather' in t,'—' in t,'–' in t,'**' in t)
E
cat docs/pilot-notes/rockhill-2024-01.md; git status --short docs summaries entries attempts claims
```

```
<persisted-output>
Output too large (47.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4690f97c-51cc-4895-be98-d3ffa798c2ba/tool-results/ba9ireceq.txt

Preview (first 2KB):
{
 "id": "ds005415",
 "name": "Numbers",
 "url": "https://openneuro.org/datasets/ds005415/versions/1.0.0",
 "doi": "10.18112/openneuro.ds005415.v1.0.0",
 "published_version": "1.0.0",
 "git_commit": "f3785fcd2f4b4d7a4df9b29a0b0266755f2a0626",
 "versions": 1,
 "latest": true,
 "published": "2024-10-25",
 "license": "CC0",
 "bids_version": "1.9.9",
 "modalities": [
  "ieeg",
  "mri"
 ],
[... 94 more lines not kept]
```

**Agent**

Both files are drafted. I'm tightening a few phrases and checking the CatalystNeuro field and the word count.

**Agent calls Bash**

```bash
python3 - <<'E'
import os,textwrap,json
for t in json.load(open('targets/openneuro.json'))['targets']:
    if t.get('id')=='ds005415': print('catalystneuro:',t.get('catalystneuro'))
p=open(os.environ['TMPDIR']+'/n.txt').read()
def r(a,b):
    global p
    assert p.count(a)==1,a
    p=p.replace(a,b)
r("No left lingual and no right parietal contact is","No left lingual, left inferior parietal or right parietal contact is")
r("(0.572 against 0.575) and `fig9","(0.572 against 0.575) and reverses when postcentral cortex is counted as parietal, and `fig9")
r("which matches as a fraction. The network","which matches as a fraction. The cut on the image that the final code uses in place of the cluster test would change six of the nine outcomes on time-frequency points. The network")
out='# rockhill-2024, Rockhill et al. 2024\n\n'+'\n\n'.join(textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in p.strip().split('\n\n'))+'\n'
open('docs/pilot-notes/rockhill-2024-01.md','w').write(out)
f='summaries/rockhill-2024-01.md'; s=open(f).read()
a="the left putamen's strong response to spoken numbers and beeps did"
assert a in s
s=s.replace(a,"the left putamen as the best subcortical site for spoken numbers and beeps did")
open(f,'w').write(s)
t=(out+s).lower(); print(len(s.split()),[w in t for w in('rather','—','–','**')])
E
git status --short docs summaries entries attempts claims; cat docs/pilot-notes/rockhill-2024-01.md summaries/rockhill-2024-01.md
```

```
catalystneuro: []
121 [False, False, False, False]
?? docs/pilot-notes/rockhill-2024-01.md
?? summaries/rockhill-2024-01.md
# rockhill-2024, Rockhill et al. 2024

Fourteen claims reproduced on the dataset, five partially and nine not
reproduced; none is blocked. Seventeen outcomes rest on an assumption, among
them that the inter-trial window is 0.5 s mirrored to 2 s, that an area's value
is that of its best label, that a contact's value for all formats is the lowest
of its four accuracies and that a significant time-frequency point comes from
the one-sample cluster test, and six are marked seed sensitive. The first
verification round agreed with 27 of the 28 outcomes and gave
`fig7b-arabic-spectral-features` as partially reproduced; the author kept
reproduced, as the protocol takes the outcome under the claim's own seed. The
second round agreed with all 28, and nothing was proposed after it, so there
was no third round. It pins version 1.0.0, the only published snapshot. The
paper, Rockhill et al., "Investigating the Triple Code Model in numerical
cognition using stereotactic electroencephalography" (PLOS ONE,
doi:10.1371/journal.pone.0313155), records sEEG in 13 adults with epilepsy who
[... 107 more lines not kept]
```

**Agent**

The summary is 121 words, just over the limit, so I'm trimming it.

**Agent calls Bash**

```bash
python3 - <<'E'
f='summaries/rockhill-2024-01.md'; s=open(f).read()
for a,b in [("Number trials could be told from the periods between them in all four formats, and","Numbers in all four formats could be told from the periods between trials, and"),("The most likely reason is that the paper leaves open how it built its between-trial comparison window and timed its sounds.","The most likely reason is that the paper leaves open how it built its between-trial window and timed its sounds."),("the left putamen as the best subcortical site for spoken numbers and beeps did","the left putamen as the best subcortical site for sounds did"),]:
    assert a in s; s=s.replace(a,b)
open(f,'w').write(s); print(len(s.split())); print(s)
E
```

```
116
The paper's main findings hold up only in part in this data. Numbers in all four formats could be told from the periods between trials, and contacts responding to every format lay in the reported fronto-parietal-temporal network, though most came from one patient. The engagement of both parietal lobes across formats, the lead of left parietal and lingual cortex, and the left putamen as the best subcortical site for sounds did not reproduce. The most likely reason is that the paper leaves open how it built its between-trial window and timed its sounds. Increases in high-frequency power gave the highest accuracy, as reported, but only 22 contacts responded to all formats, against 74 in the paper.
```

**Agent**

# rockhill-2024, Rockhill et al. 2024

Fourteen claims reproduced on the dataset, five partially and nine not reproduced; none is blocked. Seventeen outcomes rest on an assumption, among them that the inter-trial window is 0.5 s mirrored to 2 s, that an area's value is that of its best label, that a contact's value for all formats is the lowest of its four accuracies and that a significant time-frequency point comes from the one-sample cluster test, and six are marked seed sensitive. The first verification round agreed with 27 of the 28 outcomes and gave `fig7b-arabic-spectral-features` as partially reproduced; the author kept reproduced, as the protocol takes the outcome under the claim's own seed. The second round agreed with all 28, and nothing was proposed after it, so there was no third round. It pins version 1.0.0, the only published snapshot. The paper, Rockhill et al., "Investigating the Triple Code Model in numerical cognition using stereotactic electroencephalography" (PLOS ONE, doi:10.1371/journal.pone.0313155), records sEEG in 13 adults with epilepsy who passively see or hear numbers as Arabic numerals, dots, spoken numbers and beeps, classifies stimulus against inter-trial spectrograms at each contact with PCA and a linear SVM, and reports 74 contacts significant for all four formats in a fronto-parietal-temporal network that matches the Triple Code Model. The claims were written from the version of record and the linked code (alexrockhill/numbers at commit ccbf710), without the published figures, so the names and accuracies of the best contacts and the region colours could not be compared. Every claim could be tested, but on 12 of the 13 participants and 2,403 of 2,567 contacts, after three corrections to the event times. Mean accuracies are above chance in every format (0.5476 to 0.6429), but the counts of significant contacts are 337 for Arabic numerals, 269 for beeps, 792 for spoken numbers and 215 for dots against 360, 781, 962 and 342, and only Arabic numerals match. 22 contacts are significant for all four formats against 74, 16 of them in sub-83; with the other inter-trial window, an unrepeated 2 s, there are 66, which matches as a fraction. The cut on the image that the final code uses in place of the cluster test would change six of the nine outcomes on time-frequency points. The network claim reproduces, with 7 frontal, 7 parietal and 7 temporal contacts of the 22, and would be partial without sub-83. No left lingual, left inferior parietal or right parietal contact is significant for all four formats, so the two claims on the regions of Figure 4A fail, and the three best contacts are all in sub-83, in left supramarginal and superior temporal cortex. The left putamen has no significant contact of 13 for beeps and ranks third among subcortical structures for spoken numbers. Theta and beta do not generally increase as the paper says, and beta for spoken numbers goes from decreases to increases, the opposite of the paper. Among the claims that reproduce, `fig6b-spoken-top-three-contacts` does so only through ties, by 455 of 3,276 choices among 28 contacts at an accuracy of 1.000, the frontal and parietal lobes in the Arabic numeral and dots region claims pass almost by construction, as an area counts by its best label, `fig8a-dots-right-parietal-lower` rests over all contacts on a negligible difference (0.572 against 0.575) and reverses when postcentral cortex is counted as parietal, and `fig9-below-30hz-above-chance` cannot fail once significant contacts have points in these bands. The author asked a reader one question, in `questions/rockhill-2024.yaml`, whether the onset of a sound should be time zero; the answer kept the end of the sound, and no outcome changed. Timed from the onset, spoken numbers reach 973 contacts and beeps 681, and five outcomes would change, all towards the paper. Round 1 found that the lobe comparison for dots set the left parietal lobe's best label against the pooled means of the other lobes, that the choice of cluster test had to be stated as an assumption and that the contacts the paper's code lists as epileptogenic were not mentioned; in reply these were corrected or disclosed, and every claim was also run without sub-83 and without the listed contacts, the latter changing no outcome. In the same revision the author found that rounding decided whether trials exactly at the rejection threshold were kept; they are now always kept, which changed `fig7b-arabic-top-three-contacts` from not reproduced to partially reproduced. Round 2 found nine statements to correct, among them that no single best contact for dots shows all three spectral features, when sub-92 LOLES2 does, and none changed an outcome. The first full run took 48.4 minutes, with peak memory of about 3.8 GB in development, and the re-run after round 1 took 45 minutes. No run failed, but counts of significant contacts shifted by at most two between machines, which the author puts down to rounding that depends on the processor.

The event times in events.tsv are not on the clock of the EDF recordings in 11 of the 12 participants whose recording can be read, all but sub-84 (critical): the first fixation is filed at 5.0 s, while the photodiode channel shows it 10.2 to 487.6 s later, and the times appear to come from a cropped copy of each recording. With the times as filed 1.2% to 4.3% of contacts classify a format, against 8.9% to 33.0% with them corrected. In sub-82, 83, 84, 85, 86, 90 and 91 the event named as the fixation's onset is at the onset of the stimulus, so every event of these participants is about 1.1 s late once the clock is corrected (critical). In sub-84 the events are one trial out of step with the behaviour table (critical): none of 175 fixation events agrees with the row of the same rank and 174 agree with the next row, and as 137 of the 174 rows change format, formats, sounds and responses are given to the wrong trials. The EDF recording of sub-80 is truncated, with 99 s of the 1,141 s its header gives, so the participant's 164 contacts cannot be analysed (major). The other findings on the data are minor. The sample column of sub-92's events counts at 1000 Hz while its recording is at 2000 Hz, units in channels.tsv are n/a or V for seven participants where the EDF headers say microvolts, EKG and reserve channels are typed as SEEG and the one that carries the photodiode is not named, there is no participants.tsv with age and sex and no description of the columns of the events and behaviour tables, and a format of written number words and, in sub-90, 91 and 92, a letter format are described in neither the README nor the paper. The stimulus follows the fixation by 1.09 to 1.12 s, where the paper has a uniform 0.5 to 1.5 s, the next fixation follows the stimulus's end by a median of 2.43 s with little spread, where the paper has 1.5 to 3.5 s, and there are 20 to 39 trials per format in every participant, where the paper has 40. The final version of the published code uses 20 principal components, a window of -0.25 to 0.75 s and five formats, where the Methods have 50 components, -1 to 1 s and four formats. The Methods give 2,482 contacts and the Results 2,567, and the files hold exactly 2,567 usable contacts. The questions put to the paper's authors are how the inter-trial window was made as long as the 2 s stimulus window, whether the figures for spoken numbers and beeps have time zero at the end of the sound, whether the deposited event times were the ones analysed, what the maps for all formats show, how an area's value is taken from the map and which test marks a point as significant, whether the contacts listed as epileptogenic were part of the analysis, and whether the parietal lobe in the results on dots includes the postcentral gyrus.

The author's points on the protocol: it says to trust the data but not whether a correction of event times this large is a deviation, and it was recorded as a deviation and a finding with the result on the filed times shown; it has no general rule for outcomes reached only through ties, and the claims file was followed, with the number of agreeing choices reported; seeds are defined per claim, though many claims share one computation, and the seeds of one Figure 3 claim and one Figure 9 claim were used; five seeds for every reading do not fit in 60 minutes, so the alternative inter-trial window and the pooled-formats reading were run under the first seed only; the claims file gives two forms of one reading for `fig8a-dots-left-parietal-best` that disagree, and both were run and the outcome marked as assumed; finding cells are to load only what they need, but showing a clock error means streaming a whole recording, so those cells show two participants and the `sanity` cell covers all; and it does not cover claims true by construction, such as `fig9-below-30hz-above-chance`, whose outcome was kept and the weakness stated in the notes.

---

The paper's main findings hold up only in part in this data. Numbers in all four formats could be told from the periods between trials, and contacts responding to every format lay in the reported fronto-parietal-temporal network, though most came from one patient. The engagement of both parietal lobes across formats, the lead of left parietal and lingual cortex, and the left putamen as the best subcortical site for sounds did not reproduce. The most likely reason is that the paper leaves open how it built its between-trial window and timed its sounds. Increases in high-frequency power gave the highest accuracy, as reported, but only 22 contacts responded to all formats, against 74 in the paper.

## End of run

14 turns, 2 minutes, $1.29 at API prices, result: success.
