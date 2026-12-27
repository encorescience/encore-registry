# camp-2013 · recorder · run 51949795312

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py camp-2013; ls -la transcripts/camp-2013 summaries | head -40; wc attempts/camp-2013-01.yaml claims/camp-2013.yaml transcripts/camp-2013/*report.md; python3 -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
  if isinstance(o,dict):
    if '695021' in json.dumps(o) and not any(isinstance(v,(dict,list)) and '695021' in json.dumps(v) for v in o.values()): print(json.dumps(o,indent=1))
    else: [w(v) for v in o.values()]
  elif isinstance(o,list): [w(v) for v in o]
w(d)"
```

```
<persisted-output>
Output too large (39.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/000b580b-c749-4d4a-ba99-8424adadfca9/tool-results/bir5sufse.txt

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
cat claims/camp-2013.yaml
```

```
<persisted-output>
Output too large (48.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/000b580b-c749-4d4a-ba99-8424adadfca9/tool-results/b0pvohy8j.txt

Preview (first 2KB):
# Claims for de Camp (2013), F1000Research 2:127, doi:10.12688/f1000research.2-127.v1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The data were not looked at.
#
# Text read: the version of record, version 1 (PDF text, with pages 8, 9, 10, 12 and 13 viewed for
# Table 1 and Figures 5, 6, 7, 9, 10 and 11). The paper has no supplement and links no analysis code.
# It names two deposits: the Spike2 recordings (figshare 695021) and the confocal images (figshare
# 695020).
#
# Data the paper describes. Seven forager honeybees (Apis mellifera). Single-electrode intracellular
# recordings at the lateral margin of the alpha lobe, 20 000 Hz, Spike2 and CED Micro 1401, with
# Neurobiotin filling. Seven recordings of dye-coupled Protocerebro Calycal Tract (PCT) neurons are
# analysed, named by bee and hemisphere (ri right, le left). Units and total time from Figure 5:
#   A n90127ble 2 units, 238 s; B n90122bri 2 units, 381 s; C n90127le 2 units, 184 s;
#   D n90122ri 3 units, time not printed; E n90120ri 4 units, time not printed;
#   (rho and p of the 1 s bins in Table 1 imply about 450 bins for D and 212 for E);
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/camp-2013-01.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/camp-2013/*report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (95.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/000b580b-c749-4d4a-ba99-8424adadfca9/tool-results/b1ym1t8ro.txt

Preview (first 2KB):
schema_version: 3
id: camp-2013-01
datasets:
- archive: figshare
  id: '695021'
  version: '5'
  doi: 10.6084/m9.figshare.695021.v5
  relation: primary
paper: doi:10.12688/f1000research.2-127.v1
date: 2026-12-26
entry: camp-2013
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 27 more lines not kept]
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/000b580b-c749-4d4a-ba99-8424adadfca9/tool-results/b4hxy09yh.txt

Preview (first 2KB):
== transcripts/camp-2013/author-report.md
The attempt on de Camp (2013) is finished and recorded: 7 claims reproduced, 10 partially reproduced, 8 not reproduced and 2 blocked. `entry.py all` passes with 0 errors and the handover package is built. I have not committed or verified anything.

The deposit has no sorted spikes, so I had to redo the spike sorting. Every tested outcome except the immunostaining one rests on that assumed procedure. Outcomes are the same under all five seeds, but some change under the seven alternative sorts; the notebook shows all of them.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| fig5-multiple-units | Not reproduced | 10 separated units against 23 |
| fig5-antisynchrony-every-recording | Partial | 6 of 7 recordings |
| table1-long-timescale-rho | Not reproduced | 5 of 32 values within tolerance, 24 with the printed sign |
| table1-short-timescale-rho | Not reproduced | 3 of 32 within tolerance |
| table1-short-antisynchrony-rule | Not reproduced | 16 antisynchronous and 13 synchronous pairs, against 18 and 9 |
| table1-antisynchrony-both-most-frequent | Partial | Most frequent, but 10 pairs against 8 |
| table1-opposite-signs | Not reproduced | 1 and 1, against 7 and 6 |
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/000b580b-c749-4d4a-ba99-8424adadfca9/tool-results/bir5sufse.txt"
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
[... 541 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/000b580b-c749-4d4a-ba99-8424adadfca9/tool-results/b4hxy09yh.txt"
}
```

```
1	== transcripts/camp-2013/author-report.md
2	The attempt on de Camp (2013) is finished and recorded: 7 claims reproduced, 10 partially reproduced, 8 not reproduced and 2 blocked. `entry.py all` passes with 0 errors and the handover package is built. I have not committed or verified anything.
3	
4	The deposit has no sorted spikes, so I had to redo the spike sorting. Every tested outcome except the immunostaining one rests on that assumed procedure. Outcomes are the same under all five seeds, but some change under the seven alternative sorts; the notebook shows all of them.
5	
6	## 1. Outcomes
7	
8	| Claim | Outcome | Key result |
9	|---|---|---|
10	| fig5-multiple-units | Not reproduced | 10 separated units against 23 |
11	| fig5-antisynchrony-every-recording | Partial | 6 of 7 recordings |
12	| table1-long-timescale-rho | Not reproduced | 5 of 32 values within tolerance, 24 with the printed sign |
13	| table1-short-timescale-rho | Not reproduced | 3 of 32 within tolerance |
14	| table1-short-antisynchrony-rule | Not reproduced | 16 antisynchronous and 13 synchronous pairs, against 18 and 9 |
15	| table1-antisynchrony-both-most-frequent | Partial | Most frequent, but 10 pairs against 8 |
16	| table1-opposite-signs | Not reproduced | 1 and 1, against 7 and 6 |
17	| table1-one-timescale-only | Partial | One of three counts matches |
18	| table1-synchrony-both-rare | Not reproduced | 5 pairs against 2 |
19	| fig6-7-11-spikelet-amplitude | Partial | All smaller than the single neuron, but not about 10 mV |
20	| fig11-single-neuron-one-unit | Reproduced | One unit; the noise falls between 25 and 59 s |
[... 420 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/000b580b-c749-4d4a-ba99-8424adadfca9/tool-results/b0pvohy8j.txt"
}
```

```
1	# Claims for de Camp (2013), F1000Research 2:127, doi:10.12688/f1000research.2-127.v1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
3	# protocol as stated in docs/protocol.md. The data were not looked at.
4	#
5	# Text read: the version of record, version 1 (PDF text, with pages 8, 9, 10, 12 and 13 viewed for
6	# Table 1 and Figures 5, 6, 7, 9, 10 and 11). The paper has no supplement and links no analysis code.
7	# It names two deposits: the Spike2 recordings (figshare 695021) and the confocal images (figshare
8	# 695020).
9	#
10	# Data the paper describes. Seven forager honeybees (Apis mellifera). Single-electrode intracellular
11	# recordings at the lateral margin of the alpha lobe, 20 000 Hz, Spike2 and CED Micro 1401, with
12	# Neurobiotin filling. Seven recordings of dye-coupled Protocerebro Calycal Tract (PCT) neurons are
13	# analysed, named by bee and hemisphere (ri right, le left). Units and total time from Figure 5:
14	#   A n90127ble 2 units, 238 s; B n90122bri 2 units, 381 s; C n90127le 2 units, 184 s;
15	#   D n90122ri 3 units, time not printed; E n90120ri 4 units, time not printed;
16	#   (rho and p of the 1 s bins in Table 1 imply about 450 bins for D and 212 for E);
17	#   F n90127ri 5 units, 136 s; G n80108 (N80108ri in Table 1) 5 units, 546 s.
18	# An eighth recording is of one singly stained PCT neuron without calycal arborizations (Figures 2
19	# and 11). Stimuli: odours and light for 4 s, touch and sugar water on the antennae; the order in each
20	# recording is in the legend of Figure 5.
[... 978 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/camp-2013-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: camp-2013-01
3	datasets:
4	- archive: figshare
5	  id: '695021'
6	  version: '5'
7	  doi: 10.6084/m9.figshare.695021.v5
8	  relation: primary
9	paper: doi:10.12688/f1000research.2-127.v1
10	date: 2026-12-26
11	entry: camp-2013
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1316 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B12 -A25 '695021' targets/dandisets.json | head -90; grep -rn '695021\|camp-2013' --include=* targets docs papers 2>/dev/null | cut -c1-300 | head; head -qn1 docs/pilot-notes/*.md | grep -v 'et al' | head -20; head -n1 docs/pilot-notes/knierim-2000-02.md; cat summaries/README.md; for f in adams-2017 aimon-2019 allen-2026 alonso-2020 asari-2009; do echo; cat summaries/$f-01.md; done; git status --short
```

```
targets/figshare.json:1672:   "id": "695021",
targets/figshare.json:1674:   "url": "https://figshare.com/articles/dataset/Smr_recordings/695021",
targets/figshare.json:1675:   "doi": "10.6084/m9.figshare.695021.v5",
papers/manifest.yaml:5596:  figshare-695021:
papers/match/figshare-695021.yaml:1:# Whether each paper Figshare:695021 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
papers/match/figshare-695021.yaml:5:  id: '695021'
papers/match/figshare-695021.yaml:17:  reason: The paper names Figshare:695021 and no other dataset.
papers/datasets/camp-2013.yaml:8:  id: '695021'
papers/keys.yaml:439:  10.12688/f1000research.2-127.v1: camp-2013
# 000127, Chowdhury, Glaser & Miller 2020 (2026-10-13)
# 001754, Knierim, McNaughton and Poe 2000
# 001754 again, on the fixed draft (2026-10-15)
# 000130, Sohn, Narain, Meirhaeghe and Jazayeri 2019
# 001754 again, on the fixed draft (2026-10-15)
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.

The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1665,1715p targets/figshare.json; grep -c catalystneuro targets/figshare.json targets/dandisets.json; head -qn1 docs/pilot-notes/*.md | grep -iE '^# [a-z]+-[0-9]{4}, [^,]*' | grep -v 'et al' | head; head -qn1 docs/pilot-notes/*.md | grep -E ', (de|van|von|De|Van) ' | head; ls -la scripts .bashrc
```

```
"resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "695021",
   "name": "Intracellular Spike2 recordings of spike patterns in dye-coupled protocerebro calycal tract neurons in Apis mellifera",
   "url": "https://figshare.com/articles/dataset/Smr_recordings/695021",
   "doi": "10.6084/m9.figshare.695021.v5",
   "published_version": "5",
   "versions": 2,
   "item_type": "dataset",
   "published": "2013-05-06",
   "license": null,
   "asset_count": 16,
   "size_gb": 0.1777,
   "data_standards": [
    "s2r",
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
d=json.load(open('targets/figshare.json'))
L=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
e=[x for x in L if x.get('id')=='695021'][0]; e.pop('files'); print(json.dumps(e,indent=1))
print(d.keys() if isinstance(d,dict) else '')"
```

```
{
 "id": "695021",
 "name": "Intracellular Spike2 recordings of spike patterns in dye-coupled protocerebro calycal tract neurons in Apis mellifera",
 "url": "https://figshare.com/articles/dataset/Smr_recordings/695021",
 "doi": "10.6084/m9.figshare.695021.v5",
 "published_version": "5",
 "versions": 2,
 "item_type": "dataset",
 "published": "2013-05-06",
 "license": null,
 "asset_count": 16,
 "size_gb": 0.1777,
 "data_standards": [
  "s2r",
  "smr"
 ],
 "readme": false,
 "code": [],
 "species": [],
 "approaches": [],
[... 24 more lines not kept]
```

**Agent**

The dataset's entry is in `targets/figshare.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes leave out the conversion sentence. I'm writing both files now.

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Five claims reproduced on the dataset, 11 partially, eight not reproduced and one, `fig9-10-oscillatory-activity`, blocked as `methods_underspecified`, since the paper gives no measure of an oscillation; the two claims on the paper's confocal images (Figshare 695020, `data: elsewhere`) are counted apart, with `fig8-gaba-colocalization` reproduced and `fig3-dye-coupling` blocked as `other`, as the image deposit has no list of injections and no image of the singly stained neuron. All 25 tested outcomes rest on an assumption, 24 of them on how spikes were detected, sorted or separated and the colocalization claim on a limit of 1.5 times the surrounding antibody signal. The first verification round agreed with 26 of the 27 outcomes and gave `fig10-unit1-first-sugar-only` as partially reproduced where the record had reproduced; the author took it. The second round agreed with all 27, and nothing was proposed after it, so there was no third round. It pins version 5, whose files are the same as those of version 4. The paper, de Camp, "Antisynchronous spike patterns in dye coupled GABAergic feedback neurons in the brain of the honeybee Apis mellifera" (F1000Research 2:127), records Protocerebro Calycal Tract (PCT) neurons with single intracellular electrodes and reports that they are dye-coupled and mostly GABAergic, that each dye-coupled recording holds 2 to 5 units with small spikes ("spikelets"), 23 in all, that antisynchrony between units is the most frequent pattern on both a short and a 1 s timescale, and that units of one recording respond differently to odours and other stimuli. The claims were written from the version of record; the paper has no supplement and links no analysis code. The deposit has no sorted spikes, so the recordings were sorted again with k-means on three principal components. With the paper's rule that only separated clusters are units, five of the seven dye-coupled recordings give one unit and the total is 10, by a measure of separation the paper does not give; the paper's unit counts were then imposed for the other claims. Antisynchrony appears in six of the seven recordings and is the most frequent combination with 10 pairs against 8, but 5 of the 32 long-timescale and 3 of the 32 short-timescale correlations of Table 1 are within tolerance, and one pair each way has opposite signs on the two scales, against 7 and 6. Under the adopted reading of the unbinned correlation, with spike lists padded with zeros, the coefficient depends on spike counts alone and says nothing about spiking together within milliseconds, and the singly stained neuron cut into clusters gives antisynchronous pairs too. All dye-coupled units are smaller than the singly stained neuron (3.1 to 43.3 against 89.4 mV) but not about 10 mV. The singly stained neuron gives one unit, neither unit of n90127le responds clearly to linalool, and the opposite rate trends in n90122b hold as the legend of Figure 10 has them; four of the five units of n90127ri respond as stated, while both units of n90127b increase to linalool where the paper has them opposed. The response trends of Figure 7, the unit 3 suppression and the colocalization count (4 of 5 cases, one at 1.56) are fragile. Several outcomes change under the ten other sorts, and a failure at the level of units cannot be told apart from a difference in sorting. Round 1 found that the stimuli of n90122b were taken from the markers for one claim and from the legend for another, that the separation rule was the author's own, that the imposed units are often not the paper's and that the colocalization count had no control; in reply the markers were used for both claims, and synthetic clusters, moved dye masks and a comparison with the spikes labelled in Figures 6C and 7F (18 of 28 agree) were added. Round 2 found that the text and the outputs came from different runs, as the sort depended on the machine; equal peaks are now resolved in a fixed order and k-means keeps the best of 1000 starts, which changed no outcome, though the hexanol part of `fig9-other-odours` hangs on one spike and would be partially reproduced with the later of two equal peaks kept. The notebook ran in 64 s at first, after a first full run of 278 s, and 261 s at the end. The only failures were an entry check that rejected `Image.open` and a crash in an exploratory script, both fixed.

No recording has its sorted spikes, while every result on units rests on sorting done in Spike2 for which the paper gives no thresholds or templates (major); channels deleted in Spike2 can still be recovered from the files, among them the high pass filtered trace of every recording, lists of event times for four and a draft sort of the singly stained neuron. The markers of n90122bre.smr name 13 linalool, 2 linalool with green light, 1 green, 2 white and 3 octanone trials, where the legends of Figures 5B and 10 give sugar water, touch, cineole, octanone and light, which is exactly the list in the markers of n90122re.smr (major); the pulse codes support the markers but cannot prove them, and the paper's claim that a unit responds to sugar and touch rests on this recording. The voltage scale of n80108repre.smr and n80117li.smr does not give membrane potentials (major): their baselines have medians of +124 and -297 mV, against -13 to -36 mV in the other six files, and if both were ten times too large the singly stained neuron would be at 8.9 mV, below the units of n90122b. The same two files are sampled at 5000 Hz where the description and the paper say 20000 Hz, and their stimuli are single letters without a key; n90122re.smr and n90127li.smr have 8.6 s and 9.6 s of electrical artefacts that no file or text mentions (all minor). The filtered traces left in n90127le and n90127ri were made with about 220 Hz, where the legends say 100 Hz. In the paper, the Results and the legend of Figure 10 disagree on which unit of n90122b rises, the legend of Figure 9 has unit 2 of n90127b decreasing to linalool where the drawn histogram and the data show a strong increase, and the legend of Figure 10 announces 18 traces and names 17 stimuli. Three questions are put to the paper's author: which thresholds, templates and clustering were used and whether the sorted spike times can be shared, how unbinned spike lists of different length were paired, and by what measure spiking was judged oscillatory.

The author's points on the protocol: it does not cover data hidden in deleted channels, and the filtered traces were used while the draft sort was shown without deciding an outcome; it does not say how dependent claims proceed when a selection gives a different count from the paper, and the paper's count was imposed after being tested; seeds are defined per claim, and the seed of `fig5-multiple-units` was used for the sort that many claims share; `data_missing` is not allowed for an `elsewhere` claim whose images are public nowhere, so `other` was used; the record has no place for findings about a second deposit used only as an input; it does not settle what to do when markers contradict a criterion written from a legend, and the markers were followed with the legend's order as a variant; the checker rejects `Image.open` even for raw microscopy data, which was read with `tifffile`; and reading a figure by eye to number the units is not addressed, and the rates read from Figure 5 were used only for numbering and comparison.
E
{ echo '# camp-2013, de Camp et al. 2013'; echo; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/camp-2013-01.md
cat > summaries/camp-2013-01.md <<'E'
The paper's main findings held up only in part in this data. Antisynchronous activity appeared in six of the seven recordings of dye-coupled neurons, but most recordings did not separate into several spike units, and the reported correlations on short and long timescales did not reproduce. The likely reason is the spike sorting, redone here because the deposit holds no sorted spikes and the paper gives no thresholds or templates. Small spikelets and differing odour responses held in part, opposite responses of paired units to linalool did not, and GABA colocalization reproduced, though narrowly. Dye coupling in every injection could not be tested, as the deposited images come with no list of injections.
E
wc -w summaries/camp-2013-01.md docs/pilot-notes/camp-2013-01.md; grep -niE '—|rather|\*\*' summaries/camp-2013-01.md docs/pilot-notes/camp-2013-01.md; git status --short docs summaries; cat docs/pilot-notes/camp-2013-01.md
```

```
113 summaries/camp-2013-01.md
1272 docs/pilot-notes/camp-2013-01.md
1385 total
?? docs/pilot-notes/camp-2013-01.md
?? summaries/camp-2013-01.md
# camp-2013, de Camp et al. 2013

Five claims reproduced on the dataset, 11 partially, eight not reproduced and
one, `fig9-10-oscillatory-activity`, blocked as `methods_underspecified`,
since the paper gives no measure of an oscillation; the two claims on the
paper's confocal images (Figshare 695020, `data: elsewhere`) are counted
apart, with `fig8-gaba-colocalization` reproduced and `fig3-dye-coupling`
blocked as `other`, as the image deposit has no list of injections and no
image of the singly stained neuron. All 25 tested outcomes rest on an
assumption, 24 of them on how spikes were detected, sorted or separated and
the colocalization claim on a limit of 1.5 times the surrounding antibody
signal. The first verification round agreed with 26 of the 27 outcomes and
gave `fig10-unit1-first-sugar-only` as partially reproduced where the record
had reproduced; the author took it. The second round agreed with all 27, and
nothing was proposed after it, so there was no third round. It pins version 5,
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i -e 's/with 10 pairs against 8, but 5 of the 32 long-timescale/with 10 pairs where the paper has 8, but only 5 of the 32 long-timescale/' -e 's/then imposed for the other claims\. Anti/then imposed for the claims on numbered units. Anti/' $TMPDIR/n.txt
{ echo '# camp-2013, de Camp et al. 2013'; echo; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/camp-2013-01.md
grep -n -A1 'only 5\|numbered\|where the paper has$\|10 pairs' docs/pilot-notes/camp-2013-01.md; tail -c 200 docs/pilot-notes/camp-2013-01.md; git status --short docs summaries
```

```
30:paper's unit counts were then imposed for the claims on numbered units.
31-Antisynchrony appears in six of the seven recordings and is the most frequent
32:combination with 10 pairs where the paper has 8, but only 5 of the 32
33-long-timescale and 3 of the 32 short-timescale correlations of Table 1 are
or raw microscopy data, which was read with `tifffile`; and
reading a figure by eye to number the units is not addressed, and the rates
read from Figure 5 were used only for numbering and comparison.
?? docs/pilot-notes/camp-2013-01.md
?? summaries/camp-2013-01.md
```

**Agent**

I wrote both files, `docs/pilot-notes/camp-2013-01.md` and `summaries/camp-2013-01.md`, and changed nothing else. The dataset has no entry in `targets/dandisets.json`. Its entry is in `targets/figshare.json`, where `catalystneuro` is empty, so the notes have no conversion sentence. I also took the paper's title from that entry.

---

# camp-2013, de Camp et al. 2013

Five claims reproduced on the dataset, 11 partially, eight not reproduced and one, `fig9-10-oscillatory-activity`, blocked as `methods_underspecified`, since the paper gives no measure of an oscillation; the two claims on the paper's confocal images (Figshare 695020, `data: elsewhere`) are counted apart, with `fig8-gaba-colocalization` reproduced and `fig3-dye-coupling` blocked as `other`, as the image deposit has no list of injections and no image of the singly stained neuron. All 25 tested outcomes rest on an assumption, 24 of them on how spikes were detected, sorted or separated and the colocalization claim on a limit of 1.5 times the surrounding antibody signal. The first verification round agreed with 26 of the 27 outcomes and gave `fig10-unit1-first-sugar-only` as partially reproduced where the record had reproduced; the author took it. The second round agreed with all 27, and nothing was proposed after it, so there was no third round. It pins version 5, whose files are the same as those of version 4. The paper, de Camp, "Antisynchronous spike patterns in dye coupled GABAergic feedback neurons in the brain of the honeybee Apis mellifera" (F1000Research 2:127), records Protocerebro Calycal Tract (PCT) neurons with single intracellular electrodes and reports that they are dye-coupled and mostly GABAergic, that each dye-coupled recording holds 2 to 5 units with small spikes ("spikelets"), 23 in all, that antisynchrony between units is the most frequent pattern on both a short and a 1 s timescale, and that units of one recording respond differently to odours and other stimuli. The claims were written from the version of record; the paper has no supplement and links no analysis code. The deposit has no sorted spikes, so the recordings were sorted again with k-means on three principal components. With the paper's rule that only separated clusters are units, five of the seven dye-coupled recordings give one unit and the total is 10, by a measure of separation the paper does not give; the paper's unit counts were then imposed for the claims on numbered units. Antisynchrony appears in six of the seven recordings and is the most frequent combination with 10 pairs where the paper has 8, but only 5 of the 32 long-timescale and 3 of the 32 short-timescale correlations of Table 1 are within tolerance, and one pair each way has opposite signs on the two scales, against 7 and 6. Under the adopted reading of the unbinned correlation, with spike lists padded with zeros, the coefficient depends on spike counts alone and says nothing about spiking together within milliseconds, and the singly stained neuron cut into clusters gives antisynchronous pairs too. All dye-coupled units are smaller than the singly stained neuron (3.1 to 43.3 against 89.4 mV) but not about 10 mV. The singly stained neuron gives one unit, neither unit of n90127le responds clearly to linalool, and the opposite rate trends in n90122b hold as the legend of Figure 10 has them; four of the five units of n90127ri respond as stated, while both units of n90127b increase to linalool where the paper has them opposed. The response trends of Figure 7, the unit 3 suppression and the colocalization count (4 of 5 cases, one at 1.56) are fragile. Several outcomes change under the ten other sorts, and a failure at the level of units cannot be told apart from a difference in sorting. Round 1 found that the stimuli of n90122b were taken from the markers for one claim and from the legend for another, that the separation rule was the author's own, that the imposed units are often not the paper's and that the colocalization count had no control; in reply the markers were used for both claims, and synthetic clusters, moved dye masks and a comparison with the spikes labelled in Figures 6C and 7F (18 of 28 agree) were added. Round 2 found that the text and the outputs came from different runs, as the sort depended on the machine; equal peaks are now resolved in a fixed order and k-means keeps the best of 1000 starts, which changed no outcome, though the hexanol part of `fig9-other-odours` hangs on one spike and would be partially reproduced with the later of two equal peaks kept. The notebook ran in 64 s at first, after a first full run of 278 s, and 261 s at the end. The only failures were an entry check that rejected `Image.open` and a crash in an exploratory script, both fixed.

No recording has its sorted spikes, while every result on units rests on sorting done in Spike2 for which the paper gives no thresholds or templates (major); channels deleted in Spike2 can still be recovered from the files, among them the high pass filtered trace of every recording, lists of event times for four and a draft sort of the singly stained neuron. The markers of n90122bre.smr name 13 linalool, 2 linalool with green light, 1 green, 2 white and 3 octanone trials, where the legends of Figures 5B and 10 give sugar water, touch, cineole, octanone and light, which is exactly the list in the markers of n90122re.smr (major); the pulse codes support the markers but cannot prove them, and the paper's claim that a unit responds to sugar and touch rests on this recording. The voltage scale of n80108repre.smr and n80117li.smr does not give membrane potentials (major): their baselines have medians of +124 and -297 mV, against -13 to -36 mV in the other six files, and if both were ten times too large the singly stained neuron would be at 8.9 mV, below the units of n90122b. The same two files are sampled at 5000 Hz where the description and the paper say 20000 Hz, and their stimuli are single letters without a key; n90122re.smr and n90127li.smr have 8.6 s and 9.6 s of electrical artefacts that no file or text mentions (all minor). The filtered traces left in n90127le and n90127ri were made with about 220 Hz, where the legends say 100 Hz. In the paper, the Results and the legend of Figure 10 disagree on which unit of n90122b rises, the legend of Figure 9 has unit 2 of n90127b decreasing to linalool where the drawn histogram and the data show a strong increase, and the legend of Figure 10 announces 18 traces and names 17 stimuli. Three questions are put to the paper's author: which thresholds, templates and clustering were used and whether the sorted spike times can be shared, how unbinned spike lists of different length were paired, and by what measure spiking was judged oscillatory.

The author's points on the protocol: it does not cover data hidden in deleted channels, and the filtered traces were used while the draft sort was shown without deciding an outcome; it does not say how dependent claims proceed when a selection gives a different count from the paper, and the paper's count was imposed after being tested; seeds are defined per claim, and the seed of `fig5-multiple-units` was used for the sort that many claims share; `data_missing` is not allowed for an `elsewhere` claim whose images are public nowhere, so `other` was used; the record has no place for findings about a second deposit used only as an input; it does not settle what to do when markers contradict a criterion written from a legend, and the markers were followed with the legend's order as a variant; the checker rejects `Image.open` even for raw microscopy data, which was read with `tifffile`; and reading a figure by eye to number the units is not addressed, and the rates read from Figure 5 were used only for numbering and comparison.

---

The paper's main findings held up only in part in this data. Antisynchronous activity appeared in six of the seven recordings of dye-coupled neurons, but most recordings did not separate into several spike units, and the reported correlations on short and long timescales did not reproduce. The likely reason is the spike sorting, redone here because the deposit holds no sorted spikes and the paper gives no thresholds or templates. Small spikelets and differing odour responses held in part, opposite responses of paired units to linalool did not, and GABA colocalization reproduced, though narrowly. Dye coupling in every injection could not be tested, as the deposited images come with no list of injections.

## End of run

14 turns, 1 minutes, $1.29 at API prices, result: success.
