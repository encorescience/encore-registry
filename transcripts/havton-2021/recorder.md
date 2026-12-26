# havton-2021 · recorder · run 51989601316

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py havton-2021; ls -la transcripts/havton-2021 summaries | head -60; wc attempts/havton-2021-01.yaml claims/havton-2021.yaml transcripts/havton-2021/*.md
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b66b6a6-6ff4-448a-81e9-76d930e69b63/tool-results/b02wuai2o.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/havton-2021.yaml; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and ('SPARC:225' ==v or v=='225') for v in x.values()): print(json.dumps(x,indent=1))
        for k,v in x.items():
            if k=='SPARC:225': print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)"
```

```
<persisted-output>
Output too large (44.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b66b6a6-6ff4-448a-81e9-76d930e69b63/tool-results/bcgjbie1k.txt

Preview (first 2KB):
# Claims for Havton et al. (2021), "Human organ donor-derived vagus nerve biopsies allow for well-preserved ultrastructure
# and high-resolution mapping of myelinated and unmyelinated fibers", Sci. Rep., on SPARC:225.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the open access full text from Europe PMC (PMC8668909, JATS XML flattened;
# paper/10.1038-s41598-021-03248-1.txt), with the abstract, Introduction, Results, Table 1, figure
# legends, Discussion and Methods. The text cites no supplement. No PDF was supplied, so no figure
# was read; the histograms of Figures 1, 3 and 4 and the plots of Figure 5 are known only from
# their legends and the Results. The reference list is empty in the text read.
#
# Code read: none. The paper links no code and has no data availability statement in the text
# read. The Methods name the tools, Neurolucida 360 for segmentation and Prism 8 for statistics
# and frequency distributions.
#
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/havton-2021-01.yaml
```

```
<persisted-output>
Output too large (45.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b66b6a6-6ff4-448a-81e9-76d930e69b63/tool-results/bqdwlbjb8.txt

Preview (first 2KB):
schema_version: 3
id: havton-2021-01
datasets:
- archive: sparc
  id: '225'
  version: '1'
  doi: 10.26275/rt8g-gu2v
  relation: primary
paper: doi:10.1038/s41598-021-03248-1
date: '2026-12-26'
entry: havton-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/havton-2021/author-report.md; for f in transcripts/havton-2021/*-report.md; do case $f in *author-report.md) ;; *) echo "== $f"; cat $f;; esac; done
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b66b6a6-6ff4-448a-81e9-76d930e69b63/tool-results/bh7rp7lzy.txt

Preview (first 2KB):
The attempt on Havton et al. (2021) is written and handed over for verification: 7 claims reproduced, 1 partially reproduced and 22 blocked. The entry passes its checks and runs cleanly in 79 s. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| fig5d-ratio-higher-abdominal | reproduced | 4.98 cervical, 33.4 abdominal, exact p = 0.0025, as printed |
| fig5e-g-ratio-no-difference | reproduced | 0.417 and 0.424, p = 0.755 |
| fig5f-remak-ratio-no-difference | reproduced, on an assumption | 23.3 and 21.7, p = 0.876 |
| majority-unmyelinated | reproduced | 79.8% and 96.7% |
| fig2d-cervical-unmyelinated-interspersed | reproduced | unmyelinated axons outnumber myelinated fibers in 7 of 7 samples |
| fig3abc-abdominal-sparse-myelinated | reproduced | 3.6 to 13.1% of the area; tested on EM, not light microscopy |
| fig3kl-abdominal-em-unmyelinated-dominate | reproduced | holds in 5 of 5 samples, narrowly in 012-4 (13.6% against 13.1% of the area) |
| fig2-cervical-em-preservation | partially reproduced | 3 of 5 structures seen in both donors |
| fig4c (2 claims), fig4f (2 claims) | blocked, `metadata_insufficient` | the areas of Figure 4 are not marked |
| fig5a, fig5b, fig5c, table1-intersubject-variability, sexes-overlap | blocked, `data_missing` | no whole-nerve endoneurium areas |
[... 11 more lines not kept]
```

**Agent**

Outputs were truncated; reading them in full.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b66b6a6-6ff4-448a-81e9-76d930e69b63/tool-results/b02wuai2o.txt"
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 568 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b66b6a6-6ff4-448a-81e9-76d930e69b63/tool-results/bcgjbie1k.txt"
}
```

```
1	# Claims for Havton et al. (2021), "Human organ donor-derived vagus nerve biopsies allow for well-preserved ultrastructure
2	# and high-resolution mapping of myelinated and unmyelinated fibers", Sci. Rep., on SPARC:225.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read: the open access full text from Europe PMC (PMC8668909, JATS XML flattened;
8	# paper/10.1038-s41598-021-03248-1.txt), with the abstract, Introduction, Results, Table 1, figure
9	# legends, Discussion and Methods. The text cites no supplement. No PDF was supplied, so no figure
10	# was read; the histograms of Figures 1, 3 and 4 and the plots of Figure 5 are known only from
11	# their legends and the Results. The reference list is empty in the text read.
12	#
13	# Code read: none. The paper links no code and has no data availability statement in the text
14	# read. The Methods name the tools, Neurolucida 360 for segmentation and Prism 8 for statistics
15	# and frequency distributions.
16	#
17	# The dataset, from its title and description on the archive only: "Ultrastructural analysis of
18	# human vagus nerve", "Ultrastructural studies of cervical and sub-diaphragmatic human vagus nerve
19	# segments" (doi:10.26275/rt8g-gu2v, version 1). It is meant to hold the electron microscopy (EM)
20	# of the paper. The light microscopy (LM) claims (Figures 1 to 3) are included all the same.
[... 676 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b66b6a6-6ff4-448a-81e9-76d930e69b63/tool-results/bqdwlbjb8.txt"
}
```

```
1	schema_version: 3
2	id: havton-2021-01
3	datasets:
4	- archive: sparc
5	  id: '225'
6	  version: '1'
7	  doi: 10.26275/rt8g-gu2v
8	  relation: primary
9	paper: doi:10.1038/s41598-021-03248-1
10	date: '2026-12-26'
11	entry: havton-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 778 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b66b6a6-6ff4-448a-81e9-76d930e69b63/tool-results/bh7rp7lzy.txt"
}
```

```
1	The attempt on Havton et al. (2021) is written and handed over for verification: 7 claims reproduced, 1 partially reproduced and 22 blocked. The entry passes its checks and runs cleanly in 79 s. Nothing is committed.
2	
3	## 1. Outcomes
4	
5	| Claim | Outcome | Key numbers |
6	|---|---|---|
7	| fig5d-ratio-higher-abdominal | reproduced | 4.98 cervical, 33.4 abdominal, exact p = 0.0025, as printed |
8	| fig5e-g-ratio-no-difference | reproduced | 0.417 and 0.424, p = 0.755 |
9	| fig5f-remak-ratio-no-difference | reproduced, on an assumption | 23.3 and 21.7, p = 0.876 |
10	| majority-unmyelinated | reproduced | 79.8% and 96.7% |
11	| fig2d-cervical-unmyelinated-interspersed | reproduced | unmyelinated axons outnumber myelinated fibers in 7 of 7 samples |
12	| fig3abc-abdominal-sparse-myelinated | reproduced | 3.6 to 13.1% of the area; tested on EM, not light microscopy |
13	| fig3kl-abdominal-em-unmyelinated-dominate | reproduced | holds in 5 of 5 samples, narrowly in 012-4 (13.6% against 13.1% of the area) |
14	| fig2-cervical-em-preservation | partially reproduced | 3 of 5 structures seen in both donors |
15	| fig4c (2 claims), fig4f (2 claims) | blocked, `metadata_insufficient` | the areas of Figure 4 are not marked |
16	| fig5a, fig5b, fig5c, table1-intersubject-variability, sexes-overlap | blocked, `data_missing` | no whole-nerve endoneurium areas |
17	| donor-age-by-sex | blocked, `data_missing` | 10 of 27 donors present |
18	| Figure 1 (7 claims), fig2abc, Figure 3D to 3J (4 claims) | blocked, `data_missing` | no light micrographs or perineurium outlines |
19	
20	## 2. The dataset, assumptions and questions
[... 322 more lines not kept]
```

**Agent**

The dataset lookup in `targets/dandisets.json` printed nothing, so I'll check that file's structure and read a few summaries for style.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[:1])
def w(x,p=''):
    if isinstance(x,dict):
        if any(isinstance(v,str) and ('rt8g-gu2v' in v or 's41598-021-03248-1' in v) for v in x.values()) or 'havton' in json.dumps(x)[:3000] and len(json.dumps(x))<5000: print(p,json.dumps(x,indent=1)[:4000]); return
        for k,v in x.items(): w(v,p+'/'+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): w(v,p+f'/{i}')
w(d)
E
grep -n -i -E 'SPARC:225"|rt8g|havton' -r targets | cut -c1-400 | head
cat summaries/README.md summaries/{adams-2017,aimon-2019,alonso-2020}-01.md; grep -il sparc docs/pilot-notes/*.md | head; grep -h -o "The dataset was not converted[^.]*\." docs/pilot-notes/*.md | head -3; git status --short
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
targets/sparc.json:12370:   "doi": "10.26275/rt8g-gu2v",
targets/sparc.json:12375:    "10.26275/rt8g-gu2v"
targets/sparc.json:12823:     "name": "Leif Havton",
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
In simulations of the deposited models, the paper's c
[... 17 more lines not kept]
```

**Agent**

`targets/dandisets.json` has no entry for this dataset; it is listed in `targets/sparc.json`. I'll check that entry and how earlier SPARC notes open their second paragraph.

**Agent calls Bash**

```bash
sed -n 12355,12420p targets/sparc.json; grep -c catalystneuro targets/sparc.json targets/dandisets.json; for f in bayles-2018-01 lohani-2022-01 pelot-2020-02 xia-2021-01; do echo "== $f"; awk 'BEGIN{RS=""} {print substr($0,1,500) "\n--"}' docs/pilot-notes/$f.md; done; grep -n -i "converted by\|catalystneuro" docs/agents/recorder.md
```

```
"doi": "10.1038/s41598-020-70216-6",
     "title": "Compression and stretch sensitive submucosal neurons of the porcine and human colon",
     "relation": "IsDescribedBy",
     "resource_type": "JournalArticle",
     "preprint": false,
     "pmid": "32796868",
     "pmcid": "PMC7428018"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "225",
   "name": "Ultrastructural analysis of human vagus nerve",
   "url": "https://sparc.science/datasets/225?type=dataset",
   "doi": "10.26275/rt8g-gu2v",
   "published_version": "1",
   "latest": "1",
   "versions": 1,
   "version_dois": [
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
paras=["""Seven claims reproduced on the dataset, one partially, none not reproduced and 22 blocked, 18 for missing data and four, the claims on the areas of Figure 4, as `metadata_insufficient`. Two outcomes rest on an assumption: `fig5f-remak-ratio-no-difference`, on a judgement by eye of which Schwann cell nuclei belong to a myelinated axon, and `fig3kl-abdominal-em-unmyelinated-dominate`, that compact myelin means a dense sheath, without which it would be partially reproduced. Both verification rounds agreed with all 30 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 1, the only published version. The paper, Havton et al., "Human organ donor-derived vagus nerve biopsies allow for well-preserved ultrastructure and high-resolution mapping of myelinated and unmyelinated fibers" (Sci. Rep., doi:10.1038/s41598-021-03248-1), describes cervical and abdominal vagus nerve biopsies from 27 organ donors by light and electron microscopy (EM), and reports that most axons are unmyelinated at both sites, that the cervical nerve has more myelinated fibers and the abdominal nerve a higher ratio of unmyelinated to myelinated fibers, and that total fiber number, G-ratio and Remak bundle size do not differ between them. The claims were written from the open access full text without its figures; the paper cites no supplement and links no code. The claims on counts, ratios and G-ratios in the 12 EM regions of interest (seven cervical and five abdominal, from 10 donors) could be tested; those on light micrographs, on the fiber numbers of the whole nerve, on the ages of all 27 donors and on Figure 4 could not. The deposited contours are the paper's, as Table 1's myelinated and unmyelinated numbers are the deposited counts times one common factor in each of the 12 samples. The ratio of unmyelinated to myelinated fibers is 4.98 cervical and 33.4 abdominal with exact p = 0.0025, as printed, the unmyelinated share is 79.8% and 96.7%, and the G-ratio is 0.417 and 0.424 (p = 0.755). `fig2-cervical-em-preservation` is partial because three of the five structures are seen in both donors of Figure 2; myelin lamellae and the basal lamina are not resolved in images sampled at 8.7 to 8.8 nm per pixel, and the higher magnification micrographs are not deposited. Round 1 found the Remak bundle ratio weakly supported, as it rested on a 0.2 µm distance cutoff set after seeing the counts Table 1 implies, where the criterion asks for a judgement on the image; in reply the author judged all 628 nuclei by eye, which gives 23.0 and 20.5 (p = 0.755) where the cutoff gave 23.3 and 21.7. The judge had seen the implied counts, so the match with Table 1 is not independent support, and with the doubtful nuclei left out and one cervical sample per donor the cervical mean is 25.0 against a limit of 24.7, which would be partially reproduced; no difference between the sites is found under any grouping of the judgements. Round 2 asked that the assumption behind `fig3kl-abdominal-em-unmyelinated-dominate` be marked and found four findings worded beyond the outputs, which were reworded. The author asked a reader no questions. The author's session took about 30 minutes (16:38 to 17:08 UTC); the first full notebook run took 198 s, as one figure was slow to draw, later ones 75 to 79 s, and the last 221 s. No notebook run failed.""",
"""The stated scale of sample 008-3 (0.008734 µm per pixel) is too small by a factor of about 2.5 (major): its nuclei, unmyelinated axons and myelinated fibers have median diameters 2.5 to 2.8 times below the median of the other 11 samples, and the burned-in 10 µm bar has the same error. Ten of the 12 images, this one included, carry one Photoshop scale preset, and no file records another scale for 008-3. The paper used this scale, so if the whole-nerve area was measured at a correct one, the fiber numbers of abdominal subject 1 in Table 1 are too high by the square of the factor; count ratios and G-ratios are not affected. The dataset holds only the EM regions of interest: the light micrographs behind Figures 1 to 3, all perineurium outlines, the total endoneurium area of each nerve and the ages of 17 of the 27 donors are missing, which blocks 18 claims (major). The areas of Figures 4A and 4D are not marked, and no axis-parallel window at least 5 µm wide in the contoured regions of 021-1 or 026-4 has both the printed fiber counts and the printed sizes, which blocks four (major); rotated, narrower or uncontoured areas were not searched. The cervical regions average 5630 ± 148 µm² where the Methods give 5435 ± 234, which the files do not explain; `025-2.xml` is not valid XML, as its root element opens with two angle brackets; the image copies and the contour file state different scales for 013-3 and 022-2; and the region of interest is a contour named Fascicle with no note that it is not the fascicle outline, the nuclei are not labelled by whether they belong to a myelinated axon, and none of the 24 files in the primary manifest has a description (all minor). In the paper, the Results call the unmyelinated to myelinated ratio higher in the cervical nerve, the reverse of the data and the Figure 5D legend, the ± values of the G-ratios are probably standard deviations where the Methods say SE, and EM is reported for 8 subjects where the dataset and Table 1 give 10 donors. Two questions are put to the paper's authors: how a nucleus was judged to be associated with a myelinated axon, and where the areas of Figures 4A and 4D are and how their diameters were computed.""",
"""The author's points on the protocol: it does not say how to record a judgement by eye, and fixed image windows were shown and said to be chosen by eye; a criterion that asks for a judgement on the image conflicts with computing every result from the data; there is no rule for setting an assumption after seeing the paper's values, which was disclosed with the full range of thresholds; claims that depend on finding a figure's area cannot be tested from text alone; the choice between `data_missing` and `metadata_insufficient` is unclear when an area may be present but cannot be found, and the second was used; a wrong scale fits both `critical` and `major`, and `major` was used; the SHA-256 of a file read in part cannot be checked, and the manifest's value was listed as unchecked; and the manifest gives checksums in base64, as `sparc.md` says, where the header gives hex."""]
open('docs/pilot-notes/havton-2021-01.md','w').write("# havton-2021, Havton et al. 2021\n\n"+"\n\n".join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in paras)+"\n")
s="""The paper's comparisons of fiber composition held up in this data: most axons are unmyelinated in both the cervical and abdominal vagus nerve, the ratio of unmyelinated to myelinated fibers is much higher in the abdominal nerve (33.4 against 4.98), and G-ratio does not differ. Remak bundle size does not differ either, though this rests on a judgement by eye of which Schwann cell nuclei to count. The estimated fiber numbers of the whole nerve, including the larger number of myelinated fibers in the cervical nerve, could not be tested because the nerve areas are not deposited. Well-preserved cervical ultrastructure held in part, as the deposited images do not resolve myelin lamellae or the basal lamina. The light microscopy measurements could not be tested, as those images are missing."""
open('summaries/havton-2021-01.md','w').write(s+"\n"); print(len(s.split()))
E
python $TMPDIR/n.py; tail -c 50 summaries/adams-2017-01.md | xxd | tail -1; grep -nE '—|rather|\*\*' docs/pilot-notes/havton-2021-01.md summaries/havton-2021-01.md; cat docs/pilot-notes/havton-2021-01.md; git status --short docs summaries entries attempts claims
```

```
129
00000030: 2e0a                                     ..
# havton-2021, Havton et al. 2021

Seven claims reproduced on the dataset, one partially, none not reproduced and
22 blocked, 18 for missing data and four, the claims on the areas of Figure 4,
as `metadata_insufficient`. Two outcomes rest on an assumption:
`fig5f-remak-ratio-no-difference`, on a judgement by eye of which Schwann cell
nuclei belong to a myelinated axon, and
`fig3kl-abdominal-em-unmyelinated-dominate`, that compact myelin means a dense
sheath, without which it would be partially reproduced. Both verification
rounds agreed with all 30 outcomes, and nothing was proposed after the second,
so there was no third round. It pins version 1, the only published version. The
paper, Havton et al., "Human organ donor-derived vagus nerve biopsies allow for
well-preserved ultrastructure and high-resolution mapping of myelinated and
unmyelinated fibers" (Sci. Rep., doi:10.1038/s41598-021-03248-1), describes
cervical and abdominal vagus nerve biopsies from 27 organ donors by light and
electron microscopy (EM), and reports that most axons are unmyelinated at both
sites, that the cervical nerve has more myelinated fibers and the abdominal
nerve a higher ratio of unmyelinated to myelinated fibers, and that total fiber
[... 74 more lines not kept]
```

**Agent**

The notes are complete apart from one sentence I need to narrow to what the author's report covers. The summary runs 129 words, so I'm cutting it to under 120.

**Agent calls Bash**

```bash
cat > $TMPDIR/s.py <<'E'
s="""The paper's comparisons of fiber composition held up in this data: most axons are unmyelinated in both the cervical and abdominal vagus nerve, the ratio of unmyelinated to myelinated fibers is higher in the abdominal nerve (33.4 against 4.98), and G-ratio does not differ. Remak bundle size does not differ either, though this rests on judging by eye which Schwann cell nuclei to count. Whole-nerve fiber numbers, including the larger number of myelinated fibers in the cervical nerve, could not be tested because the nerve areas are not deposited. Well-preserved cervical ultrastructure held in part, as the deposited images do not resolve myelin lamellae or the basal lamina. The light microscopy measurements could not be tested, as those images are missing."""
print(len(s.split()))
open('summaries/havton-2021-01.md','w').write(s+"\n")
p='docs/pilot-notes/havton-2021-01.md'
t=open(p).read()
a="75 to 79 s, and the last 221 s. No notebook run failed."
assert a in t
open(p,'w').write(t.replace(a,"75 to 79 s, with none failed, and the run at the end took 221 s."))
E
python $TMPDIR/s.py; cat summaries/havton-2021-01.md; grep -n "221 s" docs/pilot-notes/havton-2021-01.md; git status --short docs summaries entries attempts claims targets
```

```
121
The paper's comparisons of fiber composition held up in this data: most axons are unmyelinated in both the cervical and abdominal vagus nerve, the ratio of unmyelinated to myelinated fibers is higher in the abdominal nerve (33.4 against 4.98), and G-ratio does not differ. Remak bundle size does not differ either, though this rests on judging by eye which Schwann cell nuclei to count. Whole-nerve fiber numbers, including the larger number of myelinated fibers in the cervical nerve, could not be tested because the nerve areas are not deposited. Well-preserved cervical ultrastructure held in part, as the deposited images do not resolve myelin lamellae or the basal lamina. The light microscopy measurements could not be tested, as those images are missing.
47:75 to 79 s, with none failed, and the run at the end took 221 s.
?? docs/pilot-notes/havton-2021-01.md
?? summaries/havton-2021-01.md
```

**Agent calls Bash**

```bash
sed -i 's/The light microscopy measurements could not be tested, as those images are missing\./The light microscopy measurements lack their images and could not be tested./; s/Well-preserved cervical ultrastructure held in part, as the deposited images do not/Well-preserved cervical ultrastructure held in part, as the images do not/; s/could not be tested because the nerve areas are not deposited/could not be tested, as the nerve areas are not deposited/' summaries/havton-2021-01.md; wc -w summaries/havton-2021-01.md; cat summaries/havton-2021-01.md
```

```
119 summaries/havton-2021-01.md
The paper's comparisons of fiber composition held up in this data: most axons are unmyelinated in both the cervical and abdominal vagus nerve, the ratio of unmyelinated to myelinated fibers is higher in the abdominal nerve (33.4 against 4.98), and G-ratio does not differ. Remak bundle size does not differ either, though this rests on judging by eye which Schwann cell nuclei to count. Whole-nerve fiber numbers, including the larger number of myelinated fibers in the cervical nerve, could not be tested, as the nerve areas are not deposited. Well-preserved cervical ultrastructure held in part, as the images do not resolve myelin lamellae or the basal lamina. The light microscopy measurements lack their images and could not be tested.
```

**Agent**

# havton-2021, Havton et al. 2021

Seven claims reproduced on the dataset, one partially, none not reproduced and 22 blocked, 18 for missing data and four, the claims on the areas of Figure 4, as `metadata_insufficient`. Two outcomes rest on an assumption: `fig5f-remak-ratio-no-difference`, on a judgement by eye of which Schwann cell nuclei belong to a myelinated axon, and `fig3kl-abdominal-em-unmyelinated-dominate`, that compact myelin means a dense sheath, without which it would be partially reproduced. Both verification rounds agreed with all 30 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 1, the only published version. The paper, Havton et al., "Human organ donor-derived vagus nerve biopsies allow for well-preserved ultrastructure and high-resolution mapping of myelinated and unmyelinated fibers" (Sci. Rep., doi:10.1038/s41598-021-03248-1), describes cervical and abdominal vagus nerve biopsies from 27 organ donors by light and electron microscopy (EM), and reports that most axons are unmyelinated at both sites, that the cervical nerve has more myelinated fibers and the abdominal nerve a higher ratio of unmyelinated to myelinated fibers, and that total fiber number, G-ratio and Remak bundle size do not differ between them. The claims were written from the open access full text without its figures; the paper cites no supplement and links no code. The claims on counts, ratios and G-ratios in the 12 EM regions of interest (seven cervical and five abdominal, from 10 donors) could be tested; those on light micrographs, on the fiber numbers of the whole nerve, on the ages of all 27 donors and on Figure 4 could not. The deposited contours are the paper's, as Table 1's myelinated and unmyelinated numbers are the deposited counts times one common factor in each of the 12 samples. The ratio of unmyelinated to myelinated fibers is 4.98 cervical and 33.4 abdominal with exact p = 0.0025, as printed, the unmyelinated share is 79.8% and 96.7%, and the G-ratio is 0.417 and 0.424 (p = 0.755). `fig2-cervical-em-preservation` is partial because three of the five structures are seen in both donors of Figure 2; myelin lamellae and the basal lamina are not resolved in images sampled at 8.7 to 8.8 nm per pixel, and the higher magnification micrographs are not deposited. Round 1 found the Remak bundle ratio weakly supported, as it rested on a 0.2 µm distance cutoff set after seeing the counts Table 1 implies, where the criterion asks for a judgement on the image; in reply the author judged all 628 nuclei by eye, which gives 23.0 and 20.5 (p = 0.755) where the cutoff gave 23.3 and 21.7. The judge had seen the implied counts, so the match with Table 1 is not independent support, and with the doubtful nuclei left out and one cervical sample per donor the cervical mean is 25.0 against a limit of 24.7, which would be partially reproduced; no difference between the sites is found under any grouping of the judgements. Round 2 asked that the assumption behind `fig3kl-abdominal-em-unmyelinated-dominate` be marked and found four findings worded beyond the outputs, which were reworded. The author asked a reader no questions. The author's session took about 30 minutes (16:38 to 17:08 UTC); the first full notebook run took 198 s, as one figure was slow to draw, later ones 75 to 79 s, with none failed, and the run at the end took 221 s.

The stated scale of sample 008-3 (0.008734 µm per pixel) is too small by a factor of about 2.5 (major): its nuclei, unmyelinated axons and myelinated fibers have median diameters 2.5 to 2.8 times below the median of the other 11 samples, and the burned-in 10 µm bar has the same error. Ten of the 12 images, this one included, carry one Photoshop scale preset, and no file records another scale for 008-3. The paper used this scale, so if the whole-nerve area was measured at a correct one, the fiber numbers of abdominal subject 1 in Table 1 are too high by the square of the factor; count ratios and G-ratios are not affected. The dataset holds only the EM regions of interest: the light micrographs behind Figures 1 to 3, all perineurium outlines, the total endoneurium area of each nerve and the ages of 17 of the 27 donors are missing, which blocks 18 claims (major). The areas of Figures 4A and 4D are not marked, and no axis-parallel window at least 5 µm wide in the contoured regions of 021-1 or 026-4 has both the printed fiber counts and the printed sizes, which blocks four (major); rotated, narrower or uncontoured areas were not searched. The cervical regions average 5630 ± 148 µm² where the Methods give 5435 ± 234, which the files do not explain; `025-2.xml` is not valid XML, as its root element opens with two angle brackets; the image copies and the contour file state different scales for 013-3 and 022-2; and the region of interest is a contour named Fascicle with no note that it is not the fascicle outline, the nuclei are not labelled by whether they belong to a myelinated axon, and none of the 24 files in the primary manifest has a description (all minor). In the paper, the Results call the unmyelinated to myelinated ratio higher in the cervical nerve, the reverse of the data and the Figure 5D legend, the ± values of the G-ratios are probably standard deviations where the Methods say SE, and EM is reported for 8 subjects where the dataset and Table 1 give 10 donors. Two questions are put to the paper's authors: how a nucleus was judged to be associated with a myelinated axon, and where the areas of Figures 4A and 4D are and how their diameters were computed.

The author's points on the protocol: it does not say how to record a judgement by eye, and fixed image windows were shown and said to be chosen by eye; a criterion that asks for a judgement on the image conflicts with computing every result from the data; there is no rule for setting an assumption after seeing the paper's values, which was disclosed with the full range of thresholds; claims that depend on finding a figure's area cannot be tested from text alone; the choice between `data_missing` and `metadata_insufficient` is unclear when an area may be present but cannot be found, and the second was used; a wrong scale fits both `critical` and `major`, and `major` was used; the SHA-256 of a file read in part cannot be checked, and the manifest's value was listed as unchecked; and the manifest gives checksums in base64, as `sparc.md` says, where the header gives hex.

---

**Summary (`summaries/havton-2021-01.md`)**

The paper's comparisons of fiber composition held up in this data: most axons are unmyelinated in both the cervical and abdominal vagus nerve, the ratio of unmyelinated to myelinated fibers is higher in the abdominal nerve (33.4 against 4.98), and G-ratio does not differ. Remak bundle size does not differ either, though this rests on judging by eye which Schwann cell nuclei to count. Whole-nerve fiber numbers, including the larger number of myelinated fibers in the cervical nerve, could not be tested, as the nerve areas are not deposited. Well-preserved cervical ultrastructure held in part, as the images do not resolve myelin lamellae or the basal lamina. The light microscopy measurements lack their images and could not be tested.

---

SPARC:225 has no entry in `targets/dandisets.json`. I read its entry in `targets/sparc.json`, where the `catalystneuro` field is empty, so the notes do not include the sentence about a CatalystNeuro conversion. I changed only the two new files and committed nothing.

## End of run

14 turns, 1 minutes, $1.06 at API prices, result: success.
