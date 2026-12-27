# touryan-2005 · recorder · run 51015361550

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py touryan-2005; ls transcripts/touryan-2005 summaries | head -40; wc attempts/touryan-2005-01.yaml claims/touryan-2005.yaml transcripts/touryan-2005/*report*.md; grep -n -i -B3 -A25 'pvc-2"' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/touryan-2005.yaml attempts/touryan-2005-01.yaml
```

**Agent calls Bash**

```bash
cat transcripts/touryan-2005/*report*.md; for f in $(ls -t summaries/*.md | head -3); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f188c48-7823-41f2-bfeb-58d8d8f88f43/tool-results/bcqdyz4tr.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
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

```
<persisted-output>
Output too large (103.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f188c48-7823-41f2-bfeb-58d8d8f88f43/tool-results/b5jtu4xwl.txt

Preview (first 2KB):
# Claims for Touryan, Felsen & Dan (2005), "Spatial Structure of Complex Cell Receptive Fields
# Measured with Natural Images", Neuron 45, 781-791, tested on CRCNS:pvc-2.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, main text and Experimental Procedures in full
# (paper/10.1016-j.neuron.2005.01.029.txt), with the PDF pages opened for Figures 2 to 8 and for the
# equations the text garbles. Supplement: two figures (S1 and S2, simulations of model cells) that are
# not under paper/ and were not read. No result on recorded cells rests on them. The two claims about
# them (figs1-, figs2-) are written from what the main text says and give no numbers.
# The paper links to no analysis code. pvc-2's documentation (its readme) was read as a description
# only; no data file was opened, and no claim comes from the readme.
#
# DATA THE PAPER USED
# Single units in area 17 (V1) of anesthetized adult cats (2 to 6.5 kg), tungsten electrodes, all
# layers. 25 complex cells form the main sample (Figures 2E and 4B), 14 of the complex cells were
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f188c48-7823-41f2-bfeb-58d8d8f88f43/tool-results/big785lfl.txt

Preview (first 2KB):
The Touryan et al. (2005) attempt on CRCNS:pvc-2 is finished and handed over for verification; nothing is committed. Of 29 claims, 13 are reproduced, 3 partially reproduced, 1 not reproduced and 12 blocked. The entry passes `entry.py all` with 0 errors, and a second run gave the same numbers.

## 1. Outcomes

A = rests on an assumption, S = depends on the random seed.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2e-two-significant-eigenvectors | partial, A, S | 12 of 19 cells (0.63; paper 0.72) |
| fig2e-one-or-more-than-two | partial, A | 0.16 and 0.21 (paper 0.16 and 0.12) |
| fig2c-oriented-on-off-subregions | reproduced | 19 of 19 cells |
| fig2d-linear-rf-no-structure | reproduced | 18 of 19 within control |
| fig3a-gabor-profiles | reproduced | median variance explained 0.99; frequencies within 10% |
| fig3a-quadrature-phase | reproduced, A | 85.9 degrees, SD 9.9 (paper 89.5, SD 5.8) |
| fig3b-polarity-invariant-response | reproduced, A | 82 of 82 fits increase |
| fig3b-exponent | reproduced, A | 1.86 (paper 1.65 ± 0.35) |
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f188c48-7823-41f2-bfeb-58d8d8f88f43/tool-results/bcqdyz4tr.txt"
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f188c48-7823-41f2-bfeb-58d8d8f88f43/tool-results/big785lfl.txt"
}
```

```
1	The Touryan et al. (2005) attempt on CRCNS:pvc-2 is finished and handed over for verification; nothing is committed. Of 29 claims, 13 are reproduced, 3 partially reproduced, 1 not reproduced and 12 blocked. The entry passes `entry.py all` with 0 errors, and a second run gave the same numbers.
2	
3	## 1. Outcomes
4	
5	A = rests on an assumption, S = depends on the random seed.
6	
7	| Claim | Outcome | Main numbers |
8	|---|---|---|
9	| fig2e-two-significant-eigenvectors | partial, A, S | 12 of 19 cells (0.63; paper 0.72) |
10	| fig2e-one-or-more-than-two | partial, A | 0.16 and 0.21 (paper 0.16 and 0.12) |
11	| fig2c-oriented-on-off-subregions | reproduced | 19 of 19 cells |
12	| fig2d-linear-rf-no-structure | reproduced | 18 of 19 within control |
13	| fig3a-gabor-profiles | reproduced | median variance explained 0.99; frequencies within 10% |
14	| fig3a-quadrature-phase | reproduced, A | 85.9 degrees, SD 9.9 (paper 89.5, SD 5.8) |
15	| fig3b-polarity-invariant-response | reproduced, A | 82 of 82 fits increase |
16	| fig3b-exponent | reproduced, A | 1.86 (paper 1.65 ± 0.35) |
17	| fig5b-subregions-widen-at-low-cutoff | reproduced | all 19 cells have wider subregions |
18	| fig5c-orientation-tuning-stable | reproduced | median 3.2 degrees (limit 3.6); 7 cells change by more than 10 |
19	| fig5d-spatial-frequency-bias | reproduced | all 19 cells shift lower |
20	| fig6a-prediction-below-upper-bound | reproduced | 19 of 19 cells |
[... 342 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/touryan-2005-01.yaml"
}
```

```
1	schema_version: 3
2	id: touryan-2005-01
3	datasets:
4	- archive: crcns
5	  id: pvc-2
6	  version: unversioned
7	  doi: 10.6080/K0RN35SV
8	  relation: primary
9	paper: doi:10.1016/j.neuron.2005.01.029
10	date: 2026-12-22
11	entry: touryan-2005
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 980 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/touryan-2005.yaml"
}
```

```
1	# Claims for Touryan, Felsen & Dan (2005), "Spatial Structure of Complex Cell Receptive Fields
2	# Measured with Natural Images", Neuron 45, 781-791, tested on CRCNS:pvc-2.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, main text and Experimental Procedures in full
7	# (paper/10.1016-j.neuron.2005.01.029.txt), with the PDF pages opened for Figures 2 to 8 and for the
8	# equations the text garbles. Supplement: two figures (S1 and S2, simulations of model cells) that are
9	# not under paper/ and were not read. No result on recorded cells rests on them. The two claims about
10	# them (figs1-, figs2-) are written from what the main text says and give no numbers.
11	# The paper links to no analysis code. pvc-2's documentation (its readme) was read as a description
12	# only; no data file was opened, and no claim comes from the readme.
13	#
14	# DATA THE PAPER USED
15	# Single units in area 17 (V1) of anesthetized adult cats (2 to 6.5 kg), tungsten electrodes, all
16	# layers. 25 complex cells form the main sample (Figures 2E and 4B), 14 of the complex cells were
17	# also tested with random stimuli (Figure 7). The number of cats is not given.
18	# Cell selection (Recording): excluded when the mean rate to natural images was below 1 spike/s or
19	# when responses were not significantly correlated between repeats of the same stimulus; simple cells
20	# (clear ON and OFF subregions and first harmonic to DC ratio above 1 for the best drifting grating)
[... 551 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any('pvc-2' in str(v) for v in o.values() if not isinstance(v,(dict,list))) : print(p,json.dumps(o)[:1500])
        for k,v in o.items():
            if 'pvc-2' in str(k): print(p,k,json.dumps(v)[:1500])
            w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d); print(type(d), len(d))
E
grep -n 'pvc-2' -r targets | cut -c1-400 | head; cat summaries/README.md; ls docs/pilot-notes | grep -i touryan; sed -n 1,12p docs/pilot-notes/knierim-2000-02.md; grep -l -r 'CRCNS' docs/pilot-notes | head -5; git status --short
```

```
<class 'dict'> 5
targets/crcns.json:2714:   "id": "pvc-2",
targets/crcns.json:2716:   "url": "http://crcns.org/data-sets/vc/pvc-2",
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
The conversion was redone (`mcnaughton2000-to-nwb` at commit `7346882`) and
the draft re-uploaded on 2026-10-14, and the attempt pins `draft`. Three
claims reproduced, one not reproduced and three blocked, against two, two
and three before; both rounds agreed with every outcome and nothing was
proposed, so there was no third round.

The one change of outcome, `fd4-abnormal-selectivity` from not reproduced to
reproduced (one-sided p 0.024 against 0.055), comes from the data, not the
analysis: the draft drops every copy of each group of identical rate maps,
docs/pilot-notes/brinke-2017-01.md
docs/pilot-notes/zhang-2021-01.md
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2705,2745p targets/crcns.json; grep -c catalystneuro targets/crcns.json targets/dandisets.json; head -n 12 docs/pilot-notes/scholl-2013-01.md docs/pilot-notes/hires-2015-02.md; grep -n -i 'fork\|unversioned' docs/pilot-notes/scholl-2013-01.md
```

```
"title": "Neural correlates, computation and behavioural impact of decision confidence",
     "relation": "IsDescribedBy",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "pvc-2",
   "name": "Extracellular recording from cells in cat primary visual cortex",
   "url": "http://crcns.org/data-sets/vc/pvc-2",
   "doi": "10.6080/K0RN35SV",
   "published_version": null,
   "asset_count": 3,
   "size_gb": 0.08,
   "data_standards": [
    "compressed archives"
   ],
   "species": [
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2745,2800p targets/crcns.json | grep -n -m1 -A6 catalystneuro; awk 'NR>3 && !/^$/' docs/pilot-notes/scholl-2013-01.md | fold | wc -l
```

```
9:   "catalystneuro": []
10-  },
11-  {
12-   "id": "pvc-5",
13-   "name": "Multi-electrode recordings of ongoing activity and responses to parametric stimuli in macaque V1.",
14-   "url": "http://crcns.org/data-sets/vc/pvc-5",
15-   "doi": "10.6080/K0J1012K",
93
```

**Agent**

The dataset's entry is in `targets/crcns.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes won't have the conversion sentence. I'm writing both files now.

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Thirteen claims reproduced, three partially, one not reproduced and twelve blocked, ten for missing data and two, the simulations of suppressive subunits in Figure 8, as `methods_underspecified`. Nine outcomes rest on an assumption, most on the range of eigenvalues that sets the interval of the paper's second significance criterion, and two of them, `fig2e-two-significant-eigenvectors` and `methods-spatiotemporal-same-profile`, also depend on the random seed. Both verification rounds agreed with 28 of the 29 outcomes and gave `methods-spatiotemporal-same-profile` as partially reproduced where the record has reproduced; the author kept it with the disagreement recorded, as the criterion has no partial rule and is met at the claim's own seed (0.913 against a limit of 0.9), though the four other seeds give 0.858 to 0.861. No outcome changed in either revision and nothing was proposed after round 2, so there was no third round. CRCNS gives pvc-2 no version, recorded as `unversioned` (DOI 10.6080/K0RN35SV). The paper, Touryan, Felsen and Dan, "Spatial Structure of Complex Cell Receptive Fields Measured with Natural Images" (Neuron 45:781-791), applies a spike-triggered correlation analysis, modified for natural images, to complex cells in area 17 of anesthetized cats, and reports that most cells have two significant eigenvectors, oriented Gabor-like subunits about 90 degrees apart in phase, that these predict the measured tuning and the responses to natural images, that natural images map the cells more effectively than contrast-matched random stimuli, and that no cell has a suppressive eigenvector. The claims were written from the version of record; the paper links to no code, and its supplement (Figures S1 and S2) was not supplied, so the two claims on it rest on the main text and an assumed model. The claims on the number and shape of the eigenvectors, the contrast response, the normalization cutoff and the prediction of responses could be tested; the comparison with measured grating tuning (three claims, Figure 4) and with random stimuli (seven, Figure 7) could not. Of 36 cells, 19 have a significant eigenvector, and 12 of these (0.632, against 0.72 in the paper) have two, three have one and four more than two, so both Figure 2E claims are partial. The range of 40 ranks, those Figure 2A shows, was chosen after a first run over all 143 ranks left 7 cells with a significant eigenvector, so the choice was not blind, and most later claims inherit the sample it gives; windows of 30 to 50 ranks give the same outcome, and at 60 ranks 6 of 8 cells (0.75) have two, within tolerance. The subunits are oriented in all 19 cells, though 98% of random spike trains meet that criterion too, and the Gabor fits explain a median 0.992 of the variance. The mean phase difference is 85.9 degrees (89.5 in the paper), a weak test as the sign of an eigenvector is arbitrary, and the mean exponent is 1.86 against 1.65 +/- 0.35. The eigenvectors predict responses better than the linear RF in 17 of 19 cells (p = 7.3e-05). Subregions widen and spatial frequency tuning shifts lower at a 20% cutoff in all 19 cells, while preferred orientation changes by a median of 3.23 degrees, under a limit of 3.6, with seven cells changing by more than 10. `fig8e-no-suppressive-eigenvectors` is not reproduced because of one cell of 40, 030702.A.a03, which fires at 87 spikes/s and may not be in the paper's sample; its eigenvector does not come back between halves of the images, but neither does the cell's first one at that cutoff, so whether the suppression is real is not settled. In the Figure 8 simulations the claimed result comes out in 7 of 24 settings, depending on sigma, which the paper does not give. `figs1-normalization-needed` is partial because at the 100% cutoff the two leading eigenvectors hold 0.78 to 0.89 of the weaker subunit, below 0.9, where the 35% cutoff would reproduce it. Round 1 found that the choice of 40 ranks was post hoc, that the Figure 2C measure barely discriminates, that the spatiotemporal match flips with the seed and that the `fig8bc-simulated-suppression-needs-spikes` criterion does not check that the subunits are recovered; in reply the author added other rank windows, controls from random spike trains on the real images and a significance test for the spatiotemporal analysis, and put the last point to a reader in `questions/touryan-2005.yaml`. Round 2 found sentences the outputs did not support, among them a count of simulation settings (8 and 16 for 9 and 15), and that the dependence of the phase result on the scale beyond the cutoff was not stated; these were corrected. The notebook took about 4.5 minutes at first, and three errors met during development, a zero-variance component kept by rounding, two log files with another separator and too many threads in the worker processes, were fixed.

None of the 48 cells shown natural images has grating responses: all 133 tuning files belong to the 61 cells of the 1D white noise part, and no cell is in both, so derived and measured tuning cannot be compared, nor simple cells told from complex ones (major). The random stimuli matched to the natural images in contrast, which the paper made for each of 14 cells, and the responses to them are not in the dataset, and its one white noise stimulus file, `EqualVarGWN_Movie_25hz.mat`, was shown in no deposited run (major). Nothing in the files gives the animal, whether a cell is simple or complex, or which cells the paper used: there are 48 cells with natural images against 25 in the paper, of which five were shown stimuli whose contrast varies between images and three were recorded after the paper was revised, which leaves 40 (major). Four runs of cells 040304.A.f01 and 040304.A.f05 name a stimulus, `Equalpower_Rep1.mv`, that is not deposited, so they cannot be analysed. In 11 runs the file name, the folder or the log's LogFile field disagree, among them three runs in folder 031022.A.a02 that are named 031021.A.a02. The logs hold direction and orientation settings that the documentation does not explain; one, CRFDirection, follows the preferred orientation derived from the natural image responses (mean difference 28 degrees in 19 cells, 46 when shuffled), but it is not measured tuning. Folders 040909.A.c06 and 040909.A.c07, and 030704.A.g01 and 030704.A.g02, may each hold one neuron, as their runs correlate at up to 0.193 and 0.107, but similar tuning could explain it, and each folder was counted as a cell (these four minor). Four questions are put to the paper's authors: over which eigenvalue ranks the interval of the second criterion was taken and how the components beyond the cutoff were scaled, what sign convention and phase origin the Gabor fits used, what the parameters of the model cells of Figures 8, S1 and S2 were, and which cells, how many frames and what comparison the spatiotemporal analysis used.

The author's points on the protocol: the claims file did not list the rank interval as an open detail, and step 1.6 was followed with the choice disclosed as not blind; no interval can be computed when nearly all 40 eigenvalues pass the first criterion, and all ranks were used then, without which the Figure 8E claim would have wrongly looked reproduced; it does not say how to vary seeds for a claim that draws nothing itself but uses another claim's selection, and the selection's seed was varied; it does not say how many settings must agree when a simulated claim depends on a free parameter, and those claims were blocked; with arbitrary signs a mean phase difference near 90 degrees is almost guaranteed, and the criterion was applied as written with the test called weak; the claims file does not say how to combine pairs of repeats into one p-value, and the mean correlation over pairs was tested; `docs/archives/crcns.md` says `targets/crcns.json` holds one dataset where it holds many; and the required header table of tested and blocked claims shows the verifier which claims are blocked, and it was left in.
E
{ printf '# touryan-2005, Touryan et al. 2005\n\n'; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/touryan-2005-01.md
cat > summaries/touryan-2005-01.md <<'E'
Most of the paper's findings on the subunits of complex cells held up in this data, but its comparisons with grating tuning and with random stimuli could not be tested, as those recordings are not in the dataset. The significant eigenvectors were oriented, Gabor-like and roughly in quadrature, and predicted responses to natural images better than the linear receptive field. Two eigenvectors was the most common number, but in fewer cells than reported (63% against 72%), and the count depends on a significance rule the paper does not fully describe. Lower normalization cutoffs biased spatial frequency tuning downward, as reported. The absence of suppressive eigenvectors did not reproduce, because of a single fast-firing cell that may not be in the paper's sample.
E
wc -w summaries/touryan-2005-01.md docs/pilot-notes/touryan-2005-01.md docs/pilot-notes/al{asfour-2024,len-2026,onso-2020}-01.md
grep -n -i 'rather\|—' summaries/touryan-2005-01.md docs/pilot-notes/touryan-2005-01.md; awk 'length>79' docs/pilot-notes/touryan-2005-01.md; git status --short docs summaries; cat docs/pilot-notes/touryan-2005-01.md
```

```
122 summaries/touryan-2005-01.md
 1334 docs/pilot-notes/touryan-2005-01.md
 1255 docs/pilot-notes/alasfour-2024-01.md
 1196 docs/pilot-notes/allen-2026-01.md
 1459 docs/pilot-notes/alonso-2020-01.md
 5366 total
?? docs/pilot-notes/touryan-2005-01.md
?? summaries/touryan-2005-01.md
# touryan-2005, Touryan et al. 2005

Thirteen claims reproduced, three partially, one not reproduced and twelve
blocked, ten for missing data and two, the simulations of suppressive subunits
in Figure 8, as `methods_underspecified`. Nine outcomes rest on an assumption,
most on the range of eigenvalues that sets the interval of the paper's second
significance criterion, and two of them, `fig2e-two-significant-eigenvectors`
and `methods-spatiotemporal-same-profile`, also depend on the random seed.
Both verification rounds agreed with 28 of the 29 outcomes and gave
`methods-spatiotemporal-same-profile` as partially reproduced where the record
has reproduced; the author kept it with the disagreement recorded, as the
criterion has no partial rule and is met at the claim's own seed (0.913
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,textwrap
p=os.environ['TMPDIR']+'/n.txt'; t=open(p).read()
for a,b in [
("there are 48 cells with natural images against 25 in the paper, of which five were shown stimuli whose contrast varies between images and three were recorded after the paper was revised, which leaves 40","there are 25 cells in the paper against 48 here with natural images, and leaving out five shown stimuli whose contrast varies between images and three recorded after the paper was revised leaves 40"),
("wrongly looked reproduced; it does not say","wrongly looked reproduced; the protocol does not say"),
("though 98% of random spike trains meet that criterion too","though the leading eigenvectors of random spike trains meet that criterion in 98% of cases"),
("the claimed result comes out in 7 of 24 settings","two suppressive subunits are found at 15 spikes/s and none at 2, as claimed, in 7 of 24 settings"),
]:
    assert t.count(a)==1,a
    t=t.replace(a,b)
ps=[textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in t.strip().split('\n\n')]
open('docs/pilot-notes/touryan-2005-01.md','w').write('# touryan-2005, Touryan et al. 2005\n\n'+'\n\n'.join(ps)+'\n')
s="summaries/touryan-2005-01.md"; x=open(s).read()
for a,b in [("as those recordings are not in the dataset","as the dataset lacks those recordings"),
("but in fewer cells than reported (63% against 72%), and the count depends on","but in a smaller share of cells than reported (63% against 72%); the count depends on"),
("Lower normalization cutoffs biased spatial frequency tuning downward, as reported.","Lower normalization cutoffs biased spatial frequency tuning downward."),
("because of a single fast-firing cell","because of one fast-firing cell")]:
    assert a in x,a
    x=x.replace(a,b)
open(s,'w').write(x)
E
wc -w summaries/touryan-2005-01.md; cat docs/pilot-notes/touryan-2005-01.md summaries/touryan-2005-01.md; grep -ci 'rather\|—' summaries/touryan-2005-01.md docs/pilot-notes/touryan-2005-01.md
```

```
119 summaries/touryan-2005-01.md
# touryan-2005, Touryan et al. 2005

Thirteen claims reproduced, three partially, one not reproduced and twelve
blocked, ten for missing data and two, the simulations of suppressive subunits
in Figure 8, as `methods_underspecified`. Nine outcomes rest on an assumption,
most on the range of eigenvalues that sets the interval of the paper's second
significance criterion, and two of them, `fig2e-two-significant-eigenvectors`
and `methods-spatiotemporal-same-profile`, also depend on the random seed. Both
verification rounds agreed with 28 of the 29 outcomes and gave
`methods-spatiotemporal-same-profile` as partially reproduced where the record
has reproduced; the author kept it with the disagreement recorded, as the
criterion has no partial rule and is met at the claim's own seed (0.913 against
a limit of 0.9), though the four other seeds give 0.858 to 0.861. No outcome
changed in either revision and nothing was proposed after round 2, so there was
no third round. CRCNS gives pvc-2 no version, recorded as `unversioned` (DOI
10.6080/K0RN35SV). The paper, Touryan, Felsen and Dan, "Spatial Structure of
Complex Cell Receptive Fields Measured with Natural Images" (Neuron
45:781-791), applies a spike-triggered correlation analysis, modified for
natural images, to complex cells in area 17 of anesthetized cats, and reports
[... 95 more lines not kept]
```

**Agent**

I wrote both files and changed nothing else. The dataset's entry is in `targets/crcns.json`, not `targets/dandisets.json`, and its `catalystneuro` field is empty, so the notes have no conversion sentence.

# touryan-2005, Touryan et al. 2005

Thirteen claims reproduced, three partially, one not reproduced and twelve blocked, ten for missing data and two, the simulations of suppressive subunits in Figure 8, as `methods_underspecified`. Nine outcomes rest on an assumption, most on the range of eigenvalues that sets the interval of the paper's second significance criterion, and two of them, `fig2e-two-significant-eigenvectors` and `methods-spatiotemporal-same-profile`, also depend on the random seed. Both verification rounds agreed with 28 of the 29 outcomes and gave `methods-spatiotemporal-same-profile` as partially reproduced where the record has reproduced; the author kept it with the disagreement recorded, as the criterion has no partial rule and is met at the claim's own seed (0.913 against a limit of 0.9), though the four other seeds give 0.858 to 0.861. No outcome changed in either revision and nothing was proposed after round 2, so there was no third round. CRCNS gives pvc-2 no version, recorded as `unversioned` (DOI 10.6080/K0RN35SV). The paper, Touryan, Felsen and Dan, "Spatial Structure of Complex Cell Receptive Fields Measured with Natural Images" (Neuron 45:781-791), applies a spike-triggered correlation analysis, modified for natural images, to complex cells in area 17 of anesthetized cats, and reports that most cells have two significant eigenvectors, oriented Gabor-like subunits about 90 degrees apart in phase, that these predict the measured tuning and the responses to natural images, that natural images map the cells more effectively than contrast-matched random stimuli, and that no cell has a suppressive eigenvector. The claims were written from the version of record; the paper links to no code, and its supplement (Figures S1 and S2) was not supplied, so the two claims on it rest on the main text and an assumed model. The claims on the number and shape of the eigenvectors, the contrast response, the normalization cutoff and the prediction of responses could be tested; the comparison with measured grating tuning (three claims, Figure 4) and with random stimuli (seven, Figure 7) could not. Of 36 cells, 19 have a significant eigenvector, and 12 of these (0.632, against 0.72 in the paper) have two, three have one and four more than two, so both Figure 2E claims are partial. The range of 40 ranks, those Figure 2A shows, was chosen after a first run over all 143 ranks left 7 cells with a significant eigenvector, so the choice was not blind, and most later claims inherit the sample it gives; windows of 30 to 50 ranks give the same outcome, and at 60 ranks 6 of 8 cells (0.75) have two, within tolerance. The subunits are oriented in all 19 cells, though the leading eigenvectors of random spike trains meet that criterion in 98% of cases, and the Gabor fits explain a median 0.992 of the variance. The mean phase difference is 85.9 degrees (89.5 in the paper), a weak test as the sign of an eigenvector is arbitrary, and the mean exponent is 1.86 against 1.65 +/- 0.35. The eigenvectors predict responses better than the linear RF in 17 of 19 cells (p = 7.3e-05). Subregions widen and spatial frequency tuning shifts lower at a 20% cutoff in all 19 cells, while preferred orientation changes by a median of 3.23 degrees, under a limit of 3.6, with seven cells changing by more than 10. `fig8e-no-suppressive-eigenvectors` is not reproduced because of one cell of 40, 030702.A.a03, which fires at 87 spikes/s and may not be in the paper's sample; its eigenvector does not come back between halves of the images, but neither does the cell's first one at that cutoff, so whether the suppression is real is not settled. In the Figure 8 simulations two suppressive subunits are found at 15 spikes/s and none at 2, as claimed, in 7 of 24 settings, depending on sigma, which the paper does not give. `figs1-normalization-needed` is partial because at the 100% cutoff the two leading eigenvectors hold 0.78 to 0.89 of the weaker subunit, below 0.9, where the 35% cutoff would reproduce it. Round 1 found that the choice of 40 ranks was post hoc, that the Figure 2C measure barely discriminates, that the spatiotemporal match flips with the seed and that the `fig8bc-simulated-suppression-needs-spikes` criterion does not check that the subunits are recovered; in reply the author added other rank windows, controls from random spike trains on the real images and a significance test for the spatiotemporal analysis, and put the last point to a reader in `questions/touryan-2005.yaml`. Round 2 found sentences the outputs did not support, among them a count of simulation settings (8 and 16 for 9 and 15), and that the dependence of the phase result on the scale beyond the cutoff was not stated; these were corrected. The notebook took about 4.5 minutes at first, and three errors met during development, a zero-variance component kept by rounding, two log files with another separator and too many threads in the worker processes, were fixed.

None of the 48 cells shown natural images has grating responses: all 133 tuning files belong to the 61 cells of the 1D white noise part, and no cell is in both, so derived and measured tuning cannot be compared, nor simple cells told from complex ones (major). The random stimuli matched to the natural images in contrast, which the paper made for each of 14 cells, and the responses to them are not in the dataset, and its one white noise stimulus file, `EqualVarGWN_Movie_25hz.mat`, was shown in no deposited run (major). Nothing in the files gives the animal, whether a cell is simple or complex, or which cells the paper used: there are 25 cells in the paper against 48 here with natural images, and leaving out five shown stimuli whose contrast varies between images and three recorded after the paper was revised leaves 40 (major). Four runs of cells 040304.A.f01 and 040304.A.f05 name a stimulus, `Equalpower_Rep1.mv`, that is not deposited, so they cannot be analysed. In 11 runs the file name, the folder or the log's LogFile field disagree, among them three runs in folder 031022.A.a02 that are named 031021.A.a02. The logs hold direction and orientation settings that the documentation does not explain; one, CRFDirection, follows the preferred orientation derived from the natural image responses (mean difference 28 degrees in 19 cells, 46 when shuffled), but it is not measured tuning. Folders 040909.A.c06 and 040909.A.c07, and 030704.A.g01 and 030704.A.g02, may each hold one neuron, as their runs correlate at up to 0.193 and 0.107, but similar tuning could explain it, and each folder was counted as a cell (these four minor). Four questions are put to the paper's authors: over which eigenvalue ranks the interval of the second criterion was taken and how the components beyond the cutoff were scaled, what sign convention and phase origin the Gabor fits used, what the parameters of the model cells of Figures 8, S1 and S2 were, and which cells, how many frames and what comparison the spatiotemporal analysis used.

The author's points on the protocol: the claims file did not list the rank interval as an open detail, and step 1.6 was followed with the choice disclosed as not blind; no interval can be computed when nearly all 40 eigenvalues pass the first criterion, and all ranks were used then, without which the Figure 8E claim would have wrongly looked reproduced; the protocol does not say how to vary seeds for a claim that draws nothing itself but uses another claim's selection, and the selection's seed was varied; it does not say how many settings must agree when a simulated claim depends on a free parameter, and those claims were blocked; with arbitrary signs a mean phase difference near 90 degrees is almost guaranteed, and the criterion was applied as written with the test called weak; the claims file does not say how to combine pairs of repeats into one p-value, and the mean correlation over pairs was tested; `docs/archives/crcns.md` says `targets/crcns.json` holds one dataset where it holds many; and the required header table of tested and blocked claims shows the verifier which claims are blocked, and it was left in.

---

Most of the paper's findings on the subunits of complex cells held up in this data, but its comparisons with grating tuning and with random stimuli could not be tested, as the dataset lacks those recordings. The significant eigenvectors were oriented, Gabor-like and roughly in quadrature, and predicted responses to natural images better than the linear receptive field. Two eigenvectors was the most common number, but in a smaller share of cells than reported (63% against 72%); the count depends on a significance rule the paper does not fully describe. Lower normalization cutoffs biased spatial frequency tuning downward. The absence of suppressive eigenvectors did not reproduce, because of one fast-firing cell that may not be in the paper's sample.

## End of run

13 turns, 1 minutes, $1.12 at API prices, result: success.
