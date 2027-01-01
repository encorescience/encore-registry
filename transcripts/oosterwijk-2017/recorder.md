# oosterwijk-2017 · recorder · run 53128648082

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py oosterwijk-2017; ls -la transcripts/oosterwijk-2017 summaries | head -60; wc attempts/oosterwijk-2017-01.yaml claims/oosterwijk-2017.yaml transcripts/oosterwijk-2017/*.md; grep -n -A25 -B8 'ds002547' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/oosterwijk-2017.yaml
```

**Agent calls Bash**

```bash
cat attempts/oosterwijk-2017-01.yaml
```

```
<persisted-output>
Output too large (41.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2999b524-d6b2-40b1-9c05-27148f36161c/tool-results/bntjqo1jj.txt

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
Output too large (127KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2999b524-d6b2-40b1-9c05-27148f36161c/tool-results/bbl5jo8ef.txt

Preview (first 2KB):
schema_version: 3
id: oosterwijk-2017-01
datasets:
- archive: openneuro
  id: ds002547
  version: 1.1.0
  doi: 10.18112/openneuro.ds002547.v1.1.0
  relation: primary
paper: doi:10.1093/scan/nsx037
date: 2026-12-31
entry: oosterwijk-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 26 more lines not kept]
```

```
<persisted-output>
Output too large (61.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2999b524-d6b2-40b1-9c05-27148f36161c/tool-results/b9dx32r08.txt

Preview (first 2KB):
# Claims for Oosterwijk, Snoek, Rotteveel, Barrett & Scholte (2017), Social Cognitive and Affective
# Neuroscience, tested on OpenNeuro ds002547 (SharedStates).
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC5490677, JATS flattened to text), with Methods
# and legends, and its supplement (nsx037_supp.docx), text, tables and figure images. No PDF was supplied,
# and the images of the main figures were not. The numbers of Figure 3 are read from Supplementary Figure
# 5, whose upper row shows the same precision matrices, and from the notebook that drew Figure 3 (its cells
# are headed "Figure 3 (main text)"). Figures 1, 2, 4 and 5 were read through their legends and the text.
# Quotes marked in `source` as Supplementary come from the docx; to check them, extract its text and give
# it to tools/claims_check.py as a second text.
#
# Code read: github.com/lukassnoek/SharedStates at 8be60c7c (the analysis scripts, the notebooks with
# their printed outputs, the voxel tables, the Presentation scripts) and github.com/lukassnoek/skbold,
# branch SharedStates, at 8f791d72 (feature selection, voting, conversion of FEAT output), which the
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/oosterwijk-2017/*report.md
```

```
<persisted-output>
Output too large (45.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2999b524-d6b2-40b1-9c05-27148f36161c/tool-results/bjdhz0ohu.txt

Preview (first 2KB):
There was one question, and it led to a change in the claims file.

**`tables3-no-session-effect`: changed.** The claims file gave 14 subjects in session 1 and 6 in session 2, but the Session column of Supplementary Table 3 shows 13 and 7.
- **Check:** I recomputed the t-test from the table's printed scores. A split of 13 against 7 gives the paper's t(18) = 1.73, and no 14 against 6 split made by moving one subject does.
- **Edit:** I corrected the counts in the claim's `n` and in its criterion. The statement, quote, t, p and outcome rule are unchanged.

The question now has its `answer` and is marked `answered: 2026-12-31`. `tools/claims_check.py`, run on the article plus the supplement's extracted text, reports 33 claims, 33 quotes and 0 problems. Nothing was committed or pushed, and I did not look at the dataset's data or the attempt's notebooks.
There was one answered question. It corrected a number in the claims file but left the outcome unchanged: `tables3-no-session-effect` is still **not reproduced**.

## The question and its answer
- **Asked:** whether the group sizes should be 13 subjects in session 1 and 7 in session 2, where the claims file had 14 and 6.
- **Answer:** yes, the claims file had miscounted. The reader corrected the sizes in the statistics and the criterion. The statement, the quote, the paper's t and p, and the rule for the outcome are unchanged.
- **Effect on the test:** none, because the attempt already used the 13 and 7 split in `participants.tsv`. That split is no longer listed as a deviation.

## Outcome of the affected claim

[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2999b524-d6b2-40b1-9c05-27148f36161c/tool-results/bntjqo1jj.txt",
 "allow_large": true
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
[... 570 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2999b524-d6b2-40b1-9c05-27148f36161c/tool-results/bjdhz0ohu.txt",
 "allow_large": true
}
```

```
1	There was one question, and it led to a change in the claims file.
2	
3	**`tables3-no-session-effect`: changed.** The claims file gave 14 subjects in session 1 and 6 in session 2, but the Session column of Supplementary Table 3 shows 13 and 7.
4	- **Check:** I recomputed the t-test from the table's printed scores. A split of 13 against 7 gives the paper's t(18) = 1.73, and no 14 against 6 split made by moving one subject does.
5	- **Edit:** I corrected the counts in the claim's `n` and in its criterion. The statement, quote, t, p and outcome rule are unchanged.
6	
7	The question now has its `answer` and is marked `answered: 2026-12-31`. `tools/claims_check.py`, run on the article plus the supplement's extracted text, reports 33 claims, 33 quotes and 0 problems. Nothing was committed or pushed, and I did not look at the dataset's data or the attempt's notebooks.
8	There was one answered question. It corrected a number in the claims file but left the outcome unchanged: `tables3-no-session-effect` is still **not reproduced**.
9	
10	## The question and its answer
11	- **Asked:** whether the group sizes should be 13 subjects in session 1 and 7 in session 2, where the claims file had 14 and 6.
12	- **Answer:** yes, the claims file had miscounted. The reader corrected the sizes in the statistics and the criterion. The statement, the quote, the paper's t and p, and the rule for the outcome are unchanged.
13	- **Effect on the test:** none, because the attempt already used the 13 and 7 split in `participants.tsv`. That split is no longer listed as a deviation.
14	
15	## Outcome of the affected claim
16	
17	| Claim | Before | Now |
18	|---|---|---|
19	| `tables3-no-session-effect` | not reproduced | not reproduced |
20	
[... 463 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/oosterwijk-2017-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: oosterwijk-2017-01
3	datasets:
4	- archive: openneuro
5	  id: ds002547
6	  version: 1.1.0
7	  doi: 10.18112/openneuro.ds002547.v1.1.0
8	  relation: primary
9	paper: doi:10.1093/scan/nsx037
10	date: 2026-12-31
11	entry: oosterwijk-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1758 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/oosterwijk-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for Oosterwijk, Snoek, Rotteveel, Barrett & Scholte (2017), Social Cognitive and Affective
2	# Neuroscience, tested on OpenNeuro ds002547 (SharedStates).
3	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-31, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the article as served by PubMed Central (PMC5490677, JATS flattened to text), with Methods
7	# and legends, and its supplement (nsx037_supp.docx), text, tables and figure images. No PDF was supplied,
8	# and the images of the main figures were not. The numbers of Figure 3 are read from Supplementary Figure
9	# 5, whose upper row shows the same precision matrices, and from the notebook that drew Figure 3 (its cells
10	# are headed "Figure 3 (main text)"). Figures 1, 2, 4 and 5 were read through their legends and the text.
11	# Quotes marked in `source` as Supplementary come from the docx; to check them, extract its text and give
12	# it to tools/claims_check.py as a second text.
13	#
14	# Code read: github.com/lukassnoek/SharedStates at 8be60c7c (the analysis scripts, the notebooks with
15	# their printed outputs, the voxel tables, the Presentation scripts) and github.com/lukassnoek/skbold,
16	# branch SharedStates, at 8f791d72 (feature selection, voting, conversion of FEAT output), which the
17	# README names for the main analyses. SharedStates also holds a draft of the article and an excerpt of its
18	# Methods (two PDFs); they settle none of the details left open below. It holds no FEAT design file, no
19	# preprocessing script
20	# and no code for Supplementary Figure 2 (its notebook says that was an old MATLAB pipeline). The
[... 873 more lines not kept]
```

**Agent calls Bash**

```bash
grep -o -i '.\{0,300\}002547.\{0,900\}' targets/dandisets.json | head -c 3000; grep -rlE 'ds002547' targets | head; python3 -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d));x=d if isinstance(d,list) else list(d.values());print(str(x[0])[:600])"; cat summaries/README.md summaries/a[b-e]*.md; grep -c . questions/oosterwijk-2017.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/oosterwijk-2017-01.yaml'))
o=d['outcomes'];print(len(o),sum(bool(x.get('assumed')) for x in o),[x['claim'] for x in o if x.get('seed_sensitive')])
print([(x['claim']) for x in o if not x.get('assumed')])
E
```

```
targets/openneuro.json
<class 'dict'> 5
1
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
Most of the paper's main findings held up in this data: tuning a brain network model to each person improved its prediction of functional connectivity, and local inhibition, corrected for region size, was lower in tumor regions and higher outside them than in cont
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B12 -A25 'ds002547' targets/openneuro.json | head -80; python3 -c "
import json;d=json.load(open('targets/dandisets.json'));print({k:(type(v).__name__,str(v)[:300]) for k,v in d.items()})"; head -c 900 targets/openneuro.json; grep -n -i 'openneuro\|catalystneuro' docs/agents/recorder.md | head; cat questions/oosterwijk-2017.yaml
```

```
33806-     "doi": "10.1093/cercor/bhz218",
33807-     "title": "Learning in Visual Regions as Support for the Bias in Future Value-Driven Choice",
33808-     "relation": "metadata",
33809-     "resource_type": "JournalArticle",
33810-     "preprint": false,
33811-     "pmid": "31711119",
33812-     "pmcid": "PMC7175016"
33813-    }
33814-   ],
33815-   "catalystneuro": []
33816-  },
33817-  {
33818:   "id": "ds002547",
33819-   "name": "SharedStates",
33820:   "url": "https://openneuro.org/datasets/ds002547/versions/1.1.0",
33821:   "doi": "10.18112/openneuro.ds002547.v1.1.0",
33822-   "published_version": "1.1.0",
33823-   "git_commit": "fc68bfe95908ee65728c6974790894e92bd60e7f",
33824-   "versions": 3,
33825-   "latest": true,
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Thirteen claims reproduced on the dataset, twelve partially and six not reproduced, and two are blocked for missing data. Twenty-one outcomes rest on an assumption, most of them on first-level model details the paper does not give (a 100 s high-pass filter, no confound regressors and no temporal derivatives were assumed), and two are marked seed sensitive; 16 outcomes change with the filter, confounds or derivatives. The first verification round agreed with all 33 outcomes, but its points led the author to change two: `fig4-weight-regions` went from partially to not reproduced and `figs6-self-cross-uncorrelated` from not reproduced to reproduced. The second round agreed with all 33, four of them with low confidence, and nothing was proposed after it, so there was no third round. It pins version 1.1.0. The paper, by Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (Social Cognitive and Affective Neuroscience, 2017, doi:10.1093/scan/nsx037), trains a classifier on fMRI patterns of 20 subjects imagining their own actions, interoceptive sensations and situations, and reports that it decodes these classes and also which of them subjects attend to in images of other people. The claims were written from the full text, the supplement and the authors' code, without the images of the main figures. Every claim could be tested except the two on the subjects' success ratings. The images are the dataset's fMRIPrep output where the paper used FSL 5.0, FSL's models were rewritten in Python, and at most 4000 iterations were run where the paper has 100 000. All three classes are decoded above chance within the self-focused task (precision 0.582, 0.565 and 0.661 against 0.55, 0.55 and 0.67) and from the self-focused to the other-focused task, with no permuted mean out of 400 reaching the observed ones. Precision across tasks is 0.546, 0.553 and 0.541, 0.10 to 0.11 above the printed values under every seed and reading, so that claim is not reproduced; the cause is not established, and the effect of fMRIPrep's distortion correction was not tested. Of the ten claims on the univariate contrasts five reproduce and five are partial, with one or two named regions missing in each of the five, among them the insula for interoception over action and the hippocampus for situation in the self-focused task. The absence of the insula in the other-focused task is fragile, as 138 voxels are significant at z = 2.58 and 159 with motion parameters. The weight map of Figure 4 shows 4 of 16 regions with true and permuted runs of 4000 iterations, where 8 are needed for a partial outcome; the number grows with the iterations (1, 1 and 4 at 250, 1000 and 4000), and 100 000 were not run. The correlation between self- and cross-analysis scores is undecided at the threshold (r = 0.41, p = 0.071, and p = 0.049 over all five seeds), which is not evidence that there is none. One subject, sub-08, scores 0.308 in the self-analysis, below chance, though its runs match their own event files. Cross-analysis scores differ by session (p = 0.001) and by membership of the optimization set (p = 0.014), against the paper, but all 7 subjects tested in session 2 are also in the set, so these are not two separate failures, and both absences would be reproduced without a filter or with motion parameters. The best settings of the parameter search cannot be told apart, as subjects differ by more than the settings do, and its ICA step was not run. Round 1 found that the first Figure 4 result came from a null extrapolated to 100 000 iterations while the true weights had at most 1000, that maps in fMRIPrep's template were read with masks in FSL's space, that the 13 against 7 split of the optimization set had not been run and that some readings were missing; in reply runs of equal length, a transform between the templates, all eight possible splits and the other readings were added. Its factor for FSL's smoothness correction (1.067) was itself wrong, as the code applies 1.031, which round 2 confirmed. Round 2 found that the text explained the Figure 4 null wrongly and did not say that the two group effects overlap, and both were corrected. The author asked a reader one question, on the group sizes of `tables3-no-session-effect`, and the claims file was corrected from 14 and 6 to 13 and 7 with no outcome changed. An early run hit a one-hour limit and saved nothing, after which iterations and permutations were cut, and a later full run failed when GitHub's hourly limit for anonymous calls was used up, so the masks are now read from one archive of the same commit. The clean run took 67 minutes at first, 91 minutes after round 1 and about 70 minutes at the end.

The subjects' ratings of how many trials they executed successfully are not in the snapshot, nor in the authors' code repository, so the paper's test that the tasks were equally feasible for the three classes cannot be repeated (major). The other findings on the data are minor. 26 subjects are deposited where the paper reports 22; sub-10, sub-11, sub-14, sub-18 and sub-25 have no age and no validation session, and the files do not say why. The paper excluded one subject for movement over 3 mm within runs, but none of the subjects outside the validation set moved more than 1.31 mm within a run, so the exclusion cannot be identified. The optimization sessions are not marked: 12 validation subjects have a second session where the paper has 13 in the set, and sub-21, which has two sessions and no validation session, was taken as the thirteenth. sub-14 has no other-focused run and session 1 of sub-21 has no second self-focused run, although the README says that each session has all three. The events files name the class of a trial but not the sentence or image shown, so trials cannot be kept apart by stimulus in cross-validation. In the paper, Supplementary Table 3 marks 13 validation subjects as part of the optimization set where the authors' notebook uses 12; the Methods give blocks of six images where the supplement's instruction and the events files have five; and the Methods print a 64 x 64 matrix where the field of view and voxel size imply the 80 x 80 of the files. Supplementary Figure 1 prints F(2, 17) for a test whose error df is 57, Supplementary Figure 2 gives 5000 iterations where the Methods give 1000, Supplementary Figure 7 counts 90 and 120 training trials where the Methods and code leave 78 and 108, and the legend of Supplementary Figure 8 disagrees with the authors' notebook on which cross-analysis scores are significant. The voxel threshold is printed as 0.005 (z = 2.7), but a one-sided p of 0.005 is z = 2.58. In the paper's code, `main.py` selects voxels before standardizing them, where the Methods standardize first, and the deposited script for the other-to-self permutations fits on the self-focused data. The questions put to the paper's authors are which high-pass cutoff, confounds and derivatives the first-level models had; how many permuted runs and iterations stand behind Figure 4, and whether absolute values were taken before or after averaging; how the two self-focused runs were combined, whether normalization was linear or nonlinear and which voxel threshold was used; how many tests the Bonferroni correction covers; and how FIX was trained and what the other options were during the first step of the parameter search.

The author's points on the protocol: it does not say what to do when a criterion does not ask for the other readings of an open detail, and the main reading alone was run at first and the outcome marked as assumed; one seed per claim does not fit claims that share one expensive analysis, and they share the seed of the first; repeating a costly permutation test under four more seeds was not feasible, and the scores were repeated and the permutations split into quarters; it does not cover p-value bounds that too few permutations cannot resolve, and the count and the distance from chance in SDs were reported; the Figure 4 result depends systematically on the number of iterations, which the claims file calls only Monte Carlo error; the criterion's split of 13 against 7 for the optimization set cannot be formed from the dataset, and 12 against 8 was used; one step of the parameter search could not be run, and the claim was still judged, as that step could not change the outcome; listing the `id` of every file in the header is impractical for hundreds of files, and the second code cell prints them; the header table comes before the results and stays in the verifier's copy, so it says only "tested" or "blocked"; and the target of under ten minutes per notebook cannot be met for this analysis, though all three are under the limit of sixty.
E
{ echo "# oosterwijk-2017, Oosterwijk et al. 2017"; echo; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/oosterwijk-2017-01.md
cat > summaries/oosterwijk-2017-01.md <<'E'
The paper's main finding held up in this data: brain patterns from imagining one's own actions, bodily sensations and situations could be told apart, and a classifier trained on them also decoded which of these people attended to in others. Decoding across the two tasks was better than reported, with precision near 0.55 against about 0.44, for reasons not established. The regional activation contrasts largely matched, though some named regions were missing, among them the insula for self-focused sensations over actions. The map of regions with consistent classifier weights did not reproduce, most likely because far fewer iterations were run than in the paper. Participants' ratings of their own success could not be tested, as they are not in the dataset.
E
wc -w summaries/oosterwijk-2017-01.md; grep -n -iE '—|rather|\*\*' docs/pilot-notes/oosterwijk-2017-01.md summaries/oosterwijk-2017-01.md
python3 -c "
import json
print([t.get('catalystneuro') for t in json.load(open('targets/openneuro.json'))['targets'] if t['id']=='ds002547'])"
git status --short; cat docs/pilot-notes/oosterwijk-2017-01.md
```

```
121 summaries/oosterwijk-2017-01.md
[[]]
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
?? docs/pilot-notes/oosterwijk-2017-01.md
?? scripts
?? summaries/oosterwijk-2017-01.md
# oosterwijk-2017, Oosterwijk et al. 2017

Thirteen claims reproduced on the dataset, twelve partially and six not
reproduced, and two are blocked for missing data. Twenty-one outcomes rest on
an assumption, most of them on first-level model details the paper does not
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/Precision across tasks is 0.546, 0.553 and 0.541, 0.10 to 0.11 above the printed values under every seed and reading, so that claim is not reproduced;/Precision across tasks is 0.546, 0.553 and 0.541, 0.10 to 0.11 above the printed 0.45, 0.44 and 0.44, and outside tolerance under every seed and reading, so that claim is not reproduced;/' $TMPDIR/n.txt
{ echo "# oosterwijk-2017, Oosterwijk et al. 2017"; echo; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/oosterwijk-2017-01.md
sed -i 's/, as they are not in the dataset\./; they are not in the dataset./; s/The regional activation contrasts/Regional activation contrasts/; s/Decoding across the two tasks/Decoding across tasks/' summaries/oosterwijk-2017-01.md
grep -c 'printed 0.45' docs/pilot-notes/oosterwijk-2017-01.md; grep -n 'outside tolerance\|0.44 and 0.44' docs/pilot-notes/oosterwijk-2017-01.md; wc -w summaries/oosterwijk-2017-01.md; cat summaries/oosterwijk-2017-01.md; git status --short docs summaries; git diff --stat
```

```
1
28:above the printed 0.45, 0.44 and 0.44, and outside tolerance under every seed
117 summaries/oosterwijk-2017-01.md
The paper's main finding held up in this data: brain patterns from imagining one's own actions, bodily sensations and situations could be told apart, and a classifier trained on them also decoded which of these people attended to in others. Decoding across tasks was better than reported, with precision near 0.55 against about 0.44, for reasons not established. Regional activation contrasts largely matched, though some named regions were missing, among them the insula for self-focused sensations over actions. The map of regions with consistent classifier weights did not reproduce, most likely because far fewer iterations were run than in the paper. Participants' ratings of their own success could not be tested; they are not in the dataset.
?? docs/pilot-notes/oosterwijk-2017-01.md
?? summaries/oosterwijk-2017-01.md
```

**Agent**

I wrote both files and changed nothing else. ds002547 isn't in `targets/dandisets.json`. Its entry is in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes don't have the conversion sentence.

`docs/pilot-notes/oosterwijk-2017-01.md`:

# oosterwijk-2017, Oosterwijk et al. 2017

Thirteen claims reproduced on the dataset, twelve partially and six not reproduced, and two are blocked for missing data. Twenty-one outcomes rest on an assumption, most of them on first-level model details the paper does not give (a 100 s high-pass filter, no confound regressors and no temporal derivatives were assumed), and two are marked seed sensitive; 16 outcomes change with the filter, confounds or derivatives. The first verification round agreed with all 33 outcomes, but its points led the author to change two: `fig4-weight-regions` went from partially to not reproduced and `figs6-self-cross-uncorrelated` from not reproduced to reproduced. The second round agreed with all 33, four of them with low confidence, and nothing was proposed after it, so there was no third round. It pins version 1.1.0. The paper, by Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (Social Cognitive and Affective Neuroscience, 2017, doi:10.1093/scan/nsx037), trains a classifier on fMRI patterns of 20 subjects imagining their own actions, interoceptive sensations and situations, and reports that it decodes these classes and also which of them subjects attend to in images of other people. The claims were written from the full text, the supplement and the authors' code, without the images of the main figures. Every claim could be tested except the two on the subjects' success ratings. The images are the dataset's fMRIPrep output where the paper used FSL 5.0, FSL's models were rewritten in Python, and at most 4000 iterations were run where the paper has 100 000. All three classes are decoded above chance within the self-focused task (precision 0.582, 0.565 and 0.661 against 0.55, 0.55 and 0.67) and from the self-focused to the other-focused task, with no permuted mean out of 400 reaching the observed ones. Precision across tasks is 0.546, 0.553 and 0.541, 0.10 to 0.11 above the printed 0.45, 0.44 and 0.44, and outside tolerance under every seed and reading, so that claim is not reproduced; the cause is not established, and the effect of fMRIPrep's distortion correction was not tested. Of the ten claims on the univariate contrasts five reproduce and five are partial, with one or two named regions missing in each of the five, among them the insula for interoception over action and the hippocampus for situation in the self-focused task. The absence of the insula in the other-focused task is fragile, as 138 voxels are significant at z = 2.58 and 159 with motion parameters. The weight map of Figure 4 shows 4 of 16 regions with true and permuted runs of 4000 iterations, where 8 are needed for a partial outcome; the number grows with the iterations (1, 1 and 4 at 250, 1000 and 4000), and 100 000 were not run. The correlation between self- and cross-analysis scores is undecided at the threshold (r = 0.41, p = 0.071, and p = 0.049 over all five seeds), which is not evidence that there is none. One subject, sub-08, scores 0.308 in the self-analysis, below chance, though its runs match their own event files. Cross-analysis scores differ by session (p = 0.001) and by membership of the optimization set (p = 0.014), against the paper, but all 7 subjects tested in session 2 are also in the set, so these are not two separate failures, and both absences would be reproduced without a filter or with motion parameters. The best settings of the parameter search cannot be told apart, as subjects differ by more than the settings do, and its ICA step was not run. Round 1 found that the first Figure 4 result came from a null extrapolated to 100 000 iterations while the true weights had at most 1000, that maps in fMRIPrep's template were read with masks in FSL's space, that the 13 against 7 split of the optimization set had not been run and that some readings were missing; in reply runs of equal length, a transform between the templates, all eight possible splits and the other readings were added. Its factor for FSL's smoothness correction (1.067) was itself wrong, as the code applies 1.031, which round 2 confirmed. Round 2 found that the text explained the Figure 4 null wrongly and did not say that the two group effects overlap, and both were corrected. The author asked a reader one question, on the group sizes of `tables3-no-session-effect`, and the claims file was corrected from 14 and 6 to 13 and 7 with no outcome changed. An early run hit a one-hour limit and saved nothing, after which iterations and permutations were cut, and a later full run failed when GitHub's hourly limit for anonymous calls was used up, so the masks are now read from one archive of the same commit. The clean run took 67 minutes at first, 91 minutes after round 1 and about 70 minutes at the end.

The subjects' ratings of how many trials they executed successfully are not in the snapshot, nor in the authors' code repository, so the paper's test that the tasks were equally feasible for the three classes cannot be repeated (major). The other findings on the data are minor. 26 subjects are deposited where the paper reports 22; sub-10, sub-11, sub-14, sub-18 and sub-25 have no age and no validation session, and the files do not say why. The paper excluded one subject for movement over 3 mm within runs, but none of the subjects outside the validation set moved more than 1.31 mm within a run, so the exclusion cannot be identified. The optimization sessions are not marked: 12 validation subjects have a second session where the paper has 13 in the set, and sub-21, which has two sessions and no validation session, was taken as the thirteenth. sub-14 has no other-focused run and session 1 of sub-21 has no second self-focused run, although the README says that each session has all three. The events files name the class of a trial but not the sentence or image shown, so trials cannot be kept apart by stimulus in cross-validation. In the paper, Supplementary Table 3 marks 13 validation subjects as part of the optimization set where the authors' notebook uses 12; the Methods give blocks of six images where the supplement's instruction and the events files have five; and the Methods print a 64 x 64 matrix where the field of view and voxel size imply the 80 x 80 of the files. Supplementary Figure 1 prints F(2, 17) for a test whose error df is 57, Supplementary Figure 2 gives 5000 iterations where the Methods give 1000, Supplementary Figure 7 counts 90 and 120 training trials where the Methods and code leave 78 and 108, and the legend of Supplementary Figure 8 disagrees with the authors' notebook on which cross-analysis scores are significant. The voxel threshold is printed as 0.005 (z = 2.7), but a one-sided p of 0.005 is z = 2.58. In the paper's code, `main.py` selects voxels before standardizing them, where the Methods standardize first, and the deposited script for the other-to-self permutations fits on the self-focused data. The questions put to the paper's authors are which high-pass cutoff, confounds and derivatives the first-level models had; how many permuted runs and iterations stand behind Figure 4, and whether absolute values were taken before or after averaging; how the two self-focused runs were combined, whether normalization was linear or nonlinear and which voxel threshold was used; how many tests the Bonferroni correction covers; and how FIX was trained and what the other options were during the first step of the parameter search.

The author's points on the protocol: it does not say what to do when a criterion does not ask for the other readings of an open detail, and the main reading alone was run at first and the outcome marked as assumed; one seed per claim does not fit claims that share one expensive analysis, and they share the seed of the first; repeating a costly permutation test under four more seeds was not feasible, and the scores were repeated and the permutations split into quarters; it does not cover p-value bounds that too few permutations cannot resolve, and the count and the distance from chance in SDs were reported; the Figure 4 result depends systematically on the number of iterations, which the claims file calls only Monte Carlo error; the criterion's split of 13 against 7 for the optimization set cannot be formed from the dataset, and 12 against 8 was used; one step of the parameter search could not be run, and the claim was still judged, as that step could not change the outcome; listing the `id` of every file in the header is impractical for hundreds of files, and the second code cell prints them; the header table comes before the results and stays in the verifier's copy, so it says only "tested" or "blocked"; and the target of under ten minutes per notebook cannot be met for this analysis, though all three are under the limit of sixty.

`summaries/oosterwijk-2017-01.md`:

The paper's main finding held up in this data: brain patterns from imagining one's own actions, bodily sensations and situations could be told apart, and a classifier trained on them also decoded which of these people attended to in others. Decoding across tasks was better than reported, with precision near 0.55 against about 0.44, for reasons not established. Regional activation contrasts largely matched, though some named regions were missing, among them the insula for self-focused sensations over actions. The map of regions with consistent classifier weights did not reproduce, most likely because far fewer iterations were run than in the paper. Participants' ratings of their own success could not be tested; they are not in the dataset.

## End of run

13 turns, 2 minutes, $1.45 at API prices, result: success.
