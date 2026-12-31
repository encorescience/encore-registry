# tso-2018 · recorder · run 52870480651

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py tso-2018; ls -la transcripts/tso-2018 summaries | head -40; wc attempts/tso-2018-01.yaml claims/tso-2018.yaml transcripts/tso-2018/*report.md; python3 -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if 'ds001339' in json.dumps(o) and not any(isinstance(v,(dict,list)) and 'ds001339' in json.dumps(v) for v in o.values()): print(json.dumps(o,indent=1))
        else:
            for k,v in o.items():
                if 'ds001339' in k: print(k,json.dumps(v,indent=1))
                w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)"
```

**Agent calls Bash**

```bash
cat claims/tso-2018.yaml; cat transcripts/tso-2018/author-report.md
```

```
<persisted-output>
Output too large (39.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dedadeba-7652-4f2d-b8cf-a51ba98d7239/tool-results/badq4stjf.txt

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
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dedadeba-7652-4f2d-b8cf-a51ba98d7239/tool-results/boxg5ppmx.txt

Preview (first 2KB):
# Claims for Tso, Rutherford, Fang, Angstadt & Taylor (2018), PLOS ONE 13(5), e0196503, "The 'social
# brain' is highly sensitive to the mere presence of social information: An automated meta-analysis
# and an independent study", doi:10.1371/journal.pone.0196503, tested on OPENNEURO:ds001339.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record as served by PubMed Central (PMC5933734), full text including the
# Methods, both tables and all legends, in paper/10.1371-journal.pone.0196503.txt, and the only
# supplement, S1 Table (the IAPS image numbers per condition). There is no PDF under paper/ and the
# text garbles Table 2 and leaves out the figures and the data availability statement, so these were
# read from the publisher's copy of the same article (journals.plos.org, article XML and the images of
# Figures 1 to 3). Bayes factors in Figure 3 are printed numbers in that image.
#
# Code. The paper links no analysis code. It names SPM8, SPM12, FSL (mcflirt) and the anovaBF command
# of the R package BayesFactor. Every method below is from the text, a legend or a table, or is named
# as open. The data availability statement gives the dataset (openneuro ds001339 version 00001,
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/tso-2018-01.yaml"
}
```

```
1	schema_version: 3
2	id: tso-2018-01
3	datasets:
4	- archive: openneuro
5	  id: ds001339
6	  version: '00003'
7	  doi: 10.18112/openneuro.ds001339.v00003
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0196503
10	date: '2026-12-30'
11	entry: tso-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 616 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dedadeba-7652-4f2d-b8cf-a51ba98d7239/tool-results/badq4stjf.txt"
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
[... 546 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dedadeba-7652-4f2d-b8cf-a51ba98d7239/tool-results/boxg5ppmx.txt"
}
```

```
1	# Claims for Tso, Rutherford, Fang, Angstadt & Taylor (2018), PLOS ONE 13(5), e0196503, "The 'social
2	# brain' is highly sensitive to the mere presence of social information: An automated meta-analysis
3	# and an independent study", doi:10.1371/journal.pone.0196503, tested on OPENNEURO:ds001339.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md (Reader).
6	#
7	# Text read: the version of record as served by PubMed Central (PMC5933734), full text including the
8	# Methods, both tables and all legends, in paper/10.1371-journal.pone.0196503.txt, and the only
9	# supplement, S1 Table (the IAPS image numbers per condition). There is no PDF under paper/ and the
10	# text garbles Table 2 and leaves out the figures and the data availability statement, so these were
11	# read from the publisher's copy of the same article (journals.plos.org, article XML and the images of
12	# Figures 1 to 3). Bayes factors in Figure 3 are printed numbers in that image.
13	#
14	# Code. The paper links no analysis code. It names SPM8, SPM12, FSL (mcflirt) and the anovaBF command
15	# of the R package BayesFactor. Every method below is from the text, a legend or a table, or is named
16	# as open. The data availability statement gives the dataset (openneuro ds001339 version 00001,
17	# doi:10.5281/zenodo.1210217) and the NeuroSynth page of the term "social".
18	#
19	# Data the paper used, as it reports them (Materials and methods). Fifteen healthy participants, one
20	# lost to archival errors, so 14 (4 female), 23 to 50 years (mean 38.6, SD 10.1). Appraisal task with
[... 448 more lines not kept]
```

**Agent calls Bash**

```bash
tail -n +636 attempts/tso-2018-01.yaml; ls -la transcripts/tso-2018
```

```
total 592
drwxr-xr-x   2 runner runner   4096 Dec 31 00:28 .
drwxr-xr-x 717 runner runner  24576 Dec 31 00:28 ..
-rw-r--r--   1 runner runner   4694 Dec 31 00:28 author-report.md
-rw-r--r--   1 runner runner   2175 Dec 31 00:28 author-revise-1-report.md
-rw-r--r--   1 runner runner  89724 Dec 31 00:28 author-revise-1.md
-rw-r--r--   1 runner runner   2520 Dec 31 00:28 author-revise-2-report.md
-rw-r--r--   1 runner runner  78678 Dec 31 00:28 author-revise-2.md
-rw-r--r--   1 runner runner 201206 Dec 31 00:28 author.md
-rw-r--r--   1 runner runner   2371 Dec 31 00:28 claims-check-report.md
-rw-r--r--   1 runner runner  19996 Dec 31 00:28 claims-check.md
-rw-r--r--   1 runner runner   2597 Dec 31 00:28 claims-report.md
-rw-r--r--   1 runner runner  45711 Dec 31 00:28 claims.md
-rw-r--r--   1 runner runner   8371 Dec 31 00:28 verifier-1-report.md
-rw-r--r--   1 runner runner  39300 Dec 31 00:28 verifier-1.md
-rw-r--r--   1 runner runner   9449 Dec 31 00:28 verifier-2-report.md
-rw-r--r--   1 runner runner  33760 Dec 31 00:28 verifier-2.md
```

**Agent calls Bash**

```bash
cd transcripts/tso-2018; cat author-revise-1-report.md author-revise-2-report.md claims-report.md claims-check-report.md verifier-2-report.md; cd ../..; grep -n -i -A25 -B12 'ds001339' targets/dandisets.json | cut -c1-600; ls targets; head -c 600 targets/dandisets.json; cat summaries/README.md summaries/a[bdgik]*-01.md; head -3 docs/pilot-notes/knierim-2000-02.md; ls questions | grep tso
```

```
Round 1 is answered: no outcome changed, because the verifier gave the same outcome as the attempt for all 12 claims. The entry re-ran cleanly in about 8 minutes with 0 errors. Every number from before is unchanged, and the new text matches the new outputs.

**Added to the notebook**
- **Normalization:** each participant's fit to the template, with a figure. The SPM-style fit worked in all 13 (brain outline overlap, Dice, at least 0.978). A variant using FLIRT's own cost finds the same 4 of 9 regions as the affine fit.
- **ROI coverage:** a map and voxel counts. No missing voxel is outside the field of view; the functional signal is low there. With full coverage, 7 of 9 Bayes factors are still above 3.
- **Table 1 match:** of nine ways to resample and recluster, only the adopted one gives all 11 sizes exactly. No other gives more than 2.
- **Table 2 regions:** the "partially reproduced" grade is fragile. Leaving out one participant gives 4 regions, not 5, in 10 of 13 cases, and the fifth region (right fusiform) is a weak hit. The conclusion now says so.
- **TPJ:** significant voxels near its usual location are listed for description only; the claim stays blocked.

**Corrected**
- The text now says that 13 participants give less power than the paper's 14, and that the "14 as deposited" variant is no support for a claim.
- Two points are now called inferences: that sub-04's images belong to sub-14, and that the T1 headers have left and right correct. Both findings stay rated `critical`, for review in round 2.
- The reason for the "joint" eigenvariate is stated, and the `hrf` docstring is fixed.

**Checked outside the notebook**

These tools can't be pinned in the entry, so no outcome rests on them.
- **`anovaBF`:** agrees with my Bayes factors within 2.5% on all 22 values compared.
- **FLIRT:** lands 1.3 mm from my affine fit on average, but 3.6 mm in sub-07 (8.3 mm at worst).

[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/tso-2018/verifier-1-report.md; cat tools/readme_row.py | head -60
```

```
## A. Outcomes

Under rule M0 of the claims file, the outcome is the one all readings give. Where they differ, I adopt the best supported reading and mark the outcome as resting on an assumption. All imaging outcomes use 13 participants, not 14.

| Claim | Outcome | Reason |
|---|---|---|
| fig1a-ratings-matched | blocked (data_missing) | My query of snapshot 00003 (172 files) shows only T1, bold and events files plus top-level metadata, with no ratings. No part can be tested. |
| fig1b-appraisal-time | blocked (data_missing) | Events columns are onset, duration, Run, Trial and image (cell 11; I also read two events files). `duration` is on-screen time (about 5 s), not time to a button press. No part can be tested. |
| neurosynth-eleven-clusters | reproduced | Release 0.6 has exactly 1,000 studies with the term. With 26 neighbours there are 135 clusters, 11 of at least 100 voxels, and all 11 regions are present (cell 21). |
| table1-neurosynth-values | reproduced (assumption: downsampling and reclustering) | "Nearest, ties down, reclustered" matches all 11 sizes exactly, with peaks within 0.015 and z-weighted centres equal to one decimal (cell 23). The other forms pass 8, 5 and 0 of 11. M4 prefers the form closest to Table 1. |
| table2-social-regions | partially_reproduced (assumption: SPM-style normalization) | SPM style finds 5 of 9 regions (partial); FLIRT style finds 4 of 9 (not reproduced) (cell 25). I adopt SPM style: SPM8 is named, and all 10 Table 2 peaks lie on SPM's default grid against 0 on FSL's (cell 23). The result sits on the 5-region boundary. |
| table2-cluster-values | not_reproduced | 2 of 17 values (SPM) and 4 of 17 (FLIRT) are within 10%, and partial needs 9 (cell 28). The three largest clusters are still L OTJ, PCC and R OTJ. |
| fig2-map-overlap | partially_reproduced (assumption: significant clusters, SPM style) | Significant clusters overlap in 6 of 9 regions (SPM) or 4 of 9 (FLIRT); both amygdalae and R temporal pole are missing. At uncorr
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""No claim that uses the dataset alone reproduced, one did partially, one did not reproduce and two are blocked, both for missing data; the six claims that also use the NeuroSynth map (`with_inputs`) are counted apart, with one reproduced, three partially, one not reproduced and one blocked as `methods_underspecified`, and the two claims on NeuroSynth alone (`data: elsewhere`) both reproduced. Four outcomes rest on an assumption: `table1-neurosynth-values` on how the map was downsampled to 3 mm, `table2-social-regions` on SPM8 style normalization, `fig2-map-overlap` on that and on significant clusters as the threshold, and `fig3-no-credible-effect-ifg-ltp` on the normalization and the masks. Both verification rounds agreed with all 12 outcomes and nothing was proposed after the second, so there was no third round. It pins version 00003, where the paper cites 00001, whose events files do not give the conditions. The paper, Tso, Rutherford, Fang, Angstadt and Taylor, "The 'social brain' is highly sensitive to the mere presence of social information: An automated meta-analysis and an independent study" (PLOS ONE 13(5):e0196503), compares the NeuroSynth map of the term "social" with fMRI of 14 healthy participants who appraised social and non-social IAPS pictures, and reports that the two maps strongly resemble each other, that all 11 NeuroSynth regions respond more to social pictures and that Bayesian evidence favours a social effect in 9 of them. The claims were written from the version of record, with Table 2 and the figures read from the publisher's copy; the paper links no code. The imaging claims could be tested, on 13 participants and with the steps of SPM and FSL rewritten in Python; the claims that ratings and appraisal times are matched could not, as the dataset has no behaviour, nor could the absence of the temporo-parietal junction (TPJ), which the paper does not define. The NeuroSynth website was offline (503), so the map was computed from database release 0.6, which has the paper's 1,000 studies with the term; it gives the paper's 135 clusters and 11 large ones, and one way of resampling and clustering, found by comparing variants with Table 1, gives all 11 sizes exactly, where no other of nine gives more than 2. Social pictures give the higher mean in all 11 regions in each of 16 combinations of open choices. The Bayes factor is above 3 in 7 of the 9 regions in every combination, with 1.75 in the right temporal pole and 1.58 in the right amygdala, and this shortfall cannot be assigned to signal loss, misalignment, the missing participant or a real difference. The right inferior frontal gyrus has 0.54, no credible effect as reported, but the left temporal pole has 1.79 against the paper's 0.91. The whole-brain map finds 5 of the 9 regions of Table 2 with SPM8 style normalization and 4 with an affine one, which alone would be not reproduced; the fifth region, the right fusiform gyrus, rests on 7 voxels of a neighbouring cluster, and with one participant left out 5 regions are found in 3 cases and 4 in 10. The overlap with NeuroSynth holds in 6 of 9 regions with significant clusters and in all 9 with all voxels at p < .005, which alone would be reproduced. Of the 17 cluster values of Table 2, 2 are within 10%, and of the 11 Bayes factors none in the adopted reading and at most 2 in any, though their log values correlate with the paper's at 0.91 to 0.97. Round 1 found that the normalization decides two grades, that the quality of the registration was not shown, that the amygdala and temporal pole regions were covered only in part and that 13 participants give less power; in reply the fit of each participant, a coverage map and a leave-one-out check were added. Round 2 found sentences the outputs did not support, among them that missing voxels do not explain the two weak Bayes factors, which was withdrawn. SPM was not run, so agreement with it is untested. The author asked a reader no questions. The author's work ran from about 21:30 to 22:21 UTC and the notebook takes about 8 minutes on 4 CPUs; the first full run failed on a column-order error in the last analysis cell, which was fixed.""",
"""The images of sub-04 are those of sub-14 (critical): both T1 images and functional runs 1 to 3 have identical voxels in all three snapshots, while the events files differ, so the dataset holds 13 distinct participants, not 14, and an analysis of all 14 counts one twice. That the images are sub-14's is an inference, from its five runs against sub-04's three. Left and right are reversed in the headers of the functional images compared with the T1 images (critical): in all 13 participants the functional image fits the T1 better when mirrored (normalized mutual information higher by 0.002 to 0.011), and an analysis that follows the headers exchanges the hemispheres. That the T1 header is the right one is an inference, supported by a weak asymmetry of the T1 images (correlation 0.07 to 0.25) and by the lateral peaks of Table 2. The valence and arousal ratings and the button presses are not in the dataset, which also has no participants file and no README (major). In snapshots 00001 and 00002 the events files give neither the picture nor the condition, so social and non-social blocks cannot be told apart (major), and the sform of 67 of the 68 functional files is all zero although its code marks it as valid (minor); both are fixed in 00003, and both findings were added after round 2 and not reviewed. The other findings on the data are minor. The condition codes in the events files are not described, and picture 3030 is shown where S1 Table lists 3053. The T1 images of all 14 subjects are skull-stripped, with 116 to 124 slices of 1.0 mm where the paper reports 100 of 1.5 mm, and the dataset does not say how they were processed. The DatasetDOI field, 10.52181/zenodod.1210217, does not resolve; the paper gives 10.5281/zenodo.1210217. Five questions are put to the paper's authors: which algorithm normalized the images to the MNI152 brain, how the NeuroSynth map was taken from 2 to 3 mm and from which release, whether the study's map in Figure 2 was limited to significant clusters, whether the first eigenvector was taken over both conditions together or for each, which changes the Bayes factor of the left occipito-temporal junction about twentyfold but no outcome, and which region is meant by the TPJ.""",
"""The author's points on the protocol: it says to pin the version the paper cites, 00001, but the task specified 00003, which was used; it does not say when a reimplementation of unavailable software is acceptable and when to block as `not_runnable`, and the SPM and FSL steps were rewritten in Python and recorded as a deviation; the outside map was offline and was recomputed from a NeuroSynth release at a fixed commit; it does not discuss the circularity of choosing a reading by its fit to the expected values, which the claims file allows for Table 1, and the outcome was marked as assumed with every reading shown; counting each recording once conflicts with matching the paper's 14 participants, and 13 were used with 14 as a variant; the `measured` field cannot mark a region with no cluster, so it was left out for `table2-cluster-values` and the numbers put in the notes; and the example entry uses bold in its header, which the instructions forbid."""]
w=lambda p: textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/tso-2018-01.md','w').write("# tso-2018, Tso et al. 2018\n\n"+"\n\n".join(map(w,P))+"\n")
s="""The paper's main findings held up in part in this data. All 11 "social" brain regions, which a recomputed NeuroSynth meta-analysis gave as reported, responded more to social than to non-social pictures. Bayesian evidence for this was substantial in 7 of the 9 regions reported, falling short in the right amygdala and right temporal pole for reasons that could not be settled. The whole-brain comparison and its overlap with the meta-analysis recovered only some of the reported regions, not the amygdala, most likely because one participant's images are missing and the paper does not name its normalization method. Whether picture ratings and appraisal times were matched between conditions could not be tested, as the dataset has no behavioural data."""
open('summaries/tso-2018-01.md','w').write(s+"\n")
print(len(s.split()))
E
python3 $TMPDIR/n.py; cat docs/pilot-notes/tso-2018-01.md; grep -niE "rather|—|–|\*\*" docs/pilot-notes/tso-2018-01.md summaries/tso-2018-01.md; git status --short | head -20; grep -c catalystneuro targets/openneuro.json; grep -l ds001339 targets/*; python3 -c "
import json;print([t for t in json.load(open('targets/openneuro.json')).get('targets',[]) if 'ds001339' in json.dumps(t)])" | cut -c1-1500
```

```
119
# tso-2018, Tso et al. 2018

No claim that uses the dataset alone reproduced, one did partially, one did not
reproduce and two are blocked, both for missing data; the six claims that also
use the NeuroSynth map (`with_inputs`) are counted apart, with one reproduced,
three partially, one not reproduced and one blocked as
`methods_underspecified`, and the two claims on NeuroSynth alone (`data:
elsewhere`) both reproduced. Four outcomes rest on an assumption:
`table1-neurosynth-values` on how the map was downsampled to 3 mm,
`table2-social-regions` on SPM8 style normalization, `fig2-map-overlap` on that
and on significant clusters as the threshold, and
`fig3-no-credible-effect-ifg-ltp` on the normalization and the masks. Both
verification rounds agreed with all 12 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 00003, where the paper
cites 00001, whose events files do not give the conditions. The paper, Tso,
Rutherford, Fang, Angstadt and Taylor, "The 'social brain' is highly sensitive
to the mere presence of social information: An automated meta-analysis and an
independent study" (PLOS ONE 13(5):e0196503), compares the NeuroSynth map of
the term "social" with fMRI of 14 healthy participants who appraised social and
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/recovered only some of the reported regions, not the amygdala, most likely/recovered only some of the reported regions, most likely/" $TMPDIR/n.py
sed -i "s/where no other of nine gives more than 2/where none of the other eight combinations gives more than 2/" $TMPDIR/n.py
python3 $TMPDIR/n.py; cat summaries/tso-2018-01.md; grep -A1 "exactly, where" docs/pilot-notes/tso-2018-01.md; python3 -c "
import json;print([(t.get('catalystneuro'),t.get('entry')) for t in json.load(open('targets/openneuro.json'))['targets'] if t['id']=='ds001339'])"
```

```
116
The paper's main findings held up in part in this data. All 11 "social" brain regions, which a recomputed NeuroSynth meta-analysis gave as reported, responded more to social than to non-social pictures. Bayesian evidence for this was substantial in 7 of the 9 regions reported, falling short in the right amygdala and right temporal pole for reasons that could not be settled. The whole-brain comparison and its overlap with the meta-analysis recovered only some of the reported regions, most likely because one participant's images are missing and the paper does not name its normalization method. Whether picture ratings and appraisal times were matched between conditions could not be tested, as the dataset has no behavioural data.
gives all 11 sizes exactly, where none of the other eight combinations gives
more than 2. Social pictures give the higher mean in all 11 regions in each of
[([], None)]
```

**Agent**

# tso-2018, Tso et al. 2018

No claim that uses the dataset alone reproduced, one did partially, one did not reproduce and two are blocked, both for missing data; the six claims that also use the NeuroSynth map (`with_inputs`) are counted apart, with one reproduced, three partially, one not reproduced and one blocked as `methods_underspecified`, and the two claims on NeuroSynth alone (`data: elsewhere`) both reproduced. Four outcomes rest on an assumption: `table1-neurosynth-values` on how the map was downsampled to 3 mm, `table2-social-regions` on SPM8 style normalization, `fig2-map-overlap` on that and on significant clusters as the threshold, and `fig3-no-credible-effect-ifg-ltp` on the normalization and the masks. Both verification rounds agreed with all 12 outcomes and nothing was proposed after the second, so there was no third round. It pins version 00003, where the paper cites 00001, whose events files do not give the conditions. The paper, Tso, Rutherford, Fang, Angstadt and Taylor, "The 'social brain' is highly sensitive to the mere presence of social information: An automated meta-analysis and an independent study" (PLOS ONE 13(5):e0196503), compares the NeuroSynth map of the term "social" with fMRI of 14 healthy participants who appraised social and non-social IAPS pictures, and reports that the two maps strongly resemble each other, that all 11 NeuroSynth regions respond more to social pictures and that Bayesian evidence favours a social effect in 9 of them. The claims were written from the version of record, with Table 2 and the figures read from the publisher's copy; the paper links no code. The imaging claims could be tested, on 13 participants and with the steps of SPM and FSL rewritten in Python; the claims that ratings and appraisal times are matched could not, as the dataset has no behaviour, nor could the absence of the temporo-parietal junction (TPJ), which the paper does not define. The NeuroSynth website was offline (503), so the map was computed from database release 0.6, which has the paper's 1,000 studies with the term; it gives the paper's 135 clusters and 11 large ones, and one way of resampling and clustering, found by comparing variants with Table 1, gives all 11 sizes exactly, where none of the other eight combinations gives more than 2. Social pictures give the higher mean in all 11 regions in each of 16 combinations of open choices. The Bayes factor is above 3 in 7 of the 9 regions in every combination, with 1.75 in the right temporal pole and 1.58 in the right amygdala, and this shortfall cannot be assigned to signal loss, misalignment, the missing participant or a real difference. The right inferior frontal gyrus has 0.54, no credible effect as reported, but the left temporal pole has 1.79 against the paper's 0.91. The whole-brain map finds 5 of the 9 regions of Table 2 with SPM8 style normalization and 4 with an affine one, which alone would be not reproduced; the fifth region, the right fusiform gyrus, rests on 7 voxels of a neighbouring cluster, and with one participant left out 5 regions are found in 3 cases and 4 in 10. The overlap with NeuroSynth holds in 6 of 9 regions with significant clusters and in all 9 with all voxels at p < .005, which alone would be reproduced. Of the 17 cluster values of Table 2, 2 are within 10%, and of the 11 Bayes factors none in the adopted reading and at most 2 in any, though their log values correlate with the paper's at 0.91 to 0.97. Round 1 found that the normalization decides two grades, that the quality of the registration was not shown, that the amygdala and temporal pole regions were covered only in part and that 13 participants give less power; in reply the fit of each participant, a coverage map and a leave-one-out check were added. Round 2 found sentences the outputs did not support, among them that missing voxels do not explain the two weak Bayes factors, which was withdrawn. SPM was not run, so agreement with it is untested. The author asked a reader no questions. The author's work ran from about 21:30 to 22:21 UTC and the notebook takes about 8 minutes on 4 CPUs; the first full run failed on a column-order error in the last analysis cell, which was fixed.

The images of sub-04 are those of sub-14 (critical): both T1 images and functional runs 1 to 3 have identical voxels in all three snapshots, while the events files differ, so the dataset holds 13 distinct participants, not 14, and an analysis of all 14 counts one twice. That the images are sub-14's is an inference, from its five runs against sub-04's three. Left and right are reversed in the headers of the functional images compared with the T1 images (critical): in all 13 participants the functional image fits the T1 better when mirrored (normalized mutual information higher by 0.002 to 0.011), and an analysis that follows the headers exchanges the hemispheres. That the T1 header is the right one is an inference, supported by a weak asymmetry of the T1 images (correlation 0.07 to 0.25) and by the lateral peaks of Table 2. The valence and arousal ratings and the button presses are not in the dataset, which also has no participants file and no README (major). In snapshots 00001 and 00002 the events files give neither the picture nor the condition, so social and non-social blocks cannot be told apart (major), and the sform of 67 of the 68 functional files is all zero although its code marks it as valid (minor); both are fixed in 00003, and both findings were added after round 2 and not reviewed. The other findings on the data are minor. The condition codes in the events files are not described, and picture 3030 is shown where S1 Table lists 3053. The T1 images of all 14 subjects are skull-stripped, with 116 to 124 slices of 1.0 mm where the paper reports 100 of 1.5 mm, and the dataset does not say how they were processed. The DatasetDOI field, 10.52181/zenodod.1210217, does not resolve; the paper gives 10.5281/zenodo.1210217. Five questions are put to the paper's authors: which algorithm normalized the images to the MNI152 brain, how the NeuroSynth map was taken from 2 to 3 mm and from which release, whether the study's map in Figure 2 was limited to significant clusters, whether the first eigenvector was taken over both conditions together or for each, which changes the Bayes factor of the left occipito-temporal junction about twentyfold but no outcome, and which region is meant by the TPJ.

The author's points on the protocol: it says to pin the version the paper cites, 00001, but the task specified 00003, which was used; it does not say when a reimplementation of unavailable software is acceptable and when to block as `not_runnable`, and the SPM and FSL steps were rewritten in Python and recorded as a deviation; the outside map was offline and was recomputed from a NeuroSynth release at a fixed commit; it does not discuss the circularity of choosing a reading by its fit to the expected values, which the claims file allows for Table 1, and the outcome was marked as assumed with every reading shown; counting each recording once conflicts with matching the paper's 14 participants, and 13 were used with 14 as a variant; the `measured` field cannot mark a region with no cluster, so it was left out for `table2-cluster-values` and the numbers put in the notes; and the example entry uses bold in its header, which the instructions forbid.

---

The paper's main findings held up in part in this data. All 11 "social" brain regions, which a recomputed NeuroSynth meta-analysis gave as reported, responded more to social than to non-social pictures. Bayesian evidence for this was substantial in 7 of the 9 regions reported, falling short in the right amygdala and right temporal pole for reasons that could not be settled. The whole-brain comparison and its overlap with the meta-analysis recovered only some of the reported regions, most likely because one participant's images are missing and the paper does not name its normalization method. Whether picture ratings and appraisal times were matched between conditions could not be tested, as the dataset has no behavioural data.

## End of run

11 turns, 1 minutes, $0.90 at API prices, result: success.
