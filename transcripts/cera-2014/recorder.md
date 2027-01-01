# cera-2014 · recorder · run 53126918971

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tee $TMPDIR/l; while read f; do echo "=== $f"; cat "$f"; done < $TMPDIR/l; echo; head -3 docs/pilot-notes/knierim-2000-02.md | cut -c1-300; ls summaries | tail -3; python tools/readme_row.py cera-2014; ls -la transcripts/cera-2014
```

**Agent calls Bash**

```bash
cat attempts/cera-2014-01.yaml; grep -n -B3 -A25 'ds000133' targets/dandisets.json
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/741fdd6a-3951-448f-be51-763f1c0ade2a/tool-results/b71ta0jf1.txt

Preview (first 2KB):
docs/pilot-notes/abramson-2023-01.md
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aerts-2018-01.md
docs/pilot-notes/agarwal-2018-01.md
docs/pilot-notes/aimon-2019-01.md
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
[... 16 more lines not kept]
```

```
<persisted-output>
Output too large (37.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/741fdd6a-3951-448f-be51-763f1c0ade2a/tool-results/bsrt42x9c.txt

Preview (first 2KB):
schema_version: 3
id: cera-2014-01
datasets:
- archive: openneuro
  id: ds000133
  version: "00001"
  doi: 10.18112/openneuro.ds000133.v00001
  relation: primary
paper: doi:10.1371/journal.pone.0107145
date: 2026-12-31
entry: cera-2014
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/cera-2014.yaml
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/741fdd6a-3951-448f-be51-763f1c0ade2a/tool-results/bgngh1sb4.txt

Preview (first 2KB):
# Claims for Cera, Tartaro & Sensi (2014), "Modafinil Alters Intrinsic Functional Connectivity of the
# Right Posterior Insula: A Pharmacological Resting State fMRI Study", PLoS ONE 9(9), e107145.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC4169531, JATS flattened to text),
# main text, Methods, Tables 1 and 2, figure legends. Both supplementary files were read. S001 is the
# CONSORT checklist. S002 (Protocol S1, in Italian, scanned) is the 2009 study protocol and
# ethics approval. It has no seed analysis and fixes no detail left open below.
# No PDF of the article was supplied, so the figures were read from their legends only.
# The Methods send the reader to the original study (their reference 14, Esposito et al. 2013, PLoS
# ONE 8(7), e69224) for the study group, design and acquisition. Its Methods were read online for
# those details alone, and are cited below as "original study".
#
# CODE. The paper links none. The analysis was made in BrainVoyager QX 2.3.
#
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/cera-2014; for f in author-report.md $(ls *-report.md | grep -v author-report); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (32.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/741fdd6a-3951-448f-be51-763f1c0ade2a/tool-results/bbvvjt9bk.txt

Preview (first 2KB):
=== author-report.md
All 15 claims were tested and none is blocked. The paper's main finding, that modafinil increases connectivity of the right posterior insula (PIrh), was not reproduced, though that outcome depends on a slice order the files don't give. The entry passes its check and a clean-environment run, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| t0-no-group-difference | reproduced | yes |
| t0-anterior-insula-fc | not reproduced (12 of 28 region/map pairs) | yes |
| t0-posterior-insula-fc | not reproduced (8 of 28) | |
| anterior-posterior-patterns-differ | partially reproduced (6 of 8 comparisons) | |
| t1-anterior-insula-largely-similar | reproduced (12 of 12) | yes |
| t1-anterior-insula-adds-stg-dlpfc | partially reproduced (4 of 8) | yes |
| t1-posterior-insula-fc | not reproduced (8 of 28) | |
| no-drug-effect-other-seeds | reproduced | yes |
| drug-effect-pirh | not reproduced (smallest q 0.505) | yes |
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 29000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/741fdd6a-3951-448f-be51-763f1c0ade2a/tool-results/bbvvjt9bk.txt | tail -c +1900 | head -c 28000
```

```
and EPI headers disagree by about 7 mm in z, in the same direction in every session.
  - The sidecars give phase encoding as `i`, but the image ghosts run along `j` in 26 of 26 subjects.
  - There is no slice timing or slice order.
- **Minor:**
  - Runs have 145 volumes, where the original study reports 140.
  - sub-08 has no post-session T1w image.
  - Ages, dose and pill-to-scan delay are not given.

**Findings about the paper**
- The printed threshold (q < 0.02, t > 3.93) is hard to reconcile with the cluster sizes in Table 1.
- The tables' voxel counts cannot be in 3 mm voxels.

**Assumptions:** slices were read in descending order, and white-matter and CSF signals were taken from the smoothed data. I ran the alternative to each for every claim, and also a version using 140 volumes.

**Questions for the paper's authors**
- What was the slice order?
- Were correlations or regression weights taken to the group level?
- How were the three runs combined?
- Were the tissue signals taken before or after smoothing?
- Were 140 or 145 volumes used?
[... 281 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/741fdd6a-3951-448f-be51-763f1c0ade2a/tool-results/b71ta0jf1.txt"
}
```

```
1	docs/pilot-notes/abramson-2023-01.md
2	docs/pilot-notes/adams-2017-01.md
3	docs/pilot-notes/aerts-2018-01.md
4	docs/pilot-notes/agarwal-2018-01.md
5	docs/pilot-notes/aimon-2019-01.md
6	=== docs/pilot-notes/abramson-2023-01.md
7	# abramson-2023, Abramson et al. 2023
8	
9	Ten claims reproduced on the dataset, three partially and three not
10	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
11	keeping cells, which the paper leaves open: all 12 combinations of its readings
12	were run, and where they differ the one whose counts are closest to the paper's
13	444 and 235 cells (acb) decides, as the claims file directs. Both verification
14	rounds agreed with all 16 outcomes and nothing was proposed after the second,
15	so there was no third round. It pins version 288013. The paper, Abramson,
16	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
17	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
18	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
19	fixed distance, and reports that distance cells are the majority in
20	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
[... 518 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/741fdd6a-3951-448f-be51-763f1c0ade2a/tool-results/bsrt42x9c.txt"
}
```

```
1	schema_version: 3
2	id: cera-2014-01
3	datasets:
4	- archive: openneuro
5	  id: ds000133
6	  version: "00001"
7	  doi: 10.18112/openneuro.ds000133.v00001
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0107145
10	date: 2026-12-31
11	entry: cera-2014
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 630 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/741fdd6a-3951-448f-be51-763f1c0ade2a/tool-results/bgngh1sb4.txt"
}
```

```
1	# Claims for Cera, Tartaro & Sensi (2014), "Modafinil Alters Intrinsic Functional Connectivity of the
2	# Right Posterior Insula: A Pharmacological Resting State fMRI Study", PLoS ONE 9(9), e107145.
3	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-31, protocol as stated in docs/protocol.md.
5	#
6	# TEXT READ. The version of record as served by PubMed Central (PMC4169531, JATS flattened to text),
7	# main text, Methods, Tables 1 and 2, figure legends. Both supplementary files were read. S001 is the
8	# CONSORT checklist. S002 (Protocol S1, in Italian, scanned) is the 2009 study protocol and
9	# ethics approval. It has no seed analysis and fixes no detail left open below.
10	# No PDF of the article was supplied, so the figures were read from their legends only.
11	# The Methods send the reader to the original study (their reference 14, Esposito et al. 2013, PLoS
12	# ONE 8(7), e69224) for the study group, design and acquisition. Its Methods were read online for
13	# those details alone, and are cited below as "original study".
14	#
15	# CODE. The paper links none. The analysis was made in BrainVoyager QX 2.3.
16	#
17	# WHAT WAS SEEN OF THE DATASET. Title and description, and, from the registry's own index
18	# (targets/openneuro.json), its counts of subjects (26), sessions (pre, post) and files by type. No
19	# data, participants table, README or sidecar was opened. No criterion uses the counts.
20	#
[... 583 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/741fdd6a-3951-448f-be51-763f1c0ade2a/tool-results/bbvvjt9bk.txt"
}
```

```
1	=== author-report.md
2	All 15 claims were tested and none is blocked. The paper's main finding, that modafinil increases connectivity of the right posterior insula (PIrh), was not reproduced, though that outcome depends on a slice order the files don't give. The entry passes its check and a clean-environment run, and the handover package is built. Nothing is committed.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Rests on an assumption |
7	|---|---|---|
8	| t0-no-group-difference | reproduced | yes |
9	| t0-anterior-insula-fc | not reproduced (12 of 28 region/map pairs) | yes |
10	| t0-posterior-insula-fc | not reproduced (8 of 28) | |
11	| anterior-posterior-patterns-differ | partially reproduced (6 of 8 comparisons) | |
12	| t1-anterior-insula-largely-similar | reproduced (12 of 12) | yes |
13	| t1-anterior-insula-adds-stg-dlpfc | partially reproduced (4 of 8) | yes |
14	| t1-posterior-insula-fc | not reproduced (8 of 28) | |
15	| no-drug-effect-other-seeds | reproduced | yes |
16	| drug-effect-pirh | not reproduced (smallest q 0.505) | yes |
17	| pirh-sfg-putamen-acc-bilateral | not reproduced | |
18	| pirh-right-mtg | not reproduced | |
19	| pirh-left-insula-temporal-pole | not reproduced | yes |
20	| pirh-mcc-increase | not reproduced | |
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c ds000133 targets/*.json; python3 - <<'E'
import json
for f in ("targets/dandisets.json","targets/openneuro.json"):
    d=json.load(open(f)); print(f,type(d).__name__, list(d)[:4] if isinstance(d,dict) else d[0])
    def w(o):
        if isinstance(o,dict):
            if "ds000133" in json.dumps({k:v for k,v in o.items() if isinstance(v,str)}): print(json.dumps(o)[:1500])
            for v in o.values(): w(v)
        elif isinstance(o,list):
            for v in o: w(v)
    w(d)
E
ls -t summaries | head -3; for f in aerts-2018-01 adams-2017-01; do cat summaries/$f.md; echo; done; git status --short
```

```
targets/crcns.json:0
targets/dandisets.json:0
targets/dryad.json:0
targets/ebrains.json:0
targets/figshare.json:0
targets/openneuro.json:3
targets/osf.json:0
targets/physionet.json:0
targets/reuse_datasets.json:0
targets/sparc.json:0
targets/zenodo.json:0
targets/dandisets.json dict ['schema_version', 'generated', 'source', 'counts']
targets/openneuro.json dict ['schema_version', 'archive', 'generated', 'source']
{"id": "ds000133", "name": "Modafinil alters intrinsic functional connectivity of the right posterior insula: a pharmacological resting state fMRI study", "url": "https://openneuro.org/datasets/ds000133/versions/00001", "doi": "10.18112/openneuro.ds000133.v00001", "published_version": "00001", "git_commit": "e63f35a083684e11ef26031755d697a9c0c0cc81", "versions": 1, "latest": true, "published": "2018-07-16", "license": "PDDL", "bids_version": "1.0.0rc3", "modalities": ["mri"], "subjects": 26, "sessions": ["post", "pre"], "tasks": ["Resting State"], "asset_count": 632, "size_gb": 2.8443, "snapshot_size_gb": 2.6837, "data_standards": ["BIDS", "NIfTI"], "validation": {"errors": 1, "warnings": 7617, "codes": ["JSON_KEY_RECOMMENDED", "JSON_SCHEMA_VALIDATION_ERROR", "SIDECAR_KEY_RECOMMENDED", "TSV_ADDITIONAL_COLUMNS_UNDEFINED", "UNKNOWN_BIDS_VERSION"]}, "events": 0, "derivatives": ["mriqc"], "layout": {"CHANGES": {"files": 1, "size": 35}, "README": {"files": 1, "size": 1024}, "T1w.json": {"files": 52, "size": 20079}, "T1w.nii.gz": {"files": 51, "size": 362016921}, "bold.json": {"files": 157, "size": 67782}, "bold.nii.gz": {"files": 156, "size": 2321634201}, "dataset_description.json": {"files": 1, "size": 1888}, "derivatives/mriqc/*.aff12_fdfile.1D": {"files": 156, "size": 565500}, "derivatives/mriqc/*.csv": {"files": 2, "size": 92233}, "derivatives/mriqc/*.pdf": {"files": 54, "size": 159922699}, "participants.tsv": {"files": 1, "size": 747}}, "files": [{"path": "CHANGES", "size": 3
zhong-2026-01.md
zhu-2022-01.md
zhang-2022-01.md
Most of the paper's main findings
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/cera-2014-01.md <<'E'
# cera-2014, Cera et al. 2014

Two claims reproduced on the dataset, two partially and eleven not reproduced;
none is blocked. Seven outcomes rest on an assumption, among them that no shift
is applied for slice timing, that tissue signals are taken from the smoothed
data, and the main readings of the claims file where the paper leaves a detail
open. The first verification round agreed with all 15 outcomes, but
`no-drug-effect-other-seeds` changed from reproduced to not reproduced in the
revision after it; the second round agreed with all 15 as they now stand, and
nothing was proposed after it, so there was no third round. It pins version
00001. The paper, Cera, Tartaro and Sensi, "Modafinil Alters Intrinsic
Functional Connectivity of the Right Posterior Insula: A Pharmacological Resting
State fMRI Study" (PLoS ONE 9(9):e107145), scans 26 men at rest before and three
hours after 100 mg of modafinil or placebo, 13 per group, and reports that of
four insular seeds only the right posterior one changes with the drug, gaining
connectivity with the superior frontal gyrus, putamen, dorsal anterior cingulate
and other regions. The claims were written from the version of record and its
supplement, with the figures read from their legends only; the paper links no
code. Every claim could be tested, with ANTs and numpy in place of BrainVoyager
QX 2.3 and on the 44207 voxels that every session covers, 78% of the brain mask,
which leaves out about half of the left temporal pole and left anterior
prefrontal cortex; a wider mask changes no drug result there. No voxel of the
right posterior insula's map passes FDR q < 0.02 in any of 40 rows of settings
and readings. At the printed cut of t > 3.93, 2 voxels are positive and 18
negative where about 28 are expected by chance, and at ten of the eleven places
of Table 1 the change is smaller with the drug. With 13 subjects per group an
effect below 1.54 standard deviations would be missed. The claim that the other
three seeds do not change fails on one voxel, a decrease for the left posterior
insula in the right precuneus (t = -6.92, q = 0.016); voxels there pass in six
of ten settings, and the cause of the change after round 1 is not shown by any
output. The groups do not differ before treatment in any setting. The three
claims on the regions connected with the anterior and posterior seeds find 11, 9
and 10 of 28 region and map pairs at the Bonferroni threshold, but 28, 26 and 28
at FDR q < 0.05, so they fail on the threshold and not for absent connections;
one-sided, the first would be partial with 14. The anterior maps after treatment
keep all 11 pairs found before, which is weak support, as 17 of the 28 expected
pairs were not there to keep, and descending slice order or a one-sided test
would make it partial. Round 1 found that the check of slice order could not
exclude interleaved acquisition, and that ascending order turned the main drug
claim to reproduced on a single 27 mm3 voxel; in reply the lags were measured
for odd and even pairs apart, every claim was run with five slice timings, and
head motion was estimated anew for each, after which that voxel no longer
passes. The main setting went from descending order to no shift, chosen after
the maps of round 1 had been seen. Round 2 found that the evidence for no shift
was described too strongly and that the dependence on a two-sided test was not
stated; both were corrected. The author asked a reader no questions. The
notebook took 29 minutes on four processes at first and 48 at the end. During
development a template without a skull gave wrong registrations and the tissue
segmentation failed for sub-05 post; both were replaced.

The T1w and EPI headers of a session disagree by about 7 mm, by 2.9 to 11.3 mm
along z and always in the same direction, so an analysis that overlays the
images by their headers is off by nearly two EPI slices, while one that
coregisters them is not affected; which header is wrong cannot be told (major).
The BOLD sidecars give the phase encoding direction as `i`, left to right, but
the ghost of the EPI lies along `j` in all 26 subjects, so a distortion
correction that follows the field would work along the wrong axis (major).
Nothing gives the order of the slices or says whether the images were already
corrected for it, which the paper's slice timing correction needs; the images
hold no interleaved lag and do not separate no shift from descending order
(major). The other findings on the data are minor. Every run has 145 volumes,
where the original study (Esposito et al. 2013) reports 140. sub-08 has no T1w
image in the post session. The ages, the dose and the time between pill and scan
are not given, and no file describes the participant columns or the two
sessions. In the paper, the printed threshold, q < 0.02 at t > 3.93, is hard to
fit with Table 1: it means that 19 to 38 cm3 of the brain volume tested here
pass, where the table's clusters sum to 8.4 cm3 in 1 mm voxels and 228 cm3 in 3
mm voxels. The tables' voxel counts cannot be in the 3 mm voxels of the Methods,
as one cluster of 91610 voxels would be 2.5 litres, and Table 1 prints a
coordinate as "-407.", read as -40.7. The questions put to the paper's authors
are the slice order and whether the deposited images are corrected for it,
whether correlations or regression weights went to the group tests, how the
three runs were combined, whether the tissue signals were taken before or after
smoothing and from which masks, whether 140 or 145 volumes were used, how many
voxels the Bonferroni correction covered and whether that test was one-sided or
two-sided, and over which voxels the FDR was taken.

The author's points on the protocol: it does not say how to choose when the data
cannot settle a detail and one option changes the outcome, and the choice made
before seeing results was kept and the other disclosed; claims of absence are
judged on the main reading only, yet an outcome that differs between readings
rests on an assumption, and both such claims were marked as assumed; the claims
file says no volumes were removed but its count of 140 does not match the files'
145, and all were used with 140 as a variant; the rules on outside inputs cover
only data the paper relies on, and the template and atlas, which have no DOI or
commit, were pinned by SHA-256 and listed under `inputs`; there is no guidance
on `measured` when no cluster exists to measure, and it was left out; the README
counts towards the run stamp, so editing it after a run forces another 30-minute
run, and the protocol could say to write it first; and the severity table does
not place a missing field that matters only sometimes, and slice timing was
rated major because it changes an outcome.
E
cat > summaries/cera-2014-01.md <<'E'
The paper's main finding, that modafinil increases the connectivity of the right posterior insula, did not hold up in this data: no voxel passed the paper's FDR threshold, though with 13 people per group a smaller effect could be missed. The paper leaves open details that could matter, such as the slice order and how the three runs were combined. The groups did not differ before treatment, as reported. The reported absence of a drug effect on the other three insular seeds failed on a single voxel in a fragile result. The anterior and posterior insula differed in connectivity only partly as described, and many of their listed connections missed the strict Bonferroni threshold but appeared at a looser one.
E
wc -w summaries/cera-2014-01.md; grep -nP '—|rather|\*\*' summaries/cera-2014-01.md docs/pilot-notes/cera-2014-01.md; git status --short docs summaries
```

```
120 summaries/cera-2014-01.md
?? docs/pilot-notes/cera-2014-01.md
?? summaries/cera-2014-01.md
```

**Agent calls Bash**

```bash
cat > summaries/cera-2014-01.md <<'E'
The paper's main finding, that modafinil increases the connectivity of the right posterior insula, did not hold up in this data: no voxel passed the FDR threshold in any setting tried. One possible reason is that the paper does not say over which voxels it applied that threshold. The groups did not differ before treatment, as reported. The reported absence of a drug effect on the other three insular seeds failed, but on a single voxel that depends on analysis settings. The anterior and posterior insula differed in connectivity only partly as described, and many of their listed connections missed the strict Bonferroni threshold but appeared at a looser one.
E
python3 - <<'E'
p="docs/pilot-notes/cera-2014-01.md"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("prefrontal cortex; a wider mask changes no drug result there.","prefrontal cortex; a wider mask finds no drug effect there either.")
r("output. The groups do not differ before treatment in any setting. The three","output. The groups do not differ before treatment at FDR in any setting. The three")
r("keep all 11 pairs found before, which is weak support, as 17 of the 28 expected\npairs were not there to keep, and","keep all 11 pairs found before, which is weak support, as 28 were expected, and")
r("the ghost of the EPI lies along `j` in all 26 subjects, so","the ghost of the EPI lies along `j` in all 26 subjects, one run each, so")
import textwrap
h,*ps=s.strip().split("\n\n")
s="\n\n".join([h]+[textwrap.fill(" ".join(x.split()),80,break_long_words=False,break_on_hyphens=False) for x in ps])+"\n"
open(p,"w").write(s)
E
wc -w summaries/cera-2014-01.md; cat docs/pilot-notes/cera-2014-01.md
```

```
110 summaries/cera-2014-01.md
# cera-2014, Cera et al. 2014

Two claims reproduced on the dataset, two partially and eleven not reproduced;
none is blocked. Seven outcomes rest on an assumption, among them that no shift
is applied for slice timing, that tissue signals are taken from the smoothed
data, and the main readings of the claims file where the paper leaves a detail
open. The first verification round agreed with all 15 outcomes, but
`no-drug-effect-other-seeds` changed from reproduced to not reproduced in the
revision after it; the second round agreed with all 15 as they now stand, and
nothing was proposed after it, so there was no third round. It pins version
00001. The paper, Cera, Tartaro and Sensi, "Modafinil Alters Intrinsic
Functional Connectivity of the Right Posterior Insula: A Pharmacological Resting
State fMRI Study" (PLoS ONE 9(9):e107145), scans 26 men at rest before and three
hours after 100 mg of modafinil or placebo, 13 per group, and reports that of
four insular seeds only the right posterior one changes with the drug, gaining
connectivity with the superior frontal gyrus, putamen, dorsal anterior cingulate
and other regions. The claims were written from the version of record and its
supplement, with the figures read from their legends only; the paper links no
code. Every claim could be tested, with ANTs and numpy in place of BrainVoyager
[... 72 more lines not kept]
```

**Agent**

# cera-2014, Cera et al. 2014

Two claims reproduced on the dataset, two partially and eleven not reproduced; none is blocked. Seven outcomes rest on an assumption, among them that no shift is applied for slice timing, that tissue signals are taken from the smoothed data, and the main readings of the claims file where the paper leaves a detail open. The first verification round agreed with all 15 outcomes, but `no-drug-effect-other-seeds` changed from reproduced to not reproduced in the revision after it; the second round agreed with all 15 as they now stand, and nothing was proposed after it, so there was no third round. It pins version 00001. The paper, Cera, Tartaro and Sensi, "Modafinil Alters Intrinsic Functional Connectivity of the Right Posterior Insula: A Pharmacological Resting State fMRI Study" (PLoS ONE 9(9):e107145), scans 26 men at rest before and three hours after 100 mg of modafinil or placebo, 13 per group, and reports that of four insular seeds only the right posterior one changes with the drug, gaining connectivity with the superior frontal gyrus, putamen, dorsal anterior cingulate and other regions. The claims were written from the version of record and its supplement, with the figures read from their legends only; the paper links no code. Every claim could be tested, with ANTs and numpy in place of BrainVoyager QX 2.3 and on the 44207 voxels that every session covers, 78% of the brain mask, which leaves out about half of the left temporal pole and left anterior prefrontal cortex; a wider mask finds no drug effect there either. No voxel of the right posterior insula's map passes FDR q < 0.02 in any of 40 rows of settings and readings. At the printed cut of t > 3.93, 2 voxels are positive and 18 negative where about 28 are expected by chance, and at ten of the eleven places of Table 1 the change is smaller with the drug. With 13 subjects per group an effect below 1.54 standard deviations would be missed. The claim that the other three seeds do not change fails on one voxel, a decrease for the left posterior insula in the right precuneus (t = -6.92, q = 0.016); voxels there pass in six of ten settings, and the cause of the change after round 1 is not shown by any output. The groups do not differ before treatment at FDR in any setting. The three claims on the regions connected with the anterior and posterior seeds find 11, 9 and 10 of 28 region and map pairs at the Bonferroni threshold, but 28, 26 and 28 at FDR q < 0.05, so they fail on the threshold and not for absent connections; one-sided, the first would be partial with 14. The anterior maps after treatment keep all 11 pairs found before, which is weak support, as 28 were expected, and descending slice order or a one-sided test would make it partial. Round 1 found that the check of slice order could not exclude interleaved acquisition, and that ascending order turned the main drug claim to reproduced on a single 27 mm3 voxel; in reply the lags were measured for odd and even pairs apart, every claim was run with five slice timings, and head motion was estimated anew for each, after which that voxel no longer passes. The main setting went from descending order to no shift, chosen after the maps of round 1 had been seen. Round 2 found that the evidence for no shift was described too strongly and that the dependence on a two-sided test was not stated; both were corrected. The author asked a reader no questions. The notebook took 29 minutes on four processes at first and 48 at the end. During development a template without a skull gave wrong registrations and the tissue segmentation failed for sub-05 post; both were replaced.

The T1w and EPI headers of a session disagree by about 7 mm, by 2.9 to 11.3 mm along z and always in the same direction, so an analysis that overlays the images by their headers is off by nearly two EPI slices, while one that coregisters them is not affected; which header is wrong cannot be told (major). The BOLD sidecars give the phase encoding direction as `i`, left to right, but the ghost of the EPI lies along `j` in all 26 subjects, one run each, so a distortion correction that follows the field would work along the wrong axis (major). Nothing gives the order of the slices or says whether the images were already corrected for it, which the paper's slice timing correction needs; the images hold no interleaved lag and do not separate no shift from descending order (major). The other findings on the data are minor. Every run has 145 volumes, where the original study (Esposito et al. 2013) reports 140. sub-08 has no T1w image in the post session. The ages, the dose and the time between pill and scan are not given, and no file describes the participant columns or the two sessions. In the paper, the printed threshold, q < 0.02 at t > 3.93, is hard to fit with Table 1: it means that 19 to 38 cm3 of the brain volume tested here pass, where the table's clusters sum to 8.4 cm3 in 1 mm voxels and 228 cm3 in 3 mm voxels. The tables' voxel counts cannot be in the 3 mm voxels of the Methods, as one cluster of 91610 voxels would be 2.5 litres, and Table 1 prints a coordinate as "-407.", read as -40.7. The questions put to the paper's authors are the slice order and whether the deposited images are corrected for it, whether correlations or regression weights went to the group tests, how the three runs were combined, whether the tissue signals were taken before or after smoothing and from which masks, whether 140 or 145 volumes were used, how many voxels the Bonferroni correction covered and whether that test was one-sided or two-sided, and over which voxels the FDR was taken.

The author's points on the protocol: it does not say how to choose when the data cannot settle a detail and one option changes the outcome, and the choice made before seeing results was kept and the other disclosed; claims of absence are judged on the main reading only, yet an outcome that differs between readings rests on an assumption, and both such claims were marked as assumed; the claims file says no volumes were removed but its count of 140 does not match the files' 145, and all were used with 140 as a variant; the rules on outside inputs cover only data the paper relies on, and the template and atlas, which have no DOI or commit, were pinned by SHA-256 and listed under `inputs`; there is no guidance on `measured` when no cluster exists to measure, and it was left out; the README counts towards the run stamp, so editing it after a run forces another 30-minute run, and the protocol could say to write it first; and the severity table does not place a missing field that matters only sometimes, and slice timing was rated major because it changes an outcome.

**Summary**

The paper's main finding, that modafinil increases the connectivity of the right posterior insula, did not hold up in this data: no voxel passed the FDR threshold in any setting tried. One possible reason is that the paper does not say over which voxels it applied that threshold. The groups did not differ before treatment, as reported. The reported absence of a drug effect on the other three insular seeds failed, but on a single voxel that depends on analysis settings. The anterior and posterior insula differed in connectivity only partly as described, and many of their listed connections missed the strict Bonferroni threshold but appeared at a looser one.

(Not part of either file: `targets/dandisets.json` has no entry for ds000133. It is listed in `targets/openneuro.json`, which has no `catalystneuro` field for it, so the notes carry no sentence on a CatalystNeuro conversion.)

## End of run

13 turns, 1 minutes, $0.98 at API prices, result: success.
