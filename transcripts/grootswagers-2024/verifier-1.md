# grootswagers-2024 · verifier-1 · run 52563898645

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | xargs ls -la; ls -d docs/* 2>/dev/null
```

```
Exit code 2
-rw-r--r-- 1 runner runner   46901 Dec 29 17:24 ./features_eeg.py
-rw-r--r-- 1 runner runner   59165 Dec 29 17:24 ./grootswagers-2024.yaml
-rw-r--r-- 1 runner runner   20540 Dec 29 17:43 ./paper/10.1371-journal.pcbi.1011760.supp-pcbi.1011760.s009.docx
-rw-r--r-- 1 runner runner 1941587 Dec 29 17:43 ./paper/10.1371-journal.pcbi.1011760.supp-pcbi.1011760.s010.docx
-rw-r--r-- 1 runner runner   67610 Dec 29 17:43 ./paper/10.1371-journal.pcbi.1011760.txt
-rw-r--r-- 1 runner runner 1151188 Dec 29 17:24 ./reproduce_decoding.ipynb
-rw-r--r-- 1 runner runner  209240 Dec 29 17:24 ./reproduce_similarity.ipynb
```

**Agent calls Bash**

```bash
cat grootswagers-2024.yaml | head -c 60000
```

```
<persisted-output>
Output too large (57.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/62d656b9-0143-413d-9cc5-24a45bbec12c/tool-results/b23ws28zm.txt

Preview (first 2KB):
# Claims for Grootswagers, Robinson, Shatek & Carlson (2024), PLoS Computational Biology, tested on
# OpenNeuro ds004357.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC10798643, JATS), main text, Methods,
# Table 1, all figure legends and the captions of S1 to S8 Figs. The two supplementary documents
# supplied (s009, s010) are the reviewers' comments and the authors' response, used only as background.
# The S1 to S8 image files were not supplied. Figures 2, 3, 4, 5, 6 and the supplementary searchlight
# (6.67 Hz) and 20 Hz interaction figures were viewed as the image files in the paper's repository.
#
# Code read: github.com/Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c. It holds
# the experiment script, the MATLAB scripts for preprocessing, decoding, statistics and figures, the
# raw text of the online triplet task (data_online_triplets/) and the paper's result files (results/).
# The result files were not opened. The default of the LDA classifier was read in CoSMoMVPA
# (mvpa/cosmo_classify_lda.m, master branch, 2026-12-29). The dataset's data were not looked at.
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 45000 paper/10.1371-journal.pcbi.1011760.txt
```

**Agent calls Bash**

```bash
cat features_eeg.py
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (45.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/62d656b9-0143-413d-9cc5-24a45bbec12c/tool-results/bwo2myxz7.txt

Preview (first 2KB):
"""Loading and measures for OpenNeuro ds004357 (Grootswagers et al. 2024, features EEG).

Everything is streamed from snapshot 1.0.1 of the dataset into memory. Where a parameter comes from:

- Filters, resampling, epochs: Methods, "EEG recording and preprocessing" (0.1 Hz high pass and 100 Hz low
  pass, EEGLAB default Hamming windowed sinc FIR, zero phase; epochs -100 to 600 ms; 250 Hz), in the order of
  run_preprocessing.m (github.com/Tijl/features-eeg at dfc05dc). The filter lengths are EEGLAB's defaults
  (pop_eegfiltnew: transition band 0.1 Hz for the high pass and 25 Hz for the low pass, order 3.3/(df/fs);
  pop_resample: Kaiser window, beta 5, cutoff 0.9 and transition 0.2 of the new Nyquist frequency). They are
  checked against the authors' own epochs in derivatives/cosmomvpa.
- LDA: CoSMoMVPA's cosmo_classify_lda, the classifier of run_decoding.m, with its default regularisation 0.01
  (the within-class covariance plus 0.01 times its mean variance on the diagonal).
- Folds: leave one sequence out (Methods, "Stimulus feature decoding"); two folds for the variant of the time
  generalisation (run_decoding_timegen.m) and for pairwise decoding (run_make_rdm.m).
- Bayes factors: ttestBF of the R package BayesFactor as called by stats_decoding.m, stats_timegen.m and
  stats_decoding_interactions.m: Cauchy prior of scale sqrt(2)/2 and the complement of a null interval.
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json,sys,re
for f in sys.argv[1:]:
    nb=json.load(open(f));print("#####",f,len(nb['cells']))
    for i,c in enumerate(nb['cells']):
        print(f"\n=== [{i}] {c['cell_type']} ec={c.get('execution_count')}");print(''.join(c['source']))
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('evalue','')
            print('--- OUT',list(o.get('data',{}).keys()));print(''.join(t))
E
python3 -I $TMPDIR/nb.py reproduce_decoding.ipynb > $TMPDIR/d.txt; python3 -I $TMPDIR/nb.py reproduce_similarity.ipynb > $TMPDIR/s.txt; wc $TMPDIR/*.txt; echo $TMPDIR
```

```
1667  16591 125957 /tmp/claude-1001/d.txt
   364   3012  28314 /tmp/claude-1001/s.txt
  2031  19603 154271 total
/tmp/claude-1001
```

**Agent calls Bash**

```bash
head -c 29000 grootswagers-2024.yaml | tail -c +2000
```

```
hat order, so
# spatial frequency and contrast fall from level 1 to level 4. Behaviour: 530 other participants, 500
# odd-one-out triplets each.
#
# Method shared by the EEG claims (each criterion names what it adds):
# - Preprocessing (Methods, EEG recording and preprocessing; run_preprocessing.m): 0.1 Hz high pass, then
#   100 Hz low pass, EEGLAB default Hamming windowed sinc FIR, zero phase; downsampled to 250 Hz (the code
#   does this before epoching); epochs from -100 to 600 ms; all events, target events included, no
#   interpolation or artefact rejection. Neither text nor code applies a baseline correction or a new
#   reference. Where a recording has fewer sequences than the event list, the code drops the first ones.
# - Decoding (Methods, Stimulus feature decoding; run_decoding.m): per participant, rate and time point,
#   regularised LDA on all channels, leave-one-sequence-out (40 folds), accuracy over test trials. The
#   Methods do not give the regularisation; the code uses the CoSMoMVPA default, 0.01.
# - Bayes factors (Methods, Statistical inference; stats_decoding.m): one-sample ttestBF of the BayesFactor
#   R package over the 16 participants against chance, Cauchy prior of medium width, alternative limited to
#   effect sizes above 0.5 (the Methods say "small effect sizes to infinity"; the code sets 0.5, by
#   nullInterval=c(-Inf,0.5) and the complementary Bayes factor).
# - Onset (Methods; Table 1): the first of the first three consecutive time points with BF > 10. The code
#   searches the whole epoch from -100 ms. Peak: the time of the highest group mean.
# - Confidence intervals: leave-two-participants-out, 120 subsets. The paper calls them 95%; the code takes
[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29000 grootswagers-2024.yaml
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/62d656b9-0143-413d-9cc5-24a45bbec12c/tool-results/bwhzj88bi.txt

Preview (first 2KB):
f. At 6.67 Hz. Figure
    4 marks every pair except levels 1 and 2. Reproduced when level 1 (contrast 0.9) has the highest
    mean and differs from levels 3 and 4 with BF > 10; partially reproduced when level 1 differs from
    level 4 with BF > 10 and is higher, but the rest does not hold.
- id: fig4-colour-not-by-contrast
  statement: Colour decoding does not vary with contrast.
  source: Results, Interactions and conjunctions of feature coding, paragraph 1; Figure 4, row 3, Contrast
    column; Discussion, Reliable coding of feature interactions, paragraph 1
  quote: contrast coding varied across colour, but colour decoding was not influenced by contrast, a
    result that indicates a difference in the modulatory role of each feature
  criterion: Windows and pairwise Bayes factors as in fig4-colour-contrast-by-sf. At 6.67 Hz. A claim
    of absence, judged on the paper's test. Reproduced when none of the six pairs of contrast levels
    has BF > 10; not reproduced when any has. The Bayes factors and differences are given either way,
    as BF below 10 is not by itself evidence for the null.
- id: fig4-no-orientation-interactions
  statement: Decoding of spatial frequency, colour and contrast does not vary consistently with orientation,
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "features_eeg.py"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s.txt"
}
```

```
1	##### reproduce_similarity.ipynb 17
2	
3	=== [0] markdown ec=None
4	# Reproducing Grootswagers et al. (2024) from ds004357: behaviour and neural dissimilarity
5	
6	**Paper.** Grootswagers T, Robinson AK, Shatek SM, Carlson TA (2024). Mapping the dynamics of visual feature
7	coding: Insights into perception and integration. *PLoS Computational Biology* 20(1): e1011760.
8	[doi:10.1371/journal.pcbi.1011760](https://doi.org/10.1371/journal.pcbi.1011760). The claims file was written
9	from the version of record and the paper's code, [Tijl/features-eeg](https://github.com/Tijl/features-eeg) at commit
10	`dfc05dc`.
11	
12	**Dataset.** [OpenNeuro ds004357](https://openneuro.org/datasets/ds004357/versions/1.0.1), snapshot 1.0.1,
13	doi:10.18112/openneuro.ds004357.v1.0.1, the most recent one; the paper names no version (see the header of
14	`reproduce_decoding.ipynb`, which also has the checks of the recordings).
15	
16	**Outside input.** The similarity judgements of the 530 online participants are not in the dataset. They are in the
17	paper's code repository, `data_online_triplets/`, read at commit `dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c`.
18	
19	| Claim | Data | Status |
20	|---|---|---|
[... 345 more lines not kept]
```

```
1	"""Loading and measures for OpenNeuro ds004357 (Grootswagers et al. 2024, features EEG).
2	
3	Everything is streamed from snapshot 1.0.1 of the dataset into memory. Where a parameter comes from:
4	
5	- Filters, resampling, epochs: Methods, "EEG recording and preprocessing" (0.1 Hz high pass and 100 Hz low
6	  pass, EEGLAB default Hamming windowed sinc FIR, zero phase; epochs -100 to 600 ms; 250 Hz), in the order of
7	  run_preprocessing.m (github.com/Tijl/features-eeg at dfc05dc). The filter lengths are EEGLAB's defaults
8	  (pop_eegfiltnew: transition band 0.1 Hz for the high pass and 25 Hz for the low pass, order 3.3/(df/fs);
9	  pop_resample: Kaiser window, beta 5, cutoff 0.9 and transition 0.2 of the new Nyquist frequency). They are
10	  checked against the authors' own epochs in derivatives/cosmomvpa.
11	- LDA: CoSMoMVPA's cosmo_classify_lda, the classifier of run_decoding.m, with its default regularisation 0.01
12	  (the within-class covariance plus 0.01 times its mean variance on the diagonal).
13	- Folds: leave one sequence out (Methods, "Stimulus feature decoding"); two folds for the variant of the time
14	  generalisation (run_decoding_timegen.m) and for pairwise decoding (run_make_rdm.m).
15	- Bayes factors: ttestBF of the R package BayesFactor as called by stats_decoding.m, stats_timegen.m and
16	  stats_decoding_interactions.m: Cauchy prior of scale sqrt(2)/2 and the complement of a null interval.
17	- Onset, peak and jackknife: Methods, "Statistical inference", and stats_decoding.m.
18	"""
19	import os
20	
[... 1045 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Materials and methods\|^## \|^# " paper/*.txt | head -40; tail -c +2000 paper/*0.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +57800 grootswagers-2024.yaml | head -c 100; grep -n "fig4-no-orientation" grootswagers-2024.yaml; awk '/id: fig4-no-orientation/{p=1}p' grootswagers-2024.yaml | head -c 28500
```

```
from the Methods' rule of centring on the feature's own peak; reason added.
  - s6-interactions-20hz515:- id: fig4-no-orientation-interactions
- id: fig4-no-orientation-interactions
  statement: Decoding of spatial frequency, colour and contrast does not vary consistently with orientation,
    and orientation decoding does not vary reliably with the levels of the other features.
  source: Results, Interactions and conjunctions of feature coding, paragraph 1; Figure 4, row 1 and
    Orientation column
  quote: Classification of each feature did not vary consistently as a function of orientation, and
    orientation coding did not vary reliably across the levels of the other features.
  criterion: Windows and pairwise Bayes factors as in fig4-colour-contrast-by-sf. At 6.67 Hz. The orientation
    window is centred on 120 ms as the Methods and code have it; 124 ms, the Table 1 peak, is a variant.
    A claim of absence, judged on the paper's test. Reproduced when none of the 36 pairs (six feature
    and level combinations, six pairs each) has BF > 10, as Figure 4 marks none; not reproduced when
    any has. The number and size of any differences are given.
- id: fig4-orientation-above-chance
  statement: Orientation decoding is low but above chance within every level of the other features.
  source: Results, Interactions and conjunctions of feature coding, paragraph 1; Figure 4, top row
  quote: classification appeared above chance for each subset, showing that orientation information
    was reliably present in the neural responses despite its low signal
  criterion: Windows and pairwise Bayes factors as in fig4-colour-contrast-by-sf. At 6.67 Hz, 12 subsets
[... 588 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '25,60p;177,245p' paper/*0.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '40,176p' paper/*0.txt | tr '\n' ' ' ; sed -n '251,345p' paper/*0.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d.txt",
 "limit": 620
}
```

```
1	##### reproduce_decoding.ipynb 79
2	
3	=== [0] markdown ec=None
4	# Reproducing Grootswagers et al. (2024) from ds004357: decoding
5	
6	**Paper.** Grootswagers T, Robinson AK, Shatek SM, Carlson TA (2024). Mapping the dynamics of visual feature
7	coding: Insights into perception and integration. *PLoS Computational Biology* 20(1): e1011760.
8	[doi:10.1371/journal.pcbi.1011760](https://doi.org/10.1371/journal.pcbi.1011760). The claims file was written
9	from the version of record (main text, Methods, Table 1, legends) and the paper's code,
10	[Tijl/features-eeg](https://github.com/Tijl/features-eeg) at commit `dfc05dc`.
11	
12	**Dataset.** [OpenNeuro ds004357](https://openneuro.org/datasets/ds004357/versions/1.0.1), snapshot 1.0.1,
13	doi:10.18112/openneuro.ds004357.v1.0.1. The paper names the dataset and no version. 1.0.1 is the most recent
14	snapshot; it differs from the only other one, 1.0.0, in three text files that now name the paper (shown below).
15	
16	**What it holds.** Raw EEG of all 16 participants, 127 channels at 1000 Hz, event tables, and the authors' epochs
17	(`derivatives/cosmomvpa`). Everything here is computed from the raw recordings. The deposited epochs serve to check
18	the preprocessing, and give the event rows of sub-02, whose event table is wrong (cell `finding-sub02-events`).
19	
20	**Method.** As the claims file gives it: 0.1 to 100 Hz, 250 Hz, epochs from -100 to 600 ms, regularised LDA on all
[... 600 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d.txt",
 "offset": 621,
 "limit": 460
}
```

```
621	
622	
623	=== [22] markdown ec=None
624	### Claim fig2a-orientation-weakest
625	
626	> Orientation coding is lower overall than that of the other features and has a later onset, while still being
627	> decodable in parallel with them.
628	
629	=== [23] code ec=13
630	for ref in G:
631	    for r in RATES:
632	        g = {f: G[ref][r, f] for f in FEATURES}
633	        lower = all(g["ori"]["mean"].max() < g[f]["mean"].max() for f in FEATURES[1:])
634	        later = all(g["ori"]["onset"] > g[f]["onset"] for f in FEATURES[1:])
635	        both = np.all([g[f]["bf"] > 10 for f in FEATURES], axis=0)
636	        k = [int(sum(D[ref][s][r]["main"][0].max() < D[ref][s][r]["main"][j].max() for s in SUBJECTS)) for j in (1, 2, 3)]
637	        print(f"{ref:9s} {r:8s} peak accuracy {[round(float(g[f]['mean'].max()), 4) for f in FEATURES]} lower: {lower} | onsets "
638	              f"{[int(g[f]['onset']) for f in FEATURES]} later: {later} | points with BF > 10 for all four: {both.sum()} "
639	              f"({TIMES[both].min()} to {TIMES[both].max()} ms) | participants with a lower orientation peak than SF, colour, contrast: {k}")
640	--- OUT []
[... 440 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d.txt",
 "offset": 1081
}
```

```
1081	                  f"{bool(start and e0 <= end_b <= e1)} | (c) {share:.2f} of the points from {t0} to {t1} ms: {bool(share > 0.5)}")
1082	--- OUT []
1083	recorded  6.67 Hz  spatial frequency  onset 68 | (a) end 496: True | (b) end 560: False | (c) 0.93 of the points from 70 to 500 ms: True
1084	recorded  6.67 Hz  contrast           onset 72 | (a) end 476: True | (b) end 536: True | (c) 0.93 of the points from 70 to 500 ms: True
1085	recorded  20 Hz    spatial frequency  onset 72 | (a) end 276: True | (b) end 276: True | (c) 0.88 of the points from 100 to 300 ms: True
1086	recorded  20 Hz    contrast           onset 80 | (a) end 240: False | (b) end 324: True | (c) 0.76 of the points from 100 to 300 ms: True
1087	deposited 6.67 Hz  spatial frequency  onset 68 | (a) end 532: True | (b) end 532: True | (c) 0.92 of the points from 70 to 500 ms: True
1088	deposited 6.67 Hz  contrast           onset 72 | (a) end 476: True | (b) end 536: True | (c) 0.93 of the points from 70 to 500 ms: True
1089	deposited 20 Hz    spatial frequency  onset 72 | (a) end 276: True | (b) end 296: True | (c) 0.90 of the points from 100 to 300 ms: True
1090	deposited 20 Hz    contrast           onset 80 | (a) end 232: False | (b) end 324: True | (c) 0.75 of the points from 100 to 300 ms: True
1091	
1092	
1093	=== [44] markdown ec=None
1094	## Interactions between features (Figure 4)
1095	
1096	Decoding of each feature within each level of another, averaged per participant over the five time points centred
1097	on the feature's peak.
1098	
1099	=== [45] code ec=25
1100	CENTRE = {"6.67 Hz": dict(zip(FEATURES, (120, 112, 112, 96))), "20 Hz": dict(zip(FEATURES, (120, 112, 112, 100)))}
[... 568 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '181,247p' paper/*0.txt; tail -c 1200 grootswagers-2024.yaml; python3 -c "import numba,scipy,h5py;print('ok')"; which Rscript octave; curl -sS -m 40 -X POST https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ snapshot(datasetId: \"ds004357\", tag: \"1.0.1\") { files(recursive: true) { filename size } } }"}' | head -c 3000; curl -sS -m 30 https://raw.githubusercontent.com/Tijl/features-eeg/dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c/ | head -3
```

Result: the fetched text is not kept.

**Agent**

The notebooks and claims file are read. Next I'll check the archive listing, then test the helper functions against naive implementations.

**Agent calls Bash**

```bash
f=$(ls -t /home/runner/.claude/projects/-home-runner-work--temp-work/62d656b9-0143-413d-9cc5-24a45bbec12c/tool-results/b1cp3iahb.txt); tail -c 5200 $f; echo; for p in numba scipy h5py fsspec pandas threadpoolctl sklearn requests; do python3 -c "import $p;print('$p',$p.__version__)" 2>&1 | tail -1; done
```

```
, we found that all four features contributed to behaviour to varying levels. Stimulus orientation, contrast, spatial frequency, and colour models each correlated with behavioural similarity ratings, indicating that behaviour was based on a complex weighting of the different features by which the stimuli varied. One interesting finding in the behaviour is that orientation seemed to be the poorest predictor of perceptual similarity, echoing poorer classification for orientation relative to the other features. Spatial frequency and colour accounted for the most variance in behaviour. The emergence of a multi-dimensional space using such a simple behavioural measure supports the validity of the triplet approach for higher level vision [ 68 ], and shows how powerful a simple approach can be.
 10 test is from
    the code, and that the absences seen at 6.67 Hz are shown without deciding.
  - fig6d-neural-behaviour-timing, the source now says that the text cites Fig 6C for panel D.
  - Not settled, fig2a-features-decodable, the text says all four onsets are below 90 ms and Table 1 gives
    92 and 96 ms for orientation; both readings are kept.
  - Not settled, fig2b-two-stages, the paper gives no rule for judging a stage from the map, and its code
    uses two folds where the Methods imply 40; readings and a variant are kept.
  - Not settled, fig3-individual-subjects, the legend's baseline (before the stimulus) and the code's (up
    to 50 ms, with FDR) differ, and "highly reliable" has no count; the counts are the registry's.
  - Not settled, disc-prolonged-decoding and disc-conjunction-shorter, the paper does not say how a duration
    was measured; readings are kept.
  - Not settled, the paper calls the jackknife intervals 95% while the code takes the 5th and 95th percentiles;
    they decide only fig2a-onset-overlap, which names the variant.
  - Not settled, the image files of S1 to S8 Figs were not supplied; the repository's versions were used
    where they exist.
T
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/Tijl/features-eeg/dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c; for f in run_decoding_timegen.m run_preprocessing.m run_decoding_conjunctions.m stats_decoding.m plot_decoding_individual.m run_make_rdm.m stats_decoding_interactions.m plot_RSA.m; do for d in "" scripts/ code/ matlab/; do c=$(curl -sS -m 30 -o m_$f -w '%{http_code}' $B/$d$f); [ "$c" = 200 ] && echo "$d$f ok" && break; done; echo "$f $c"; done; curl -sS -m 30 "https://api.github.com/repos/Tijl/features-eeg/git/trees/dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c?recursive=1" | grep '"path"' | head -80
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/Tijl/features-eeg/dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c/code; for f in fdr.m stats_timegen.m stats_decoding_conjunction.m run_decoding.m run_searchlight_decoding.m run_decoding_interactions.m bayesfactor_R_wrapper.m; do curl -sS -m 30 -o m_$f $B/$f; done; for f in m_run_preprocessing.m m_run_decoding.m m_run_decoding_timegen.m m_run_decoding_conjunctions.m m_run_make_rdm.m m_stats_decoding.m m_fdr.m m_stats_timegen.m; do echo "##### $f"; cat $f; done; (python3 -m venv v && v/bin/pip install -q numba scipy h5py fsspec pandas threadpoolctl scikit-learn requests aiohttp 2>&1 | tail -3)
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001; for f in m_plot_decoding_individual.m m_plot_RSA.m m_stats_decoding_interactions.m m_run_decoding_interactions.m m_stats_decoding_conjunction.m m_run_searchlight_decoding.m; do echo "##### $f"; cat $f; done
```

```
##### m_run_preprocessing.m
function run_preprocessing(partid)

    %% eeglab
    if ~ismac
        addpath('../CoSMoMVPA/mvpa')
        addpath('../eeglab')
    else
        addpath('~/CoSMoMVPA/mvpa')
        addpath('~/PHD/Matlabtoolboxes/eeglab')
    end
    eeglab
    pop_editoptions('option_savetwofiles', 0);
    
    %% get files
    
    contfn = sprintf('data/derivatives/eeglab/sub-%02i_task-rsvp_continuous.set',partid);
    if isfile(contfn)
        fprintf('Using %s\n',contfn)
    	EEG_cont = pop_loadset(contfn);
[... 746 more lines not kept]
```

```
##### m_plot_decoding_individual.m
%% plot_decoding_indi
addpath('~/Repository/CommonFunctions/Matplotlibcolors2/')

load('../results/stats_decoding.mat')

durations = {'soa150','soa50'};
targetlabels = {'ori','sf','color','contrast'};
tv = stats.timevect;
co = tab10;
f=figure(1);clf
f.Position(3:4) = [1000 700];
for s=1:16
    a=subplot(4,4,s);a.FontSize=12;hold on
    plot(tv,x*0+.25,'k-');
    h=[];
    for feat=1:4
        x = stats.soa150.(targetlabels{feat}).mu_all(s,:);
        h(feat) = plot(tv,x,'Color',co(feat,:),'LineWidth',2);

[... 859 more lines not kept]
```

**Agent**

The paper's code is reachable and matches the helper's description so far. I'll now run independent synthetic tests of each helper in parallel.

**Agent calls Bash**

```bash
D=/tmp/claude-1001; W=$PWD; nproc
cat > $D/common.py <<E
import sys,warnings; warnings.filterwarnings("ignore"); sys.path.insert(0,"$W")
import numpy as np, features_eeg as fe
rng=np.random.default_rng(0)
def lda(Xt,y,Xe,K,lam=0.01):
    C=Xt.shape[1]; M=np.array([Xt[y==k].mean(0) for k in range(K)])
    R=Xt-M[y]; S=R.T@R/len(Xt); S=S+np.eye(C)*lam*np.trace(S)/C
    W=np.linalg.solve(S,M.T).T; o=.5*(W*M).sum(1); return (Xe@W.T-o).argmax(1),W,o
L=np.array([[a,b,c,d] for a in range(4) for b in range(4) for c in range(4) for d in range(4)])
def data(T,S,C,seed=0,amp=.25,bad=False):
    r=np.random.default_rng(seed); X=r.normal(size=(T,S,256,C))@(np.eye(C)+.3*r.normal(size=(C,C)))
    for k in range(4): X+=amp*r.normal(size=(T,1,4,C))[:,:,L[:,k]]
    X+=amp*r.normal(size=(T,1,256,C))+5
    if bad: X[:,2]*=60
    return X.astype(np.float32)
E
cat > $D/t1.py <<'E'
from common import *
X=data(3,6,12); near=np.array([[np.r_[c,[(c+j)%12 for j in range(1,5)]] for c in range(12)]])
for nm,fold in (("loso",np.arange(6)),("two",np.arange(6)%2)):
    F=fold.max()+1; w=np.zeros((4,F,3,4,13),np.float32)
    acc,sl=fe.decode(X,np.arange(256)[None],L.T[None].copy(),4,fold,w,near,0,3); g=fe.generalise(X,fold,L.T.copy(),w)
    A=np.zeros((4,3,3)); SL=np.zeros((4,3,12))
    for q in range(4):
        y=np.tile(L[:,q],(6,1))
        for f in range(F):
            tr,te=fold!=f,fold==f
            for t in range(3):
                Xt=X[t,tr].reshape(-1,12).astype(float)
                for u in range(3): A[q,t,u]+=(lda(Xt,y[tr].ravel(),X[u,te].reshape(-1,12).astype(float),4)[0]==y[te].ravel()).sum()/1536
                for c in range(12): SL[q,t,c]+=(lda(Xt[:,near[0,c]],y[tr].ravel(),X[t,te].reshape(-1,12)[:,near[0,c]].astype(float),4)[0]==y[te].ravel()).sum()/1536
    print(nm,"max |diff| main",abs(acc[0]-A[:,[0,1,2],[0,1,2]]).max(),"timegen",abs(g-A).max(),"searchlight",abs(sl[0]-SL).max(),"acc",A.min(),A.max())
k,st,lb=fe.interaction_design(L); a,_=fe.decode(X,st,lb,4,np.arange(6),fe._none,near[:0],0,0); m=0
for i,(by,lev,oth) in enumerate(k):
    for q,f in enumerate(oth):
        s=np.where(L[:,by]==lev)[0]; h=0
        for v in range(6):
            tr=np.arange(6)!=v; h+=(lda(X[0,tr][:,s].reshape(-1,12).astype(float),np.tile(L[s,f],5),X[0,v][s].astype(float),4)[0]==L[s,f]).sum()/384
        m=max(m,abs(h-a[i,q,0]))
print("interactions max diff",m)
E
cat > $D/t2.py <<'E'
from common import *
cells,combos=fe.conjunction_design(L)
for bad in (False,True):
    X=data(1,6,12,seed=3,bad=bad); acc,d=fe.decode_conjunctions(X,cells,combos); m=0;n=0
    import itertools; two=list(itertools.combinations(range(4),2))
    for p,(f,g) in enumerate(fe.PAIRS):
        for q,((a,b),(c,e)) in enumerate([(x,y) for x in two for y in two]):
            is_=lambda i,j:(L[:,f]==i)&(L[:,g]==j)
            y=np.full(256,-1); y[is_(a,c)|is_(b,e)]=0; y[is_(b,c)|is_(a,e)]=1; s=np.where(y>=0)[0]; h=0
            for v in range(6):
                tr=np.arange(6)!=v; h+=(lda(X[0,tr][:,s].reshape(-1,12).astype(float),np.tile(y[s],5),X[0,v][s].astype(float),2)[0]==y[s]).sum()/384
            m=max(m,abs(h-acc[p,q,0])); n+=abs(h-acc[p,q,0])>1e-9
    print("conjunctions artefact" if bad else "conjunctions","max diff",m,"contrasts differing",n,"of 216; direct",d, "acc",acc.min(),acc.max())
E
cat > $D/t3.py <<'E'
from common import *
X=data(1,9,20,seed=5,amp=.5); half=(np.arange(20,29)%2).astype(np.int64); out=fe.pairwise(X,half); r=np.random.default_rng(1); m=0
for _ in range(1500):
    i,j=sorted(r.choice(256,2,replace=False))[::-1]; h=0
    for d in (0,1):
        tr,te=half==d,half!=d
        Xt=np.r_[X[0,tr,i],X[0,tr,j]].astype(float); y=np.r_[np.zeros(tr.sum(),int),np.ones(tr.sum(),int)]; Xe=np.r_[X[0,te,i],X[0,te,j]].astype(float); ye=np.r_[np.zeros(te.sum(),int),np.ones(te.sum(),int)]
        h+=(lda(Xt,y,Xe,2)[0]==ye).mean()/2
    m=max(m,abs(h-out[0,i*(i-1)//2+j]))
print("pairwise max diff over 1500 pairs",m,"mean acc",out.mean())
i,j=np.tril_indices(256,-1); print("pair order matches lower_triangle",np.array_equal(i*(i-1)//2+j,np.arange(32640)))
E
cat > $D/t4.py <<'E'
from common import *
from scipy.stats import nct,t as T,cauchy
from scipy.integrate import quad
def bf(tv,n,lo,hi):
    s=2**.5/2; f=lambda d:nct.pdf(tv,n-1,d*n**.5)*cauchy.pdf(d,scale=s)
    a=quad(f,hi,hi+3,limit=200)[0]+quad(f,hi+3,30,limit=200)[0]; mass=cauchy.sf(hi,scale=s)
    if np.isfinite(lo): a+=quad(f,lo-3,lo,limit=200)[0]+quad(f,-30,lo-3,limit=200)[0]; mass+=cauchy.cdf(lo,scale=s)
    return a/mass/T.pdf(tv,n-1)
for n,iv in ((16,fe.ABOVE),(14,fe.ABOVE),(16,fe.TWO_SIDED)):
    ts,lb=fe._bf_table(n,iv); print(n,iv,[(tv,round(float(np.exp(np.interp(tv,ts,lb))),5),round(bf(tv,n,*iv),5)) for tv in (-3,0,1,2,3,3.5,4,6,9)])
print("onset",fe.onset_index([0,11,11,0,11,11,11,0]),fe.last_run_end([0,11,11,11,0,11,11]),"none",fe.onset_index([0]*5))
k,o=fe.preprocessing_kernel(); fr=np.array([0,.02,.05,.1,1,50,90,100,112.5,125]); n=np.arange(len(k))-len(k)//2
print("kernel gain",dict(zip(fr.tolist(),[round(float((k*np.cos(2*np.pi*f*n/1000)).sum()),4) for f in fr])),o)
x=np.zeros((1,60000),np.float32); x[0,30000]=1; y=fe.preprocess(x); print("impulse peak at 250 Hz sample",y[0].argmax(),"expected 7500")
E
cd $D; for i in 1 2 3 4; do (timeout 280 v/bin/python t$i.py > o$i 2>&1; echo "exit $?" >> o$i) & done; wait; cat o1 o2 o3 o4
```

**Agent calls Bash**

```bash
curl -sS -m 40 -X POST https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ dataset(id: \"ds004357\") { snapshots { tag } } snapshot(datasetId: \"ds004357\", tag: \"1.0.1\") { files(recursive: true) { filename size } } }"}' | python3 -c "
import json,sys;d=json.load(sys.stdin)['data'];print(d['dataset']);f=d['snapshot']['files'];print(len(f),sum(x['size'] for x in f)/1e9);print([x['filename'] for x in f if not x['filename'].startswith('sub-')])"
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json,base64,os
for f in ("reproduce_decoding.ipynb","reproduce_similarity.ipynb"):
    for i,c in enumerate(json.load(open(f))["cells"]):
        for o in c.get("outputs",[]):
            p=o.get("data",{}).get("image/png")
            if p: open(f"/tmp/claude-1001/{f[10:13]}_{i}.png","wb").write(base64.b64decode(p)); print(f,i)
E
curl -sS -m 60 -o /tmp/claude-1001/fig4.png https://raw.githubusercontent.com/Tijl/features-eeg/dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c/figures/Figure4_decoding_interaction_peaksoa150.png; ls -la /tmp/claude-1001/*.png
```

```
4
loso max |diff| main 1.1102230246251565e-16 timegen 1.1102230246251565e-16 searchlight 0.0006510416666667407 acc 0.16080729166666669 0.5625
two max |diff| main 1.1102230246251565e-16 timegen 1.1102230246251565e-16 searchlight 5.551115123125783e-17 acc 0.15950520833333334 0.5572916666666666
interactions max diff 1.1102230246251565e-16
exit 0
conjunctions max diff 1.1102230246251565e-16 contrasts differing 0 of 216; direct [0] acc 0.453125 0.6119791666666666
conjunctions artefact max diff 0.01041666666666663 contrasts differing 23 of 216; direct [0] acc 0.4322916666666667 0.578125
exit 0
pairwise max diff over 1500 pairs 2.384185793236071e-08 mean acc 0.89952046
pair order matches lower_triangle True
exit 0
16 (-inf, 0.5) [(-3, 8e-05, np.float64(8e-05)), (0, 0.01245, np.float64(0.01245)), (1, 0.145, np.float64(0.145)), (2, 1.59445, np.float64(1.59445)), (3, 14.02498, np.float64(14.02503)), (3.5, 38.2746, np.float64(38.27473)), (4, 99.81877, np.float64(99.81906)), (6, 3260.61806, np.float64(3260.62438)), (9, 255075.19326, np.float64(255075.47093))]
14 (-inf, 0.5) [(-3, 0.00018, np.float64(0.00018)), (0, 0.01772, np.float64(0.01772)), (1, 0.18404, np.float64(0.18404)), (2, 1.77845, np.float64(1.77846)), (3, 13.51104, np.float64(13.51108)), (3.5, 34.12617, np.float64(34.12628)), (4, 82.18007, np.float64(82.1803)), (6, 1911.86266, np.float64(1911.86615)), (9, 89647.32175, np.float64(89647.41304))]
16 (-0.5, 0.5) [(-3, 7.01253, np.float64(7.01255)), (0, 0.01245, np.float64(0.01245)), (1, 0.0732, np.float64(0.0732)), (2, 0.79736, np.float64(0.79736)), (3, 7.01253, np.float64(7.01255)), (3.5, 19.13733, np.float64(19.13739)), (4, 49.9094, np.float64(49.90955)), (6, 1630.30904, np.float64(1630.3122)), (9, 127537.59663, np.float64(127537.73547))]
onset 4 3 none -1
kernel gain {0.0: 0.0, 0.02: 0.0746, 0.05: 0.497, 0.1: 0.9963, 1.0: 0.9999, 50.0: 0.9978, 90.0: 0.9997, 100.0: 0.9944, 112.5: 0.2496, 125.0: 0.0} (33000, 132, 130)
impulse peak at 250 Hz sample 7500 expected 7500
ex
[... 1 more lines not kept]
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
D=/tmp/claude-1001; cd $D
cat > u1.py <<'E'
from common import *
import sys; kind=sys.argv[1]; import itertools
C,S=127,40; r=np.random.default_rng(7)
A=np.eye(C)+.3*r.normal(size=(C,C))/C**.5+r.normal(size=(C,1))*.8; X=r.normal(size=(1,S,256,C))@A.T*20
for k in range(4): X+=1.2*r.normal(size=(1,1,4,C))[:,:,L[:,k]]
X+=1.0*r.normal(size=(1,1,256,C))
if kind=="seq": X[0,5]+=r.normal(size=(256,1))*r.normal(size=(1,C))*8000
if kind=="chan": X[0,:,:,3]+=np.cumsum(r.normal(size=S*256)).reshape(S,256)*150; print("chan SD",X[0,:,:,3].std())
X=X.astype(np.float32); near=np.zeros((0,C,5),np.int64)
acc,_=fe.decode(X,np.arange(256)[None],L.T[None].copy(),4,np.arange(S),fe._none,near,0,0)
ref=[]
for q in range(4):
    h=0
    for v in range(S):
        tr=np.arange(S)!=v; h+=(lda(X[0,tr].reshape(-1,C).astype(float),np.tile(L[:,q],S-1),X[0,v].astype(float),4)[0]==L[:,q]).sum()
    ref.append(h/(S*256))
print(kind,"main helper",acc[0,:,0].round(5),"exact",np.round(ref,5))
cells,combos=fe.conjunction_design(L); acc,d=fe.decode_conjunctions(X,cells,combos); two=list(itertools.combinations(range(4),2)); dif=[]
for p in (2,5):
    f,g=fe.PAIRS[p]
    for q,((a,b),(c,e)) in list(enumerate([(x,y) for x in two for y in two]))[::3]:
        is_=lambda i,j:(L[:,f]==i)&(L[:,g]==j)
        y=np.full(256,-1); y[is_(a,c)|is_(b,e)]=0; y[is_(b,c)|is_(a,e)]=1; s=np.where(y>=0)[0]; h=0
        for v in range(S):
            tr=np.arange(S)!=v; h+=(lda(X[0,tr][:,s].reshape(-1,C).astype(float),np.tile(y[s],S-1),X[0,v][s].astype(float),2)[0]==y[s]).sum()/(64*S)
        dif.append(acc[p,q,0]-h)
dif=np.array(dif); print(kind,"conjunction helper-exact: mean",dif.mean(),"max abs",abs(dif).max(),"n differ",(dif!=0).sum(),"of",len(dif),"direct",d,"acc",acc.mean())
E
for k in clean seq chan; do (OPENBLAS_NUM_THREADS=1 timeout 200 v/bin/python u1.py $k > p$k 2>&1; echo "exit $?" >>p$k)& done
(v/bin/pip install -q pillow 2>/dev/null; v/bin/python -c "
from PIL import Image
im=Image.open('fig4.png').convert('RGB');print(im.size);im.thumbnail((1500,1500));im.save('fig4s.png')")&
wait; cat pclean pseq pchan
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dec_61.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dec_37.png"
}
```

```
(5993, 5145)
clean main helper [0.46738 0.43828 0.44141 0.43184] exact [0.46738 0.43828 0.44141 0.43184]
clean conjunction helper-exact: mean 1.6276041666651864e-05 max abs 0.0003906249999999223 n differ 14 of 24 direct [0] acc 0.5092050057870371
exit 0
seq main helper [0.41768 0.35225 0.36504 0.39014] exact [0.41768 0.35225 0.36504 0.39014]
seq conjunction helper-exact: mean -0.00013020833333335138 max abs 0.00390625 n differ 15 of 24 direct [0] acc 0.5039840133101853
exit 0
chan SD 3926.6889620979478
chan main helper [0.4458  0.42646 0.4293  0.42334] exact [0.4458  0.42646 0.4293  0.42324]
chan conjunction helper-exact: mean 6.938893903907228e-18 max abs 1.6653345369377348e-16 n differ 12 of 24 direct [0] acc 0.5087818287037037
exit 0
Shell cwd was reset to
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig4s.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -c '^- id:' grootswagers-2024.yaml; python3 -I - <<'E'
import re
t=open('grootswagers-2024.yaml').read(); ids=re.findall(r'^- id: (\S+)',t,re.M); a=open('/tmp/claude-1001/d.txt').read()+open('/tmp/claude-1001/s.txt').read()
print(len(ids),[i for i in ids if '### Claim '+i not in a])
E
cd /tmp/claude-1001; curl -sS -m 20 https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/mvpa/cosmo_classify_lda.m | grep -v '^%' | sed -n '1,200p' | grep -n "regulari\|class_cov\|offset\|ntrain\|trace" ; curl -sS -m 20 https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/mvpa/cosmo_chunkize.m | tail -60
curl -sS -m 20 https://raw.githubusercontent.com/Tijl/features-eeg/dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c/code/plot_decoding.m | grep -n -i "searchlight\|180\|timegen\|soa\|durations" | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > /tmp/claude-1001/q.py <<'E'
import re,glob,sys
norm=lambda s:re.sub(r'[^a-z0-9<>×.]','',s.lower())
P=norm(open(glob.glob('paper/*0.txt')[0]).read()); t=open('grootswagers-2024.yaml').read()
for b in re.split(r'^- id: ',t,flags=re.M)[1:]:
    m=re.search(r'^  quote: (.*?)(?=^  \w+:)',b,re.M|re.S)
    if m:
        for part in m.group(1).split('...'):
            q=norm(re.sub(r'\s+',' ',part))
            if q not in P: print("NOT VERBATIM",b.split()[0],part[:160])
E
python3 -I /tmp/claude-1001/q.py; echo quotes done
cat > /tmp/claude-1001/n.py <<'E'
import numpy as np
T=np.arange(-25,150)*4; r=np.random.default_rng(0)
def shows(m):
    run=m[:-2]&m[1:-1]&m[2:]; h=np.zeros(len(m),bool)
    for i in np.where(run)[0]: h[i:i+3]=True
    return (h&(T>=90)&(T<=130)).any()
for a in (0,.5,.8,.9):
    n=0
    for _ in range(4000):
        e=r.normal(size=275); x=np.zeros(275)
        for i in range(1,275): x[i]=a*x[i-1]+e[i]
        x=x[100:]; b=x[T<0]; n+=shows(np.array([(b<v).mean()>=.95 for v in x]))
    print("noise autocorrelation",a,"false 'shows feature' rate",n/4000)
E
/tmp/claude-1001/v/bin/python /tmp/claude-1001/n.py
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verifier report, round 1: doi:10.1371/journal.pcbi.1011760 on ds004357 v1.0.1**

The claims file holds 33 claims, and both notebooks together test all 33. My outcome is "reproduced" for every one. Several hold under only one of the readings their criterion allows, and one changes with the reference used. "Recorded" is the notebook's main analysis. "Deposited" is its variant with sub-07 to sub-16 average-referenced.

## A. Outcomes

Cells are in `reproduce_decoding.ipynb` unless marked S (`reproduce_similarity.ipynb`).

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-features-decodable | reproduced | All eight onsets exist (68 to 96 ms). Reading (b) holds. Reading (a), all below 90 ms, fails because orientation is 92 and 96 ms (cell 15). |
| table1-feature-onsets | reproduced | 8 of 8 are within tolerance. Only SF at 6.67 Hz is not exact: 68 against 72 ms, with BF 10.3 at 68 ms (cell 17). |
| table1-feature-peaks | reproduced | 8 of 8 are within tolerance. Contrast at 20 Hz is 96 against 100 ms (cell 19). |
| fig2a-peak-order | reproduced | The order holds at both rates and in 120 of 120 subsets (cell 21). |
| fig2a-orientation-weakest | reproduced | Orientation has the lowest peak and the latest onset at both rates. All four features have BF > 10 together at 49 and 20 points (cell 23). |
| fig2a-onset-overlap | reproduced | The three intervals share 72 ms, or 68 to 72 ms with central 95% intervals (cell 25). |
| fig2a-20hz-later-onset | reproduced | Colour and contrast are both 8 ms later at 20 Hz. Colour is later in only 87 of 120 subsets (cell 27). |
| fig2a-peaks-same-across-rates | reproduced | Differences are -4, 0, 0 and 0 ms (cell 29). |
| fig2a-higher-accuracy-667 | reproduced | 6.67 Hz is higher for all four features under both readings (cell 31). |
| fig2a-central-occipital | reproduced | The best channel is in the wider set (b) in 16 of 16 cases. It is in the strict set (a) in 15 of 16; the exception is 20 Hz orientation, second peak, at O9 (cell 33). |
| fig2a-double-peak | reproduced | 4 of 4 features show the pattern at both rates (cell 35). |
| fig2b-two-stages | reproduced | Reading (b) holds for 4 of 4. Reading (a), the block-mean BF, holds only for SF and contrast, which alone would be partial (cell 38). |
| fig3-individual-subjects | reproduced | Reading (b) holds: 16 of 16 for SF, colour and contrast, and 15 of 16 for orientation. Reading (a) fails on sub-08 (cell 41). |
| disc-prolonged-decoding | reproduced | Only reading (c) holds in all four cases, with shares of 0.93, 0.93, 0.88 and 0.76. Reading (a) fails for 20 Hz contrast (end 240 ms) and (b) for 6.67 Hz SF (end 560 ms) (cell 43). |
| fig4-colour-contrast-by-sf | reproduced | Both features fall with SF, and every pair marked in Figure 4 has BF > 10 (cell 47). |
| fig4-sf-contrast-by-colour | reproduced | Levels 3 and 4 exceed 1 and 2, and all needed pairs have BF > 10 (cell 49). |
| fig4-sf-by-contrast | reproduced | Level 1 is highest. BF is 16.3 against level 3 and 3.2e4 against level 4 (cell 51). |
| fig4-colour-not-by-contrast | reproduced | No pair has BF > 10, and the largest BF is 0.177 (cell 53). |
| fig4-no-orientation-interactions | reproduced | 0 of 36 pairs have BF > 10 as recorded. The deposited variant has 1 of 36 (cell 55; see B1). |
| fig4-orientation-above-chance | reproduced | Reading (a): 12 of 12 means are above 0.25. Reading (b) holds for only 9 of 12 (cell 57). |
| s6-interactions-20hz | reproduced | All five directions hold with BF(1-4) > 10, with the contrast window at 100 or 96 ms (cell 59; see B2). |
| fig5b-conjunctions-reliable | reproduced | All four have onsets, at 80 to 104 ms (cell 63). |
| fig5b-orientation-conjunctions-absent | reproduced | Neither has three consecutive points. Orientation x colour has two single points, 168 and 244 ms (cell 65). |
| table1-conjunction-onsets | reproduced | 9 of 9 onsets match exactly, and the three empty cells are empty (cell 67). |
| table1-conjunction-peaks | reproduced | The 8 deciding peaks, and all 12, match exactly (cell 69). |
| fig5b-onset-progression | reproduced | Onsets are 80, 84, 88 and 104 ms, in strict order in 117 of 120 subsets (cell 71). |
| fig5b-conjunction-onset-later | reproduced | Differences are 16, 12, 8 and 12 ms (cell 73). |
| fig5b-sf-colour-peak-later | reproduced | The difference is +8 ms, in 120 of 120 subsets (cell 75). |
| disc-conjunction-shorter | reproduced | 4 of 4 are shorter under both readings, and the features are maintained in 4 of 4 (cell 77). |
| methods-models-orthogonal | reproduced | r = -0.00757 (p = .171) and -0.00727 (p = .189) (S cell 5). |
| fig6b-behaviour-feature-models | reproduced | r = .567, .497, .118 and .054, all p < .001 (S cell 7). |
| fig6d-neural-behaviour-timing | reproduced | Onsets of 80 and 84 ms and peaks of 108 and 112 ms are exact (S cell 13). |
| fig6d-neural-behaviour-sustained | reproduced | Reading (a) holds: 268 ms at 6.67 Hz. Reading (b) fails, as 20 Hz lasts 104 ms (S cell 15). |

**Chance levels.** The notebook uses 0.25, 0.5 and 0, as the paper does.

**Blocked claims.** None. The archive API confirms 100 files (74.7 GB), with raw EEG and epochs for all 16 participants. The triplet data are not in the archive; they are in the paper's repository, as the claims file says.

## B. Problems

1. **[affects a conclusion]** Cell 55, `average_reference`. `fig4-no-orientation-interactions` depends on the reference.
   - With the deposited reference, SF decoding at orientation levels 2 and 4 differs with BF 12.6, which the criterion would call not reproduced.
   - The recorded reference is the better main analysis. `run_preprocessing.m` has no re-referencing step.
   - By my count, recorded data match 39 of 41 Table 1 times exactly, against 35 of 41 for deposited.
   - The conclusion should state this sensitivity.

2. **[affects a conclusion]** Cell 59, `s6-interactions-20hz`. The absences reported at 6.67 Hz do not all hold at 20 Hz.
   - Colour by contrast has BF 53.8, 2470 and 18.1 for pairs 1-4, 2-4 and 3-4.
   - SF by orientation has BF 120 and 14.9 for pairs 1-3 and 3-4.
   - Orientation by contrast has BF 19.7 for pair 1-4.
   - The claims file excludes these from the decision, but "same trend in results" could be read to include them. "Reproduced" covers only the five named interactions.

3. **[affects a conclusion]** Cell 38, `fig2b-two-stages`. The result rests on the lenient reading (b), which needs only one point with BF > 10 among 100 to 121.
   - For orientation, train 1 and test 2, the block BF is 0.45 and 9 of 16 participants are below chance.
   - For colour, the same block has BF 8.2.
   - Below-chance transfer in both directions is firmly supported only for SF and contrast.

4. **[does not affect a conclusion]** Cell 43. `disc-prolonged-decoding` is met only by the registry's own threshold of more than half the points. The stated end times are not recovered for every case.

5. **[does not affect a conclusion]** Cell 41, `shows`. No false-positive rate is given for the Figure 3 rule. In my simulation, pure noise passes 1% to 29% of the time, depending on autocorrelation. That is far below 15 of 16. The "similar temporal dynamics" part is not judged, and the lowest orientation correlation is 0.03.

6. **[does not affect a conclusion]** Cells 3 and 5, `load_events`. The sub-02 event rows come from the authors' derivative, because its `events.tsv` is wrong. This is well supported: the rates of all 60 sequences match the markers, and decoding is near chance with the `events.tsv` labels.

7. **[does not affect a conclusion]** Cell 33. The code's neighbour count of 4 was not run as a variant. The claims file rules for 5 channels, so this follows the criterion.

8. **[does not affect a conclusion]** `analyse_decoding`. The two-fold split alternates sequences, while the paper's code uses `cosmo_chunkize`. The notebook does not check that the two are the same. This is a variant only.

9. **[does not affect a conclusion]** `_loso_weights`. The approximate solver is not checked in the notebook. Against an exact LDA at realistic size, the mean difference was at most 0.00013. The largest for one contrast was 0.004, with a simulated extreme artefact.

10. **[does not affect a conclusion]** Cell 13. SF at 6.67 Hz has three points with BF > 10 before stimulus onset. They are counted but not located or discussed. They are not three in a row, since the onset search starts at -100 ms and returns 68 ms.

**Checks that passed**
- **Decoding:** main decoding, time generalisation, interactions and pairwise decoding equal independent exact LDAs on clean synthetic data. Searchlight differs by at most one trial.
- **Bayes factors:** they match direct numerical integration for both null intervals and for n = 14 and 16.
- **Filters:** the kernel has the expected cutoffs and no time shift.
- **Regularisation:** it matches the CoSMoMVPA source.
- **Leakage:** I found none; folds are whole sequences.

**Claims file:** I found no misreading of the paper. Every quote is verbatim, and the pairs it says Figure 4 marks agree with the repository's image. Some Table 1 tolerances are very wide (80 ms for the SF x contrast peak, 212 ms for the non-deciding orientation x contrast peak). The exact matches make this harmless.

## C. What I could not check

- **Real-data runs:** I did not download the data or re-run the notebooks, so per-participant values rest on the printed outputs. Saved arrays of participant by time accuracy would let me recompute every Bayes factor, onset and interval.
- **Epoch agreement beyond one point:** the match to the authors' epochs is shown only for Oz at 100 ms. The lowest correlation across all channels and times, per participant, would settle it.
- **Conjunction solver on real recordings:** an exact-LDA comparison for sub-06 and sub-09 at a few time points would show it directly.
- **Searchlight neighbours:** I could not compare them with the FieldTrip layout the paper's code uses. A printed neighbour list from that layout would allow it.
- **Pre-stimulus SF points:** their times and Bayes factors are not printed.
- **S1 to S8 Figs:** the image files were not supplied, and I did not open the repository's versions.

## End of run

31 turns, 5 minutes, $2.27 at API prices, result: success.
