# stephan-otto-2017 · recorder · run 52893957691

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) ; do echo "== $f"; cat $f; done; echo; echo ==== ; head -5 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py stephan-otto-2017; ls -la transcripts/stephan-otto-2017 summaries | head -60; grep -n -B3 -A25 'ds000203' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/stephan-otto-2017-01.yaml
```

```
<persisted-output>
Output too large (40.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1d9956e-7e09-41c9-82e2-80790d2e13db/tool-results/byhmtdn2u.txt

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
Output too large (118.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1d9956e-7e09-41c9-82e2-80790d2e13db/tool-results/b1i4alzwi.txt

Preview (first 2KB):
schema_version: 3
id: stephan-otto-2017-01
datasets:
- archive: openneuro
  id: ds000203
  version: '00001'
  doi: 10.18112/openneuro.ds000203.v00001
  relation: primary
paper: doi:10.1371/journal.pone.0169551
date: '2026-12-30'
entry: stephan-otto-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/stephan-otto-2017.yaml
```

```
<persisted-output>
Output too large (48KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1d9956e-7e09-41c9-82e2-80790d2e13db/tool-results/bo4tu6jl7.txt

Preview (first 2KB):
# Claims for Stephan-Otto et al. (2017), PLoS ONE, "Visual Imagery and False Memory for Pictures:
# A Functional Magnetic Resonance Imaging Study in Healthy Participants",
# doi:10.1371/journal.pone.0169551. Its data are in OpenNeuro ds000203.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the full text as served by PubMed Central (PMC5207728, JATS XML flattened to text under
# paper/), main text, Methods, Tables 1 to 5 and the legends. No PDF was supplied. The supplement is
# two figures (S1 Fig and S2 Fig, activity for each trial type at encoding and at recall). Their
# images were not supplied, only their legends, which state no finding, so no claim is made from
# them. The text gives only the title of the Figure 1 legend; the numbers of Figure 1 are in Table 2.
# The bold type the tables use for peak-level significance is lost in the text and is not used.
#
# Code: the paper links none. It names SPM8 under MATLAB 2009a, and Presentation for the stimuli.
# The text supplied has no data availability statement and names no dataset version.
# Of the dataset, only its record in targets/openneuro.json was read (title, and the counts and
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/stephan-otto-2017; for f in *report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1d9956e-7e09-41c9-82e2-80790d2e13db/tool-results/bi902ts68.txt

Preview (first 2KB):
=== answer-report.md
There was one question, and it is answered. The claims file did not change.

**`table4-imagery-wp-ww`** (also raised for `table2-imagery-correct-none`, `table2-imagery-wp-pp`, `encoding-delusion-none` and the other claims that use the score as a covariate)
- **Question:** should the non-verbal score alone, reading (c) of O5, decide "auditory hallucination proneness" in place of the sum of both scores, reading (a)?
- **Answer:** the claim stands, because the file does not misread the paper.
    - **What the paper says:** the Methods say only that "Auditory non-verbal and verbal hallucination proneness scores were computed as well". The Results and Tables then use one unqualified "auditory hallucination proneness" score. No passage says which score it is, and the paper links no code.
    - **What the file already does:** O5 states this gap, names all three readings, and lets the sum decide as an assumption.
    - **Why the evidence offered does not change it:** the match to Table 5 and to the printed correlation appears only once they are recomputed from the dataset. The deciding reading is fixed from the paper before the analysis, so I did not change it on the strength of results.
- **For the author:** this is an open method detail (Author, step 1.6). The answer advises showing the outcomes under (c) beside those under (a), and putting the question to the paper's authors with the Table 5 match as evidence.

`tools/claims_check.py` reports 30 claims, 26 quotes and 0 problems. Only `questions/stephan-otto-2017.yaml` was edited, and nothing was committed.
=== author-answers-report.md
No outcome changed: the reader's answer leaves the claims file as it was. The entry is locked, passes its checks with 0 errors, and ran clea
[... 4 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1d9956e-7e09-41c9-82e2-80790d2e13db/tool-results/byhmtdn2u.txt",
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
[... 563 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1d9956e-7e09-41c9-82e2-80790d2e13db/tool-results/b1i4alzwi.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: stephan-otto-2017-01
3	datasets:
4	- archive: openneuro
5	  id: ds000203
6	  version: '00001'
7	  doi: 10.18112/openneuro.ds000203.v00001
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0169551
10	date: '2026-12-30'
11	entry: stephan-otto-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1650 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1d9956e-7e09-41c9-82e2-80790d2e13db/tool-results/bo4tu6jl7.txt",
 "allow_large": true
}
```

```
1	# Claims for Stephan-Otto et al. (2017), PLoS ONE, "Visual Imagery and False Memory for Pictures:
2	# A Functional Magnetic Resonance Imaging Study in Healthy Participants",
3	# doi:10.1371/journal.pone.0169551. Its data are in OpenNeuro ds000203.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the full text as served by PubMed Central (PMC5207728, JATS XML flattened to text under
8	# paper/), main text, Methods, Tables 1 to 5 and the legends. No PDF was supplied. The supplement is
9	# two figures (S1 Fig and S2 Fig, activity for each trial type at encoding and at recall). Their
10	# images were not supplied, only their legends, which state no finding, so no claim is made from
11	# them. The text gives only the title of the Figure 1 legend; the numbers of Figure 1 are in Table 2.
12	# The bold type the tables use for peak-level significance is lost in the text and is not used.
13	#
14	# Code: the paper links none. It names SPM8 under MATLAB 2009a, and Presentation for the stimuli.
15	# The text supplied has no data availability statement and names no dataset version.
16	# Of the dataset, only its record in targets/openneuro.json was read (title, and the counts and
17	# names of files: 26 subjects, two functional runs each). No data file was opened.
18	#
19	# DATA THE PAPER USED (Methods)
20	# - 26 healthy participants (10 female, age mean 37.3, sd 9.1), with education level and verbal IQ
[... 772 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1d9956e-7e09-41c9-82e2-80790d2e13db/tool-results/bi902ts68.txt",
 "allow_large": true
}
```

```
1	=== answer-report.md
2	There was one question, and it is answered. The claims file did not change.
3	
4	**`table4-imagery-wp-ww`** (also raised for `table2-imagery-correct-none`, `table2-imagery-wp-pp`, `encoding-delusion-none` and the other claims that use the score as a covariate)
5	- **Question:** should the non-verbal score alone, reading (c) of O5, decide "auditory hallucination proneness" in place of the sum of both scores, reading (a)?
6	- **Answer:** the claim stands, because the file does not misread the paper.
7	    - **What the paper says:** the Methods say only that "Auditory non-verbal and verbal hallucination proneness scores were computed as well". The Results and Tables then use one unqualified "auditory hallucination proneness" score. No passage says which score it is, and the paper links no code.
8	    - **What the file already does:** O5 states this gap, names all three readings, and lets the sum decide as an assumption.
9	    - **Why the evidence offered does not change it:** the match to Table 5 and to the printed correlation appears only once they are recomputed from the dataset. The deciding reading is fixed from the paper before the analysis, so I did not change it on the strength of results.
10	- **For the author:** this is an open method detail (Author, step 1.6). The answer advises showing the outcomes under (c) beside those under (a), and putting the question to the paper's authors with the Table 5 match as evidence.
11	
12	`tools/claims_check.py` reports 30 claims, 26 quotes and 0 problems. Only `questions/stephan-otto-2017.yaml` was edited, and nothing was committed.
13	=== author-answers-report.md
14	No outcome changed: the reader's answer leaves the claims file as it was. The entry is locked, passes its checks with 0 errors, and ran clean from a fresh environment in 566 s. The verifier's package is built. I haven't committed or pushed anything.
15	
16	## The question
17	There was one question: should the non-verbal score alone, read
[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rl 'ds000203' targets; grep -c . targets/dandisets.json; python - <<'E'
import json,glob
for f in glob.glob('targets/*.json'):
    d=json.load(open(f)); it=d if isinstance(d,list) else sum([v for v in d.values() if isinstance(v,list)],[]) or list(d.values())
    for x in it:
        s=json.dumps(x)
        if 'ds000203' in s: print(f,s[:2500])
        if f.endswith('dandisets.json') and x is it[0]: print('sample',s[:600])
E
cat summaries/README.md summaries/a{bramson-2023,dams-2017,imon-2019}-01.md; git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -200 | xargs grep -lE 'openneuro|OpenNeuro|SPM' | head; git status --short
```

```
targets/openneuro.json
11862
sample {"dandiset": "000003", "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells", "published_version": "0.261122.2143", "asset_count": 101, "size_gb": 1887.65, "data_standards": ["Neurodata Without Borders (NWB)"], "species": ["Mus musculus - House mouse"], "approaches": ["behavioral approach", "electrophysiological approach"], "papers": [{"doi": "10.1016/j.neuron.2016.12.011", "title": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells", "relation": "IsDescribedBy", "resource_type": "JournalArticle",
targets/openneuro.json {"id": "ds000203", "name": "Visual imagery and false memory for pictures", "url": "https://openneuro.org/datasets/ds000203/versions/00001", "doi": "10.18112/openneuro.ds000203.v00001", "published_version": "00001", "git_commit": "28a500aa1ae7194e6eef9c515eb6527aa1e63f23", "versions": 1, "latest": true, "published": "2018-07-16", "license": "PDDL", "bids_version": "1.0.2", "modalities": ["mri"], "subjects": 26, "sessions": [], "tasks": ["Visual imagery false memory"], "asset_count": 298, "size_gb": 3.3023, "snapshot_size_gb": 2.1269, "data_standards": ["BIDS", "NIfTI"], "validation": {"errors": 2, "warnings": 3228, "codes": ["GZIP_HEADER_FILENAME", "GZIP_HEADER_MTIME", "JSON_KEY_RECOMMENDED", "NOT_INCLUDED", "SIDECAR_KEY_RECOMMENDED", "SUSPICIOUSLY_LONG_EVENT_DESIGN", "TSV_ADDITIONAL_COLUMNS_UNDEFINED"]}, "events": 52, "derivatives": ["mriqc"], "layout": {"CHANGES": {"files": 1, "size": 274}, "README": {"files": 1, "size": 1881}, "T1w.nii.gz": {"files": 26, "size": 469027686}, "T1w_group.html": {"files": 1, "size": 283673}, "bold.json": {"files": 1, "size": 659}, "bold.nii.gz": {"files": 52, "size": 1657145126}, "bold_group.html": {"files": 1, "size": 338156}, "dataset_description.json": {"files": 1, "size": 1022}, "derivatives/mriqc/*.csv": {"files": 2, "size": 67618}, "derivatives/mriqc/*.html": {"files": 80, "size": 
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""Sixteen claims reproduced on the dataset, four partially and nine not reproduced; one, `imagery-lower-than-norm`, is blocked for missing data, as the scores of the 210 participants it compares with are a personal communication. Thirteen outcomes rest on an assumption. Both verification rounds agreed with all 30 outcomes and nothing was proposed after the second, so there was no third round. It pins version 00001, the only snapshot. The paper, Stephan-Otto et al., "Visual Imagery and False Memory for Pictures: A Functional Magnetic Resonance Imaging Study in Healthy Participants" (PLoS ONE, doi:10.1371/journal.pone.0169551), scans 26 healthy participants while they see words with or without pictures and later recall which had a picture, and reports that people with high visual imagery are slower when they falsely remember pictures and activate the amygdala and other regions more at encoding, and frontal and parietal regions more at recall, than people with low imagery. The claims were written from the full text without the images of the two supplementary figures; the paper links no code and leaves open, among others, the event duration in the model, the auditory hallucination score used as a covariate and the rule for matching a map to its regions. Every reading was run, and where they differ the claims file lets impulse events, SRI24 space and the sum of the two auditory scores decide. The scores and response times reproduce: 25.38 pictures and 9.54 words of 45 remembered as pictures, false memories slower than correct ones (1860 against 1576 ms), and marginal means of 2224 and 1596 ms for false memories in the high and low imagery groups. At encoding all four regions of pictures over words are found, but words over pictures fails (cluster FWE p = 0.367) and two of four clusters are found for remembered words over remembered pictures; with events of 3.5 s both of these claims would be reproduced. At recall the caudate is found for remembered pictures and the calcarine and lingual cluster is not; against pictures remembered as words this rests on one cluster of five at p = 0.0495, and small choices move the count from none to three. None of the five claims of more activation with high imagery reproduces. Four of the nine failures, `table2-imagery-correct-none`, `table2-imagery-wp-pp`, `encoding-delusion-none` and `table4-imagery-wp-ww`, rest on the summed auditory score, which is very probably not the paper's: the non-verbal score alone matches all 24 values of Table 5 to within 0.01, and would make the first and third reproduced and the other two partial. With that score and events of 3.5 s, all five regions of `table4-imagery-wp-ww` are found by distance to the printed peaks, while no reading finds more than one of the three regions of `table2-imagery-wp-ww`, the amygdala claim. The author asked a reader in `questions/stephan-otto-2017.yaml` whether the non-verbal score should decide; the answer was that the paper does not say and the claims stand, so the outcomes under each score are shown side by side. SPM8 was replaced by a Python port of its steps, and an EPI template in SRI24 space was made by warping SPM8's. Round 1 found that the dependence on the score and the event duration was understated, that the 4 s shift of the event times was weak at recall and not explained by the volume counts, and that four pairs of left-out recall runs were not run; in reply these were run, every image claim was shown at shifts of -6 to 0 s, and the author found that the clock check had used events of 3.5 s and not impulses as the text said. Round 2 listed ten sentences that the outputs did not support or that left something out, all corrected, among them that -4 s is not the best fit for the impulse model that decides, and that eight outcomes differ at -3 s; the shift was kept, as changing it then would have been choosing after seeing the outcomes. The first full run took 58 minutes because parallel processes competed for CPUs, and the second showed small numerical drift between runs, whose fix changed `encoding-delusion-none` from reproduced to not reproduced; the final clean run of the first draft took 16 minutes and the later ones 566 s and about 15 minutes. The home page of the SRI24 atlas blocks scripts, so a public mirror was used.""",
"""The event times and the images do not share a clock (critical): with events of 3.5 s the contrast of pictures against words is strongest with the event times 4 s earlier than `events.tsv` gives them (mean T 6.52, against 3.32 as given, higher in 26 of 26 participants), and so is the response to all trials at recall (4.31 against 2.69, higher in 24 of 26). With impulses the best shift is 1 to 3 s, so the times are too late but the size of the offset, 1 to 4 s, is not settled; nothing in the files mentions it, and with the times as given pictures over words falls from four regions to one and both partial recall results fall to none. The recall run of sub-02 has 242 volumes and stops before 7 of its 90 trials start, and the other runs have 267 or 265 volumes where the paper's numbers leave 263, with no word on which were removed (major). The paper left out one encoding run and two recall runs for machine errors, and the dataset has all 52 runs and does not mark the three (major); the subgroup sizes narrow them to sub-20 or sub-23 at encoding and to six pairs at recall, and sub-23, sub-02 and sub-21 were assumed. The event files hold no response times, encoding answers or stimulus names, and no file describes their labels; only average response times per answer type are given, in `participants.tsv` (major). The other findings on the data are minor. sub-13 has no false memory but a false memory response time, equal to that of its correct rejections, and sub-08 and sub-21 also have the same average for two answer types. Trials start 5.84 s apart on average, where the paper gives 6.68 s. The bold sidecar gives an echo time of 0.40 s where the paper has 40 ms, and its multiband factor of 4 contradicts its 26 different slice times. The recall run of sub-11 has unexplained steps of about 4% in the whole-head signal. In the paper, 90 trials at a mean of 6.68 s take about 600 s while 270 volumes take 540 s; contrasts with false memories can have at most 24 participants at encoding and 23 at recall, as sub-13 has none, where Tables 1 and 3 give 25 and 24; and the SRI24 and MNI coordinates of the left medial superior frontal peak in Table 1 disagree by 10.5 mm, which suggests a wrong sign or number. Five questions are put to the paper's authors: whether events were modelled as impulses or with 3.5 s, which auditory score was the covariate in the fMRI tests, which runs were left out, which template was used, how SRI24 space was reached and at what voxel size, and whether the 270 volumes include the seven discarded ones and from which volume the event times count.""",
"""The author's points on the protocol: it does not cover data that settle a reading the claims file decides otherwise, and the file was followed with every reading shown and a reader asked; it does not say when a claim of absence, judged once, counts as assumed, and it was marked so where any reading gave a different outcome; it says nothing on undocumented exclusions, and the runs were inferred from the subgroup sizes, taken as an assumption and the alternative run; it has no guidance for software that cannot be installed, such as SPM8 under MATLAB, and a Python port was written and recorded as a deviation; its seed rules cover random draws and not rounding, and the fits were made stable across thread counts and the marginal results reported as such; and reading files by `urls[0]` returned HTTP 500 for the dataset's README, which was read with a matching hash from the snapshot address and the GitHub mirror."""]
open('docs/pilot-notes/stephan-otto-2017-01.md','w').write("# stephan-otto-2017, Stephan-Otto et al. 2017\n\n"+"\n\n".join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in P)+"\n")
s="""The behavioural findings held up in this data, but the main brain imaging finding, stronger activation in people with high visual imagery during false memories of pictures, did not. High imagers were slower when falsely remembering pictures, 2224 against 1596 ms, as reported. Their extra amygdala activation at encoding and frontal and parietal activation at recall were not found, most likely because the paper does not state the event duration or which auditory hallucination score it controlled for. Other choices bring back much of the recall result, but never the full amygdala result. Pictures activated visual areas more than words as reported, once event times that run late in the dataset were shifted, while activation for correctly recalled pictures was only partly found."""
open('summaries/stephan-otto-2017-01.md','w').write(s+"\n"); print(len(s.split()))
E
python $TMPDIR/n.py; grep -nE '—|rather|\*\*' docs/pilot-notes/stephan-otto-2017-01.md summaries/stephan-otto-2017-01.md; wc docs/pilot-notes/stephan-otto-2017-01.md; git status --short docs summaries; cat docs/pilot-notes/stephan-otto-2017-01.md
```

```
123
 108 1373 7869 docs/pilot-notes/stephan-otto-2017-01.md
?? docs/pilot-notes/stephan-otto-2017-01.md
?? summaries/stephan-otto-2017-01.md
# stephan-otto-2017, Stephan-Otto et al. 2017

Sixteen claims reproduced on the dataset, four partially and nine not
reproduced; one, `imagery-lower-than-norm`, is blocked for missing data, as the
scores of the 210 participants it compares with are a personal communication.
Thirteen outcomes rest on an assumption. Both verification rounds agreed with
all 30 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 00001, the only snapshot. The paper, Stephan-Otto
et al., "Visual Imagery and False Memory for Pictures: A Functional Magnetic
Resonance Imaging Study in Healthy Participants" (PLoS ONE,
doi:10.1371/journal.pone.0169551), scans 26 healthy participants while they see
words with or without pictures and later recall which had a picture, and
reports that people with high visual imagery are slower when they falsely
remember pictures and activate the amygdala and other regions more at encoding,
and frontal and parietal regions more at recall, than people with low imagery.
The claims were written from the full text without the images of the two
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import os
f=os.environ['TMPDIR']+'/n.py'; t=open(f).read()
for a,b in [("with events of 3.5 s both of these claims","with events of 3.5 s in SRI24 space both of these claims"),
("the SRI24 and MNI coordinates of the left medial superior frontal peak in Table 1 disagree by 10.5 mm, which","the left medial superior frontal peak of Table 1 misses by 10.5 mm the affine transform that fits the printed SRI24 and MNI pairs to a median of 0.7 mm, which"),
("At recall the caudate is found for remembered pictures and the calcarine and lingual cluster is not; against pictures remembered as words this rests on one cluster of five at p = 0.0495, and small choices move the count from none to three.","At recall both caudates are found for remembered pictures over remembered words, without the calcarine and lingual cluster; over pictures remembered as words only the right caudate is, one cluster of five, at p = 0.0495, and small choices move the count from none to three."),
("The behavioural findings held up in this data, but the main brain imaging finding,","The behavioural findings held up in this data, but the main imaging finding,"),
("Pictures activated visual areas more than words as reported, once event times that run late in the dataset were shifted, while activation for correctly recalled pictures was only partly found.","Pictures activated visual areas more than words, once the dataset's late event times were shifted, while activation for correctly recalled pictures was only partly found.")]:
    assert a in t,a; t=t.replace(a,b)
open(f,'w').write(t)
E
python $TMPDIR/e.py && python $TMPDIR/n.py; cat summaries/stephan-otto-2017-01.md docs/pilot-notes/stephan-otto-2017-01.md; git status --short docs summaries claims attempts entries
```

```
117
The behavioural findings held up in this data, but the main imaging finding, stronger activation in people with high visual imagery during false memories of pictures, did not. High imagers were slower when falsely remembering pictures, 2224 against 1596 ms, as reported. Their extra amygdala activation at encoding and frontal and parietal activation at recall were not found, most likely because the paper does not state the event duration or which auditory hallucination score it controlled for. Other choices bring back much of the recall result, but never the full amygdala result. Pictures activated visual areas more than words, once the dataset's late event times were shifted, while activation for correctly recalled pictures was only partly found.
# stephan-otto-2017, Stephan-Otto et al. 2017

Sixteen claims reproduced on the dataset, four partially and nine not
reproduced; one, `imagery-lower-than-norm`, is blocked for missing data, as the
scores of the 210 participants it compares with are a personal communication.
Thirteen outcomes rest on an assumption. Both verification rounds agreed with
all 30 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 00001, the only snapshot. The paper, Stephan-Otto
et al., "Visual Imagery and False Memory for Pictures: A Functional Magnetic
Resonance Imaging Study in Healthy Participants" (PLoS ONE,
doi:10.1371/journal.pone.0169551), scans 26 healthy participants while they see
words with or without pictures and later recall which had a picture, and
reports that people with high visual imagery are slower when they falsely
remember pictures and activate the amygdala and other regions more at encoding,
and frontal and parietal regions more at recall, than people with low imagery.
The claims were written from the full text without the images of the two
supplementary figures; the paper links no code and leaves open, among others,
the event duration in the model, the auditory hallucinatio
[... 92 more lines not kept]
```

**Agent**

I wrote both files, and changed nothing else. Nothing is committed. `targets/dandisets.json` has no entry for ds000203; its record is in `targets/openneuro.json`, which has no `catalystneuro` field, so the notes don't mention a CatalystNeuro conversion.

**`docs/pilot-notes/stephan-otto-2017-01.md`**

# stephan-otto-2017, Stephan-Otto et al. 2017

Sixteen claims reproduced on the dataset, four partially and nine not reproduced; one, `imagery-lower-than-norm`, is blocked for missing data, as the scores of the 210 participants it compares with are a personal communication. Thirteen outcomes rest on an assumption. Both verification rounds agreed with all 30 outcomes and nothing was proposed after the second, so there was no third round. It pins version 00001, the only snapshot. The paper, Stephan-Otto et al., "Visual Imagery and False Memory for Pictures: A Functional Magnetic Resonance Imaging Study in Healthy Participants" (PLoS ONE, doi:10.1371/journal.pone.0169551), scans 26 healthy participants while they see words with or without pictures and later recall which had a picture, and reports that people with high visual imagery are slower when they falsely remember pictures and activate the amygdala and other regions more at encoding, and frontal and parietal regions more at recall, than people with low imagery. The claims were written from the full text without the images of the two supplementary figures; the paper links no code and leaves open, among others, the event duration in the model, the auditory hallucination score used as a covariate and the rule for matching a map to its regions. Every reading was run, and where they differ the claims file lets impulse events, SRI24 space and the sum of the two auditory scores decide. The scores and response times reproduce: 25.38 pictures and 9.54 words of 45 remembered as pictures, false memories slower than correct ones (1860 against 1576 ms), and marginal means of 2224 and 1596 ms for false memories in the high and low imagery groups. At encoding all four regions of pictures over words are found, but words over pictures fails (cluster FWE p = 0.367) and two of four clusters are found for remembered words over remembered pictures; with events of 3.5 s in SRI24 space both of these claims would be reproduced. At recall both caudates are found for remembered pictures over remembered words, without the calcarine and lingual cluster; over pictures remembered as words only the right caudate is, one cluster of five, at p = 0.0495, and small choices move the count from none to three. None of the five claims of more activation with high imagery reproduces. Four of the nine failures, `table2-imagery-correct-none`, `table2-imagery-wp-pp`, `encoding-delusion-none` and `table4-imagery-wp-ww`, rest on the summed auditory score, which is very probably not the paper's: the non-verbal score alone matches all 24 values of Table 5 to within 0.01, and would make the first and third reproduced and the other two partial. With that score and events of 3.5 s, all five regions of `table4-imagery-wp-ww` are found by distance to the printed peaks, while no reading finds more than one of the three regions of `table2-imagery-wp-ww`, the amygdala claim. The author asked a reader in `questions/stephan-otto-2017.yaml` whether the non-verbal score should decide; the answer was that the paper does not say and the claims stand, so the outcomes under each score are shown side by side. SPM8 was replaced by a Python port of its steps, and an EPI template in SRI24 space was made by warping SPM8's. Round 1 found that the dependence on the score and the event duration was understated, that the 4 s shift of the event times was weak at recall and not explained by the volume counts, and that four pairs of left-out recall runs were not run; in reply these were run, every image claim was shown at shifts of -6 to 0 s, and the author found that the clock check had used events of 3.5 s and not impulses as the text said. Round 2 listed ten sentences that the outputs did not support or that left something out, all corrected, among them that -4 s is not the best fit for the impulse model that decides, and that eight outcomes differ at -3 s; the shift was kept, as changing it then would have been choosing after seeing the outcomes. The first full run took 58 minutes because parallel processes competed for CPUs, and the second showed small numerical drift between runs, whose fix changed `encoding-delusion-none` from reproduced to not reproduced; the final clean run of the first draft took 16 minutes and the later ones 566 s and about 15 minutes. The home page of the SRI24 atlas blocks scripts, so a public mirror was used.

The event times and the images do not share a clock (critical): with events of 3.5 s the contrast of pictures against words is strongest with the event times 4 s earlier than `events.tsv` gives them (mean T 6.52, against 3.32 as given, higher in 26 of 26 participants), and so is the response to all trials at recall (4.31 against 2.69, higher in 24 of 26). With impulses the best shift is 1 to 3 s, so the times are too late but the size of the offset, 1 to 4 s, is not settled; nothing in the files mentions it, and with the times as given pictures over words falls from four regions to one and both partial recall results fall to none. The recall run of sub-02 has 242 volumes and stops before 7 of its 90 trials start, and the other runs have 267 or 265 volumes where the paper's numbers leave 263, with no word on which were removed (major). The paper left out one encoding run and two recall runs for machine errors, and the dataset has all 52 runs and does not mark the three (major); the subgroup sizes narrow them to sub-20 or sub-23 at encoding and to six pairs at recall, and sub-23, sub-02 and sub-21 were assumed. The event files hold no response times, encoding answers or stimulus names, and no file describes their labels; only average response times per answer type are given, in `participants.tsv` (major). The other findings on the data are minor. sub-13 has no false memory but a false memory response time, equal to that of its correct rejections, and sub-08 and sub-21 also have the same average for two answer types. Trials start 5.84 s apart on average, where the paper gives 6.68 s. The bold sidecar gives an echo time of 0.40 s where the paper has 40 ms, and its multiband factor of 4 contradicts its 26 different slice times. The recall run of sub-11 has unexplained steps of about 4% in the whole-head signal. In the paper, 90 trials at a mean of 6.68 s take about 600 s while 270 volumes take 540 s; contrasts with false memories can have at most 24 participants at encoding and 23 at recall, as sub-13 has none, where Tables 1 and 3 give 25 and 24; and the left medial superior frontal peak of Table 1 misses by 10.5 mm the affine transform that fits the printed SRI24 and MNI pairs to a median of 0.7 mm, which suggests a wrong sign or number. Five questions are put to the paper's authors: whether events were modelled as impulses or with 3.5 s, which auditory score was the covariate in the fMRI tests, which runs were left out, which template was used, how SRI24 space was reached and at what voxel size, and whether the 270 volumes include the seven discarded ones and from which volume the event times count.

The author's points on the protocol: it does not cover data that settle a reading the claims file decides otherwise, and the file was followed with every reading shown and a reader asked; it does not say when a claim of absence, judged once, counts as assumed, and it was marked so where any reading gave a different outcome; it says nothing on undocumented exclusions, and the runs were inferred from the subgroup sizes, taken as an assumption and the alternative run; it has no guidance for software that cannot be installed, such as SPM8 under MATLAB, and a Python port was written and recorded as a deviation; its seed rules cover random draws and not rounding, and the fits were made stable across thread counts and the marginal results reported as such; and reading files by `urls[0]` returned HTTP 500 for the dataset's README, which was read with a matching hash from the snapshot address and the GitHub mirror.

**`summaries/stephan-otto-2017-01.md`**

The behavioural findings held up in this data, but the main imaging finding, stronger activation in people with high visual imagery during false memories of pictures, did not. High imagers were slower when falsely remembering pictures, 2224 against 1596 ms, as reported. Their extra amygdala activation at encoding and frontal and parietal activation at recall were not found, most likely because the paper does not state the event duration or which auditory hallucination score it controlled for. Other choices bring back much of the recall result, but never the full amygdala result. Pictures activated visual areas more than words, once the dataset's late event times were shifted, while activation for correctly recalled pictures was only partly found.

## End of run

12 turns, 1 minutes, $1.34 at API prices, result: success.
