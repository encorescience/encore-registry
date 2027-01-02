# karimi-rouzbahani-2025 · recorder · run 53191824971

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py karimi-rouzbahani-2025; ls -la transcripts/karimi-rouzbahani-2025 summaries | head -60; wc attempts/karimi-rouzbahani-2025-01.yaml claims/karimi-rouzbahani-2025.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds004100' in v for v in o.values()): print(json.dumps(o,indent=1)[:5000]);return
        for k,v in o.items():
            if 'ds004100' in k: print(k,json.dumps(v,indent=1)[:5000])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

**Agent calls Read**

```json
{
 "file_path": "claims/karimi-rouzbahani-2025.yaml"
}
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ae6f24a6-f4d3-4708-aac4-b20f00d1eb24/tool-results/bq4rzoi1y.txt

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
1	# Claims for Karimi-Rouzbahani & McGonigal (2025), "Directionality of neural activity in and out of
2	# the seizure onset zone in focal epilepsy", Network Neuroscience, doi:10.1162/netn_a_00454, tested
3	# on OpenNeuro ds004100 (the paper cites version 1.1.3).
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2027-01-01, protocol as stated in docs/protocol.md. Nothing of the dataset's files was looked at.
7	#
8	# TEXT READ. The full text as served by PubMed Central (PMC12226147, JATS flattened): main text,
9	# Methods, legends. The supplement (PDF: Table S1, Text S1, Figures S1 to S5), read in full, with the
10	# Bayes factors (BF) and medians printed in Figures S1 to S5 read from the page images. The PDF of the
11	# main article was not supplied, so the numbers printed inside Figures 3 to 6 (each BF, each r and P of
12	# Figure 4, the median AUCs of Figure 6A) were not read. Claims on those figures rest on the text.
13	#
14	# CODE READ. github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity, commit
15	# 0ffc3fb5fc4d6cbc449b42e7ab4c3b57104fdc1e: ten MATLAB scripts (Pap_*.m) for plotting, statistics and
16	# classification, and Pap_method_visulisation.m, which repeats the preprocessing for one patient. It
17	# does NOT hold the scripts that ran PySpi, drew the channels or computed the node metrics. To see what
18	# the named toolboxes do, their public code was read: PySpi (github.com/DynamicsAndNeuralSystems/pyspi,
19	# tags v0.4 and v1.1.1, and CHANGELOG.md at 23d2e9f), the Brain Connectivity Toolbox (BCT, copy at
20	# github.com/brainlife/BCT 049f05b) and bayesFactor (github.com/klabhub/bayesFactor 8253c13).
[... 713 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/karimi-rouzbahani-2025-01.yaml"
}
```

```
1	schema_version: 3
2	id: karimi-rouzbahani-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds004100
6	  version: 1.1.3
7	  doi: 10.18112/openneuro.ds004100.v1.1.3
8	  relation: primary
9	paper: doi:10.1162/netn_a_00454
10	date: 2027-01-01
11	entry: karimi-rouzbahani-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1422 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/karimi-rouzbahani-2025; for f in author-report.md $(ls *-report.md | grep -v '^author'); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (30.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ae6f24a6-f4d3-4708-aac4-b20f00d1eb24/tool-results/bjlfqak1w.txt

Preview (first 2KB):
== author-report.md
The reproduction attempt is finished and handed over: of 35 claims, 14 are reproduced, 6 partially reproduced, 15 not reproduced and none blocked. The entry passes its checks with 0 errors. The attempt record is `attempts/karimi-rouzbahani-2025-01.yaml`. I have not verified my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig3a-sink-five-measures (A) | not reproduced |
| fig3a-seven-insufficient | not reproduced |
| fig3a-cds-opposite | reproduced |
| fig3b-source-anm-sgc (A) | partially reproduced |
| fig3b-eleven-insufficient | not reproduced |
| fig3-anm-supports-both | partially reproduced |
| figs1 | reproduced |
| figs2-in-strength-stable (A) | not reproduced |
| figs2-out-strength-stable (A) | not reproduced |
[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/karimi-rouzbahani-2025-01.yaml",
 "offset": 1443
}
```

```
1443	    agrees: true
1444	    outcome: not_reproduced
1445	    reason: SGC 1.98+, 0.405−, 0.549+ (cell 31). Reproduced under 1b.
1446	    response: Outcome kept, marked as resting on an assumption. The notebook and the notes now say that
1447	      this holds under the claims file's main reading and is not evidence against the paper. (Problem
1448	      1)
1449	  - claim: figs3-interictal-out-strength
1450	    agrees: true
1451	    outcome: not_reproduced
1452	    reason: Only ANM of the three named effects holds; CDS 1.88−, SGC 0.20+ (cell 32). Partial under 1b.
1453	    response: Outcome kept, marked as resting on an assumption. The notebook and the notes now say that
1454	      this holds under the claims file's main reading and is not evidence against the paper. (Problem
1455	      1)
1456	  - claim: figs3-ictal-in-strength
1457	    agrees: true
1458	    outcome: reproduced
1459	    reason: CDS 25.4− is the only lower measure; ANM 1e4+ (cell 33). RECI, SGC and LMFIT are also higher,
1460	      unlike Figure S3, but the criterion allows that.
1461	    response: Outcome kept. The numbers were updated after the re-run.
1462	  - claim: fig4a-cross-patient-correlation
[... 399 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ae6f24a6-f4d3-4708-aac4-b20f00d1eb24/tool-results/bq4rzoi1y.txt"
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
[... 552 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ae6f24a6-f4d3-4708-aac4-b20f00d1eb24/tool-results/bjlfqak1w.txt"
}
```

```
1	== author-report.md
2	The reproduction attempt is finished and handed over: of 35 claims, 14 are reproduced, 6 partially reproduced, 15 not reproduced and none blocked. The entry passes its checks with 0 errors. The attempt record is `attempts/karimi-rouzbahani-2025-01.yaml`. I have not verified my own work, and nothing is committed.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome |
7	|---|---|
8	| fig3a-sink-five-measures (A) | not reproduced |
9	| fig3a-seven-insufficient | not reproduced |
10	| fig3a-cds-opposite | reproduced |
11	| fig3b-source-anm-sgc (A) | partially reproduced |
12	| fig3b-eleven-insufficient | not reproduced |
13	| fig3-anm-supports-both | partially reproduced |
14	| figs1 | reproduced |
15	| figs2-in-strength-stable (A) | not reproduced |
16	| figs2-out-strength-stable (A) | not reproduced |
17	| figs3-ictal-in-strength | reproduced |
18	| figs3-interictal-out-strength (A) | not reproduced |
19	| fig4a | partially reproduced |
20	| fig4b-within-patient-correlation (A) | reproduced |
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(o,p):
    if isinstance(o,dict):
        if any('ds004100' in str(v) for v in o.values() if not isinstance(v,(dict,list))) : print(p,json.dumps(o,indent=1)[:4000])
        for k,v in o.items():
            if 'ds004100' in k: print(p,k,json.dumps(v,indent=1)[:4000])
            w(v,p+'/'+k)
    elif isinstance(o,list):
        for v in o: w(v,p)
w(d,'')
E
ls targets; grep -rln ds004100 targets; cat summaries/README.md; for s in abramson-2023 adams-2017 aerts-2018 aimon-2019; do cat summaries/$s-01.md; echo; done; grep -rl OPENNEURO docs/pilot-notes | head -3; head -3 docs/pilot-notes/knierim-2000-02.md; git status --short; grep -l "OpenNeuro\|openneuro" docs/pilot-notes/*.md | head -3
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/openneuro.json
# Attempt summaries

[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for t in d['targets']:
    if 'ds004100' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
c=json.load(open('targets/dandisets.json'))
print([ (k) for k in c['targets'][0]], 'ds004100' in json.dumps(c))
E
grep -c -i catalystneuro targets/openneuro.json
```

```
{
 "id": "ds004100",
 "name": "HUP iEEG Epilepsy Dataset",
 "url": "https://openneuro.org/datasets/ds004100/versions/1.1.3",
 "doi": "10.18112/openneuro.ds004100.v1.1.3",
 "published_version": "1.1.3",
 "git_commit": "da07f99bcd7a801f86191eceb2d35b0520c55d1a",
 "versions": 8,
 "latest": true,
 "published": "2023-03-22",
 "license": "CC0",
 "bids_version": "1.4.0",
 "modalities": [
  "ieeg"
 ],
 "subjects": 57,
 "sessions": [
  "presurgery"
 ],
 "tasks": [
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/n.txt <<'E'
Fourteen claims reproduced on the dataset, six partially and fifteen not reproduced; none is blocked. Eleven outcomes rest on an assumption, and two, `fig5a-betweenness` and `figs4-no-demographic-effects`, are marked seed sensitive. Both verification rounds agreed with all 35 outcomes, and there was no third round. It pins version 1.1.3. The paper, Karimi-Rouzbahani and McGonigal, "Directionality of neural activity in and out of the seizure onset zone in focal epilepsy" (Network Neuroscience, doi:10.1162/netn_a_00454), computes 13 directed connectivity measures between intracranial contacts of 55 patients and reports that the seizure onset zone (SOZ) is a sink between seizures and a source during them, that it sits apart from the rest of the network, and that a random forest on six node metrics localises it from interictal as well as from ictal data. The claims were written from the full text, the supplement and the authors' code, without the PDF of the main article, so the numbers printed inside Figures 3 to 6 were not read. Every claim could be tested, but with the connectivity measures and node metrics rewritten from the public toolboxes, as the scripts that computed them are not in the paper's repository. The localisation results hold: the median AUC is 0.686 interictal and 0.674 ictal against about 0.5 for shuffled labels, and 0.690 and 0.699 with folds split by contact, on which the conclusion stands because the pooled folds put epochs of one contact in both training and test. Most failures are claims that name specific measures or metrics, and several hang on what the paper leaves open. PySpi before 3.0 returned DTF, DCOH, PDCOH and SGC transposed, and the paper does not say whether this was turned. With in and out strength as the Methods define them, ANM (BF 142) and DI (BF 4e6) of the five named measures show the interictal sink, and ANM (BF 2.87e3) but not SGC (BF 0.375) the ictal source; with the matrices unchanged both claims would be reproduced. Interictal eccentricity is higher in the SOZ for none of the five named measures with lengths of 1/weight, and for exactly those five with weights as lengths and unchanged matrices. The record says that such outcomes hold under the claims file's main reading and are not evidence against the paper. Other failures do not depend on the reading: LMFIT has evidence for both hypotheses where the paper has ANM alone, no ictal recording is localised better in the early epoch (BF 0.208 to 0.323), and eccentricity, DI and ANM are not the strongest contributors to localisation. `fig4b-within-patient-correlation` reproduces but is fragile, with nine positive measures by the median r and eight by the mean. `fig5a-betweenness` is borderline, as two of five seeds reproduce it and one does so partially. The absence of demographic effects fails under one seed and with the AUC from class scores (BF 470 for region in ictal data), which the Methods' words "threshold-free classification performance" favour, while the code uses predicted classes. Blinding failed in round 1, as a conclusion cell with the outcome table was left in the notebook handed over; the cells were then split. Round 1 found that outcomes hang on the open readings, that the shuffled-label comparison in the pooled folds is not valid by itself and that the combined readings had not been run for the classifier; in reply these were run, and a comparison with PySpi's packages showed DTF, DCOH and PDCOH off by up to 0.05, which was corrected with no outcome changed. It also noted that SOZ contacts are exempt from the 10 mm spacing and lie closer together (median 5.7 mm against 13.5 mm), which could by itself raise SOZ strength and cannot be separated in this design. Round 2 found sentences the outputs did not support, among them one on the count of ictal recordings, and a finding blamed on the dataset that turned out to be a slip in the paper; all were corrected. Questions for a reader are in `questions/karimi-rouzbahani-2025.yaml`, among them one on the form of the AUC. The notebook ran in 1,881 s in the author's session, where the entry was run twice because some conclusions quoted numbers from a development run. PySpi's "kernel" estimator was not run, as it was estimated at about 13 hours, and the classifier used 10 repeats where the Methods give 1,000.

One seizure of HUP111 is deposited twice, as ictal run-02 and run-04 (critical): all 104 channels are identical over the whole file but for 50 samples (0.1 s) shortly before the end, where run-02 holds zeros and run-04 the signal, and nothing says that they are one recording. The duplicate is in versions 1.1.0 to 1.1.3; run-04 was left out, and no outcome changes with it. Two pairs of contacts carry one signal and are marked good, LB1 and LB2 of HUP133 in all five ictal recordings and RA9 and RA10 of HUP144 in all seven recordings, and in HUP144 only RA9 is listed as a seizure onset contact, so one signal carries both labels (major). The channels table of HUP180's interictal run-02 marks 2 contacts as SOZ where its other six recordings mark 8; CHANGES says that version 1.1.3 corrected the list, so this file appears to have been missed (major). The other findings on the data are minor. RF04 of HUP138 and RL1 of HUP160 are constant at -34844 uV in some recordings and marked good. `participants.tsv` and the README count 58 patients, but HUP132 has no files. The 57 `coordsystem.json` files name fsaverage and meters, while the coordinates are in millimeters and, by the README, in ICBM152 MNI space, and the identifier of HUP151 in `participants.tsv` has a trailing space. HUP089 and HUP116 have coordinates for only 25 of 94 and 12 of 50 good contacts. In the paper, row 39 of Table S1, where HUP157 belongs, holds the values of HUP158, a patient the paper left out, so its tables count 35 patients with Engel I and the files 36. The section on switching and the Discussion describe ictal out strength as higher outside the SOZ, where the Results and Figure S1 show it higher inside, and the ictal half of Figure S4 prints the region panel twice, so the result for pathology is not shown. DTF and PDCOH are the same quantity when computed for two channels at a time, and after the code's absolute values PSI, GD and IGCI have equal in and out strengths and cannot tell a sink from a source. The published classification scripts use 5 folds and 10 repeats where the Methods give 10 and 1,000. The questions put to the paper's authors are whether the matrices of DTF, DCOH, PDCOH and SGC were transposed, whether weights or their inverses were passed as path lengths for eccentricity and for betweenness, which PySpi release and which Gaussian estimator were used, how first passage times became one value per contact, what was done for the patient with 38 seizure onset contacts, whether the AUC came from predicted classes or class scores, and whether the signs in Figure 4B were read from the median or the mean r.

The author's points on the protocol: it says to run every reading but not whether to run all combinations, and one was varied at a time, plus the combinations that matter for the match; it does not say how a variant outside the named readings counts, and the main outcome was kept with disagreements described in the notes; the claim's own seed decides even when the seeds split evenly, which was followed with the split described; it says nothing about processor or linear-algebra settings, though one OpenBLAS setting altered some values and, in one seed, the result for `fig4b-within-patient-correlation`, and the setting was fixed in the notebook; it has no rule for reducing costly repeats, and 10 repeats and 10 label shuffles were used in place of 1,000; it does not say whether to keep the paper's likely input or correct it when recordings are duplicated or faulty, and it was corrected and recorded as a difference from the paper; and it asks for a runtime under ten minutes, where this took about 31, within the 60-minute limit.
E
(printf '# karimi-rouzbahani-2025, Karimi-Rouzbahani et al. 2025\n\n'; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//') > docs/pilot-notes/karimi-rouzbahani-2025-01.md
cat > summaries/karimi-rouzbahani-2025-01.md <<'E'
The paper's main findings held up in part in this data. A classifier told seizure onset contacts from others above chance, and as well between seizures as during them. The onset zone as a sink between seizures and a source during them appeared for only some of the named connectivity measures, most likely because the paper does not say how it oriented the matrices of its spectral measures. Its greater distance from the rest of the network, measured by eccentricity, did not reproduce, and the paper does not state how path lengths were defined. The reported link between inflow before and outflow during seizures was largely found, but the measures and metrics named as most useful for localisation were not the strongest here under any reading tried.
E
sed -i 's/inflow before and outflow during seizures/inflow between seizures and outflow during them/' summaries/karimi-rouzbahani-2025-01.md
wc -w summaries/karimi-rouzbahani-2025-01.md docs/pilot-notes/karimi-rouzbahani-2025-01.md; grep -n -i 'rather\|—\|\*\*' summaries/karimi-rouzbahani-2025-01.md docs/pilot-notes/karimi-rouzbahani-2025-01.md; git status --short docs summaries; cat docs/pilot-notes/karimi-rouzbahani-2025-01.md summaries/karimi-rouzbahani-2025-01.md
```

```
128 summaries/karimi-rouzbahani-2025-01.md
1369 docs/pilot-notes/karimi-rouzbahani-2025-01.md
1497 total
?? docs/pilot-notes/karimi-rouzbahani-2025-01.md
?? summaries/karimi-rouzbahani-2025-01.md
# karimi-rouzbahani-2025, Karimi-Rouzbahani et al. 2025

Fourteen claims reproduced on the dataset, six partially and fifteen not
reproduced; none is blocked. Eleven outcomes rest on an assumption, and two,
`fig5a-betweenness` and `figs4-no-demographic-effects`, are marked seed
sensitive. Both verification rounds agreed with all 35 outcomes, and there was
no third round. It pins version 1.1.3. The paper, Karimi-Rouzbahani and
McGonigal, "Directionality of neural activity in and out of the seizure onset
zone in focal epilepsy" (Network Neuroscience, doi:10.1162/netn_a_00454),
computes 13 directed connectivity measures between intracranial contacts of 55
patients and reports that the seizure onset zone (SOZ) is a sink between
seizures and a source during them, that it sits apart from the rest of the
network, and that a random forest on six node metrics localises it from
interictal as well as from ictal data. The claims were written from the full
text, the supplement and the authors' code, without the PDF of the main
[... 97 more lines not kept]
```

**Agent**

The summary is over its 120-word limit, so I'm trimming it and tightening two sentences in the notes.

**Agent calls Bash**

```bash
cd  cat > summaries/karimi-rouzbahani-2025-01.md <<'E'
The paper's main findings held up only in part in this data. A classifier told seizure onset contacts from others above chance, as well between seizures as during them. The onset zone as a sink between seizures and a source during them appeared for only some of the named connectivity measures, most likely because the paper does not say how it oriented its spectral matrices. The onset zone's greater distance from the rest of the network (eccentricity) did not reproduce, and the paper does not state how path lengths were defined. Contacts receiving more between seizures did tend to send more during them, but the features named as most useful for localisation did not rank highest under any reading tried.
E
sed -i -e 's/It also noted that SOZ contacts/The rounds also noted that SOZ contacts/' -e 's/fails under one seed and with the AUC from class/fails under one seed and several other choices, above all with the AUC from class/' $TMPDIR/n.txt
(printf '# karimi-rouzbahani-2025, Karimi-Rouzbahani et al. 2025\n\n'; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//') > docs/pilot-notes/karimi-rouzbahani-2025-01.md
wc -w summaries/karimi-rouzbahani-2025-01.md; grep -c '' docs/pilot-notes/karimi-rouzbahani-2025-01.md; grep -n -A1 'rounds also\|several other' docs/pilot-notes/karimi-rouzbahani-2025-01.md; git status --short docs summaries
```

```
120 summaries/karimi-rouzbahani-2025-01.md
111
40:The absence of demographic effects fails under one seed and several other
41-choices, above all with the AUC from class scores (BF 470 for region in ictal
--
50:The rounds also noted that SOZ contacts are exempt from the 10 mm spacing and
51-lie closer together (median 5.7 mm against 13.5 mm), which could by itself
?? docs/pilot-notes/karimi-rouzbahani-2025-01.md
?? summaries/karimi-rouzbahani-2025-01.md
```

**Agent calls Bash**

```bash
cd  sed -i 's/held up only in part in this data/held up only partly in this data/; s/The onset zone.s greater distance from the rest of the network/Its greater distance from the rest of the network/' summaries/karimi-rouzbahani-2025-01.md; wc -w summaries/karimi-rouzbahani-2025-01.md; cat summaries/karimi-rouzbahani-2025-01.md docs/pilot-notes/karimi-rouzbahani-2025-01.md
```

```
117 summaries/karimi-rouzbahani-2025-01.md
The paper's main findings held up only partly in this data. A classifier told seizure onset contacts from others above chance, as well between seizures as during them. The onset zone as a sink between seizures and a source during them appeared for only some of the named connectivity measures, most likely because the paper does not say how it oriented its spectral matrices. Its greater distance from the rest of the network (eccentricity) did not reproduce, and the paper does not state how path lengths were defined. Contacts receiving more between seizures did tend to send more during them, but the features named as most useful for localisation did not rank highest under any reading tried.
# karimi-rouzbahani-2025, Karimi-Rouzbahani et al. 2025

Fourteen claims reproduced on the dataset, six partially and fifteen not
reproduced; none is blocked. Eleven outcomes rest on an assumption, and two,
`fig5a-betweenness` and `figs4-no-demographic-effects`, are marked seed
sensitive. Both verification rounds agreed with all 35 outcomes, and there was
no third round. It pins version 1.1.3. The paper, Karimi-Rouzbahani and
McGonigal, "Directionality of neural activity in and out of the seizure onset
zone in focal epilepsy" (Network Neuroscience, doi:10.1162/netn_a_00454),
computes 13 directed connectivity measures between intracranial contacts of 55
patients and reports that the seizure onset zone (SOZ) is a sink between
seizures and a source during them, that it sits apart from the rest of the
network, and that a random forest on six node metrics localises it from
interictal as well as from ictal data. The claims were written from the full
text, the supplement and the authors' code, without the PDF of the main
article, so the numbers printed inside Figures 3 to 6 were not read. Every
claim could be tested, but with the connectivity measures and node metrics
rewritten from the public toolboxes, as the scripts that computed them are not
[... 93 more lines not kept]
```

**Agent**

# karimi-rouzbahani-2025, Karimi-Rouzbahani et al. 2025

Fourteen claims reproduced on the dataset, six partially and fifteen not reproduced; none is blocked. Eleven outcomes rest on an assumption, and two, `fig5a-betweenness` and `figs4-no-demographic-effects`, are marked seed sensitive. Both verification rounds agreed with all 35 outcomes, and there was no third round. It pins version 1.1.3. The paper, Karimi-Rouzbahani and McGonigal, "Directionality of neural activity in and out of the seizure onset zone in focal epilepsy" (Network Neuroscience, doi:10.1162/netn_a_00454), computes 13 directed connectivity measures between intracranial contacts of 55 patients and reports that the seizure onset zone (SOZ) is a sink between seizures and a source during them, that it sits apart from the rest of the network, and that a random forest on six node metrics localises it from interictal as well as from ictal data. The claims were written from the full text, the supplement and the authors' code, without the PDF of the main article, so the numbers printed inside Figures 3 to 6 were not read. Every claim could be tested, but with the connectivity measures and node metrics rewritten from the public toolboxes, as the scripts that computed them are not in the paper's repository. The localisation results hold: the median AUC is 0.686 interictal and 0.674 ictal against about 0.5 for shuffled labels, and 0.690 and 0.699 with folds split by contact, on which the conclusion stands because the pooled folds put epochs of one contact in both training and test. Most failures are claims that name specific measures or metrics, and several hang on what the paper leaves open. PySpi before 3.0 returned DTF, DCOH, PDCOH and SGC transposed, and the paper does not say whether this was turned. With in and out strength as the Methods define them, ANM (BF 142) and DI (BF 4e6) of the five named measures show the interictal sink, and ANM (BF 2.87e3) but not SGC (BF 0.375) the ictal source; with the matrices unchanged both claims would be reproduced. Interictal eccentricity is higher in the SOZ for none of the five named measures with lengths of 1/weight, and for exactly those five with weights as lengths and unchanged matrices. The record says that such outcomes hold under the claims file's main reading and are not evidence against the paper. Other failures do not depend on the reading: LMFIT has evidence for both hypotheses where the paper has ANM alone, no ictal recording is localised better in the early epoch (BF 0.208 to 0.323), and eccentricity, DI and ANM are not the strongest contributors to localisation. `fig4b-within-patient-correlation` reproduces but is fragile, with nine positive measures by the median r and eight by the mean. `fig5a-betweenness` is borderline, as two of five seeds reproduce it and one does so partially. The absence of demographic effects fails under one seed and several other choices, above all with the AUC from class scores (BF 470 for region in ictal data), which the Methods' words "threshold-free classification performance" favour, while the code uses predicted classes. Blinding failed in round 1, as a conclusion cell with the outcome table was left in the notebook handed over; the cells were then split. Round 1 found that outcomes hang on the open readings, that the shuffled-label comparison in the pooled folds is not valid by itself and that the combined readings had not been run for the classifier; in reply these were run, and a comparison with PySpi's packages showed DTF, DCOH and PDCOH off by up to 0.05, which was corrected with no outcome changed. The rounds also noted that SOZ contacts are exempt from the 10 mm spacing and lie closer together (median 5.7 mm against 13.5 mm), which could by itself raise SOZ strength and cannot be separated in this design. Round 2 found sentences the outputs did not support, among them one on the count of ictal recordings, and a finding blamed on the dataset that turned out to be a slip in the paper; all were corrected. Questions for a reader are in `questions/karimi-rouzbahani-2025.yaml`, among them one on the form of the AUC. The notebook ran in 1,881 s in the author's session, where the entry was run twice because some conclusions quoted numbers from a development run. PySpi's "kernel" estimator was not run, as it was estimated at about 13 hours, and the classifier used 10 repeats where the Methods give 1,000.

One seizure of HUP111 is deposited twice, as ictal run-02 and run-04 (critical): all 104 channels are identical over the whole file but for 50 samples (0.1 s) shortly before the end, where run-02 holds zeros and run-04 the signal, and nothing says that they are one recording. The duplicate is in versions 1.1.0 to 1.1.3; run-04 was left out, and no outcome changes with it. Two pairs of contacts carry one signal and are marked good, LB1 and LB2 of HUP133 in all five ictal recordings and RA9 and RA10 of HUP144 in all seven recordings, and in HUP144 only RA9 is listed as a seizure onset contact, so one signal carries both labels (major). The channels table of HUP180's interictal run-02 marks 2 contacts as SOZ where its other six recordings mark 8; CHANGES says that version 1.1.3 corrected the list, so this file appears to have been missed (major). The other findings on the data are minor. RF04 of HUP138 and RL1 of HUP160 are constant at -34844 uV in some recordings and marked good. `participants.tsv` and the README count 58 patients, but HUP132 has no files. The 57 `coordsystem.json` files name fsaverage and meters, while the coordinates are in millimeters and, by the README, in ICBM152 MNI space, and the identifier of HUP151 in `participants.tsv` has a trailing space. HUP089 and HUP116 have coordinates for only 25 of 94 and 12 of 50 good contacts. In the paper, row 39 of Table S1, where HUP157 belongs, holds the values of HUP158, a patient the paper left out, so its tables count 35 patients with Engel I and the files 36. The section on switching and the Discussion describe ictal out strength as higher outside the SOZ, where the Results and Figure S1 show it higher inside, and the ictal half of Figure S4 prints the region panel twice, so the result for pathology is not shown. DTF and PDCOH are the same quantity when computed for two channels at a time, and after the code's absolute values PSI, GD and IGCI have equal in and out strengths and cannot tell a sink from a source. The published classification scripts use 5 folds and 10 repeats where the Methods give 10 and 1,000. The questions put to the paper's authors are whether the matrices of DTF, DCOH, PDCOH and SGC were transposed, whether weights or their inverses were passed as path lengths for eccentricity and for betweenness, which PySpi release and which Gaussian estimator were used, how first passage times became one value per contact, what was done for the patient with 38 seizure onset contacts, whether the AUC came from predicted classes or class scores, and whether the signs in Figure 4B were read from the median or the mean r.

The author's points on the protocol: it says to run every reading but not whether to run all combinations, and one was varied at a time, plus the combinations that matter for the match; it does not say how a variant outside the named readings counts, and the main outcome was kept with disagreements described in the notes; the claim's own seed decides even when the seeds split evenly, which was followed with the split described; it says nothing about processor or linear-algebra settings, though one OpenBLAS setting altered some values and, in one seed, the result for `fig4b-within-patient-correlation`, and the setting was fixed in the notebook; it has no rule for reducing costly repeats, and 10 repeats and 10 label shuffles were used in place of 1,000; it does not say whether to keep the paper's likely input or correct it when recordings are duplicated or faulty, and it was corrected and recorded as a difference from the paper; and it asks for a runtime under ten minutes, where this took about 31, within the 60-minute limit.

---

The paper's main findings held up only partly in this data. A classifier told seizure onset contacts from others above chance, as well between seizures as during them. The onset zone as a sink between seizures and a source during them appeared for only some of the named connectivity measures, most likely because the paper does not say how it oriented its spectral matrices. Its greater distance from the rest of the network (eccentricity) did not reproduce, and the paper does not state how path lengths were defined. Contacts receiving more between seizures did tend to send more during them, but the features named as most useful for localisation did not rank highest under any reading tried.

---

Note for the workflow: ds004100 has no entry in `targets/dandisets.json`. I used its entry in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes carry no conversion sentence.

## End of run

13 turns, 2 minutes, $1.50 at API prices, result: success.
