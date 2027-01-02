# tisdall-2023 · recorder · run 53296420309

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py tisdall-2023; ls transcripts/tisdall-2023 summaries claims/tisdall-2023.yaml; ls -la transcripts/tisdall-2023; wc attempts/tisdall-2023-01.yaml claims/tisdall-2023.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/tisdall-2023-01.yaml"
}
```

```
<persisted-output>
Output too large (53.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e0a77075-da5a-421d-aafb-b48b9c0ae224/tool-results/bty20kiuk.txt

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
1	schema_version: 3
2	id: tisdall-2023-01
3	datasets:
4	  - archive: openneuro
5	    id: ds004711
6	    version: 1.0.0
7	    doi: 10.18112/openneuro.ds004711.v1.0.0
8	    relation: primary
9	paper: doi:10.3758/s13415-022-01060-6
10	date: 2027-01-01
11	entry: tisdall-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1395 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/tisdall-2023.yaml"
}
```

```
1	# Claims for Tisdall & Mata (2023), Cognitive, Affective, & Behavioral Neuroscience, doi
2	# 10.3758/s13415-022-01060-6, on OpenNeuro ds004711.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# Text read: the version of record as served by PubMed Central (PMC10390623, JATS flattened to
7	# paper/10.3758-s13415-022-01060-6.txt), with Method, Results, Table 1, the figure legends and the
8	# Discussion; and the supplement (MOESM1, PDF only), Appendix A (supplemental methods) and Appendix B
9	# (Tables B1 and B2, Figures B1 to B7). There is no PDF of the main text, so Figures 3 to 6 were read
10	# from their legends and the Results. The second reader also saw Figure 6 in the authors' preprint
11	# (OSF fwezy, /preprint, Tisdall_Mata_AgeUncertainty_preprint.pdf, page 54). Supplement pages 20 and 21 (Figures B5 and B6) were also read as
12	# rendered images. No data of the dataset were looked at.
13	#
14	# Quotes. Claims whose source starts with "Supplement" quote the supplement PDF, which has no .txt
15	# under paper/. tools/claims_check.py finds those quotes only when the text extracted from the PDF
16	# (PyMuPDF keeps its ligatures) is given as a second file; that is how they were checked.
17	#
18	# Code read: OSF project fwezy (Open practices statement), folder /code, files behavior_bart.R,
19	# behavior_delaydiscounting.R, sca_permutation.R, netplots.R and plot_age_covariates.R, each at OSF
20	# version 1, uploaded 2022-12-12 (OSF storage has no commits). They start from derived tables with one
[... 1039 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/tisdall-2023/*report.md; grep -n -B3 -A40 'ds004711' targets/dandisets.json | head -n 120
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e0a77075-da5a-421d-aafb-b48b9c0ae224/tool-results/bh44reyft.txt

Preview (first 2KB):
All 39 claims were tested and none is blocked: 26 reproduced, 11 partially reproduced, 2 not reproduced. The clean run passed from the locked environment, `entry.py check` gives 0 errors, and the handover package is built. I looked at all 46 plots in the executed copy. Nothing was committed or pushed.

## 1. Outcomes

"Paper" gives the paper's value where there is one.

| Claim | Outcome | Key numbers |
|---|---|---|
| osf-participant-link (added by me) | reproduced | 175 of 175 rows match one participant |
| tableb1-risk-taking-no-difference | reproduced | p 0.62, 0.77, 0.14 |
| tableb1-earnings | reproduced | 7.00 and 5.90 CHF |
| figb1-earnings-by-age-group | reproduced | 6.40, 6.45, 6.50 CHF |
| figb2-bart-index-correlations | reproduced | 0.84, 0.70, 0.43, -0.73 |
| fig4a, fig4c, fig4def, figb4 | reproduced (4) | all within tolerance |
| figb5-bart-average-map | partial | accumbens t 4.15, threshold 5.18 |
| figb5-bart-parametric-map | partial | accumbens shows no increase |
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e0a77075-da5a-421d-aafb-b48b9c0ae224/tool-results/bh44reyft.txt"
}
```

```
1	All 39 claims were tested and none is blocked: 26 reproduced, 11 partially reproduced, 2 not reproduced. The clean run passed from the locked environment, `entry.py check` gives 0 errors, and the handover package is built. I looked at all 46 plots in the executed copy. Nothing was committed or pushed.
2	
3	## 1. Outcomes
4	
5	"Paper" gives the paper's value where there is one.
6	
7	| Claim | Outcome | Key numbers |
8	|---|---|---|
9	| osf-participant-link (added by me) | reproduced | 175 of 175 rows match one participant |
10	| tableb1-risk-taking-no-difference | reproduced | p 0.62, 0.77, 0.14 |
11	| tableb1-earnings | reproduced | 7.00 and 5.90 CHF |
12	| figb1-earnings-by-age-group | reproduced | 6.40, 6.45, 6.50 CHF |
13	| figb2-bart-index-correlations | reproduced | 0.84, 0.70, 0.43, -0.73 |
14	| fig4a, fig4c, fig4def, figb4 | reproduced (4) | all within tolerance |
15	| figb5-bart-average-map | partial | accumbens t 4.15, threshold 5.18 |
16	| figb5-bart-parametric-map | partial | accumbens shows no increase |
17	| figb5-linear-exponential-no-difference | **not reproduced** (assumed) | 4 voxels, FWE p 0.018 |
18	| figb5-immediacy-map | reproduced | all four regions found |
19	| figb5-delay-no-difference | **not reproduced** (assumed) | 4 white-matter voxels, FWE p 0.021 |
20	| fig5-behaviour-converges-within-task | reproduced | 0.91, 0.93, 0.70 |
[... 431 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e0a77075-da5a-421d-aafb-b48b9c0ae224/tool-results/bty20kiuk.txt"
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
[... 1403 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py tisdall-2023; ls -la transcripts/tisdall-2023; ls summaries | tail -n 5; for f in $(ls summaries/*.md | tail -n 3); do cat $f; echo; done
```

```
| [OPENNEURO:ds004711](https://openneuro.org/datasets/ds004711/versions/1.0.0) | [Tisdall et al. 2023](https://doi.org/10.3758/s13415-022-01060-6) | 14 (+11) | 3 (+8) | 2 | 0 | [`tisdall-2023`](entries/tisdall-2023) |
total 948
drwxr-xr-x   2 runner runner   4096 Jan  2 12:19 .
drwxr-xr-x 775 runner runner  28672 Jan  2 12:19 ..
-rw-r--r--   1 runner runner   6891 Jan  2 12:19 author-report.md
-rw-r--r--   1 runner runner   2762 Jan  2 12:19 author-revise-1-report.md
-rw-r--r--   1 runner runner 176192 Jan  2 12:19 author-revise-1.md
-rw-r--r--   1 runner runner   2413 Jan  2 12:19 author-revise-2-report.md
-rw-r--r--   1 runner runner 120956 Jan  2 12:19 author-revise-2.md
-rw-r--r--   1 runner runner 385048 Jan  2 12:19 author.md
-rw-r--r--   1 runner runner   2489 Jan  2 12:19 claims-check-report.md
-rw-r--r--   1 runner runner  27873 Jan  2 12:19 claims-check.md
-rw-r--r--   1 runner runner   3024 Jan  2 12:19 claims-report.md
-rw-r--r--   1 runner runner  72135 Jan  2 12:19 claims.md
-rw-r--r--   1 runner runner  11637 Jan  2 12:19 verifier-1-report.md
-rw-r--r--   1 runner runner  51442 Jan  2 12:19 verifier-1.md
-rw-r--r--   1 runner runner   9286 Jan  2 12:19 verifier-2-report.md
-rw-r--r--   1 runner runner  35331 Jan  2 12:19 verifier-2.md
zhu-2022-01.md
zhu-2023-02.md
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "004711\|tisdall" -r targets | cut -c1-600 | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])
def walk(o,p=''):
    if isinstance(o,dict):
        if any('004711' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(p,o)
        for k,v in o.items():
            if '004711' in k: print(p,k,v)
            walk(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+'/%d'%i)
walk(d)
E
cat summaries/README.md; cat questions/tisdall-2023.yaml; ls docs/pilot-notes | grep -i tisdall; grep -L "converted by CatalystNeuro" $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) | head
```

```
targets/openneuro.json:51684:   "id": "ds004711",
targets/openneuro.json:51686:   "url": "https://openneuro.org/datasets/ds004711/versions/1.0.0",
targets/openneuro.json:51687:   "doi": "10.18112/openneuro.ds004711.v1.0.0",
<class 'dict'> ['schema_version', 'generated', 'source']
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
# Questions from attempt tisdall-2023-01 (author, 2027-01-02, after verification round 1) about the claims file
# claims/tisdall-2023.yaml. Each is asked under docs/protocol.md, Author, step 1.6, and "Hand over for
# verification". The attempt applied the criterion as written and showed the reading the question proposes beside it.
dataset: ds004711
paper: doi:10.3758/s13415-022-01060-6
questions:
- claim: tableb1-risk-taking-no-difference
  asked: 2027-01-02
  question: Shared method E reads adjusted average pumps as a mean over all unexploded trials, and its
    readings E1 are (a) that mean over both balloons and (b) the mean of the two balloon types' values. The
    verifier of round 1 found that the paper appears to have used a third scoring, the mean of the two runs'
    means. Should E1 list it as a reading, for each balloon type and for both together?
  passage: Supplement, Table B1, where adjusted average pumps on linear and exponential balloons are 6.24 and
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 51675,51720p targets/openneuro.json; grep -c catalystneuro targets/openneuro.json
cat > $TMPDIR/n.txt <<'E'
Fourteen claims reproduced on the dataset, three partially and two not reproduced; the 19 claims that also use the covariates of the paper's own table of participants on OSF (`with_inputs`) are counted apart, with 11 reproduced and eight partially, and none is blocked. The link claim `osf-participant-link`, which the author added and which matches all 175 rows of that table to exactly one participant each, is left out of these counts and reproduced. Six outcomes rest on an assumption, mostly on which reading of the first-level models decides, and two are marked seed sensitive. Both verification rounds agreed with all 39 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.0. The paper, by Tisdall and Mata (Cognitive, Affective, & Behavioral Neuroscience, doi:10.3758/s13415-022-01060-6), scans 175 people aged 16 to 81 during a balloon risk-taking task (BART) and a delay discounting task, and runs 768 specifications of the effect of age on behavior and on activation in nucleus accumbens, anterior insula, medial prefrontal cortex (MPFC) and thalamus. It reports that most age effects are null, that those found are mainly in BART activation, and that the choice of outcome seems to matter more than the choice of covariates. The claims were written from the version of record, the supplement and the authors' five R scripts, which start from derived tables and hold no scoring, preprocessing, first-level models or group maps. Every claim could be tested, but with a Python pipeline in place of SPM12, with ANTs for the normalization, and with an analysis mask at 0.2 of the global mean in place of SPM12's default of 0.8. All claims on behavior alone reproduce. 646 of 768 specifications are null (624 in the paper), and the spread of the age effect is 0.112 over outcomes and 0.008 over covariate sets. The significant effects are 26 positive and 96 negative against 58 and 86, and `table1-significant-effects` is partial only because other readings bring the negative count within tolerance. All seven claims on single age effects in the brain are partial, with the paper's direction but other counts of significant specifications, among them 16 of 32 for MPFC in the parametric contrast and 2 of 32 for MPFC in the delay contrast, where the paper has 32 for both. The paper's own table run through the same code gives its counts exactly, so the differences come from the activation values, which correlate 0.46 to 0.88 with the paper's. In the group maps the insula, cingulate and prefrontal effects of the BART are found but the accumbens increase is not (largest t 4.15 against a threshold of 5.18 in the average contrast); only 61 of the region's 153 voxels have data in all participants, signal loss appears to weaken the effect, and most of the gap to the paper is not explained. The two claims that no voxel differs, between linear and exponential balloons and between two-week and four-week delays, fail on four voxels each (FWE p = 0.018 and 0.021), and one reading of each gives none. Round 1 found that the thalamus claim rests on a rule for the coregistration of sub-013 added after results were seen, that the mask and a single registration seed carried several outcomes, that the permutation test was run under one reading only and that alignment was not shown; in reply all images were run under a second registration seed, which would turn `table1-permutation` (p = 0.044, then 0.052) and `fig6-age-mpfc-delay` (2 of 32, then 0) to not reproduced, and the other checks were added with no outcome changed. Without the rule for sub-013 the thalamus claim has one significant specification (p = 0.0497), with it none (smallest p 0.051), and with the 0.8 mask it would not be reproduced. Round 2 found last-digit differences between text and outputs and counts that had moved between copies, most likely because `numpy` uses AVX-512 instructions where the processor has them; the helper now fixes this and the text's numbers came back. The author put one question to a reader in `questions/tisdall-2023.yaml`, whether the mean of the two runs' means should be listed as a scoring of adjusted pumps. The notebook ran in 52.5 minutes at first, against a limit of 60, and the two notebooks in 46 and 47 minutes at the end. OSF returned server errors during the last runs, so the helper now falls back to OSF's storage service for the same table and checks its md5. Three more registration seeds and a comparison with SPM12 itself were not run, and the event timing in the BART is not proven for every run.

The functional and T1w images are skull-stripped, and with SPM12's default mask only 28% of nucleus accumbens, 59% of frontal medial cortex and 69% of thalamus voxels are kept on average, with no accumbens voxel in one participant; neither this consequence nor the mask used for the stripping is described, and images with the skull are not in the dataset (major). The events column `pumps_demean_type` is described as the demeaned number of pumps on a balloon but holds the running index of the display minus the run's mean pumps per balloon of that type; the two agree on 12% of displays, the column is missing on 7643 displays, and its mean is -2.28, not 0 (major). Nothing in the dataset says which participants the paper excluded or why: sub-042, sub-147 and sub-148 have all images but are not among the 175, and two of them exceed the paper's motion limit while the third has little motion (major). Education, income, numeracy and working memory, which the specification curve uses, are not in the dataset (major), and its participant labels differ from the identifiers of the OSF table with no mapping given, so rows could be matched only through age, gender and task indices (major). Five participants have fewer than 80 delay discounting trials (75 to 79), with trial numbers that run without a gap, so the missing trials cannot be seen in the numbering (minor). In the paper, the main text and equation A1 give 0.05 CHF per pump on linear balloons, where the task paid 0.10 CHF on all 2213 cashed-out linear balloons, which gives the 7.00 CHF of Table B1; and the Results call the association of age with MPFC activation for linear against exponential balloons positive, where the Discussion, Figure B6 and the counts of Table 1 make it negative. In the table the paper's code starts from, adjusted pumps are the mean of the two run means, where the Methods define a mean over trials, and the proportion of immediate choices leaves out trials without a response, where the text counts all trials with a today option. The questions put to the paper's authors are which definition of adjusted pumps was meant; how the pump number was demeaned and whether `pumps_demean_type` was the modulator used, as with it and two sessions two counts of age effects equal the paper's (24 of 32 for insula in the parametric contrast and 16 of 32 for MPFC in linear against exponential balloons) while MPFC in the parametric contrast stays at 16 against 32; whether the two BART runs were modelled as one session or two; which onset vectors the delay discounting model had and how the removed 4 against 6 week trials were handled; which analysis mask and voxel size were used and whether the images were stripped before or after the published analysis; and which atlas labels stand for ventral striatum and ventromedial prefrontal cortex, and whether the effect of pump number in the latter is a decrease.

The author's points on the protocol: the claims file is fixed but outside data needs a link claim, and the other claims cannot list it in `depends_on` without being changed, so the record says so under each; claims marked `dataset` also need the paper's table to know the 175 participants, which was recorded as a deviation; no rule covers the seed of a step that serves many claims, and one shared seed was derived for the normalization, as five runs of the pipeline would take over four hours; it does not say when replacing software is acceptable and when a claim is `not_runnable`, and SPM12 was replaced with the deviation recorded; some criteria accept any reading and others name a deciding one, and each was followed as written; no rule covers fixing the pipeline after seeing results, and the late check that affects only sub-013 and moved the thalamus claim from not reproduced to reproduced was disclosed; "Do not download files to disk" does not mention derived results, which were kept in the temporary directory during development while the entry streams everything; and a runtime under ten minutes is not reachable for the preprocessing of a whole fMRI dataset.
E
python - <<'E'
import os,textwrap
t=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
open('docs/pilot-notes/tisdall-2023-01.md','w').write('# tisdall-2023, Tisdall et al. 2023\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in t)+'\n')
s="""The paper's main conclusion held up in this data: most effects of age on risk taking, delay discounting and the related brain activation are null (646 of 768 analyses, against 624 in the paper), and the choice of outcome matters more than the choice of covariates. Older age again went with lower anterior insula and higher medial prefrontal activation during risk taking, but how many analyses showed each effect differed from the paper. The age effect on prefrontal activation for reward delays nearly vanished. The most likely reason is the image analysis, which the paper does not fully describe and which was rebuilt here without the original software. The behavioural results reproduced, but the expected nucleus accumbens response to reward was not found."""
print(len(s.split()))
open('summaries/tisdall-2023-01.md','w').write(s+'\n')
E
grep -niE "rather|—|\*\*" docs/pilot-notes/tisdall-2023-01.md summaries/tisdall-2023-01.md; wc docs/pilot-notes/tisdall-2023-01.md docs/pilot-notes/a*-01.md | tail -n 1; git status --short; cat docs/pilot-notes/tisdall-2023-01.md
```

```
"resource_type": "JournalArticle",
     "preprint": false,
     "pmid": "37608682",
     "pmcid": "PMC10619382"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds004711",
   "name": "AgeRisk",
   "url": "https://openneuro.org/datasets/ds004711/versions/1.0.0",
   "doi": "10.18112/openneuro.ds004711.v1.0.0",
   "published_version": "1.0.0",
   "git_commit": "0fa37692c62402d79df734e81469153659803456",
   "versions": 1,
   "latest": true,
   "published": "2023-08-23",
   "license": "CC0",
   "bids_version": "v1.8.0 (2022-10-29)",
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/tisdall-2023-01.md'
b=open(p).read().split('\n\n')
def r(i,a,c):
    t=' '.join(b[i].split()); assert t.count(a)==1,a
    b[i]=textwrap.fill(t.replace(a,c),79,break_long_words=False,break_on_hyphens=False)
r(1,'aged 16 to 81','aged 16.15 to 81.38')
r(1,'in reply all images were run','in reply the images of the 175 participants were run')
r(1,'was run under one reading only','was run only under the deciding readings')
open(p,'w').write('\n\n'.join(x.strip() for x in b)+'\n')
s="""The paper's main conclusion held up in this data: most effects of age on risk taking, delay discounting and related brain activation are null (646 of 768 analyses, against 624 in the paper), and the choice of outcome matters more than the choice of covariates. During risk taking, older age again went with lower anterior insula and higher medial prefrontal activation, but in different numbers of analyses than reported. The age effect on prefrontal activation for reward delays was barely detectable. The most likely reason is the image analysis, which the paper does not fully describe and which was rebuilt with other software. The behavioural results reproduced, but the expected nucleus accumbens response to reward was not found."""
print(len(s.split()))
open('summaries/tisdall-2023-01.md','w').write(s+'\n')
E
cat docs/pilot-notes/tisdall-2023-01.md summaries/tisdall-2023-01.md; git diff --stat
```

```
118
# tisdall-2023, Tisdall et al. 2023

Fourteen claims reproduced on the dataset, three partially and two not
reproduced; the 19 claims that also use the covariates of the paper's own table
of participants on OSF (`with_inputs`) are counted apart, with 11 reproduced
and eight partially, and none is blocked. The link claim
`osf-participant-link`, which the author added and which matches all 175 rows
of that table to exactly one participant each, is left out of these counts and
reproduced. Six outcomes rest on an assumption, mostly on which reading of the
first-level models decides, and two are marked seed sensitive. Both
verification rounds agreed with all 39 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 1.0.0. The paper, by
Tisdall and Mata (Cognitive, Affective, & Behavioral Neuroscience,
doi:10.3758/s13415-022-01060-6), scans 175 people aged 16.15 to 81.38 during a
balloon risk-taking task (BART) and a delay discounting task, and runs 768
specifications of the effect of age on behavior and on activation in nucleus
accumbens, anterior insula, medial prefrontal cortex (MPFC) and thalamus. It
reports that most age effects are null, that those found are mainly in BART
activation, and that the choice of outcome seems to matter more than the choice
[... 101 more lines not kept]
```

**Agent**

# tisdall-2023, Tisdall et al. 2023

Fourteen claims reproduced on the dataset, three partially and two not reproduced; the 19 claims that also use the covariates of the paper's own table of participants on OSF (`with_inputs`) are counted apart, with 11 reproduced and eight partially, and none is blocked. The link claim `osf-participant-link`, which the author added and which matches all 175 rows of that table to exactly one participant each, is left out of these counts and reproduced. Six outcomes rest on an assumption, mostly on which reading of the first-level models decides, and two are marked seed sensitive. Both verification rounds agreed with all 39 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.0. The paper, by Tisdall and Mata (Cognitive, Affective, & Behavioral Neuroscience, doi:10.3758/s13415-022-01060-6), scans 175 people aged 16.15 to 81.38 during a balloon risk-taking task (BART) and a delay discounting task, and runs 768 specifications of the effect of age on behavior and on activation in nucleus accumbens, anterior insula, medial prefrontal cortex (MPFC) and thalamus. It reports that most age effects are null, that those found are mainly in BART activation, and that the choice of outcome seems to matter more than the choice of covariates. The claims were written from the version of record, the supplement and the authors' five R scripts, which start from derived tables and hold no scoring, preprocessing, first-level models or group maps. Every claim could be tested, but with a Python pipeline in place of SPM12, with ANTs for the normalization, and with an analysis mask at 0.2 of the global mean in place of SPM12's default of 0.8. All claims on behavior alone reproduce. 646 of 768 specifications are null (624 in the paper), and the spread of the age effect is 0.112 over outcomes and 0.008 over covariate sets. The significant effects are 26 positive and 96 negative against 58 and 86, and `table1-significant-effects` is partial only because other readings bring the negative count within tolerance. All seven claims on single age effects in the brain are partial, with the paper's direction but other counts of significant specifications, among them 16 of 32 for MPFC in the parametric contrast and 2 of 32 for MPFC in the delay contrast, where the paper has 32 for both. The paper's own table run through the same code gives its counts exactly, so the differences come from the activation values, which correlate 0.46 to 0.88 with the paper's. In the group maps the insula, cingulate and prefrontal effects of the BART are found but the accumbens increase is not (largest t 4.15 against a threshold of 5.18 in the average contrast); only 61 of the region's 153 voxels have data in all participants, signal loss appears to weaken the effect, and most of the gap to the paper is not explained. The two claims that no voxel differs, between linear and exponential balloons and between two-week and four-week delays, fail on four voxels each (FWE p = 0.018 and 0.021), and one reading of each gives none. Round 1 found that the thalamus claim rests on a rule for the coregistration of sub-013 added after results were seen, that the mask and a single registration seed carried several outcomes, that the permutation test was run only under the deciding readings and that alignment was not shown; in reply the images of the 175 participants were run under a second registration seed, which would turn `table1-permutation` (p = 0.044, then 0.052) and `fig6-age-mpfc-delay` (2 of 32, then 0) to not reproduced, and the other checks were added with no outcome changed. Without the rule for sub-013 the thalamus claim has one significant specification (p = 0.0497), with it none (smallest p 0.051), and with the 0.8 mask it would not be reproduced. Round 2 found last-digit differences between text and outputs and counts that had moved between copies, most likely because `numpy` uses AVX-512 instructions where the processor has them; the helper now fixes this and the text's numbers came back. The author put one question to a reader in `questions/tisdall-2023.yaml`, whether the mean of the two runs' means should be listed as a scoring of adjusted pumps. The notebook ran in 52.5 minutes at first, against a limit of 60, and the two notebooks in 46 and 47 minutes at the end. OSF returned server errors during the last runs, so the helper now falls back to OSF's storage service for the same table and checks its md5. Three more registration seeds and a comparison with SPM12 itself were not run, and the event timing in the BART is not proven for every run.

The functional and T1w images are skull-stripped, and with SPM12's default mask only 28% of nucleus accumbens, 59% of frontal medial cortex and 69% of thalamus voxels are kept on average, with no accumbens voxel in one participant; neither this consequence nor the mask used for the stripping is described, and images with the skull are not in the dataset (major). The events column `pumps_demean_type` is described as the demeaned number of pumps on a balloon but holds the running index of the display minus the run's mean pumps per balloon of that type; the two agree on 12% of displays, the column is missing on 7643 displays, and its mean is -2.28, not 0 (major). Nothing in the dataset says which participants the paper excluded or why: sub-042, sub-147 and sub-148 have all images but are not among the 175, and two of them exceed the paper's motion limit while the third has little motion (major). Education, income, numeracy and working memory, which the specification curve uses, are not in the dataset (major), and its participant labels differ from the identifiers of the OSF table with no mapping given, so rows could be matched only through age, gender and task indices (major). Five participants have fewer than 80 delay discounting trials (75 to 79), with trial numbers that run without a gap, so the missing trials cannot be seen in the numbering (minor). In the paper, the main text and equation A1 give 0.05 CHF per pump on linear balloons, where the task paid 0.10 CHF on all 2213 cashed-out linear balloons, which gives the 7.00 CHF of Table B1; and the Results call the association of age with MPFC activation for linear against exponential balloons positive, where the Discussion, Figure B6 and the counts of Table 1 make it negative. In the table the paper's code starts from, adjusted pumps are the mean of the two run means, where the Methods define a mean over trials, and the proportion of immediate choices leaves out trials without a response, where the text counts all trials with a today option. The questions put to the paper's authors are which definition of adjusted pumps was meant; how the pump number was demeaned and whether `pumps_demean_type` was the modulator used, as with it and two sessions two counts of age effects equal the paper's (24 of 32 for insula in the parametric contrast and 16 of 32 for MPFC in linear against exponential balloons) while MPFC in the parametric contrast stays at 16 against 32; whether the two BART runs were modelled as one session or two; which onset vectors the delay discounting model had and how the removed 4 against 6 week trials were handled; which analysis mask and voxel size were used and whether the images were stripped before or after the published analysis; and which atlas labels stand for ventral striatum and ventromedial prefrontal cortex, and whether the effect of pump number in the latter is a decrease.

The author's points on the protocol: the claims file is fixed but outside data needs a link claim, and the other claims cannot list it in `depends_on` without being changed, so the record says so under each; claims marked `dataset` also need the paper's table to know the 175 participants, which was recorded as a deviation; no rule covers the seed of a step that serves many claims, and one shared seed was derived for the normalization, as five runs of the pipeline would take over four hours; it does not say when replacing software is acceptable and when a claim is `not_runnable`, and SPM12 was replaced with the deviation recorded; some criteria accept any reading and others name a deciding one, and each was followed as written; no rule covers fixing the pipeline after seeing results, and the late check that affects only sub-013 and moved the thalamus claim from not reproduced to reproduced was disclosed; "Do not download files to disk" does not mention derived results, which were kept in the temporary directory during development while the entry streams everything; and a runtime under ten minutes is not reachable for the preprocessing of a whole fMRI dataset.

---

The paper's main conclusion held up in this data: most effects of age on risk taking, delay discounting and related brain activation are null (646 of 768 analyses, against 624 in the paper), and the choice of outcome matters more than the choice of covariates. During risk taking, older age again went with lower anterior insula and higher medial prefrontal activation, but in different numbers of analyses than reported. The age effect on prefrontal activation for reward delays was barely detectable. The most likely reason is the image analysis, which the paper does not fully describe and which was rebuilt with other software. The behavioural results reproduced, but the expected nucleus accumbens response to reward was not found.

## End of run

11 turns, 1 minutes, $1.39 at API prices, result: success.
