# scala-2021 · claims · run 48871181983

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md | sed -n '/## Reader/,/^## [A-Z]/p'; ls paper claims claims/scala-2021; wc -c paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-020-2907-3.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; python3 -c "
s=open('10.1038-s41586-020-2907-3.txt').read()
print(s[55600:90000])"
```

```
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfdacfcc-9fc7-447f-850e-e04f9981b370/tool-results/br70xv7bo.txt

Preview (first 2KB):
1)-transformed and correlations were computed across the same genes that were used for t-type assignments (see above). Extraction of electrophysiological features Twenty-nine electrophysiological properties of the neurons were automatically extracted based on the raw membrane voltage traces (Extended Data Fig. 4 ) using Python scripts from the Allen Software Development Kit (SDK) ( https://github.com/AllenInstitute/AllenSDK ) with some modifications to account for our experimental paradigm ( https://github.com/berenslab/EphysExtraction ). For each hyperpolarizing current injection, the resting membrane potential was computed as the mean membrane voltage during 100 ms before stimulation onset and the input resistance as the difference between the steady state voltage and the resting membrane potential, divided by the injected current value (we took the average voltage of the last 100 ms before stimulus offset as steady state). The median of these values over all hyperpolarizing traces was taken as the final resting membrane potential and input resistance, respectively. To estimate the rheobase (the minimum current needed to elicit any spikes), we used robust regression (random sample consensus algorithm, as implemented in sklearn.linear_model.RANSACRegressor) of the spiking frequency onto the injected current using the five lowest depolarizing currents with non-zero spike count (if there were fewer than five, we used those available). The point at which the regression line crossed the x -axis gave the rheobase estimate (Extended Data Fig. 4 ). We restricted it to be between the highest injected current that elicited no spikes and the lowest injected current that elicited at least one spike. If the regression line crossed the x -axis outs
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfdacfcc-9fc7-447f-850e-e04f9981b370/tool-results/br70xv7bo.txt"
}
```

```
1	1)-transformed and correlations were computed across the same genes that were used for t-type assignments (see above). Extraction of electrophysiological features Twenty-nine electrophysiological properties of the neurons were automatically extracted based on the raw membrane voltage traces (Extended Data Fig. 4 ) using Python scripts from the Allen Software Development Kit (SDK) ( https://github.com/AllenInstitute/AllenSDK ) with some modifications to account for our experimental paradigm ( https://github.com/berenslab/EphysExtraction ). For each hyperpolarizing current injection, the resting membrane potential was computed as the mean membrane voltage during 100 ms before stimulation onset and the input resistance as the difference between the steady state voltage and the resting membrane potential, divided by the injected current value (we took the average voltage of the last 100 ms before stimulus offset as steady state). The median of these values over all hyperpolarizing traces was taken as the final resting membrane potential and input resistance, respectively. To estimate the rheobase (the minimum current needed to elicit any spikes), we used robust regression (random sample consensus algorithm, as implemented in sklearn.linear_model.RANSACRegressor) of the spiking frequency onto the injected current using the five lowest depolarizing currents with non-zero spike count (if there were fewer than five, we used those available). The point at which the regression line crossed the x -axis gave the rheobase estimate (Extended Data Fig. 4 ). We restricted it to be between the highest injected current that elicited no spikes and the lowest injected current that elicited at least one spike. If the regression line crossed the x -axis outside this interval, the first current step that elicited at least one spike was used. The action potential (AP) threshold, AP amplitude, AP width, afterhyperpolarization (AHP), afterdepolarization (ADP), the first AP latency, and the
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
s=open('10.1038-s41586-020-2907-3.txt').read()
print(s[90000:])"
```

```
<persisted-output>
Output too large (33.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfdacfcc-9fc7-447f-850e-e04f9981b370/tool-results/bm7c5b8eo.txt

Preview (first 2KB):
nscriptomic and electrophysiological distances within individual families. a , b , Pooled within-family analysis. The same analysis as in Fig. 4c but showing within-family as well as between-family pairs of t-types. Using a cutoff of at least 10 neurons per t-type (a) and a cutoff of at least 5 neurons per t-type (b). c – n , Transcriptomic and electrophysiological distances within individual families. Only t-types with ≥ 5 neurons are used for this analysis (used t-types are listed in the second column). Transcriptomically well-isolated Sst Chodl and Pvalb Vipr2_2 were excluded. Three electrophysiological features with the highest correlation to the transcriptomic distance are shown on the right, for each family. Extended Data Fig. 8 Phenotypic variability of individual t-types. The extended version of Fig. 5 . a , Confusion matrices for classifying cells from each t-type into seven transcriptomic families, using electrophysiological, morphological, and combined features. Only t-types with at least 10 cells are shown. For morphological and combined features we only took cells from one cortical layer. Values in each column sum to 1. Arrows mark t-types that are classified into wrong families more often than 25% of the time. We used kNN-based classifier with k = 10. b , Normalized total variance of features in each t-type. Higher values correspond to t-types with more variable phenotypes. Horizontal grey band shows the min/max normalized variances of k -means clusters. c , Three exemplary traces of cells from the Vip Mybpc1_2 type (all with confidence ≥ 95%) and t-SNE overlay coloured by the rebound. Inset: the same t-SNE embedding as in Fig. 1 . Main plot: zoom-in. d , Three exemplary traces of cells from the Sst Pvalb Calb2 (confidence
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfdacfcc-9fc7-447f-850e-e04f9981b370/tool-results/bm7c5b8eo.txt"
}
```

```
1	nscriptomic and electrophysiological distances within individual families. a , b , Pooled within-family analysis. The same analysis as in Fig. 4c but showing within-family as well as between-family pairs of t-types. Using a cutoff of at least 10 neurons per t-type (a) and a cutoff of at least 5 neurons per t-type (b). c – n , Transcriptomic and electrophysiological distances within individual families. Only t-types with ≥ 5 neurons are used for this analysis (used t-types are listed in the second column). Transcriptomically well-isolated Sst Chodl and Pvalb Vipr2_2 were excluded. Three electrophysiological features with the highest correlation to the transcriptomic distance are shown on the right, for each family. Extended Data Fig. 8 Phenotypic variability of individual t-types. The extended version of Fig. 5 . a , Confusion matrices for classifying cells from each t-type into seven transcriptomic families, using electrophysiological, morphological, and combined features. Only t-types with at least 10 cells are shown. For morphological and combined features we only took cells from one cortical layer. Values in each column sum to 1. Arrows mark t-types that are classified into wrong families more often than 25% of the time. We used kNN-based classifier with k = 10. b , Normalized total variance of features in each t-type. Higher values correspond to t-types with more variable phenotypes. Horizontal grey band shows the min/max normalized variances of k -means clusters. c , Three exemplary traces of cells from the Vip Mybpc1_2 type (all with confidence ≥ 95%) and t-SNE overlay coloured by the rebound. Inset: the same t-SNE embedding as in Fig. 1 . Main plot: zoom-in. d , Three exemplary traces of cells from the Sst Pvalb Calb2 (confidence ≥ 95%) and t-SNE overlay coloured by the maximum firing rate. e , Exemplary morphologies of L5 cells from the Pvalb Reln type and t-SNE overlay coloured by the axonal width/height log-ratio as in Fig. 4e . f , Exemplary morphologie
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cd ..; cat claims/scala-2021/000008.yaml claims/scala-2021/000035.yaml; cat papers/datasets/scala-2021.yaml; ls paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfdacfcc-9fc7-447f-850e-e04f9981b370/tool-results/bivddvw74.txt"
}
```

```
1	# Claims for Scala, Kobak et al. (2021), "Phenotypic variation of transcriptomic cell types in
2	# mouse motor cortex", Nature 598:144-150, on dandiset 000008.
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-20,
4	# protocol pilot-10 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access (CC BY), as served by Europe PMC (PMC8113357):
7	# main text, Methods, figure legends and Extended Data figure legends. Not in the text: the
8	# Extended Data Tables 1 and 2 (descriptions of the t-types), the Supplementary Files 1 to 3
9	# (galleries of morphologies and traces, dot plots of all features, the list of morphometric
10	# statistics) and the figures themselves. No PDF was supplied. No claim below rests on numbers
11	# that are only in those items; the Extended Data figures are read from their legends only.
12	#
13	# Code read: https://github.com/berenslab/mini-atlas at commit
14	# 3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9. It holds the analysis notebooks (feature extraction
15	# from the NWB files in preprocess-ephys-files.ipynb with ephys_extractor.py and
16	# ephys_features.py; t-type assignment; reduced-rank regression with sparseRRR.py; the
17	# t-SNEs, kNN family classifiers, normalized variances and Leiden entropies in
18	# phenotype-tsne.ipynb; the distance correlations of Fig. 4 and Extended Data Fig. 7 in
19	# families.ipynb; Extended Data Fig. 6 in physiological-temperature.ipynb) and the paper's
20	# preprocessed data: per-cell metadata (m1_patchseq_meta_data.csv, 1,329 cells, with t-type,
[... 855 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfdacfcc-9fc7-447f-850e-e04f9981b370/tool-results/bivddvw74.txt",
 "offset": 876,
 "limit": 420
}
```

```
876	    exon and intron counts over gene lengths summed, CPM, log2(x + 1), standardized. Rank 5,
877	    alpha 1, relaxed solutions; 10-fold cross-validation with the code's folds (one permutation
878	    with seed 42, contiguous folds); R2 and the correlations averaged over folds. For lambda, the
879	    Methods give 0.5 for the 25-gene fit, the code's cross-validation cell uses 0.45; both are
880	    run and the number of genes selected is reported. The Methods log-transform four features,
881	    the code's RRR notebook three (latency not); the Methods' choice is the main reading and
882	    the code's a variant. Reproduced when, under the main reading at either lambda, all four
883	    values are within tolerance; partially reproduced when R2 is and a correlation is not, or
884	    when only the variant matches.
885	  depends_on:
886	  - link-metadata-table
887	- id: ed5-rrr-ion-channels
888	  statement: A reduced-rank regression restricted to ion channel genes does not perform much
889	    worse than the full model, with cross-validated R2 0.33 and correlations 0.86, 0.71 and 0.56.
890	  source: Results, Distinct phenotypes of major families, paragraph 2; Extended Data Figure 5e, f
891	  quote: A reduced-rank regression model restricted to using only ion channel genes (Extended Data
892	    Fig. 5 ) did not perform much worse than the full model (cross-validated R 2 = 0.33 and
893	    correlations 0.86, 0.71, and 0.56, respectively, with regularization set to select 25 genes).
894	  data: with_inputs
895	  expected:
[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
head -80 claims/fouke-2025.yaml; grep -n "^[a-z_]*:" claims/fouke-2025.yaml; grep -rln "^  datasets:" claims/*.yaml | head -3
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p claims/carrier-2026.yaml | grep -v "^#" | head -30; grep -n "datasets:" -A3 claims/carrier-2026.yaml | head -12; ls tools; sed -n 1,60p tools/claims_check.py
```

```
118:  datasets:
119-  - zenodo-17624449
120-  - zenodo-17794764
121-- id: fig1d-cb-125-frequency-unchanged
--
144:  datasets:
145-  - zenodo-17624449
146-  - zenodo-17794764
147-- id: fig1e-cb-salinity-crash-fractions
--
176:  datasets:
177-  - zenodo-17624449
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,30p claims/carrier-2026.yaml; python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
# Claims for Carrier, Romano, Scaria, Palmer, O'Leary, Marder & Powell (2026), "The combined
# effects of temperature and salinity on the stomatogastric nervous system of two species of
# decapod crustacea", J Neurophysiol 135: 797-814, doi:10.1152/jn.00294.2025, tested on
# Zenodo:17624449 (Part I, folder zenodo-17624449) and Zenodo:17794764 (Part II, folder
# zenodo-17794764).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-25,
# protocol as stated in docs/protocol.md (version pilot-19, Reader).
#
# Text read. The version of record (J Neurophysiol PDF, CC-BY 4.0), full text in
# paper/10.1152-jn.00294.2025.txt: main text, Methods, figure legends 1 to 9, Table 1, Data
# availability. The paper has no supplement and cites none. The PDF could not be rendered in this
# run, so the bar heights of Figures 1E, 4E and 9 (percentages) were not read; only the numbers
# the text states are used.
#
# Code read. None. The paper links no code repository; Data availability says "All data and
# custom analysis scripts" are in the two Zenodo records. The archives' file lists show no
# separate script files, so any scripts sit inside the data archives, which a reader does not
# open. Burst detection, frequency and phase were computed with "custom Spike2 (CED) or MATLAB
# (MathWorks) scripts" (Methods, Data Analysis and Statistics); regressions and two-sample tests
# in GraphPad Prism; mixed-effects models of frequency in R (lme4, lmerTest); in vivo spectrograms
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 120 git clone -q https://github.com/berenslab/mini-atlas.git && cd mini-atlas && git log -1 --format=%H && ls
```

```
3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9
README.md
code
cover.png
data
figures
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/mini-atlas; ls code data | head -80; python3 - <<'E'
import json
nb=json.load(open('code/physiological-temperature.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        print('---',i); print(''.join(c['source'])[:2500])
E
```

```
code:
allen-data-preprocess.ipynb
ephys_extractor.py
ephys_features.py
extract-morphometric-features.ipynb
families.ipynb
flagship-figure.ipynb
patch-seq-data-load.ipynb
phenotype-tsne.ipynb
physiological-temperature.ipynb
plot-ephys-features.ipynb
plot-them-all.ipynb
preprocess-ephys-files.ipynb
preprocess-morph-SWC-files.ipynb
reduced-rank-regression.ipynb
rnaseqTools.py
sparseRRR.py
ttype-assignment.ipynb
ttype-coverage.ipynb

[... 575 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/mini-atlas; python3 - <<'E'
import json
nb=json.load(open('code/families.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        s=''.join(c['source'])
        if 'Chodl' in s or 'pearsonr' in s: print('---',i); print(s[:1800])
E
head -3 data/m1_patchseq_phys_temp_meta_data.csv | cut -c1-600
```

```
--- 7
from scipy.spatial.distance import pdist

selection = (ttypes['type']!='') & (m1.exclude=='') & ~np.isnan(np.sum(ephysTransformed,axis=1)) & \
            (ttypes['type'] != 'Sst Chodl') & \
            (ttypes['type'] != 'Pvalb Vipr2_2')

meanTypePhenotype = np.zeros((clusterN, ephysTransformed.shape[1])) * np.nan

for c in range(clusterN):
    ind = selection & (ttypes['type'] == clusterNames[c])
    if np.sum(ind) >= 10:
        meanTypePhenotype[c,:] = np.mean(ephysTransformed[ind,:], axis=0)

m1data = pickle.load(open('../data/processed/reduced-allen-data/10X_cells_v2_AIBS.pickle', 'rb'))
meanTypeRNA = np.zeros((clusterN, m1data['neurons']['counts'].shape[1])) * np.nan

for c in range(clusterN):
    ind = m1data['neurons']['clusters'] == c
    if np.sum(ind) >= 10:
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/mini-atlas; python3 - <<'E'
import json
nb=json.load(open('code/physiological-temperature.ipynb'))
s=''.join(nb['cells'][23]['source']); print(s[2400:])
for i in range(24,len(nb['cells'])):
    c=nb['cells'][i]; print('---',i,c['cell_type']); print(''.join(c['source'])[:1200])
for i in (13,22):
  for o in nb['cells'][i].get('outputs',[]): print(i,''.join(o.get('text',''))[:1500])
E
```

```
m1_34.ephys[subset,:][:,m1.ephysNames=='AP threshold (mV)'], s = 4, color='b')
plt.xlabel('Input resistance (MOhm)')
plt.ylabel('AP threshold (mV)')
plt.legend(['IT (34°C)', 'ET (34°C)'], loc='lower right', bbox_to_anchor=[1.4,0])

plt.axes([.6,.1,.2,.35])
subset   = (ttypes34['family']=='IT') & (layers34=='5') 
plt.scatter(m1_34.ephys[subset,:][:,m1.ephysNames=='Input resistance (MOhm)'],
            m1_34.ephys[subset,:][:,m1.ephysNames=='AP width (ms)'], s = 4, color='r')

subset   = (ttypes34['family']=='ET') & (layers34=='5')
plt.scatter(m1_34.ephys[subset,:][:,m1.ephysNames=='Input resistance (MOhm)'],
            m1_34.ephys[subset,:][:,m1.ephysNames=='AP width (ms)'], s = 4, color='b')
plt.xlabel('Input resistance (MOhm)')
plt.ylabel('AP width (ms)')
plt.legend(['IT (34°C)', 'ET (34°C)'], bbox_to_anchor=[1.4,1])

sns.despine()

fig.text(.13, .45, 'f', fontsize=8, fontweight='bold', va='top')
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
s=open('claims/scala-2021/000008.yaml').read()
body=s[s.index('claims:\n'):s.index('checks:\n')]
# drop ed6-physiological-temperature
a=body.index('- id: ed6-physiological-temperature'); b=body.index('# --- Transcriptomic coverage')
body=body[:a]+body[b:]
open('/tmp/claude/body8.yaml','w').write(body) if False else None
import os
open(os.environ['TMPDIR']+'/body8.yaml','w').write(body)
print(len(body.splitlines()))
E
grep -n "^- id:" $TMPDIR/body8.yaml
```

```
878
3:- id: cohort-cells-mice
23:- id: cohort-ages
55:- id: cohort-genotypes
101:- id: stimulus-protocol
121:- id: soma-depth-count
141:- id: ed4-example-cell
247:- id: ephys-feature-count
266:- id: fig2-family-features
286:- id: fig3d-families-ephys
315:- id: ed6-it-et-room-features
335:- id: fig1a-ttype-coverage
362:- id: fig1b-depth-layers
378:- id: l45-it1-boundary
396:- id: fig4c-distance-correlation
429:- id: ed7-within-families
452:- id: fig4d-it-depth
474:- id: fig4a-vip-tau
498:- id: fig4b-sst-rebound
521:- id: fig4e-pvalb-axon-shape
[... 15 more lines not kept]
```

**Agent**

Text is complete (main, Methods, figure and Extended Data legends); code repo is at the same commit the earlier reader used. Now assembling the merged file.

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
T=os.environ['TMPDIR']
body=open(T+'/body8.yaml').read()
elsewhere={'fig4e-pvalb-axon-shape','rnaseq-depth','ttype-qc-counts','ed2-smartseq-similarity','morph-reconstructions'}
blocks=re.split(r'(?m)^(?=- id: |# --- )',body)
out=[]
for b in blocks:
    m=re.match(r'- id: (\S+)',b)
    if m and m.group(1) not in elsewhere:
        b=b.rstrip('\n')+'\n  datasets:\n  - "000008"\n'
    out.append(b)
open(T+'/body8b.yaml','w').write(''.join(out))
E
tail -5 $TMPDIR/body8b.yaml
```

```
Reproduced when every file matches a published row and at least 99% of cells agree on all 28 features
    other than the rheobase, which the code fits with RANSAC on random subsets without a seed; the rheobase
    agreement is reported. Partially reproduced when at least 90% agree; not reproduced otherwise.
  datasets:
  - "000008"
```

**Agent calls Bash**

```bash
cat > $TMPDIR/head.yaml <<'E'
# Claims for Scala, Kobak et al. (2021), "Phenotypic variation of transcriptomic cell types in
# mouse motor cortex", Nature 598:144-150, doi:10.1038/s41586-020-2907-3, tested on DANDI:000008
# (main data set, room temperature; folder 000008) and DANDI:000035 (follow-up recordings at
# physiological temperature; folder 000035).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-11,
# protocol as stated in docs/protocol.md (Reader). Merges the two per-dataset files read before
# (claims/scala-2021/000008.yaml and 000035.yaml), re-read against the full text and the code.
#
# Text read: the version of record, open access (CC BY), as served by Europe PMC (PMC8113357),
# in paper/10.1038-s41586-020-2907-3.txt: main text, Methods, figure legends and Extended Data
# figure legends. Not in the text: the Extended Data Tables 1 and 2 (descriptions of the
# t-types), the Supplementary Files 1 to 3 (galleries of morphologies and traces, dot plots of
# all features, the list of morphometric statistics) and the figures themselves. No PDF was
# supplied. These items are descriptive galleries and lists; no claim below rests on numbers
# that are only in them, and the Extended Data figures are read from their legends only.
#
# Code read: https://github.com/berenslab/mini-atlas at commit
# 3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9 (the commit the earlier reader used). It holds the
# analysis notebooks (feature extraction from the NWB files in preprocess-ephys-files.ipynb with
# ephys_extractor.py and ephys_features.py; t-type assignment; reduced-rank regression with
# sparseRRR.py; the t-SNEs, kNN family classifiers, normalized variances and Leiden entropies in
# phenotype-tsne.ipynb; the distance correlations of Fig. 4 and Extended Data Fig. 7 in
# families.ipynb; Extended Data Fig. 6 in physiological-temperature.ipynb) and the paper's
# preprocessed data: per-cell metadata (m1_patchseq_meta_data.csv, 1,329 cells, with t-type,
# family, soma depth, cortical thickness, Cre line, mouse, exclusion reasons), the 29
# electrophysiological features of 1,328 cells (m1_patchseq_ephys_features.csv), exon and intron
# counts, morphometric features and z-profiles, and the same tables for the 34 degree cohort
# (m1_patchseq_phys_temp_*). Choices the code fixes where the Methods are silent are cited in the
# criteria as "the code". The notebooks carry printed outputs; those of
# physiological-temperature.ipynb (cells 13 and 22: family counts of the 34 degree cohort, 175
# layer 5 cells, 184 cells with features, and the Mann-Whitney rankings of features) were seen
# while reading the code, before the criteria were written.
#
# The data the paper used. Main data set: 1,329 neurons from 266 adult mice (median age 75
# days) of ten genotypes (wild type and nine Cre/Ai9 lines), patched in acute coronal slices of
# primary motor cortex at room temperature (25 degrees C). Each neuron got 600 ms current steps
# from -200 pA in 20 pA increments up to 1,380 pA (Methods). Measured variables: the membrane
# voltage traces, from which 29 features are extracted (17 used in all statistics); per cell,
# the soma depth and cortical thickness (normalized soma depth, and a layer from Nissl boundaries
# 0.07, 0.29 and 0.73; the targeted layer for the 45 cells without depth); the transcriptome
# (exon and intron counts), from which each cell gets a t-type and a family; and for 646 cells a
# morphological reconstruction. Families are Lamp5, Sncg, Vip, Sst, Pvalb (inhibitory) and IT,
# ET, NP, CT (excitatory; the code puts the L6b t-types in CT). Follow-up at physiological
# temperature: 185 neurons from 8 mice (7 Sst-Cre/Ai9, 1 Pvalb-Cre/Ai9), recorded at 34 degrees
# C with kynurenic acid and picrotoxin, mostly layer 5 Sst and excitatory neurons, same
# stimulation, no morphology; 177 got a t-type (Methods, Experiments at physiological
# temperature).
#
# What is where. Data availability: electrophysiological recordings in DANDI 000008 (main data
# set) and 000035 (physiological temperature) in NWB format; sequencing data at NeMO
# (http://data.nemoarchive.org/biccn/grant/zeng/tolias; the code's README gives NeMO accession
# dat-kq04hua and GEO GSE163764); reconstructions at the Brain Image Library
# (https://download.brainimagelibrary.org/3a/88/3a88a7687ab66069/); all preprocessed data and
# metadata in the mini-atlas repository. Transcriptomic distances and t-SNE positions use the
# reference single-cell 10x v2 data set of Yao et al. 2021 (doi:10.1038/s41586-021-03500-8),
# which the code reads as a reduced pickle (10X_cells_v2_AIBS.pickle, Zenodo record 5118962, or
# rebuilt with allen-data-preprocess.ipynb). Claims that need the per-cell t-type or family are
# marked `dataset`, as the t-type is part of the paper's record of each recorded cell; whether
# the files carry it, or it must come from the paper's metadata table through a link claim, is
# for the author to find. Claims that need gene counts, the reference data or morphology are
# marked `with_inputs` or `elsewhere`.
#
# Ids. The ids of 000008.yaml are kept. Findings that 000035.yaml listed under other ids take the
# 000008 id: fig1-ttype-coverage is fig1a-ttype-coverage, fig2-rrr-prediction is fig2-rrr,
# fig3d-families-separate is fig3d-families-ephys, fig3d-morphology-combined is
# fig3d-morph-combined. The 000008 placeholder ed6-physiological-temperature is replaced by the
# 000035 claims on the 34 degree data (ed6-it-et-overlap, ed6-sst-transcriptomic-distance and
# the others with ids starting ed6-). New: sst-pvalb-calb2-intermediate, lamp5-lhx6-deep,
# chandelier-pvalb-vipr2, fig3b-morph-depth.
#
# Statistics. The text reports no test or interval whose result is a finding (Extended Data Fig.
# 6i prints a p-value inside the figure only), so no claim has `statistics`.
#
# Common method, from the Methods and the code, used by several criteria. "The 17 features":
# the 29 extracted features less afterdepolarization, burstiness, rebound number of APs, sag
# area, sag time, wildness, AP Fano factor, ISI Fano factor, latency at +20 pA, AP amplitude
# average adaptation index, ISI average adaptation index and spike frequency adaptation; AP CV,
# ISI CV, ISI adaptation index and latency log-transformed (Methods; the code's RRR notebook
# log-transforms only the first three, named as a variant in fig2-rrr). "The ephys
# representation": the 17 features standardized over all cells with all 17 defined (1,320
# cells, excluded and unassigned cells included, as the code does), turned into all 17
# principal components, all scaled by the standard deviation of PC1 (Methods, t-SNE
# visualization; code phenotype-tsne.ipynb). "Excluded cells": the 5 cells with a t-type that
# the Methods exclude (4 with excitatory RNA but inhibitory phenotype, 1 outside MOp; Methods,
# t-type assignment). The code's metadata table lists 7 cells with an exclusion reason; 2 of the
# 6 RNA/phenotype mismatches there already failed transcriptomic quality control and have no
# t-type, so both sources give the same 5. "Layer": from normalized soma depth with the
# boundaries above, the targeted layer where depth is missing (Methods, Cortical thickness
# normalization; code). For the 34 degree cells the code computes the layer the same way from
# the soma depth and cortical thickness of m1_patchseq_phys_temp_meta_data.csv
# (physiological-temperature.ipynb, cell 5), and their family is their t-type's.
schema_version: 2
paper: doi:10.1038/s41586-020-2907-3
E
echo ok
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/new.yaml <<'E'
# --- Further findings of the main data set (added in the merged reading) --------------------
- id: sst-pvalb-calb2-intermediate
  statement: The Sst Pvalb Calb2 type, transcriptomically between the Sst and Pvalb subclasses,
    is also between them in its morpho-electric phenotype.
  source: Results, Patch-seq of mouse primary motor cortex, paragraph 4
  quote: Another finding was that the Sst Pvalb Calb2 type, which is transcriptomically in between
    the Sst and Pvalb subclasses, was also in between these subclasses in terms of its
    morpho-electric phenotype
  criterion: The electrophysiological part only; the paper gives no measure here, and the
    nearest one it uses is the kNN family classifier of Fig. 5a (Methods, kNN classification;
    code get_type_confusion in phenotype-tsne.ipynb), run as in fig5a-ttypes-between-families.
    Two readings of "in between", both run, (a) of the Sst Pvalb Calb2 cells, at least 25% (the
    Fig. 5a legend's threshold for a wrong family) are classified as Pvalb and at least 25% as
    Sst; (b) in the ephys representation, the Euclidean distance from the t-type's mean to the
    Sst family mean and to the Pvalb family mean (the t-type's own cells left out of the Sst
    mean) are each smaller than the distance between the Sst and Pvalb family means. The
    thresholds of both readings are the reader's, not the paper's. Reproduced when both hold;
    when they differ, the outcome rests on the reading the author adopts. The morphological
    part is not tested here (morphology is not in the dandisets).
  depends_on:
  - link-metadata-table
  datasets:
  - "000008"
- id: lamp5-lhx6-deep
  statement: The Lamp5 Lhx6 type consists of deep (layer 5 and 6) neurogliaform cells.
  source: Results, Patch-seq of mouse primary motor cortex, paragraph 4
  quote: One interesting case was the transcriptomically isolated Lamp5 Lhx6 type, which consists of
    deep L5/L6 neurogliaform cells (NGCs).
  criterion: The depth part only; the neurogliaform morphology is not in the dandisets and is
    not tested. Layer of each Lamp5 Lhx6 cell (excluded cells left out) as in the opening
    comment, from the Nissl boundaries of the Fig. 1b legend. The paper gives no share;
    reproduced when the median normalized soma depth is beyond the L2/3 to L5 boundary (0.29)
    and at least 80% of the cells are in L5 or L6, a standard share for "consists of", named
    as the reader's; partially reproduced when only the median holds.
  depends_on:
  - link-metadata-table
  datasets:
  - "000008"
- id: chandelier-pvalb-vipr2
  statement: Chandelier cells from both superficial and deep layers belong to the
    transcriptomically isolated Pvalb Vipr2 types.
  source: Results, Patch-seq of mouse primary motor cortex, paragraph 4
  quote: Furthermore, we confirmed that chandelier cells from both superficial and deep layers
    belonged to transcriptomically isolated Pvalb Vipr2 types.
  data: elsewhere
  where: Brain Image Library, https://download.brainimagelibrary.org/3a/88/3a88a7687ab66069/
    (SWC reconstructions)
  criterion: Recorded for coverage. Chandelier identity is read from the axonal morphology,
    which the paper shows only in Extended Data Fig. 3 and Supplementary File 1; the dandisets
    hold no morphology, and the paper gives no measure. Not tested here.
- id: fig3b-morph-depth
  statement: In the t-SNE of morphological features, excitatory and inhibitory cells separate,
    and within each class cells segregate by soma depth, excitatory cells forming mostly a
    one-dimensional manifold; inhibitory families are less separable than with
    electrophysiology.
  source: Results, Distinct phenotypes of major families, paragraph 4; Figure 3b
  quote: Within each class, cells were strongly segregated by the soma depth, with excitatory cells
    forming mostly a one-dimensional manifold.
  data: elsewhere
  where: mini-atlas data/m1_patchseq_morph_features.csv and m1_patchseq_morph_zprofiles.csv at
    commit 3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9; SWC reconstructions at the Brain Image
    Library
  criterion: Recorded for coverage; the embedding is built from morphology only, which the
    dandisets do not hold. The family separability part is tested in fig3d-morph-combined.
# --- The physiological-temperature cohort (dandiset 000035) --------------------------------
- id: ed6-cohort
  statement: At physiological temperature, 185 neurons were sequenced from 8 adult mice (7
    Sst-Cre/Ai9 and 1 Pvalb-Cre/Ai9); 177 got a t-type (110 Sst, 43 IT, 12 ET, 10 Pvalb, 2 NP);
    175 were in layer 5; electrophysiological features were extracted for 184.
  source: Methods, Experiments at physiological temperature, paragraph 2
  quote: We sequenced in total 185 neurons, obtained from 8 adult mice (7 Sst -Cre/Ai9 and 1 Pvalb
    -Cre/Ai9), of which 177 neurons passed the transcriptomic quality control and got a t-type
    assignment ... One hundred and ten cells mapped to the Sst subclass, 43 to IT, 12 to ET, 10 to
    Pvalb , and 2 to NP. 175 cells were assigned to L5 in the post hoc analysis ... extracted
    electrophysiological features of 184 cells.
  expected:
  - quantity: neurons
    value: 185
    tolerance: 0
  - quantity: mice
    value: 8
    tolerance: 0
  - quantity: Sst-Cre mice
    value: 7
    tolerance: 0
  - quantity: Pvalb-Cre mice
    value: 1
    tolerance: 0
  - quantity: neurons with a t-type
    value: 177
    tolerance: 0
  - quantity: Sst neurons
    value: 110
    tolerance: 0
  - quantity: IT neurons
    value: 43
    tolerance: 0
  - quantity: ET neurons
    value: 12
    tolerance: 0
  - quantity: Pvalb neurons
    value: 10
    tolerance: 0
  - quantity: NP neurons
    value: 2
    tolerance: 0
  - quantity: layer 5 neurons
    value: 175
    tolerance: 0
  - quantity: neurons with electrophysiological features
    value: 184
    tolerance: 18.4
  criterion: The counts of neurons, mice and labels are exact records, so their tolerance is
    zero. Families are read from the t-type names, as the paper names them (L5 PT types are
    ET). Layer 5 is a normalized soma depth between 0.29 and 0.73, as the code computes it
    (physiological-temperature.ipynb, cell 5). The number with features depends on the
    extraction, so it takes the default 10%; two readings of "extracted features", (a) as the
    code counts it (cell 13), a cell whose extraction returned a feature row, and (b) a cell
    with all 17 features defined. Reproduced when every count is within its tolerance under
    one reading of the last; partially reproduced when the neuron, mouse and family counts
    match and others do not.
  depends_on:
  - link-cells
  datasets:
  - "000035"
- id: ed6-stimulus-protocol
  statement: Cells at physiological temperature were stimulated with the same paradigm as the
    main data set, 600 ms current pulses from -200 pA upwards in 20 pA steps up to 1,380 pA,
    sometimes stopped earlier.
  source: Methods, Patch-seq recording procedures, paragraph 4, and Experiments at physiological
    temperature, paragraph 1
  quote: Each neuron was injected with 600-ms-long current pulses starting from −200 pA and up to
    1,380 pA with 20-pA increment steps (in some cases stimulation was stopped before reaching 1,380
    pA) ... Intrinsic electrophysiological recordings were obtained using the same stimulation
    paradigm as described above.
  criterion: For every file, the stimulus of each sweep is read from the file. A cell conforms
    when every step lasts 600 ms (to within 1 ms), the first step is -200 pA, consecutive
    sweeps differ by 20 pA (the 0 pA sweep included), and the largest step is at most 1,380
    pA. The 1 ms margin and the 90% share are standard choices for recording jitter, not the
    paper's. Reproduced when all cells conform; partially reproduced when at least 90% do; not
    reproduced otherwise.
  datasets:
  - "000035"
- id: ed6-it-et-overlap
  statement: Follow-up experiments at 34 degrees C confirmed the electrophysiological overlap
    between IT and ET neurons seen at room temperature.
  source: Results, Distinct phenotypes of major families, paragraph 3; Extended Data Figure 6a-g
  quote: We confirmed the electrophysiological overlap between IT and ET neurons in follow-up
    experiments at 34 °C (Extended Data Fig. 6 ).
  criterion: The paper shows this only in plots (Extended Data Fig. 6a-g) and gives no measure;
    the code draws panels f and g as scatter plots of layer 5 IT and ET cells at 34 degrees in
    input resistance against AP threshold and input resistance against AP width
    (physiological-temperature.ipynb, cell 23), and applies no classifier to these cells. The
    measure at room temperature is the kNN classifier of Fig. 3d, with the paper's 25%
    threshold for a wrong family (Fig. 5a legend). Two readings, both run, (a) the Fig. 3d
    classifier (Methods, kNN classification; k = 10, Euclidean, leave-one-out, majority
    family) on the 34 degree cells with all 17 features, in the ephys representation built
    from those cells, families scored Sst, Pvalb, IT and ET (NP not used, as in the paper);
    (b) the same classifier on the layer 5 IT and ET cells only, in each of the two
    standardized feature planes of panels f and g. Overlap is confirmed when at least 25% of
    ET cells are classified as IT or at least 25% of IT cells as ET. Reproduced when this holds
    under (a) and in at least one plane of (b); not reproduced when it holds under neither;
    when the readings differ, the outcome rests on the reading the author adopts.
  depends_on:
  - link-cells
  - link-features
  datasets:
  - "000035"
- id: ed6-it-et-ap-threshold
  statement: At 34 degrees C, the AP threshold showed a prominent difference between layer 5 IT
    and ET neurons.
  source: Extended Data Figure 6e and its legend
  quote: The last panel additionally shows one feature that showed prominent difference at 34 °C.
  criterion: The legend names the feature only in the figure; the code's fifth panel is AP
    threshold (physiological-temperature.ipynb, cell 23, featuresToShow). As the code does it
    (cell 22), layer 5 IT against layer 5 ET cells at 34 degrees, a Mann-Whitney test for each
    of the 29 features except rebound number of APs, ranked by p; two-sided, as the legend
    names the test for room temperature (the code calls scipy's mannwhitneyu with its default
    alternative, whose meaning depends on the scipy version, shown as a variant). No
    correction for multiple comparisons (Extended Data Fig. 6 legend). "Prominent" is read as
    p < 0.05 and a rank among the five smallest p after leaving out UDR, sag time and sag area,
    as the legend leaves them out at room temperature (five, the number of panels a-e); the
    threshold and rank are the reader's. Reproduced when both hold; partially reproduced when
    p < 0.05 and the rank is lower; not reproduced when p >= 0.05.
  depends_on:
  - link-cells
  - link-features
  datasets:
  - "000035"
- id: ed6-sst-temperature
  statement: For layer 5 Sst t-types, AP amplitude and AP width changed the most between room
    temperature and 34 degrees C, but the relative differences between t-types stayed roughly
    the same; AHP, input resistance, rebound and sag ratio changed little, and the relative
    differences between t-types stayed the same.
  source: Extended Data Figure 6h and its legend
  quote: AP amplitude and AP width changed the most between conditions, but the relative
    differences between t-types stayed roughly the same. The other four shown features did not
    change much, and the relative differences between t-types stayed the same.
  criterion: Selection as the code (physiological-temperature.ipynb, cell 16) and the legend fix
    it. Layer 5 Sst cells in both conditions, excluded cells left out at room temperature;
    t-types with at least 5 cells in both conditions; the six features AP amplitude, AP width,
    AHP, input resistance, rebound and sag ratio. Room-temperature values from dandiset 000008,
    34 degree values from 000035, both extracted with the paper's code. The paper gives no
    measure; the code shows medians per t-type and condition. The measures are the reader's,
    (i) for each feature the shift is the median over those t-types of the difference of
    t-type medians (34 minus 25 degrees), divided by the standard deviation of the feature over
    all layer 5 Sst cells at room temperature, and part (i) holds when AP amplitude and AP
    width have the two largest absolute shifts; (ii) for each feature the Spearman correlation
    across t-types between the t-type medians at the two temperatures, and part (ii) holds
    when it is positive for all six features and its median over the six is at least 0.5.
    Reproduced when both parts hold, partially reproduced when one does, not reproduced when
    neither.
  depends_on:
  - link-metadata-table
  - link-cells
  datasets:
  - "000008"
  - "000035"
- id: ed6-sst-transcriptomic-distance
  statement: At physiological temperature, as at room temperature, the electrophysiological
    distance between layer 5 Sst t-types correlated with their transcriptomic distance, so the
    continuous variation across neighbouring Sst t-types was confirmed.
  source: Results, Continuous phenotypic variation, paragraph 2; Extended Data Figure 6i, j
  quote: Here we also found that morpho-electric properties varied continuously across the
    transcriptomic landscape ... We confirmed this effect in follow-up experiments at physiological
    temperature (Extended Data Fig. 6 ).
  data: with_inputs
  criterion: As the code does it (physiological-temperature.ipynb, cell 19) and the Extended Data
    Fig. 6i legend describes it. Layer 5 Sst cells at 34 degrees with all 17 features, Sst Chodl
    left out; the 17 features (four log-transformed) standardized over the 34 degree cells with
    all features; t-types with at least 5 such cells; mean feature vector per t-type; Euclidean
    distance between means. Transcriptomic distance is the correlation distance between the
    t-types' mean log(x + 1) UMI counts in the reference 10x v2 data (t-types with at least 10
    reference cells) over the 500 most variable genes of the MGE group (the code's 'pvsst'
    subset). Pearson r and its p over all pairs; the figure shows the p-value, the text gives
    no threshold, and no correction is applied (legend). Reproduced when r > 0 with p < 0.05,
    a conventional threshold, not the paper's; partially reproduced when r > 0 with p >= 0.05.
    The room-temperature counterpart is fig4b-sst-rebound. Needs the reference 10x v2 data
    (Yao et al. 2021) as the code reads them.
  depends_on:
  - link-cells
  - link-features
  datasets:
  - "000035"
- id: link-cells
  kind: link
  statement: The recordings of dandiset 000035 are the cells of the paper's published table of
    the 34 degree cohort, with the same t-type, layer and soma depth.
  source: Data availability; mini-atlas data/m1_patchseq_phys_temp_meta_data.csv at commit
    3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9
  quote: All preprocessed data (gene counts, electrophysiological and morphological features) and
    meta data are available at https://github.com/berenslab/mini-atlas ...
    https://dandiarchive.org/dandiset/000035 (physiological temperature) in NWB format.
  data: with_inputs
  criterion: Cells are matched by the cell identifier stored in each file (cell_id) and the
    table's Cell column. The link holds (reproduced) when at least 95% of the dandiset's cells
    match and at least 95% of matched cells agree on t-type, on layer (the file's inferred
    layer against the layer the paper's code computes from soma depth and cortical thickness)
    and on soma depth. Partially reproduced when at least 95% match by identifier but agreement
    on a field is lower; not reproduced otherwise. The table supplies what the files lack to
    the claims that list this claim under depends_on.
  datasets:
  - "000035"
- id: link-features
  kind: link
  statement: The electrophysiological features extracted from the files of dandiset 000035 with
    the paper's code agree with the paper's published features for the same cells.
  source: Methods, Extraction of electrophysiological features; mini-atlas
    data/m1_patchseq_phys_temp_ephys_features.csv at commit
    3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9
  quote: Twenty-nine electrophysiological properties of the neurons were automatically extracted
    based on the raw membrane voltage traces ... For all statistical analysis we used 17 features
    out of the extracted 29
  data: with_inputs
  criterion: Features extracted from every file as in ed4-example-cell. For each of the 17
    features, Spearman correlation across matched cells between the value computed here and
    the published value. Reproduced when the correlation is at least 0.9 for at least 15 of
    the 17 features and at least 0.8 for all; partially reproduced when at least 0.8 for at
    least 12; not reproduced otherwise.
  depends_on:
  - link-cells
  datasets:
  - "000035"
E
cat $TMPDIR/head.yaml $TMPDIR/body8b.yaml $TMPDIR/new.yaml > claims/scala-2021.yaml
python tools/claims_check.py claims/scala-2021.yaml paper/10.1038-s41586-020-2907-3.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather\|ed6-physiological-temperature\|fig3d-families-separate" claims/scala-2021.yaml; grep -n "34 degree follow-up of the" -A2 claims/scala-2021.yaml
```

```
65:# fig3d-families-separate is fig3d-families-ephys, fig3d-morphology-combined is
66:# fig3d-morph-combined. The 000008 placeholder ed6-physiological-temperature is replaced by the
420:    methods_underspecified. The 34 degree follow-up of the
421-    same overlap is in dandiset 000035 and not tested here.
422-  depends_on:
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/scala-2021.yaml'; s=open(p).read()
s=s.replace("methods_underspecified. The 34 degree follow-up of the\n    same overlap is in dandiset 000035 and not tested here.","methods_underspecified. The 34 degree follow-up of the\n    same overlap is ed6-it-et-overlap.")
open(p,'w').write(s)
E
python tools/claims_check.py claims/scala-2021.yaml paper/10.1038-s41586-020-2907-3.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import yaml;d=yaml.safe_load(open('claims/scala-2021.yaml'))['claims']
print(len(d),sum('criterion' in c for c in d),sum('expected' in c for c in d),sum(c.get('kind')=='link' for c in d))
from collections import Counter;print(Counter(c.get('data','dataset') for c in d));print(Counter(tuple(c.get('datasets',[])) for c in d))"
```

```
46 46 16 4
Counter({'dataset': 23, 'with_inputs': 16, 'elsewhere': 7})
Counter({('000008',): 31, (): 7, ('000035',): 7, ('000008', '000035'): 1})
```

**Agent**

I've written `claims/scala-2021.yaml`, covering both datasets. The quote checker passes with no problems: 46 claims, 44 quotes, 0 statistical values. Nothing is committed.

**Text read.** The version of record from Europe PMC (PMC8113357, CC BY): main text, Methods, figure legends and Extended Data figure legends. No PDF was supplied. The text does not include Extended Data Tables 1–2 (t-type descriptions) or Supplementary Files 1–3 (morphology and trace galleries, feature dot plots, the morphometric feature list). These are descriptive, and no claim rests on numbers found only there, so nothing a claim needed is missing.

**Code read.** github.com/berenslab/mini-atlas at commit 3bf98a5, the same commit the earlier reader used. While reading it I saw the outputs the notebook prints for the 34 °C cohort (family counts, the 175 layer 5 cells, the 184 cells with features, the feature rankings). That was before writing any criteria, and the opening comment says so.

**Claims.** There are 42 findings plus 4 links back to the paper's published tables. All 46 have criteria; 44 have quotes (the two links without one need none). 16 have expected values with tolerances, and 0 have statistics, because the text reports no test whose result is a finding; the only p-value is printed inside Extended Data Fig. 6i.
- **Datasets:** 31 claims rest on 000008, 7 on 000035, 1 on both (temperature change in layer 5 Sst t-types), and 7 on data held elsewhere (sequencing and morphology).
- **Data used:** 23 use the dataset alone, 16 need outside inputs, 7 use data held elsewhere.
- **Ids:** the 000008 ids are kept, and the four findings 000035 listed under other ids now use them; the opening comment gives the mapping.
- **Replaced:** 000008's placeholder claim for the 34 °C data is replaced by 000035's claims on the 34 °C data, with criteria rewritten from the code.
- **New:** four claims, on Sst Pvalb Calb2 lying between Sst and Pvalb, the depth of Lamp5 Lhx6 cells, chandelier cells in Pvalb Vipr2 types, and depth segregation in the morphology t-SNE.

**Correction to the earlier 000035 file.** Its criterion for the 34 °C IT/ET overlap said it ran "as its code does it". The code applies no classifier to the 34 °C cells; it only draws two scatter plots (Extended Data Fig. 6f, g). The criterion now names its readings as the reader's.

**Details the paper leaves open, and the readings named:**
- **Excluded cells:** the Methods leave out 5 cells; the code keeps them in some analyses (Fig. 3d, Fig. 5a, Fig. 5b). The Methods version is the main reading and the code's is a variant.
- **Fig. 4c t-types:** the code leaves out Sst Chodl and Pvalb Vipr2_2, the Methods don't. Both are run; the paper's counts of 50 t-types and 200 pairs show which one it used.
- **Reduced-rank regression:** the regularization strength is 0.5 in the Methods and 0.45 in the code, and the Methods log-transform four features where the code does three.
- **Feature block for the combined t-SNE:** the Methods say 16 dimensions, but they build 17 components and the code uses all 17. Both are run.
- **34 °C IT/ET overlap:**
  - (a) the Fig. 3d classifier run on the 34 °C cells;
  - (b) the same classifier in the two feature planes of Extended Data Fig. 6f, g.
- **"Prominent" AP threshold difference at 34 °C:** read as p < 0.05 and among the five smallest p. Two-sided as the legend says; the code's default test is shown as a variant.
- **34 °C count of cells with features (184):** either the cells with a feature row (the code's count) or the cells with all 17 features defined.
- **"In between" for Sst Pvalb Calb2:** read either from classifier fractions of at least 25% to each family, or from distances between mean feature vectors.
- **Vague words the paper gives no measure for:** "many", "continuous", "close to the boundary", "on the boundary", "consists of", "changed the most" and "stayed the same". Each criterion names its readings, and the thresholds are marked as the reader's, not the paper's.

## End of run

24 turns, 3 minutes, $2.08 at API prices, result: success.
