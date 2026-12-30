# anjum-2024 · recorder · run 52665204767

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls summaries | tail -n 5; python tools/readme_row.py anjum-2024; ls -la transcripts/anjum-2024; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds004584' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(json.dumps(x,indent=1)[:4000])
        for k,v in x.items():
            if 'ds004584' in k: print(k,json.dumps(v,indent=1)[:4000])
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)"
```

**Agent calls Bash**

```bash
cat attempts/anjum-2024-01.yaml
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/495f47b1-9e46-4ed4-8f48-35a5c6376119/tool-results/b1e920fvj.txt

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
Output too large (68.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/495f47b1-9e46-4ed4-8f48-35a5c6376119/tool-results/b509qm5l8.txt

Preview (first 2KB):
schema_version: 3
id: anjum-2024-01
datasets:
- archive: openneuro
  id: ds004584
  version: 1.0.0
  doi: 10.18112/openneuro.ds004584.v1.0.0
  relation: primary
paper: doi:10.1038/s41531-023-00602-0
date: '2026-12-29'
entry: anjum-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/anjum-2024.yaml
```

```
<persisted-output>
Output too large (68.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/495f47b1-9e46-4ed4-8f48-35a5c6376119/tool-results/be1gx36gi.txt

Preview (first 2KB):
# Claims for Anjum et al. (2024), "Resting-state EEG
# measures cognitive impairment in Parkinson's disease", npj Parkinson's Disease,
# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record as served by PubMed Central (PMC10764756, open access JATS), main
# text, Methods, legends and tables, in paper/10.1038-s41531-023-00602-0.txt; and the supplement
# (Supplementary Tables 1 and 2, Supplementary Figures 1 to 3, legend and one frame of Supplementary
# Video 1) in the PDF beside it. No PDF of the main text was supplied, so the images of Figures 2 and
# 3 were read from PMC's open access bucket (pmc-oa-opendata, PMC10764756.1). The Reporting Summary was
# read there by the checker; it repeats the Methods and adds that no data were excluded. The video
# itself was not read; no claim rests on it. The reference list is empty in the text.
#
# Code. The paper's Code availability names https://github.com/MDFahimAnjum and
# http://narayanan.lab.uiowa.edu. On 2026-12-29 neither gave the code of this paper. None of the
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/anjum-2024/author-report.md; for f in transcripts/anjum-2024/*-report.md; do case $f in *author-report.md) ;; *) echo "== $f"; cat $f;; esac; done
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/495f47b1-9e46-4ed4-8f48-35a5c6376119/tool-results/b3aga2j3y.txt

Preview (first 2KB):
The attempt on anjum-2024 is finished and ready for verification. All 38 claims have an outcome: 17 reproduced, 9 partially reproduced, 3 not reproduced and 9 blocked. The clean run from the locked environment passes, `entry.py check` gives 0 errors, and the handover is built.

**Main caution:** a reproduced LEAPD claim here means the paper's procedure gives the paper's number. It does not show that the index measures cognition. The paper chooses electrodes and parameters on the same participants that test them:

| Search and scores | LOOCV or held-out rho with MoCA |
|---|---|
| Paper's procedure, true scores | 0.656 |
| Same search repeated on shuffled scores (10 shuffles) | 0.60 to 0.72 |
| Search kept inside the training folds, true scores | 0.22 |

The paper's out-of-sample test speaks to this, but its 32 participants are not in the dataset.

## 1. Outcomes

A = rests on an assumption; S = changes with the random seed.

[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/495f47b1-9e46-4ed4-8f48-35a5c6376119/tool-results/b1e920fvj.txt",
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
[... 518 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/anjum-2024-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: anjum-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds004584
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds004584.v1.0.0
8	  relation: primary
9	paper: doi:10.1038/s41531-023-00602-0
10	date: '2026-12-29'
11	entry: anjum-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1144 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/anjum-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Anjum et al. (2024), "Resting-state EEG
2	# measures cognitive impairment in Parkinson's disease", npj Parkinson's Disease,
3	# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record as served by PubMed Central (PMC10764756, open access JATS), main
8	# text, Methods, legends and tables, in paper/10.1038-s41531-023-00602-0.txt; and the supplement
9	# (Supplementary Tables 1 and 2, Supplementary Figures 1 to 3, legend and one frame of Supplementary
10	# Video 1) in the PDF beside it. No PDF of the main text was supplied, so the images of Figures 2 and
11	# 3 were read from PMC's open access bucket (pmc-oa-opendata, PMC10764756.1). The Reporting Summary was
12	# read there by the checker; it repeats the Methods and adds that no data were excluded. The video
13	# itself was not read; no claim rests on it. The reference list is empty in the text.
14	#
15	# Code. The paper's Code availability names https://github.com/MDFahimAnjum and
16	# http://narayanan.lab.uiowa.edu. On 2026-12-29 neither gave the code of this paper. None of the
17	# GitHub account's repositories holds LEAPD code, and the lab site's link for this paper
18	# (bit.ly/CogPDEEG, a Dropbox zip) says the file was deleted. The same lab page links the code of the
19	# group's 2020 LEAPD paper ("Linear predictive coding distinguishes spectral EEG features of
20	# Parkinson's disease"; bit.ly/2QD3N7j, "Data and Code.zip", folder "sharable code", MATLAB files dated
[... 1270 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/495f47b1-9e46-4ed4-8f48-35a5c6376119/tool-results/b3aga2j3y.txt",
 "allow_large": true
}
```

```
1	The attempt on anjum-2024 is finished and ready for verification. All 38 claims have an outcome: 17 reproduced, 9 partially reproduced, 3 not reproduced and 9 blocked. The clean run from the locked environment passes, `entry.py check` gives 0 errors, and the handover is built.
2	
3	**Main caution:** a reproduced LEAPD claim here means the paper's procedure gives the paper's number. It does not show that the index measures cognition. The paper chooses electrodes and parameters on the same participants that test them:
4	
5	| Search and scores | LOOCV or held-out rho with MoCA |
6	|---|---|
7	| Paper's procedure, true scores | 0.656 |
8	| Same search repeated on shuffled scores (10 shuffles) | 0.60 to 0.72 |
9	| Search kept inside the training folds, true scores | 0.22 |
10	
11	The paper's out-of-sample test speaks to this, but its 32 participants are not in the dataset.
12	
13	## 1. Outcomes
14	
15	A = rests on an assumption; S = changes with the random seed.
16	
17	| Claim | Outcome | Key numbers |
18	|---|---|---|
19	| methods-impairment-counts | reproduced | 53, 11, median 26 |
20	| table1-moca-lower-in-pd | reproduced | 24.31 vs 26.67, p = 0.0002 |
[... 401 more lines not kept]
```

**Agent**

The dataset lookup printed nothing, so I'll check that entry directly, along with a few existing summaries.

**Agent calls Bash**

```bash
grep -n -B3 -A25 "ds004584" targets/dandisets.json | head -n 80; grep -rl ds004584 targets | head; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d));print(json.dumps(d if isinstance(d,dict) else d[0])[:900])"; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "== $f"; cat $f; done; ls docs/pilot-notes | grep -i anjum; ls attempts | grep -i anjum; head -n 60 paper/10.1038-s41531-023-00602-0.txt 2>/dev/null | cut -c1-600; grep -rh -A12 "s41531-023-00602-0" papers* targets --include=*.yaml --include=*.json 2>/dev/null | head -n 30
```

Result: not kept, because it reads the paper's text.

**Agent**

The dataset is from OpenNeuro and isn't in `targets/dandisets.json`, so there is no `catalystneuro` value and the conversion sentence doesn't apply.

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'EOF'
Seventeen claims reproduced on the dataset, nine partially and three not reproduced, and nine are blocked for missing data. Four outcomes rest on an assumption: `fig2a-beta-power` and `fig2a-theta-power`, that band power is not divided by the total power of the spectrum (S-a), and `fig2d-frequency-ranges` and `table2-moca-pd-and-controls`, that the parameter search maximizes the age-adjusted correlation (H-a). Six are marked seed sensitive. Both verification rounds agreed with all 38 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.0. The paper, Anjum et al., "Resting-state EEG measures cognitive impairment in Parkinson's disease" (npj Parkinson's Disease, doi:10.1038/s41531-023-00602-0), records eyes-open resting EEG in 100 participants with Parkinson's disease (PD) and 49 controls, and reports that MoCA scores correlate with band power and, about twice as strongly, with LEAPD, an index built from linear predictive coding (LPC) at eight electrodes (rho = 0.68), which also detects cognitive impairment with an AUC of 0.90. The claims were written from the version of record, its supplement and the images of Figures 2 and 3; the code of this paper is not available, so the group's 2020 LEAPD code was read for details the Methods leave open. The claims on MoCA in the 149 participants could be tested, except the one that adjusts for depression score, disease duration and levodopa dose; that one, the five on the NIH-Toolbox tests and the three on 32 out-of-sample participants could not. The impairment counts reproduce exactly (53 PD and 11 controls), as do the alpha, gamma and delta correlations and the alpha/theta ratio (0.362 at P4) within tolerance. Beta power at P4 gives 0.324 under S-a, just below the bound of 0.333, and theta at F5 gives -0.154 with p = 0.062; with relative power (S-b) they are 0.366 and -0.170 (p = 0.039) and both claims would be reproduced, so the paper probably used S-b, but the reading fixed before the data were seen was kept. The combined index gives rho 0.656 both as the mean of the three cross-validation schemes and in leave-one-out, against 0.68 and 0.70, and is stronger than beta power (Steiger's z = 4.37). Detection is partial, with AUC 0.847 and accuracy 76.95% inside tolerance and specificity 70.41% under its bound of 73.03%. These matches are not evidence that the index measures cognition, as electrodes and parameters are chosen on the participants that test them: with the whole search repeated on 60 shuffles of the scores the leave-one-out rho is 0.60 to 0.75 (p = 0.61 for the true value), and with the search kept inside the training folds it is 0.233, 0.217 and 0.203 over three outer splits. The claims on shuffled scores reproduce, but like the paper's control they keep the parameters chosen on the true scores and cannot detect this. Single electrodes do better on the true scores than in all sixty shuffles (p = 0.016, the smallest that sixty can give), so a weaker relation may be there. `table2-moca-pd-and-controls` is not reproduced because controls (0.645) are not lower than PD (0.598), which changes with the seed and with H-b, and `fig3e-number-of-electrodes` because rho rises by a further 21% beyond 10 electrodes where the criterion allows 10%. Round 1 found that the index is no better than chance once the search is counted, then on 10 shuffles and one outer split, that S-b fits the printed values better, that several outcomes hang on the seed and that H-a is debatable; in reply the shuffles were raised to 60, not the 100 the verifier asked for, as the notebook had to stay under an hour, and a new notebook, `filter_checks.ipynb`, tried another filter order, narrower bands and Yule-Walker LPC on the eight named electrodes. Round 2 found sentences the outputs did not support, among them that the size of the correlations does not depend on these choices, which were corrected; in reply `lpc_estimator.ipynb` ran Yule-Walker LPC on all 60 electrodes, giving a mean rho of 0.623 and 0.638 in leave-one-out, within tolerance under the claim's seed but just short under two of the four others. The lower filter order, butter(3, band), was not run on all 60 electrodes, so whether it would change `fig2c-single-electrode-leapd` is not known. The author asked a reader no questions. The author's clean run took 48 minutes, 37 of them encoding every electrode in 406 bands, and the three notebooks ran in 55, 10 and 41 minutes at the end. No notebook cell failed in the author's two full runs.

The NIH-Toolbox scores (PVT, PCPST, DCCST, FICAT, PSMT), disease duration, levodopa equivalent dose and geriatric depression scores that the paper analyses are not in the dataset, which has age, sex, MoCA and UPDRS, and six claims cannot be tested for this (major). The paper's Data availability names this dataset and the lab site, whose link for the paper's data says the file was deleted. The 32 out-of-sample PD participants (trial NCT03808675) are not in the dataset either, and its description does not say so; they are the paper's only test on participants not used to choose the LEAPD parameters, and three claims rest on them (major). Two later OpenNeuro datasets of the group, ds008875 and ds007020, list no scores, and a third, ds008768, could not be opened. The other findings on the data are minor. The recording of sub-087 is about 150 times larger than the typical one (median electrode standard deviation 3366 against 22.8 over participants) and nothing in the files marks it; leaving it out moves the band-power correlations by at most 0.004 and gives a leave-one-out rho of 0.638 for the index. All channels.tsv files give type and units as n/a, including the channels that are not EEG (Resp in 29 recordings, X, Y and Z in sub-068). The JSON files of all 149 recordings give AFz as the ground though it is a recorded channel in all of them, the electrode coordinates are stated in mm but lie on a unit sphere, and the README says EEG was recorded for two minutes where the recordings last 2.0 to 5.7 minutes. Ten recordings (sub-001 to sub-008, sub-101 and sub-102) have FT9, PO3 and PO4 where the others have Iz, I1 and I2, a second montage the dataset does not mention; the 60 electrodes the paper uses are in every recording. In the paper, Equations 5 and 6 as lettered put the distance to the subspace of normal cognition in the numerator of the index, the reverse of the text and the Figure 1 legend, which were followed, and the F-test with six covariates and 100 PD participants is printed with 91 residual degrees of freedom where 92 are expected. The questions put to the paper's authors are whether each spectrum was divided by its total area, whether the correlation maximized in the search was adjusted for age, what the 10-fold split, the LPC order and subspace dimension of each electrode, the step and narrowest width of the bands and the LPC estimator were, whether the "6th order" filter has 12 poles or 6 and was applied as second-order sections or as a transfer function, which is unstable in SciPy for 53 of the 406 bands, and what the full procedure, search included, gives on shuffled scores.

The author's points on the protocol: the claims file's preferred spectral reading decides even though the other one matches every printed value, and the rule was followed with the mismatch recorded; it does not say how to report a claim that reproduces only as a procedure, and the outcome was kept with two reference analyses and a finding about the paper added; it is unclear whether upstream seeds vary too when dependent claims are run under five seeds, and the split of the search and the claim's own draws were varied together; `seed_sensitive` was set from the deciding reading only where there are several, with the other in the notes; the confounds claim, testable in part, was blocked with the available covariates shown for information; code from an earlier paper with no commit or DOI was listed under `inputs` as method details only; the identifiers of about 600 files read are too many to print, so the notebook prints a hash of the list for each file type; and a notebook time of ten minutes is not possible for an exhaustive search, which took 48, under the limit of 60.
EOF
{ echo "# anjum-2024, Anjum et al. 2024"; echo; fold -s -w 79 $TMPDIR/n.txt >/dev/null; python - <<'EOF'
import os,textwrap
t=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
print('\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in t))
EOF
} > docs/pilot-notes/anjum-2024-01.md
cat > summaries/anjum-2024-01.md <<'EOF'
The paper's main findings held up only in part in this data. The combined LEAPD index of resting EEG correlated with MoCA scores about as strongly as reported (0.656 against 0.68), but the same procedure gave equally high correlations on shuffled scores, because it chooses electrodes and settings on the participants that test them. Detection of cognitive impairment came close to the reported performance, with lower specificity, and carries the same caution. MoCA also correlated with alpha, beta, gamma and delta power, while the theta correlation missed significance, most likely because the paper does not say how band power was scaled. The test on new patients and the results for NIH-Toolbox scores could not be checked, as those data are not in the dataset.
EOF
wc -w summaries/anjum-2024-01.md; wc -lw docs/pilot-notes/anjum-2024-01.md
grep -nE "—|–|\brather\b|\*\*" docs/pilot-notes/anjum-2024-01.md summaries/anjum-2024-01.md
git status --short; cat docs/pilot-notes/anjum-2024-01.md
```

```
124 summaries/anjum-2024-01.md
 113 1403 docs/pilot-notes/anjum-2024-01.md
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
?? docs/pilot-notes/anjum-2024-01.md
?? scripts
?? summaries/anjum-2024-01.md
# anjum-2024, Anjum et al. 2024

Seventeen claims reproduced on the dataset, nine partially and three not
reproduced, and nine are blocked for missing data. Four outcomes rest on an
assumption: `fig2a-beta-power` and `fig2a-theta-power`, that band power is not
[... 108 more lines not kept]
```

**Agent**

The summary is over the 120-word limit and one sentence in the notes reads badly, so I'll fix both.

**Agent calls Bash**

```bash
python - <<'EOF'
import textwrap
p='docs/pilot-notes/anjum-2024-01.md'
ps=open(p).read().strip().split('\n\n')
flat=[' '.join(x.split('\n')) for x in ps]
a="The impairment counts reproduce exactly (53 PD and 11 controls), as do the alpha, gamma and delta correlations and the alpha/theta ratio (0.362 at P4) within tolerance."
b="The impairment counts reproduce exactly (53 PD and 11 controls), and the alpha, gamma and delta correlations and that of the alpha/theta ratio (0.362 at P4) are within tolerance."
assert a in flat[1]
flat[1]=flat[1].replace(a,b)
open(p,'w').write('\n\n'.join(textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in flat)+'\n')
EOF
cat > summaries/anjum-2024-01.md <<'EOF'
The paper's main findings held up only in part in this data. The combined LEAPD index of resting EEG correlated with MoCA scores about as strongly as reported (0.656 against 0.68), but the same procedure did as well on shuffled scores, because it chooses electrodes and settings on the participants that test them. Detection of cognitive impairment came close to the reported performance, with lower specificity, and carries the same caution. MoCA also correlated with alpha, beta, gamma and delta power, while the theta correlation missed significance, most likely because the paper does not say how band power was scaled. Results in new patients and for NIH-Toolbox scores could not be tested, as those data are not in the dataset.
EOF
wc -w summaries/anjum-2024-01.md; head -n 32 docs/pilot-notes/anjum-2024-01.md | tail -n 10; git diff --stat
```

```
120 summaries/anjum-2024-01.md
participants could not. The impairment counts reproduce exactly (53 PD and 11
controls), and the alpha, gamma and delta correlations and that of the
alpha/theta ratio (0.362 at P4) are within tolerance. Beta power at P4 gives
0.324 under S-a, just below the bound of 0.333, and theta at F5 gives -0.154
with p = 0.062; with relative power (S-b) they are 0.366 and -0.170 (p = 0.039)
and both claims would be reproduced, so the paper probably used S-b, but the
reading fixed before the data were seen was kept. The combined index gives rho
0.656 both as the mean of the three cross-validation schemes and in
leave-one-out, against 0.68 and 0.70, and is stronger than beta power
(Steiger's z = 4.37). Detection is partial, with AUC 0.847 and accuracy 76.95%
```

**Agent**

Under 120 means at most 119, so one more trim.

**Agent calls Bash**

```bash
sed -i 's/came close to the reported performance, with lower specificity, and carries/came close to the reported performance, with lower specificity, but carries/; s/held up only in part in this data/held up only partly in this data/; s/Results in new patients and for NIH-Toolbox scores/Results in new patients and for NIH-Toolbox scores/; s/, as those data are not in the dataset/, as those data are missing/' summaries/anjum-2024-01.md; wc -w summaries/anjum-2024-01.md; cat summaries/anjum-2024-01.md; cat docs/pilot-notes/anjum-2024-01.md | wc -l
```

```
116 summaries/anjum-2024-01.md
The paper's main findings held up only partly in this data. The combined LEAPD index of resting EEG correlated with MoCA scores about as strongly as reported (0.656 against 0.68), but the same procedure did as well on shuffled scores, because it chooses electrodes and settings on the participants that test them. Detection of cognitive impairment came close to the reported performance, with lower specificity, but carries the same caution. MoCA also correlated with alpha, beta, gamma and delta power, while the theta correlation missed significance, most likely because the paper does not say how band power was scaled. Results in new patients and for NIH-Toolbox scores could not be tested, as those data are missing.
114
```

**Agent**

I wrote both files, `docs/pilot-notes/anjum-2024-01.md` and `summaries/anjum-2024-01.md`, and changed nothing else. The dataset is not in `targets/dandisets.json` because it comes from OpenNeuro, so the notes do not open with the CatalystNeuro sentence.

# anjum-2024, Anjum et al. 2024

Seventeen claims reproduced on the dataset, nine partially and three not reproduced, and nine are blocked for missing data. Four outcomes rest on an assumption: `fig2a-beta-power` and `fig2a-theta-power`, that band power is not divided by the total power of the spectrum (S-a), and `fig2d-frequency-ranges` and `table2-moca-pd-and-controls`, that the parameter search maximizes the age-adjusted correlation (H-a). Six are marked seed sensitive. Both verification rounds agreed with all 38 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.0. The paper, Anjum et al., "Resting-state EEG measures cognitive impairment in Parkinson's disease" (npj Parkinson's Disease, doi:10.1038/s41531-023-00602-0), records eyes-open resting EEG in 100 participants with Parkinson's disease (PD) and 49 controls, and reports that MoCA scores correlate with band power and, about twice as strongly, with LEAPD, an index built from linear predictive coding (LPC) at eight electrodes (rho = 0.68), which also detects cognitive impairment with an AUC of 0.90. The claims were written from the version of record, its supplement and the images of Figures 2 and 3; the code of this paper is not available, so the group's 2020 LEAPD code was read for details the Methods leave open. The claims on MoCA in the 149 participants could be tested, except the one that adjusts for depression score, disease duration and levodopa dose; that one, the five on the NIH-Toolbox tests and the three on 32 out-of-sample participants could not. The impairment counts reproduce exactly (53 PD and 11 controls), and the alpha, gamma and delta correlations and that of the alpha/theta ratio (0.362 at P4) are within tolerance. Beta power at P4 gives 0.324 under S-a, just below the bound of 0.333, and theta at F5 gives -0.154 with p = 0.062; with relative power (S-b) they are 0.366 and -0.170 (p = 0.039) and both claims would be reproduced, so the paper probably used S-b, but the reading fixed before the data were seen was kept. The combined index gives rho 0.656 both as the mean of the three cross-validation schemes and in leave-one-out, against 0.68 and 0.70, and is stronger than beta power (Steiger's z = 4.37). Detection is partial, with AUC 0.847 and accuracy 76.95% inside tolerance and specificity 70.41% under its bound of 73.03%. These matches are not evidence that the index measures cognition, as electrodes and parameters are chosen on the participants that test them: with the whole search repeated on 60 shuffles of the scores the leave-one-out rho is 0.60 to 0.75 (p = 0.61 for the true value), and with the search kept inside the training folds it is 0.233, 0.217 and 0.203 over three outer splits. The claims on shuffled scores reproduce, but like the paper's control they keep the parameters chosen on the true scores and cannot detect this. Single electrodes do better on the true scores than in all sixty shuffles (p = 0.016, the smallest that sixty can give), so a weaker relation may be there. `table2-moca-pd-and-controls` is not reproduced because controls (0.645) are not lower than PD (0.598), which changes with the seed and with H-b, and `fig3e-number-of-electrodes` because rho rises by a further 21% beyond 10 electrodes where the criterion allows 10%. Round 1 found that the index is no better than chance once the search is counted, then on 10 shuffles and one outer split, that S-b fits the printed values better, that several outcomes hang on the seed and that H-a is debatable; in reply the shuffles were raised to 60, not the 100 the verifier asked for, as the notebook had to stay under an hour, and a new notebook, `filter_checks.ipynb`, tried another filter order, narrower bands and Yule-Walker LPC on the eight named electrodes. Round 2 found sentences the outputs did not support, among them that the size of the correlations does not depend on these choices, which were corrected; in reply `lpc_estimator.ipynb` ran Yule-Walker LPC on all 60 electrodes, giving a mean rho of 0.623 and 0.638 in leave-one-out, within tolerance under the claim's seed but just short under two of the four others. The lower filter order, butter(3, band), was not run on all 60 electrodes, so whether it would change `fig2c-single-electrode-leapd` is not known. The author asked a reader no questions. The author's clean run took 48 minutes, 37 of them encoding every electrode in 406 bands, and the three notebooks ran in 55, 10 and 41 minutes at the end. No notebook cell failed in the author's two full runs.

The NIH-Toolbox scores (PVT, PCPST, DCCST, FICAT, PSMT), disease duration, levodopa equivalent dose and geriatric depression scores that the paper analyses are not in the dataset, which has age, sex, MoCA and UPDRS, and six claims cannot be tested for this (major). The paper's Data availability names this dataset and the lab site, whose link for the paper's data says the file was deleted. The 32 out-of-sample PD participants (trial NCT03808675) are not in the dataset either, and its description does not say so; they are the paper's only test on participants not used to choose the LEAPD parameters, and three claims rest on them (major). Two later OpenNeuro datasets of the group, ds008875 and ds007020, list no scores, and a third, ds008768, could not be opened. The other findings on the data are minor. The recording of sub-087 is about 150 times larger than the typical one (median electrode standard deviation 3366 against 22.8 over participants) and nothing in the files marks it; leaving it out moves the band-power correlations by at most 0.004 and gives a leave-one-out rho of 0.638 for the index. All channels.tsv files give type and units as n/a, including the channels that are not EEG (Resp in 29 recordings, X, Y and Z in sub-068). The JSON files of all 149 recordings give AFz as the ground though it is a recorded channel in all of them, the electrode coordinates are stated in mm but lie on a unit sphere, and the README says EEG was recorded for two minutes where the recordings last 2.0 to 5.7 minutes. Ten recordings (sub-001 to sub-008, sub-101 and sub-102) have FT9, PO3 and PO4 where the others have Iz, I1 and I2, a second montage the dataset does not mention; the 60 electrodes the paper uses are in every recording. In the paper, Equations 5 and 6 as lettered put the distance to the subspace of normal cognition in the numerator of the index, the reverse of the text and the Figure 1 legend, which were followed, and the F-test with six covariates and 100 PD participants is printed with 91 residual degrees of freedom where 92 are expected. The questions put to the paper's authors are whether each spectrum was divided by its total area, whether the correlation maximized in the search was adjusted for age, what the 10-fold split, the LPC order and subspace dimension of each electrode, the step and narrowest width of the bands and the LPC estimator were, whether the "6th order" filter has 12 poles or 6 and was applied as second-order sections or as a transfer function, which is unstable in SciPy for 53 of the 406 bands, and what the full procedure, search included, gives on shuffled scores.

The author's points on the protocol: the claims file's preferred spectral reading decides even though the other one matches every printed value, and the rule was followed with the mismatch recorded; it does not say how to report a claim that reproduces only as a procedure, and the outcome was kept with two reference analyses and a finding about the paper added; it is unclear whether upstream seeds vary too when dependent claims are run under five seeds, and the split of the search and the claim's own draws were varied together; `seed_sensitive` was set from the deciding reading only where there are several, with the other in the notes; the confounds claim, testable in part, was blocked with the available covariates shown for information; code from an earlier paper with no commit or DOI was listed under `inputs` as method details only; the identifiers of about 600 files read are too many to print, so the notebook prints a hash of the list for each file type; and a notebook time of ten minutes is not possible for an exhaustive search, which took 48, under the limit of 60.

**Summary**

The paper's main findings held up only partly in this data. The combined LEAPD index of resting EEG correlated with MoCA scores about as strongly as reported (0.656 against 0.68), but the same procedure did as well on shuffled scores, because it chooses electrodes and settings on the participants that test them. Detection of cognitive impairment came close to the reported performance, with lower specificity, but carries the same caution. MoCA also correlated with alpha, beta, gamma and delta power, while the theta correlation missed significance, most likely because the paper does not say how band power was scaled. Results in new patients and for NIH-Toolbox scores could not be tested, as those data are missing.

## End of run

13 turns, 2 minutes, $1.26 at API prices, result: success.
