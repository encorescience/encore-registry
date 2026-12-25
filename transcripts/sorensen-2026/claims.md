# sorensen-2026 · claims · run 51771107694

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper tools; ls claims | grep -i soren; cat papers/datasets/sorensen-2026.yaml; grep -n -A12 sorensen-2026 papers/keys.yaml; wc paper/*.txt; head -c 1500 paper/*.txt; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls claims/schema* schema* docs 2>/dev/null; ls -t claims | tail -3; head -c 6000 claims/bech-2026.yaml
```

```
docs:
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
queue.md
replicates.md

schemas:
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
wc -L paper/*.txt; cat schemas/claims.schema.json; pdfinfo paper/*.pdf; pdftotext -layout paper/*.pdf $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; head -150 $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-026-10424-8.txt",
 "limit": 110,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import sys
L=open(sys.argv[1]).read().split('\n'); seen=set(); out=[]
for i,l in enumerate(L,1):
    if len(l)>200:
        k=l.strip()
        if any(k[:150] in s for s in seen) : 
            out.append(f"{i}\t[dup {len(l)}]"); continue
        seen.add(k)
    if l.strip(): out.append(f"{i}\t{l}")
open(sys.argv[2],'w').write('\n'.join(out))
E
python3 $TMPDIR/d.py paper/*.txt $TMPDIR/p.txt; wc $TMPDIR/p.txt; grep -n '## ' $TMPDIR/p.txt; python3 -c "import fitz" ; python3 -c "import pypdf"; which mutool qpdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '60,130p' $TMPDIR/p.txt
```

```
<persisted-output>
Output too large (43.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d174c0c1-d6fc-4a98-a429-60f7ea9b8be4/tool-results/bz8qmmx9i.txt

Preview (first 2KB):
113	## WNMs of predicted ET, NP, CT and L6b MET-types
115	To understand the local and interareal axonal projections of the EP, NP, CT and L6b MET-types, we generated a dataset of 202 VIS cortical neurons reconstructed from whole-brain fMOST images (Figs. 1b and 3k–q ). As with IT neurons, we used transgenic mouse lines and viral strategies to capture all projection neuron subclasses (Extended Data Fig. 1 and Supplementary Table 2 ), as well as lines that selectively labelled T-types (that is, Chrna6 -IRES2-FlpO-WPRE-neo) and/or subclasses (that is, Nxph4 -T2A-CreERT2; Nxph4 is a marker gene for L6b subclass neurons).
117	We identified all L5 ET, L5 NP, L6 CT and L6b MET-types in the WNM dataset (Fig. 3k–q ). Of note, although the transgenic line labelling a neuron was not used as part of our classification, we still found that 11 out of 14 neurons reconstructed in the T-type-specific Chrna6 -IRES2-FlpO mice mapped to the L5 ET-1 Chrna6 MET-type (for comparison, in the Patch-seq dataset, 22 out of 24 neurons from the Chrna6 -IRES2-FlpO mice mapped to the L5 ET VISp Chrna6 T-type; Extended Data Fig. 1 ). The remaining three WNMs mapped to L5 ET-2 (2) and L4 IT (1). This finding served to validate our MET-type predictions for these neurons. At the subclass level, all L6b-assigned neurons were labelled by the L6b-selective Nxph4 -CreER line. When we compared MET-types across datasets, we found consistent dendritic phenotypes (Fig. 3e,l,m and Extended Data Fig. 11 ).
...
</persisted-output>
```

**Agent calls Bash**

```bash
sed -n '131,212p' $TMPDIR/p.txt
```

```
<persisted-output>
Output too large (39.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d174c0c1-d6fc-4a98-a429-60f7ea9b8be4/tool-results/boi59y51i.txt

Preview (first 2KB):
255	## Mapping to the whole-brain reference taxonomy
257	We also mapped Patch-seq cells to a recently generated whole-mouse brain taxonomy 3 and examined the correspondence between transcriptomic types assigned from this taxonomy and the VISp-derived reference taxonomy. Here we used the hierarchical approximate nearest neighbour (HANN) method implemented in the scrattch-mapping package ( https://github.com/alleninstitute/scrattch-mapping ). This method involved traversing the taxonomy hierarchy, selecting offspring node-differentiating marker genes at each node, and finding the approximate nearest neighbour T-type using marker gene correlation as the distance metric.
259	## Assessing mapping quality
261	As in Gouwens et al. 4 , we evaluated the T-type mappings by considering the confidence with which a Patch-seq transcriptome mapped to one or more reference T-types, and the expected level of ambiguity between reference T-types. We classified mapping quality measures (based on the correlation and the Kullback–Leibler divergence between the mapping probability distributions of Patch-seq cells and the reference mapping probability distribution; see Gouwens et al. 4 ) into ‘highly consistent’, ‘moderately consistent’ and ‘inconsistent’ categories. Excitatory neurons ( n = 1,528) that passed our quality control criteria for both electrophysiological and transcriptomic data were included in this study. Of these cells ( n = 1,277) mapped to T-types with ‘high consistency’, a similar fraction to what we found for inhibitory neurons using the same method 4 . In this study, we excluded cells with inconsistent mapping from further analyses.
263	## Visualization of reference cells and Patch-seq cells
...
</persisted-output>
```

**Agent calls Bash**

```bash
sed -n '213,318p' $TMPDIR/p.txt; sed -n '325,326p;329,336p' $TMPDIR/p.txt
```

```
419	## Statistics and research design
421	No statistical methods were used to predetermine sample sizes, but the sample sizes here are similar to those reported in previous publications. No randomization was used during data collection as there was a single experimental condition for all acquired data. The different stimulus protocols were not presented in a randomized order. Data collection and analyses were not performed blind to the conditions of the experiments as there was a single experimental condition for all acquired data.
423	Correlations were measured by the non-parametric Spearman rank correlation coefficient unless otherwise noted. The Kruskal–Wallis test followed by post-hoc Dunn’s test was used to identify significant differences across multiple groups. The P values of multiple comparisons (for example, correlations between all morphological latent factors and axonal features) were adjusted by the Benjamini–Hochberg method 74 for a family-wise error rate of 0.05.
425	## Reporting summary
427	Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article.
429	## Online content
431	Any methods, additional references, Nature Portfolio reporting summaries, source data, extended data, supplementary information, acknowledgements, peer review information; details of author contributions and competing interests; and statements of data and code availability are available at https://doi.org/10.1038/s41586-026-10424-8 .
433	## Supplementary information
435	Supplementary Data Visual gallery of local morphologies featuring Patch-seq (dendrites only) and whole-neuron reconstructions (dendrites in MET-type colors; axons in gray). Data are categorized by methodology and brain region, then ordered by somatic depth from the pia. Reporting Summary Supplementary Table 1 Individual Patch-seq cell metadata including donor genotype, sex, anatomical structure, T-type/MET-type classifications, and morphological reconstruct
[... 107 more lines not kept]
```

**Agent**

Main text, Methods and extended data legends are all present. The supplement PDF has no extractable text, so I'll check that separately. Next I'll read the rest of the Results and Methods.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d174c0c1-d6fc-4a98-a429-60f7ea9b8be4/tool-results/bz8qmmx9i.txt",
 "allow_large": true
}
```

```
1	113	## WNMs of predicted ET, NP, CT and L6b MET-types
2	115	To understand the local and interareal axonal projections of the EP, NP, CT and L6b MET-types, we generated a dataset of 202 VIS cortical neurons reconstructed from whole-brain fMOST images (Figs. 1b and 3k–q ). As with IT neurons, we used transgenic mouse lines and viral strategies to capture all projection neuron subclasses (Extended Data Fig. 1 and Supplementary Table 2 ), as well as lines that selectively labelled T-types (that is, Chrna6 -IRES2-FlpO-WPRE-neo) and/or subclasses (that is, Nxph4 -T2A-CreERT2; Nxph4 is a marker gene for L6b subclass neurons).
3	117	We identified all L5 ET, L5 NP, L6 CT and L6b MET-types in the WNM dataset (Fig. 3k–q ). Of note, although the transgenic line labelling a neuron was not used as part of our classification, we still found that 11 out of 14 neurons reconstructed in the T-type-specific Chrna6 -IRES2-FlpO mice mapped to the L5 ET-1 Chrna6 MET-type (for comparison, in the Patch-seq dataset, 22 out of 24 neurons from the Chrna6 -IRES2-FlpO mice mapped to the L5 ET VISp Chrna6 T-type; Extended Data Fig. 1 ). The remaining three WNMs mapped to L5 ET-2 (2) and L4 IT (1). This finding served to validate our MET-type predictions for these neurons. At the subclass level, all L6b-assigned neurons were labelled by the L6b-selective Nxph4 -CreER line. When we compared MET-types across datasets, we found consistent dendritic phenotypes (Fig. 3e,l,m and Extended Data Fig. 11 ).
4	119	The local axon of these predicted MET-types also exhibited clear differences across types (Fig. 3l,n and Extended Data Fig. 8 ). Predicted L5 ET neurons had relatively little local axon, which was distributed in L5 and, to varying degrees, in L1 (with L5 ET-2 having the most L1 axon). Predicted L5 NP neurons had abundant local axon in L6. Predicted L6 CT neurons had wedge-shaped or very narrow local axons restricted to L4–L6. Deeper predicted L6 CT neurons also possessed one or two axon collatera
[... 68 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d174c0c1-d6fc-4a98-a429-60f7ea9b8be4/tool-results/boi59y51i.txt",
 "allow_large": true
}
```

```
1	255	## Mapping to the whole-brain reference taxonomy
2	257	We also mapped Patch-seq cells to a recently generated whole-mouse brain taxonomy 3 and examined the correspondence between transcriptomic types assigned from this taxonomy and the VISp-derived reference taxonomy. Here we used the hierarchical approximate nearest neighbour (HANN) method implemented in the scrattch-mapping package ( https://github.com/alleninstitute/scrattch-mapping ). This method involved traversing the taxonomy hierarchy, selecting offspring node-differentiating marker genes at each node, and finding the approximate nearest neighbour T-type using marker gene correlation as the distance metric.
3	259	## Assessing mapping quality
4	261	As in Gouwens et al. 4 , we evaluated the T-type mappings by considering the confidence with which a Patch-seq transcriptome mapped to one or more reference T-types, and the expected level of ambiguity between reference T-types. We classified mapping quality measures (based on the correlation and the Kullback–Leibler divergence between the mapping probability distributions of Patch-seq cells and the reference mapping probability distribution; see Gouwens et al. 4 ) into ‘highly consistent’, ‘moderately consistent’ and ‘inconsistent’ categories. Excitatory neurons ( n = 1,528) that passed our quality control criteria for both electrophysiological and transcriptomic data were included in this study. Of these cells ( n = 1,277) mapped to T-types with ‘high consistency’, a similar fraction to what we found for inhibitory neurons using the same method 4 . In this study, we excluded cells with inconsistent mapping from further analyses.
5	263	## Visualization of reference cells and Patch-seq cells
6	265	For visual comparison of reference dissociated and Patch-seq cells, we selected the 7,339 dissociated FACS-sorted neurons from the VISp from the Tasic et al. 16 reference dataset that were within the glutamatergic branch of the hierarchy (32 T-types) and used 1,398 
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/AllenInstitute/exc_vis_manuscript 2>&1 | tail -3; cd exc_vis_manuscript && git log -1 --format='%H %ci' && git ls-files | head -200 && du -sh . && cat README.md | head -80
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-026-10424-8.supp.pdf"
}
```

```
7f187ac1efdc0d81b18b5d539fa602b3bae1a550 2025-11-25 10:33:28 -0800
.gitattributes
.gitignore
LICENSE
README.md
data/Master_Feature_Relabel_Map.json
data/ScriptArgs.json
data/dend_children.json
data/gene_lists/cell_adhesion_molecule_genes.txt
data/gene_lists/exc_inc_response_genes_hrvatin.txt
data/gene_lists/gene_changes.txt
data/gene_lists/gpcr_and_neuropetide_receptors.txt
data/gene_lists/ligand_gated_ion_channel_genes.txt
data/gene_lists/select_markers_exc_clusters.csv
data/gene_lists/synaptic_exocytosis_genes.txt
data/gene_lists/transcription_factor_genes.txt
data/gene_lists/voltage_gated_ion_channel_genes.txt
data/hex_color_dict.json
data/kim_et_al_2020/Callaway_results_on_v1_and_v1_alm_taxonomies.csv
data/kim_et_al_2020/GSE133230_logCPM_945filtered_cells.csv
[... 263 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && git ls-files | grep -v '^data/\|^derived_data/' ; for f in data/patchseq/exc_mMET_ephys_features.csv derived_data/hump_measures_l6it.csv derived_data/l6it_subthresh_risetimes.csv derived_data/l5et_avg_inst_rates.csv derived_data/inferred_met_types.csv derived_data/exc_met_cell_text_assignments.csv data/patchseq/manually_failing_sweeps.csv data/patchseq/pseq_genotype_reporter_by_id.csv; do echo "== $f"; head -1 $f | cut -c1-1500; done; ls | grep -i manifest
```

```
.gitattributes
.gitignore
LICENSE
README.md
exc_patchseq_file_manifest.csv
figures/Makefile.example
figures/fig_additional_srrr_lf.py
figures/fig_ephys_supplement_it.py
figures/fig_ephys_supplement_nonit.py
figures/fig_glm_fits.py
figures/fig_glm_fits_supplement.py
figures/fig_glm_predictions.py
figures/fig_met_flatmaps.py
figures/fig_met_it.py
figures/fig_met_matrix_graph.py
figures/fig_met_non_it.py
figures/fig_met_summary.py
figures/fig_met_type_markers.py
figures/fig_patchseq_sankey_and_soma_depths.py
figures/fig_resp_gene.py
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && grep -rlE "rheobase|risetime|rise_time|hump|kruskal|dunn|inst_rate|sag" --include=*.py --include=*.R --include=*.ipynb --include=Makefile* . | xargs wc -l
```

```
618 ./figures/plot_SuppFig_ContraCellTypes.py
   221 ./figures/fig_ephys_supplement_nonit.py
   386 ./figures/fig_met_non_it.py
   882 ./figures/plot_SuppFig_SomaDepth_ByFeaturePlots.py
   273 ./figures/fig_ephys_supplement_it.py
   734 ./figures/fig_met_it.py
   861 ./figures/Makefile.example
   299 ./scripts/glmnet_lf_fitting_subclass.R
   186 ./scripts/me_cell_ephys_info.py
   260 ./scripts/glm_lf_subclass_loo.R
   287 ./scripts/subclass_sparse_rrr_selected.R
   222 ./scripts/single_feature_elasticnet_cv.R
    90 ./scripts/fit_subthresh_hump.py
   204 ./scripts/ref_de_ion_channels.R
   231 ./scripts/subclass_tx_pc_elasticnet_cv.R
    77 ./scripts/measure_inst_avg_rates.py
   341 ./scripts/subclass_sparse_rrr_cv.R
    93 ./scripts/find_subthresh_depol_rise_time.py
   396 ./scripts/subclass_sparse_rrr_cv_holdout.R
   297 ./scripts/subclass_sparse_rrr_selected_holdout.R
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && cat figures/fig_ephys_supplement_nonit.py; sed -n '1,273p' figures/fig_ephys_supplement_it.py | grep -v '^import'
```

```
import json
import os
import re
import h5py
import warnings
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.colors as colors
import matplotlib.gridspec as gridspec
import matplotlib.cm as cm
import seaborn as sns
import argschema as ags
import allensdk.core.swc as swc
import ipfx.script_utils as su
from scipy.stats import kruskal
from scikit_posthocs import posthoc_dunn
from morph_plotting import basic_morph_plot, adjust_lightness
from matplotlib.lines import Line2D
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && cat scripts/find_subthresh_depol_rise_time.py scripts/fit_subthresh_hump.py
```

```
import json
import numpy as np
import pandas as pd
import argschema as ags
import ipfx.script_utils as su
from ipfx.stimulus import StimulusOntology
import allensdk.core.json_utilities as ju
import ipfx.time_series_utils as tsu
import ipfx.stim_features as stf
import ipfx.data_set_features as dsf
from tqdm import tqdm
from tqdm.contrib.concurrent import process_map
from scipy.optimize import curve_fit


class FitSubthreshRiseTimeParameters(ags.ArgSchema):
    input_file = ags.fields.InputFile(description="file with specimen IDs")
    output_file = ags.fields.OutputFile()
    subthresh_fit_file = ags.fields.InputFile()
    ephys_info_file = ags.fields.InputFile()
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && cat scripts/measure_inst_avg_rates.py scripts/me_cell_ephys_info.py
```

```
import json
import numpy as np
import pandas as pd
import argschema as ags
import ipfx.script_utils as su
from ipfx.stimulus import StimulusOntology
import allensdk.core.json_utilities as ju
import ipfx.time_series_utils as tsu
import ipfx.stim_features as stf
import ipfx.data_set_features as dsf
from tqdm import tqdm
from tqdm.contrib.concurrent import process_map


class InstAvgRatesParameters(ags.ArgSchema):
    input_file = ags.fields.InputFile(description="file with specimen IDs")
    ephys_info_file = ags.fields.InputFile()
    output_file = ags.fields.OutputFile()

def fit_specimen(input_tuple):
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && sed -n 60,560p figures/fig_met_it.py
```

```
)
    morph_file = ags.fields.InputFile(
        description="csv file with unnormalized morph features",
    )
    aligned_depths_file = ags.fields.InputFile(
        description="csv file with aligned depth profiles",
    )
    layer_depths_file = ags.fields.InputFile(
        description="json file with distances from top of layer to pia",
    )
    layer_aligned_swc_dir = ags.fields.InputDir(
        description="directory with layer-aligned swc files",
    )
    ephys_features_file = ags.fields.InputFile(
        description="csv file with traditional ephys features",
    )
    ap_waveform_file = ags.fields.InputFile(
        description="h5 file with AP waveforms",
    )
    ephys_info_file = ags.fields.InputFile(
[... 482 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && sed -n 60,386p figures/fig_met_non_it.py; cat scripts/subthresh_features.py | head -132
```

```
default="csv file with inferred met types",
    )
    morph_file = ags.fields.InputFile(
        description="csv file with unnormalized morph features",
    )
    aligned_depths_file = ags.fields.InputFile(
        description="csv file with aligned depth profiles",
    )
    layer_depths_file = ags.fields.InputFile(
        description="json file with distances from top of layer to pia",
    )
    layer_aligned_swc_dir = ags.fields.InputDir(
        description="directory with layer-aligned swc files",
    )
    ephys_features_file = ags.fields.InputFile(
        description="csv file with traditional ephys features",
    )
    ap_waveform_file = ags.fields.InputFile(
        description="h5 file with AP waveforms",
    )
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q --filter=blob:none https://github.com/AllenInstitute/ipfx && cd ipfx && git log -1 --format='%H %ci' && git tag | tail -5; ls ipfx/bin; cat ipfx/bin/run_feature_collection.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && cat scripts/fit_subthresh_time_constants.py; cat scripts/collect_l6b_subthresh_traces.py | tail -90; grep -n "ephys_features\|hump\|risetime\|subthresh\|inst_rate" figures/Makefile.example
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && grep -n "spearman\|pearson\|r2\|holdout\|width\|input_res\|kim\|PC\|linregress\|polyfit\|bin" figures/fig_sparse_rrr.py | head -150
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && grep -n "spearman\|multipletests\|p_adj\|fdr\|vis_length\|total_len\|def \|dropna" figures/fig_wnm_lf.py | head -80; cat scripts/local_axon_predicts_predicted_met_type_confmat.py; cat scripts/flatmap_dist_test.py | tail -120; cat scripts/infer_met_types.py | tail -150
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && sed -n 1,299p scripts/glmnet_lf_fitting_subclass.R; grep -n "kruskal\|dunn\|mannwhitney\|spearman\|perm\|multipletests\|fdr\|n_iter\|def " figures/plot_SuppFig_ContraCellTypes.py figures/plot_SuppFig_ITLocalLongRangeScatter.py figures/plot_proj_mat_histos_main_figure.py figures/plot_SuppFig_ProjectionMatrices.py
```

```
9f76cda0913a5dc207dd51e2527f6897fd0f8657 2026-12-11 21:43:53 +0100
v2.0.1
v2.1.0
v2.1.1
v2.1.2
v2.2.0
README.md
__init__.py
generate_fx_input.py
generate_pipeline_input.py
generate_qc_input.py
generate_se_input.py
get_fx_output.py
make_stimulus_ontology.py
mcc-output.json
mcc_get_settings.py
misc-settings.json
pipeline_from_specimen_id.py
pipeline_from_specimen_id.sh
plot_ephys_nwb.py
[... 405 more lines not kept]
```

```
import json
import numpy as np
import pandas as pd
import argschema as ags
import ipfx.script_utils as su
from ipfx.stimulus import StimulusOntology
import allensdk.core.json_utilities as ju
import ipfx.time_series_utils as tsu
import ipfx.stim_features as stf
import ipfx.data_set_features as dsf
from tqdm import tqdm
from tqdm.contrib.concurrent import process_map
from scipy.optimize import curve_fit


class FitSubthreshTimeConstantsParameters(ags.ArgSchema):
    input_file = ags.fields.InputFile(description="file with specimen IDs")
    manual_fail_sweep_file = ags.fields.InputFile()
    output_file = ags.fields.OutputFile()
    lower_pct = ags.fields.Float(default=0.1)
[... 188 more lines not kept]
```

```
35:        description="csv file with sPCA ephys features",
181:def holdout_r2(w, v, gene_data, feature_data, train_specimen_ids, test_specimen_ids,
194:    r2 = 1 - np.sum((y_test - x_test @ w @ v.T) ** 2) / np.sum(y_test ** 2)
195:    return r2
236:        "spiking_width": "AP width",
247:        "apical_dendrite_extent_x": "apical width",
249:        "apical_dendrite_depth_pc_0": "apical profile (PC1)",
250:        "apical_dendrite_depth_pc_1": "apical profile (PC2)",
251:        "apical_dendrite_depth_pc_2": "apical profile (PC3)",
252:        "apical_dendrite_depth_pc_3": "apical profile (PC4)",
276:        "basal_dendrite_extent_x": "basal width",
329:    # Convert from sPCA space to "classic" feature space, if requested
344:        s=5, edgecolors=edge_color, linewidths=0.25)
354:def plot_binned_ap(ax, specimen_ids, values_for_binning, bins, ap_v, ap_v_spec_ids,
359:        vmin = values_for_binning.min()
361:        vmax = values_for_binning.max()
364:    binned_filt = np.digitize(values_for_binning, bins)
366:    for bin_idx in range(1, len(bins)):
367:        ids_in_bin = specimen_ids[binned_filt == bin_idx]
368:        mask = np.in1d(ap_v_spec_ids, ids_in_bin)
[... 49 more lines not kept]
```

```
15:from scipy.stats import spearmanr
16:from statsmodels.stats.multitest import multipletests
89:    "axon_total_length": "local axon length",
97:    "complete_axon_total_length": "complete axon length",
118:def plot_axon_pc_weights(ax, loadings, depths, layer_edges, xlabel="", xlim=(-0.2, 0.2)):
131:def sp_rrr_fit_info(filepart, modality, h5f, select_features, excluded_features=None):
153:def flatmap_morph_plot(morph, flatmap_coords, ax, alpha=1.0, scale_factor=1, zorder=1, color="black", x_ind=0, y_ind=1):
173:def plot_flat_morphs(subplot_spec, specimen_ids, lf_values, full_swc_dir, h5f, boundaries,
237:def main(args):
298:        local_res = spearmanr(sc_full_morph_lf_df.loc[:, lf_cols],
312:        complete_res = spearmanr(sc_full_morph_lf_df.loc[:, lf_cols],
322:            "spearman_r": r_list,
330:    corr_df = corr_df.dropna()
332:    reject, pvals_adj, _, _ = multipletests(corr_df["pvalue"].values, method='fdr_bh')
554:    feat_col = "complete_axon_total_length"
647:        sc_pivot = g.pivot(columns=["lf"], index="variable", values="spearman_r")
674:        sc_pivot = g.pivot(columns=["lf"], index="variable", values="spearman_r")
import os
import json
import pandas as pd
[... 659 more lines not kept]
```

```
library(tibble)
library(dplyr)
library(readr)
library(purrr)
library(MuMIn)
library(parallel)
library(glmnet)

require(doMC)
registerDoMC(cores = 4)

aicc_cvglmnet <- function (cvfit) {
    fit <- cvfit$glmnet.fit
    K <- fit$df + 1 # adding one for intercept term
    n <- fit$nobs
    aicc <- deviance(fit) + 2 * K + (2 * K * (K + 1)) / (n - K - 1)
    ind <- cvfit$index[1] # lambda.min
    aicc[ind]
}

[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && sed -n 100,240p figures/fig_sparse_rrr.py; sed -n 575,870p figures/fig_sparse_rrr.py
```

```
'L6 CT-1': '#74CAFF',
    'L6 CT-2': '#578EBF',
    'L6b': '#2B7880',
}


SUBCLASS_INFO = [
    {
        "set_of_types": ["L2/3 IT"],
        "filepart": "L23-IT",
    },
    {
        "set_of_types": ["L4 IT", "L4/L5 IT", "L5 IT-1", "L5 IT-2", "L5 IT-3 Pld5"],
        "filepart": "L4-L5-IT",
    },
    {
        "set_of_types": ["L6 IT-1", "L6 IT-2", "L6 IT-3"],
        "filepart": "L6-IT",
    },
    {
[... 418 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && sed -n 237,345p figures/fig_wnm_lf.py; sed -n 380,400p figures/fig_wnm_lf.py; sed -n 100,345p figures/plot_SuppFig_ContraCellTypes.py; sed -n 195,240p figures/plot_SuppFig_ITLocalLongRangeScatter.py
```

```
def main(args):
    full_morph_lf_df = pd.read_csv(args["full_morph_lf_file"], index_col=0)
    full_morph_lf_df.index = [i[:-4] for i in full_morph_lf_df.index]

    full_morph_meta_df = pd.read_csv(args["full_morph_meta_file"], index_col=0)
    full_morph_meta_df.index = [i[:-4] for i in full_morph_meta_df.index]

    full_morph_lf_df = full_morph_lf_df.merge(full_morph_meta_df, left_index=True, right_index=True)

    local_axon_df = pd.read_csv(args["local_axon_feature_file"], index_col=0)
    complete_axon_df = pd.read_csv(
        args["complete_axon_feature_file"],
        index_col=0)
    complete_axon_df.index = [i[:-4] for i in complete_axon_df.index]


    axon_pc_weights_df = pd.read_csv(args["axon_pc_weight_file"], header=None)
    axon_pc_depths = -np.arange(axon_pc_weights_df.shape[1]) * 5.

    with open(args["layer_depths_file"], "r") as f:
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ipfx && sed -n '/def preprocess_long_square_sweeps/,/return/p;/def categorize_iclamp/,/return/p' ipfx/script_utils.py; cat ipfx/subthresh_features.py; sed -n '/class LongSquareAnalysis/,/^class ShortSquare/p' ipfx/stimulus_protocol_analysis.py; grep -n -A40 "def detection_parameters" ipfx/data_set_features.py; grep -n -B3 -A25 "DETECTION_PARAMETERS\s*=" ipfx/data_set_features.py
```

```
def categorize_iclamp_sweeps(
    data_set, stimuli_names, sweep_qc_record, sweep_qc_option="none", specimen_id=None
):

    my_sweep_qc_record = sweep_qc_record.loc[
        sweep_qc_record["specimen_id"] == specimen_id
    ]
    iclamp_st = data_set.filtered_sweep_table(
        clamp_mode=data_set.CURRENT_CLAMP, stimuli=stimuli_names
    )

    if iclamp_st.shape[0] == 0:
        return np.array([])
def preprocess_long_square_sweeps(
    data_set, sweep_numbers, extra_dur=0.2, subthresh_min_amp=-100.0
):
    if len(sweep_numbers) == 0:
        raise er.FeatureError("No long square sweeps available for feature extraction")

    lsq_sweeps, lsq_stim_timing = validate_sweeps(
[... 712 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && cat scripts/callaway_ps_pcs.py | tail -110; sed -n 120,396p scripts/subclass_sparse_rrr_cv_holdout.R; cat scripts/select_sparse_rrr_hyperparameters_holdout.py | tail -90; sed -n 60,200p scripts/subclass_sparse_rrr_selected_holdout.R
```

```
'L56 (reassigned from L23)',
        'L56',
        'Glia (reassigned from L23)',
        'Glia (reassigned from L5)',
        'L4 (reassigned from L5)'
        #'L4 (reassigned from L23)'
    ]

    filt_call_anno_df = joined_call_anno_df[
        (~joined_call_anno_df["annotatedType"].isin(drop_groups)) &
        (joined_call_anno_df["v1_call"] != "PoorQ") &
        (joined_call_anno_df["SeqRun"].isin(Callaway_seq_runs))
    ]

    filt_call_ids = filt_call_anno_df.index.tolist()
    print(F"{len(filt_call_ids)}")
    # Also drop one cell that maps I2 to a L5 type (and had been re-assigned by
    # Callaway lab as a L4. Seems a bit fishy)
    remove_cell_ids = ['T41_T35.18_S212_L006_2306839.0']
    filt_call_ids = [i for i in filt_call_ids if i not in remove_cell_ids]
[... 599 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && head -5 exc_patchseq_file_manifest.csv | cut -c1-900; sed -n 1,204p scripts/ref_de_ion_channels.R | grep -v '^ *#' ; sed -n 1,200p scripts/me_cell_ephys_info.py | grep -c .; python3 - <<'E'
import json;d=json.load(open('data/ScriptArgs.json'));print(list(d))
E
curl -s -m 30 https://api.dandiarchive.org/api/dandisets/001455/versions/ | head -c 1500
```

Result: the fetched text is not kept.

**Agent**

The code settles most of the electrophysiology methods. I still need to check the pinned IPFX version and how earlier Patch-seq claims files classify outside cell-type labels.

**Agent calls Bash**

```bash
cd claims; for f in $(grep -lis "patch-seq" *.yaml); do echo "$f with_inputs=$(grep -c 'data: with_inputs' $f) with_labels=$(grep -c 'data: with_labels' $f) elsewhere=$(grep -c 'data: elsewhere' $f)"; done; grep -n -i -B2 -A12 "cell.type label\|t-type label\|transcriptomic type" lee-2023.yaml gouwens-2020.yaml 2>/dev/null | head -80; grep -h -A1 "data: elsewhere" *.yaml | grep where | sort | uniq -c | sort -rn | head -5
```

```
arbabi-2023.yaml with_inputs=14 with_labels=0 elsewhere=19
berg-2020.yaml with_inputs=4 with_labels=12 elsewhere=17
calvigioni-2023.yaml with_inputs=1 with_labels=0 elsewhere=1
chartrand-2023.yaml with_inputs=8 with_labels=15 elsewhere=18
dalley-2026.yaml with_inputs=16 with_labels=49 elsewhere=35
dembrow-2024.yaml with_inputs=0 with_labels=30 elsewhere=10
lee-2023.yaml with_inputs=5 with_labels=18 elsewhere=23
mansvelder-2026.yaml with_inputs=23 with_labels=6 elsewhere=9
scala-2021.yaml with_inputs=16 with_labels=0 elsewhere=9
yang-2026-electrophysiological.yaml with_inputs=0 with_labels=0 elsewhere=0
yang-2026-flexible.yaml with_inputs=23 with_labels=0 elsewhere=0
lee-2023.yaml-104-  source: Results, Comparison of features across human GABAergic subclasses, paragraphs 1 and 3
lee-2023.yaml-105-  quote: properties of 778 neurons from the four canonical GABAergic subclasses in human cortex. We
lee-2023.yaml:106:    described neurons in cortical layers 2 to 6 (L2–6) across 44 transcriptomic types ...
lee-2023.yaml-107-    LAMP5/PAX6 ( n = 75), VIP ( n = 99), SST ( n = 149), and PVALB ( n = 352)
lee-2023.yaml-108-  data: with_labels
lee-2023.yaml-109-  depends_on:
lee-2023.yaml-110-  - cell-metadata-link
lee-2023.yaml-111-  expected:
lee-2023.yaml-112-  - quantity: neurons in the study
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ipfx && git tag | tr '\n' ' '; git show v1.0.2:ipfx/bin/run_feature_collection.py > ../rfc102.py 2>/dev/null && sed -n '/def extract_features/,/^def first_spike_ramp/p' ../rfc102.py; grep -n "sweep_qc_option" ../rfc102.py; git show v1.0.2:ipfx/subthresh_features.py | sed -n '/^def sag/,/return sag/p'; git show v1.0.2:ipfx/script_utils.py | sed -n '/def categorize_iclamp/,/^def /p;/def preprocess_long_square_sweeps/,/return/p'; sed -n '/def identify_suprathreshold_sweeps/,/^def /p' ipfx/feature_vectors.py; git show v1.0.2:ipfx/spike_train_features.py | sed -n '/def fit_fi_slope/,/return/p'; head -1 ../exc_vis_manuscript/data/patchseq/exc_mMET_ephys_features.csv | tr ',' '\n' | grep stimulus_amp
```

**Agent calls Bash**

```bash
cd  grep -n -A14 '"data": {' schemas/claims.schema.json | head -40; grep -n -A22 '"where"' schemas/claims.schema.json | head -40; grep -h -A3 "where:" claims/*.yaml | head -12
```

```
nwb1-support v1.0.0 v1.0.0.beta1 v1.0.0.beta2 v1.0.0.beta3 v1.0.0.beta4 v1.0.0.beta5 v1.0.1 v1.0.2 v1.0.3 v1.0.4 v1.0.5 v1.0.7 v1.0.8 v2.0.0 v2.0.1 v2.1.0 v2.1.1 v2.1.2 v2.2.0 def extract_features(data_set, ramp_sweep_numbers, ssq_sweep_numbers, lsq_sweep_numbers,
                     amp_interval=20, max_above_rheo=100):
    features = {}
    # RAMP FEATURES -----------------
    if len(ramp_sweep_numbers) > 0:
        _, _, ramp_an = su.preprocess_ramp_sweeps(data_set,
            ramp_sweep_numbers)
        first_spike_ramp_features = first_spike_ramp(ramp_an)
        features.update(first_spike_ramp_features)

    # SHORT SQUARE FEATURES -----------------
    if len(ssq_sweep_numbers) > 0:
        _, basic_ssq_features, ssq_an = su.preprocess_short_square_sweeps(data_set,
            ssq_sweep_numbers)
        first_spike_ssq_features = first_spike_ssq(ssq_an)
        first_spike_ssq_features["short_square_current"] = basic_ssq_features["stimulus_amplitude"]
        features.update(first_spike_ssq_features)

    # LONG SQUARE SUBTHRESHOLD FEATURES -----------------
    if len(lsq_sweep_numbers) > 0:
[... 243 more lines not kept]
```

```
138:          "data": {
139-            "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
140-            "enum": [
141-              "dataset",
142-              "with_labels",
143-              "with_inputs",
144-              "elsewhere"
145-            ]
146-          },
147-          "where": {
148-            "description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
149-            "type": "string",
150-            "minLength": 1
151-          },
152-          "datasets": {
--
192:                "data": {
193-                  "const": "elsewhere"
194-                }
195-              },
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && for f in data/wnm/*.csv derived_data/data_for_glm_lf.csv derived_data/sp_rrr_full_morph_latent_factors.csv; do echo "== $f"; head -1 $f | cut -c1-1300; done; sed -n 40,260p scripts/glm_lf_subclass_loo.R | grep -v '^ *#' | head -150; grep -rln "cross_val\|confusion" scripts figures
```

```
== data/wnm/AxonRawReatureWide.csv
specimen_id,apical_dendrite_bias_x,apical_dendrite_bias_y,apical_dendrite_depth_pc_0,apical_dendrite_depth_pc_1,apical_dendrite_depth_pc_2,apical_dendrite_depth_pc_3,apical_dendrite_depth_pc_4,apical_dendrite_early_branch_path,apical_dendrite_extent_x,apical_dendrite_extent_y,apical_dendrite_frac_above_axon,apical_dendrite_frac_below_axon,apical_dendrite_frac_intersect_axon,apical_dendrite_max_branch_order,apical_dendrite_max_euclidean_distance,apical_dendrite_max_path_distance,apical_dendrite_mean_contraction,apical_dendrite_mean_diameter,apical_dendrite_mean_moments_along_max_distance_projection,apical_dendrite_num_branches,apical_dendrite_num_outer_bifurcations,apical_dendrite_soma_percentile_x,apical_dendrite_soma_percentile_y,apical_dendrite_std_moments_along_max_distance_projection,apical_dendrite_total_length,apical_dendrite_total_surface_area,axon_bias_x,axon_bias_y,axon_depth_pc_0,axon_depth_pc_1,axon_depth_pc_2,axon_depth_pc_3,axon_depth_pc_4,axon_emd_with_apical_dendrite,axon_exit_distance,axon_exit_theta,axon_extent_x,axon_extent_y,axon_frac_above_apical_dendrite,axon_frac_below_apical_dendrite,axon_frac_intersect_apical_dendrite,axon_max_branch_order,axon_max_euclidean_distance,axon_max_path_distance,axon_mean_contraction,axon_num_branches,axon_soma_percentile_x,axon
== data/wnm/FullMorphMetaData_Master.csv
,predicted_met_type,probability,ccf_soma_location,ccf_soma_location_nolayer,ccf_soma_x,ccf_soma_y,ccf_soma_z,distance_soma_moved_out_of_brain_correction,cre_line,azimuth,altitude,auto_projection_subclass,dend_derived_predicted_subclass,dend_derived_predicted_probability,local_axon_derived_subclass,met_classifier_routing_call
== data/wnm/LocalAxonHistogramLoadings.csv
0.0005784925076301722,0.0007484102581680752,0.004455094299749884,0.007085433851005907,0.010221290855056131,0.020211248395652325,0.03562010709990158,0.057857083565861604,0.07043098894279282,0.09354454110526643,0.10941693980504479,0.1267311448235579,0.139
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && tail -110 scripts/me_umap_embedding.py; sed -n 1,400p scripts/met_types_by_graph.py | grep -n "thresh\|leiden\|resolution\|seed\|n_iter\|percentile\|add_argument\|fields" ; grep -n "0.5\|thresh\|Agglom\|mean" scripts/met_consensus_from_coclustering.py | head -30; grep -n -A14 "umap\|met_types_by_graph\|cocluster" figures/Makefile.example | head -110; sed -n '/def translation_from/,/^def /p;/def plot_lf_vs_feature/,/^def /p' figures/fig_sparse_rrr.py
```

```
#!/usr/bin/env python
from mimetypes import init
from random import seed
from matplotlib.cm import ScalarMappable
import numpy as np
import pandas as pd
import mouse_met_figs.utils as utils
import umap
import feather
import argschema as ags

class UmapParameters(ags.ArgSchema):
    features_file = ags.fields.InputFile(
        description="CSV of ephys or morpho features, with cell specimen id in index_col=0")
    min_dist = ags.fields.Float(default=0.1, allow_none=True, description="min_dist parameter for UMAP")
    n_neighbors = ags.fields.Integer(default=15, allow_none=True, description="n_neighbors parameter for UMAP")
    initial_positions_file = ags.fields.InputFile(
        description="csv with UMAP seeds by initial_positions_feature",
        allow_none=True,
        default=None)
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/exc_vis_manuscript && grep -n "aicc\|AICc\|delta" figures/fig_glm_fits_supplement.py | head -30; grep -n "spearman\|corr\|abs" figures/fig_srrr_methods.py figures/fig_srrr_lf_vs_tx_pc.py figures/fig_resp_gene.py | head -60; grep -n "class\|cv\|r2 \|0\.1" scripts/consolidate_single_feature_cv_results.py | head -20; sed -n 1,110p scripts/combine_data_files_for_glm_lf.py | tail -70
```

```
172:    aicc_df_list = []
176:        df = pd.read_csv(os.path.join(args["glm_results_dir"], f"{sc}_aicc_loglik.csv"),
179:        aicc_df_list.append(df)
191:    all_aicc_df = pd.concat(aicc_df_list)
192:    all_aicc_df = all_aicc_df.pivot(index=["subclass", "region"], columns="model_type", values="AICc")
193:    all_aicc_df["subclass_name"] = [SUBCLASS_NAMES[sc] for sc in all_aicc_df.reset_index()["subclass"]]
195:    all_aicc_df["delta_surf_null"] = all_aicc_df["surface"] - all_aicc_df["null"]
196:    all_aicc_df["delta_lf_null"] = all_aicc_df["lf"] - all_aicc_df["null"]
197:    all_aicc_df["delta_full_null"] = all_aicc_df["full"] - all_aicc_df["null"]
198:    all_aicc_df["region_category"] = [REGION_CATEGORY_LOOKUP[r]
199:        for r in all_aicc_df.index.get_level_values("region")]
201:    all_loglik_df = pd.concat(aicc_df_list)
207:    best_models = all_aicc_df[model_type_cols].idxmin(axis=1)
figures/fig_srrr_methods.py:11:from scipy.stats import spearmanr
figures/fig_srrr_methods.py:61:    sp_corrs = spearmanr(gene_lf["ephys"], gene_lf["morph"]).statistic
figures/fig_srrr_methods.py:62:    if np.isscalar(sp_corrs):
figures/fig_srrr_methods.py:63:        sp_corrs = np.array([[sp_corrs]])
figures/fig_srrr_methods.py:65:        sp_corrs = sp_corrs[:gene_lf["ephys"].shape[1], gene_lf["ephys"].shape[1]:]
figures/fig_srrr_methods.py:66:        sp_corrs = np.reshape(sp_corrs, (gene_lf["ephys"].shape[1], gene_lf["morph"].shape[1]))
figures/fig_srrr_methods.py:67:    sns.heatmap(np.abs(sp_corrs).T, square=True, vmin=0, vmax=1, cmap="Reds",
[... 98 more lines not kept]
```

**Agent**

I've read enough to write. I'm generating the YAML from a script so the shared method text stays identical across claims and the quoting is always valid.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/gen && cat > $TMPDIR/gen/gen.py <<'EOF'
import sys, yaml
COMMIT="7f187ac1efdc0d81b18b5d539fa602b3bae1a550"
HEAD=open(sys.argv[1]).read()
C=[]
def S(p,test=None,rel=None,about=None,stat=None,corr=None,n=None):
    d={}
    if about: d['about']=about
    if test: d['test']=test
    if stat: d['statistic']=stat
    d['p']=p
    if rel: d['p_relation']=rel
    if corr: d['corrected']=corr
    if n: d['n']=n
    return d
def E(q,v,t=None,u=None):
    d={'quantity':q,'value':v}
    d['tolerance']=round(abs(v)*0.1,6) if t is None else t
    if u: d['unit']=u
    return d
def add(id,statement,source,quote=None,criterion=None,data=None,where=None,stats=None,exp=None,dep=None,inferred=None):
    d={'id':id,'statement':statement,'source':source}
    if quote: d['quote']=quote
    if inferred: d['inferred']=inferred
    if stats: d['statistics']=stats
    if data: d['data']=data
    if where: d['where']=where
    if dep: d['depends_on']=dep
    if exp: d['expected']=exp
    if criterion: d['criterion']=' '.join(criterion.split())
    C.append(d)
GH=f"GitHub AllenInstitute/exc_vis_manuscript, commit {COMMIT}"
WNM=f"Brain Image Library doi:10.35077/g.1177 (whole-neuron reconstructions); the projection matrix, axon features and predicted MET-types computed from them in {GH}, data/wnm"
PSM=f"Brain Image Library doi:10.35077/g.1177 (Patch-seq dendritic reconstructions); the morphological features computed from them in {GH}, data/patchseq"
TX=f"NeMO archive, https://data.nemoarchive.org/other/grant/aibs_internal/zeng/transcriptome/scell/PATCHseq/mouse/raw/ (Patch-seq transcriptomes, as the Data availability section gives it); derived tables in {GH}, derived_data"
LAB=("Cells are grouped by MET-type label (assigned or inferred; Supplementary Table 1, or "
     "derived_data/inferred_met_types.csv, column inferred_met_type, in the paper's code).")
SW=("Sweeps and features as in the header (Common electrophysiology method), under both sweep-quality readings.")
def KW(group,rest):
    return (f"{LAB} {SW} A Kruskal-Wallis test across the {group}, then post-hoc Dunn tests "
     "(Methods, Statistics and research design), with P values adjusted by Benjamini-Hochberg (same "
     "section). The code adjusts by Holm (stats_prop_for_mets in figures/fig_ephys_supplement_it.py); that "
     f"is shown as a variant. {rest}")
IT="ten IT MET-types"; NON="seven ET, NP, CT and L6b MET-types"
R="Results, "
# ---------- dataset
add('patchseq-cell-count',"The Patch-seq dataset holds 1,528 excitatory neurons of the mouse visual cortex with electrophysiological recordings.",
 R+"Integrated taxonomy of MET excitatory neuron types, paragraph 1; Methods, Assessing mapping quality",
 "Patch-seq recordings of excitatory neurons ( n = 1,528) were included in this study",
 exp=[E('Patch-seq neurons with electrophysiology',1528)],
 criterion="Count of distinct cells (not files) with intracellular recordings. Reproduced when it is within tolerance. Any difference from 1,528 is reported.")
add('fig2g-3g-met-type-counts',"The Patch-seq cells with electrophysiology fall into 17 MET-types, whose sizes the legends of Figures 2g and 3g give (from 10 L6 IT-3 cells to 311 L5 ET-3 cells).",
 "Figure 2g and 3g legends; "+R+"Integrated taxonomy of MET excitatory neuron types, paragraph 3",
 "n = 42 L5 ET-1 Chrna6 cells, 83 L5 ET-2 cells, 311 L5 ET-3 cells, 35 L5 NP cells, 102 L6b cells, 255 L6 CT-1 cells and 53 L6 CT-2 cells",
 data='with_labels',
 exp=[E('MET-types',17,0)]+[E(k+' cells',v) for k,v in [('L2/3 IT',105),('L4 IT',100),('L4/L5 IT',146),('L5 IT-1',61),('L5 IT-2',16),('L5 IT-3',12),('L6 IT-1',29),('L6 IT-2',53),('L6 IT-3',10),('L5/L6 IT Car3',24),('L5 ET-1 Chrna6',42),('L5 ET-2',83),('L5 ET-3',311),('L5 NP',35),('L6b',102),('L6 CT-1',255),('L6 CT-2',53)]],
 criterion=LAB+""" Counted among the dataset's cells. The number of types is a count of categories, so its tolerance is
 zero. Reproduced when there are 17 types and every count is within 10%; partially reproduced when the 17
 types are present and at least 12 counts are. The legends' counts sum to 1,437, which agrees with 384
 assigned and 1,053 inferred labels (Results); the Methods give 1,090 inferred labels, which does not.""")
# ---------- IT ephys
add('l23-it-higher-rheobase',"L2/3 IT neurons have a significantly higher rheobase than every other IT MET-type except L5/L6 IT Car3.",
 R+"IT MET-types, paragraph 4; Figure 2g; Extended Data Fig. 5a",
 "the f–I curves of L2/3 IT neurons had significantly higher rheobases than other MET-types (Kruskal–Wallis test P = 8.65 × 10 −47 , post-hoc Dunn tests P = 0.00182 or less) apart from L5/L6 IT Car3 neurons",
 data='with_labels',stats=[S(8.65e-47,'Kruskal-Wallis test',about='rheobase across IT MET-types'),S(0.00182,"post-hoc Dunn's test",about='L2/3 IT against each other IT MET-type apart from L5/L6 IT Car3, largest P (printed "or less")')],
 criterion=KW(IT,"""Rheobase is the amplitude of the smallest depolarizing 1 s step with a spike. Reproduced when the
 Kruskal-Wallis test has p < 0.05 and L2/3 IT is higher, with adjusted Dunn p < 0.05, than all eight types
 other than L5/L6 IT Car3; partially reproduced for five to seven of the eight. "Higher" is judged on group
 means, which the figure shows."""))
add('l23-it-car3-rheobase-similar',"The rheobase of L2/3 IT neurons does not differ significantly from that of L5/L6 IT Car3 neurons.",
 R+"IT MET-types, paragraph 4; Extended Data Fig. 5a","apart from L5/L6 IT Car3 neurons (post-hoc Dunn P = 0.607)",
 data='with_labels',stats=[S(0.607,"post-hoc Dunn's test",about='L2/3 IT against L5/L6 IT Car3',n='105 L2/3 IT and 24 L5/L6 IT Car3 cells')],
 criterion=KW(IT,"""A claim of absence, judged on the Dunn test of L2/3 IT against L5/L6 IT Car3 for rheobase.
 Reproduced when its adjusted p is 0.05 or more; not reproduced when it is below. The difference of the group means
 is reported either way."""))
add('ed5b-it-subthreshold-depth-gradient',"From L2/3 to L5, IT MET-types show increasing membrane time constant and hyperpolarization-induced sag with cortical depth.",
 R+"IT MET-types, paragraph 4; Extended Data Fig. 5b",
 "IT MET-types from L2/3 to L5 showed a consistent increase in several subthreshold properties (for example, membrane time constant and hyperpolarization-induced sag) with depth in the cortex",
 data='with_labels',
 criterion=LAB+" "+SW+""" The paper names no test of the trend, so two readings are named, for the time constant and the
 sag, over L2/3 IT, L4 IT, L4/L5 IT, and L5 IT-1 and L5 IT-2 (taken together as L5); L5 IT-3 Pld5 is the exception the
 sentence itself makes. (a) The group means, as Extended Data Fig. 5b plots them, rise at each of the three steps;
 (b) the Spearman correlation (the Methods' default) of the cells' values with the order of the four groups is positive
 with p < 0.05. Reproduced when both properties hold under one reading; partially reproduced when one
 property does.""")
add('ed5b-l5it3-like-l6it',"L5 IT-3 Pld5 is the exception to the depth trend, with input resistance, membrane time constant and sag closer to those of L6 IT MET-types.",
 R+"IT MET-types, paragraph 4; Extended Data Fig. 5b",
 "except for L5 IT-3 Pld5, which had input resistance, membrane time constant and sag values closer to L6 IT MET-types",
 data='with_labels',
 criterion=LAB+" "+SW+""" No test is given, so the comparison is of the group means that Extended Data Fig. 5b plots. For
 each property, the distance of the L5 IT-3 Pld5 mean from the mean of the L6 IT-1, L6 IT-2 and L6 IT-3 group means,
 against its distance from the mean of the L5 IT-1 and L5 IT-2 group means. Reproduced when the first is smaller for
 all three properties; partially reproduced for one or two. The group has 12 cells, so a bootstrap interval is
 reported with it.""")
RT="""L6 IT cells are L6 IT-1, L6 IT-2, L6 IT-3 and L5/L6 IT Car3. The sweep is the cell's subthreshold long-square sweep of
 largest positive amplitude (find_subthresh_depol_rise_time.py and fit_subthresh_hump.py, both reading the table of
 fit_subthresh_time_constants.py). The steady state is the mean voltage of the last 100 ms of the step."""
KW6=("A Kruskal-Wallis test across the four types, then Dunn tests adjusted by Benjamini-Hochberg (Methods, Statistics "
 "and research design); the code's Holm adjustment (plot_l6it_ephys_property in figures/fig_met_it.py) is a variant.")
add('fig2i-car3-faster-rise',"L5/L6 IT Car3 neurons have faster rise times during depolarizing current steps than L6 IT-1 and L6 IT-2 neurons.",
 R+"IT MET-types, paragraph 5; Figure 2i, left","They exhibited faster rise times during depolarizing current steps",
 data='with_labels',stats=[S(5.529e-6,'Kruskal-Wallis test',about='rise times across the four L6 IT MET-types',n='29 L6 IT-1, 51 L6 IT-2, 9 L6 IT-3 and 23 L5/L6 IT Car3 cells'),
  S(1.446e-5,"post-hoc Dunn's test",about='L6 IT-1 against L5/L6 IT Car3',corr='adjusted for multiple comparisons'),S(1.632e-5,"post-hoc Dunn's test",about='L6 IT-2 against L5/L6 IT Car3',corr='adjusted for multiple comparisons')],
 criterion=LAB+" "+SW+" "+RT+""" The rise time is the interval between the first crossings of 10% and 90% of the change from
 baseline (mean of the 100 ms before the step) to steady state (Fig. 2h legend and the first script). """+KW6+""" Reproduced when
 the Kruskal-Wallis p < 0.05 and Car3 has a shorter mean rise time than both L6 IT-1 and L6 IT-2 with adjusted
 p < 0.05; partially reproduced for one of the two.""")
add('fig2i-car3-larger-hump',"L5/L6 IT Car3 neurons have larger depolarizing humps just below spike threshold than L6 IT-1 and L6 IT-2 neurons.",
 R+"IT MET-types, paragraph 5; Figure 2i, right","a number of these neurons also exhibited large depolarizing ‘humps’ at potentials just below the action potential firing threshold",
 data='with_labels',stats=[S(0.000572,'Kruskal-Wallis test',about='hump amplitudes across the four L6 IT MET-types',n='29 L6 IT-1, 51 L6 IT-2, 9 L6 IT-3 and 23 L5/L6 IT Car3 cells'),
  S(0.00355,"post-hoc Dunn's test",about='L6 IT-1 against L5/L6 IT Car3',corr='adjusted for multiple comparisons'),S(0.000457,"post-hoc Dunn's test",about='L6 IT-2 against L5/L6 IT Car3',corr='adjusted for multiple comparisons')],
 criterion=LAB+" "+SW+" "+RT+""" The hump amplitude is the largest voltage during the step minus the steady state
 (fit_subthresh_hump.py). """+KW6+""" Reproduced when the Kruskal-Wallis p < 0.05 and Car3 has a larger mean amplitude than
 both L6 IT-1 and L6 IT-2 with adjusted p < 0.05; partially reproduced for one of the two.""")
add('car3-hump-timing',"In L5/L6 IT Car3 neurons the time of the hump often corresponds to the time of the first action potential at rheobase.",
 R+"IT MET-types, paragraph 5; Figure 2h","The timing of this hump frequently corresponded to the timing of the first action potential at rheobase",
 data='with_labels',
 criterion=LAB+" "+SW+" "+RT+""" The hump latency is the time from step onset to the largest voltage; the rheobase latency
 is that of the first spike in the rheobase sweep (fit_subthresh_hump.py). The paper gives neither a test nor a limit for
 "corresponded", and does not say which cells count as having a hump. Readings over Car3 cells, (a) the Spearman
 correlation (the Methods' default) of the two latencies is positive with p < 0.05; (b) the same among the Car3 cells whose
 hump amplitude is above the Car3 median. Reproduced when one holds. The median absolute difference of the
 latencies is reported.""")
# ---------- UMAP
UM="""The features are the z-scored sparse principal components (Methods, Electrophysiology feature analysis). The code embeds
 them with UMAP, min_dist 0.1 and 15 neighbours, started at the transcriptomic UMAP's median position of each cell's T-type
 (figures/Makefile.example; me_umap_embedding.py). Readings, (a) that embedding, and (b) the default start, since the start in (a)
 brings in the T-types."""
add('fig2b-it-ephys-umap-overlap',"In the electrophysiology UMAP, IT T-types are biased towards different but overlapping regions of one large island.",
 R+"IT MET-types, paragraph 1; Figure 2b","T-types appear biased towards different but overlapping regions of a single, large island",
 data='with_labels',
 criterion="Cells are labelled with their T-type (Supplementary Table 1). "+UM+""" The paper judges the figure by eye, so a measure is fixed
 here. For each IT cell, the share of its 15 nearest IT neighbours in the embedding with its own T-type, against the mean of 1,000 shuffles of
 the labels. Reproduced when the mean share is above the shuffles' 95th percentile (biased) and below 0.5 (overlapping) under both readings.""")
add('fig3b-ephys-umap-np-l6b',"In the electrophysiology UMAP, L5 NP neurons form a separate island, while L6b neurons lie in the region occupied mostly by IT neurons.",
 R+"ET, NP, CT and L6b MET-types, paragraph 1; Figure 3b","L6b neurons were found among the region of the UMAP occupied mostly by IT neurons, whereas L5 NPs were located on a separate island",
 data='with_labels',
 criterion=LAB+" "+UM+""" The paper judges the figure by eye, so a measure is fixed here, on each cell's 15 nearest neighbours in the
 embedding. Reproduced when, under both readings, the median L5 NP cell has mostly L5 NP neighbours, and the median L6b cell has more IT
 neighbours than ET, NP and CT neighbours together; partially reproduced when one part holds.""")
add('ephys-62-spcs',"Sparse principal component analysis of the electrophysiology yields 62 components from 12 data categories.",
 "Methods, Electrophysiology feature analysis","This yielded 62 sPCs in total from 12 data categories",
 exp=[E('sparse principal components kept',62)],
 criterion="""All 1,528 cells. The categories and their windows follow the Methods (spike shapes and their derivatives for short pulses and
 steps, interspike interval, spike features in time bins across steps at 10 pA intervals from rheobase, subthreshold responses from -90 to -10
 pA in 10 ms bins), as the linked IPFX feature-vector and DRCME sparse PCA code implement them; components above 1% adjusted explained variance
 are kept. The number of components fitted and the sparsity penalty for each category are not in the text or in the paper's repository;
 the defaults of DRCME are used and said to be so. Reproduced when the total is within tolerance.""")
# ---------- non-IT ephys
add('fig3f-ap-width',"L5 ET MET-types have somewhat narrower, and L6b neurons somewhat broader, action potentials than the other ET, NP, CT and L6b MET-types.",
 R+"ET, NP, CT and L6b MET-types, paragraph 2; Figure 3f; Extended Data Fig. 5d",
 "with the L5 ET MET-types having somewhat narrower and L6b having somewhat broader action potentials",
 data='with_labels',
 criterion=KW(NON,"""The width is that of the first spike at rheobase, at half height (Methods; ap_1_width_0_long_square in the code). The
 paper gives no P value for it. Reproduced when the mean width of each L5 ET type is below that of L5 NP, L6 CT-1, L6 CT-2 and L6b,
 and L6b has the largest mean of the seven; partially reproduced when one part holds. The tests are reported."""))
add('np-lowest-rheobase',"L5 NP neurons are more excitable, with a significantly lower rheobase than the other ET, CT and L6b MET-types.",
 R+"ET, NP, CT and L6b MET-types, paragraph 2; Figure 3g; Extended Data Fig. 5d",
 "Cells in the L5 NP MET-type were more excitable with a significantly lower rheobase than the other MET-types",
 data='with_labels',stats=[S(5.39e-56,'Kruskal-Wallis test',about='rheobase across the seven MET-types'),S(0.00158,"post-hoc Dunn's test",about='L5 NP against the other types, largest P (printed "≤")')],
 criterion=KW(NON,"""Reproduced when the Kruskal-Wallis p < 0.05 and L5 NP has a lower mean rheobase than all six other types with adjusted
 Dunn p < 0.05; partially reproduced for three to five."""))
add('np-higher-input-resistance',"L5 NP neurons have a higher input resistance than the other ET, CT and L6b MET-types.",
 R+"ET, NP, CT and L6b MET-types, paragraph 2; Extended Data Fig. 5e",
 "L5 NP neurons also had a higher input resistance (Kruskal–Wallis P = 1.22 × 10 −92 , post-hoc Dunn P ≤ 3.35 × 10 −4 )",
 data='with_labels',stats=[S(1.22e-92,'Kruskal-Wallis test',about='input resistance across the seven MET-types'),S(3.35e-4,"post-hoc Dunn's test",about='L5 NP against the other types, largest P (printed "≤")')],
 criterion=KW(NON,"""Reproduced when the Kruskal-Wallis p < 0.05 and L5 NP has a higher mean input resistance than all six other types with
 adjusted Dunn p < 0.05; partially reproduced for three to five."""))
add('np-longer-time-constant',"L5 NP neurons have a longer membrane time constant than the other ET, CT and L6b MET-types.",
 R+"ET, NP, CT and L6b MET-types, paragraph 2; Extended Data Fig. 5e",
 "longer membrane time constant (Kruskal–Wallis P = 3.65 × 10 −25 , post-hoc Dunn P ≤ 0.000281) than the other MET-types",
 data='with_labels',stats=[S(3.65e-25,'Kruskal-Wallis test',about='membrane time constant across the seven MET-types'),S(0.000281,"post-hoc Dunn's test",about='L5 NP against the other types, largest P (printed "≤")')],
 criterion=KW(NON,"""Reproduced when the Kruskal-Wallis p < 0.05 and L5 NP has a longer mean time constant than all six other types with
 adjusted Dunn p < 0.05; partially reproduced for three to five. Cells without a valid fit are left out and counted."""))
add('et-lower-input-resistance',"L5 ET MET-types have lower average input resistances than the L5 NP, L6 CT and L6b MET-types.",
 R+"ET, NP, CT and L6b MET-types, paragraph 2; Extended Data Fig. 5e","whereas L5 ETs had lower average input resistances",
 data='with_labels',
 criterion=LAB+" "+SW+""" The sentence is about averages and names no test. Reproduced when the mean input resistance of each of the three L5
 ET types is below the mean of each of L5 NP, L6 CT-1, L6 CT-2 and L6b; partially reproduced when the mean of all L5 ET cells is below
 each of them but not every ET type is.""")
add('l6b-less-sag',"Hyperpolarization-induced sag is significantly less pronounced in L6b neurons than in the L5 ET, L5 NP and L6 CT MET-types.",
 R+"ET, NP, CT and L6b MET-types, paragraph 2; Extended Data Fig. 5e,f",
 "All these MET-types exhibited hyperpolarization-induced sag, but it was significantly less pronounced in L6b neurons than in the others",
 data='with_labels',stats=[S(3.18e-74,'Kruskal-Wallis test',about='sag across the seven MET-types'),S(7.59e-11,"post-hoc Dunn's test",about='L6b against the other types, largest P (printed "≤")')],
 criterion=KW(NON,"""Reproduced when the Kruskal-Wallis p < 0.05, L6b has a lower mean sag than all six other types with adjusted Dunn
 p < 0.05, and every type's mean sag is above zero; partially reproduced for three to five types."""))
add('l6ct1-vs-ct2-properties',"L6 CT-1 neurons have lower resting potentials, lower input resistances and higher rheobase than L6 CT-2 neurons.",
 R+"ET, NP, CT and L6b MET-types, paragraph 2; Figure 3g; Extended Data Fig. 5d,e",
 "L6 CT-1 neurons could be distinguished from L6 CT-2 neurons by their lower resting potentials (post-hoc Dunn P = 0.0116) and input resistances (post-hoc Dunn P = 7.38 × 10 −5 ) and correspondingly higher rheobase (post-hoc Dunn P = 1.14 × 10 −12",
 data='with_labels',stats=[S(0.0116,"post-hoc Dunn's test",about='resting potential, L6 CT-1 against L6 CT-2',n='255 L6 CT-1 and 53 L6 CT-2 cells'),S(7.38e-5,"post-hoc Dunn's test",about='input resistance, L6 CT-1 against L6 CT-2'),S(1.14e-12,"post-hoc Dunn's test",about='rheobase, L6 CT-1 against L6 CT-2')],
 criterion=KW(NON,"""The resting potential is the code's v_baseline, the mean pre-step voltage of the long-square sweeps, uncorrected for the
 liquid junction potential. The Methods say a bias current holds the cell at the resting potential recorded after break-in; that recorded
 value, if the files hold it, is shown as a variant. Reproduced when all three differences have the stated direction (group means) with
 adjusted Dunn p < 0.05; partially reproduced for one or two."""))
add('fig3i-et-bursting',"L5 ET-1 Chrna6 neurons rarely fire bursts of action potentials, like L5 ET-2 cells and unlike most L5 ET-3 cells.",
 "Discussion, paragraph 3; Figure 3h,i","L5 ET-1 Chrna6 neurons rarely fired bursts of action potentials, unlike most of the L5 ET-3 cells (but like L5 ET-2 cells)",
 data='with_labels',
 criterion=LAB+" "+SW+""" The measure of Fig. 3i, from measure_inst_avg_rates.py and fig_met_non_it.py. Among the rheobase, +30 or +40 pA and +50
 or +60 pA sweeps, the one with the fewest spikes, of those with at least two; its maximum instantaneous rate is the inverse of its shortest interval between
 spike thresholds. The paper gives no limit for a burst. Readings, (a) the maximum instantaneous rate is higher in L5 ET-3 than in L5 ET-1 and
 in L5 ET-2 by Kruskal-Wallis and Dunn tests (Benjamini-Hochberg, p < 0.05), the test of the Methods; (b) with a burst taken as a rate above 100
 spikes/s (a common convention, not the paper's), more than half of L5 ET-3 cells and fewer than half of L5 ET-1 and of L5 ET-2 cells burst.
 Reproduced when both hold; partially reproduced when one does. The fractions at 50, 150 and 200 spikes/s are reported.""")
# ---------- with gene expression
SR="""Sparse reduced-rank regression per subclass (Methods, Sparse RRR), on log-transformed expression of the subclass's highly variable genes and the
 z-scored features kept by single-feature elastic net fits with cross-validated R2 > 0.1; rank, alpha and lambda are chosen by 10-fold
 cross-validation, with 15% of cells, stratified by MET-type, held out (subclass_sparse_rrr_cv_holdout.R)."""
SR2=""" The sign of a latent factor is arbitrary (Extended Data Fig. 12 legend), so directions are given relative to the paper's bi-plots."""
add('fig4i-l23-ap-width-elf1',"In L2/3 IT neurons, the first electrophysiology latent factor calculated from gene expression explains action potential width, higher values going with narrower action potentials.",
 R+"Transcriptomic variation and cross-modal correspondence, paragraph 5; Figure 4i,j",
 "variation in the action potential width of L2/3 IT neurons could be explained well by the first electrophysiology latent factor (L2/3 IT E-LF-1; Fig. 4i ), with higher latent factors predicting narrower action potentials",
 data='with_inputs',
 criterion=SR+SR2+""" The latent factor is computed from expression, and the width is the mean over the spikes of the rheobase sweep
 (ap_mean_width_0_long_square in fig_sparse_rrr.py). Readings, (a) the published weights (derived_data/sparse_rrr_fits_with_selected_hyperparams_holdout.h5); (b)
 a refit. No statistic is given, so reproduced when the Spearman correlation (the Methods' default) of factor and width is negative with p
 < 0.05 over all L2/3 IT cells under one reading, with the sign in (b) set so that E-LF-1 matches (a). The correlation in held-out cells is reported.""")
add('fig4k-l23-elf1-projection-signature',"In L2/3 IT neurons, the first electrophysiology latent factor is associated with a gene signature that separates VISal-projecting from VISpm-projecting cells.",
 R+"Transcriptomic variation and cross-modal correspondence, paragraph 5; Figure 4k",
 "this latent factor was associated with a projection-related gene signature of L2/3 IT neurons observed in a previous study",
 data='elsewhere',where=TX+"; expression and gene lists of reference 47 (Kim et al. 2020) in data/kim_et_al_2020 there",
 criterion=SR+""" The signature is the first of 20 principal components of 838 genes (log fold change > 1, adjusted p < 0.05, from either of two analyses) in
 345 cells of reference 47, onto which the L2/3 IT Patch-seq cells are projected (Methods, Calculation of VISpm-projecting versus VISal-projecting
 transcriptomic signature; callaway_ps_pcs.py). No statistic is given. Reproduced when the Spearman correlation of E-LF-1 with that component
 has p < 0.05.""")
add('fig4l-l6b-input-resistance-elf1',"In L6b neurons, input resistance is closely related to the first electrophysiology latent factor calculated from gene expression.",
 R+"Transcriptomic variation and cross-modal correspondence, paragraph 6; Figure 4l,m",
 "Other electrophysiological properties of certain subclasses had close relationships with specific latent factors, such as L6b E-LF-1 and input resistance",
 data='with_inputs',
 criterion=SR+SR2+""" Readings, (a) the published weights (derived_data/sparse_rrr_fits_with_selected_hyperparams_holdout.h5); (b) a refit. The text states no
 direction or statistic. Reproduced when the Spearman correlation (the Methods' default) of the factor and input resistance over L6b cells has p
 < 0.05 under one reading. As in Fig. 4m, the mean responses to -90 pA steps in bins of E-LF-1 with edges -2.5, -1, 0.5 and 2 are shown.""")
add('fig4h-srrr-similar-performance',"Within a subclass, sparse RRR predicts electrophysiological and morphological features about equally well, and performance on held-out cells is similar to the cross-validated estimates.",
 R+"Transcriptomic variation and cross-modal correspondence, paragraph 3; Figure 4h",
 "the sparse RRR procedure had similar performance for electrophysiological and morphological features within a subclass; we also observed that performance on the held-out test datasets were generally similar to the cross-validated estimates",
 data='with_inputs',
 criterion=SR+""" R2 is the total over features; the held-out value is as in holdout_r2 of fig_sparse_rrr.py, for the six subclasses of Fig. 4b-g. The
 paper defines no limit for "similar" and prints no values, so a measure is fixed here. Reproduced when, in at least four of the six
 subclasses, the two modalities' cross-validated R2 differ by no more than 0.05, and at least eight of the twelve held-out values lie within 0.05 of
 their cross-validated value; partially reproduced when one part holds. All values are reported.""")
add('fig4h-srrr-poor-car3-np',"Sparse RRR performs poorly for the L5/L6 IT Car3 and L5 NP subclasses.",
 R+"Transcriptomic variation and cross-modal correspondence, paragraph 3; Figure 4h","the performance of sparse RRR was poor for the L5/L6 IT Car3 and L5 NP subclasses",
 data='with_inputs',
 criterion=SR+""" Cross-validated R2 for the eight subclasses, as in Fig. 4h. Reproduced when, for both modalities, Car3 and L5 NP have the two lowest values;
 partially reproduced when that holds for one modality.""")
add('ed12d-latent-factors-correlated',"Within a subclass, latent factors found separately for electrophysiology and morphology are often correlated with each other.",
 R+"Transcriptomic variation and cross-modal correspondence, paragraph 3; Extended Data Fig. 12d",
 "within a subclass, the latent factors identified for each modality often were correlated with each other",
 data='with_inputs',
 criterion=SR+""" Spearman correlations between the electrophysiology and morphology latent factors, both calculated from gene expression (Extended Data
 Fig. 12d legend; fig_srrr_methods.py). "Often" is not defined. Reproduced when, in at least half of the subclasses shown, at least one pair of
 factors correlates with Benjamini-Hochberg p < 0.05.""")
add('ed14c-latent-factors-tx-pcs',"Sparse RRR latent factors are often correlated with the transcriptomic principal components of the reference taxonomy.",
 R+"Transcriptomic variation and cross-modal correspondence, paragraph 4; Extended Data Fig. 14c",
 "Sparse RRR latent factors often were correlated with Tx PCs",
 data='with_inputs',
 criterion=SR+""" The components come from PCA of the reference dissociated cells of each subclass, onto which Patch-seq cells are projected (Methods,
 Dimensionality reduction for continuous transcriptomic variation). Spearman correlations as in fig_srrr_lf_vs_tx_pc.py. "Often" is not defined. Reproduced when
 more than half of the latent factors correlate with at least one component with Benjamini-Hochberg p < 0.05.""")
# ---------- MET-type definition
add('met-types-17-clusters',"Community detection on 389 cells with all three data modalities gives 17 MET-types; 384 cells are assigned and five are not.",
 R+"Integrated taxonomy of MET excitatory neuron types, paragraph 3; Methods, MET-type definition",
 "This procedure resulted in 384 cells being assigned to 17 MET-types",
 data='with_inputs',exp=[E('MET-types',17),E('cells assigned',384)],
 criterion="""As the Methods, MET-type definition. Consensus electrophysiology and morphology clusters; a graph of cells and T-type by ME-type nodes, with cells
 joined by the top 1%, 1.5% or 2% of average correlations; Leiden community detection with 20 seeds per cut-off; consensus over the 60 runs; cells
 with an average co-clustering rate of 50% or less left out. The code adds a resolution of 1.0, a minimum edge weight of 0.05, a cell weight factor of 2 and
 the seeds (met_types_by_graph.py). Reproduced when both numbers are within tolerance.""")
add('t-types-map-to-single-met-type',"Nearly all T-types are strongly associated with a single MET-type; L4 IT Rspo1, L6 IT Car3 and L5 ET Chrna6 correspond nearly one to one, and only four L6 IT and two L5 ET T-types split.",
 "Methods, MET-type definition, paragraph 2; Figures 2d and 3d","We observed that nearly all T-types were strongly associated with a single MET-type",
 data='elsewhere',where=GH+", derived_data/inferred_met_types.csv (also the paper's Supplementary Table 1)",
 criterion="""On the 384 cells whose MET-type was assigned by clustering (column met_type), not inferred, since inferred labels follow the T-type. For each T-type, the
 share of its cells in its commonest MET-type. Reproduced when that share is at least 0.9 for at least 80% of the T-types other than the six the Methods list as split,
 and L4 IT VISp Rspo1, L6 IT VISp Car3 and L5 ET VISp Chrna6 each have a share of at least 0.9 in L4 IT, L5/L6 IT Car3 and L5 ET-1 Chrna6. The
 paper gives no limit for "strongly"; 0.9 is fixed here, and other values are shown.""")
add('high-consistency-mapping',"Of the 1,528 Patch-seq cells, 1,277 map to T-types with high consistency.",
 "Methods, Assessing mapping quality","Of these cells ( n = 1,277) mapped to T-types with ‘high consistency’",
 data='elsewhere',where=TX,exp=[E('cells mapped with high consistency',1277)],
 criterion="""Mapping and quality classes as in the Methods (Mapping to the VISp reference taxonomy; Assessing mapping quality), which take the limits on correlation and
 Kullback-Leibler divergence from reference 4 (Gouwens et al.). Reproduced when the count is within tolerance.""")
add('ed1-chrna6-line-patchseq',"In the Patch-seq dataset, 22 of 24 neurons from Chrna6-IRES2-FlpO mice map to the L5 ET VISp Chrna6 T-type.",
 R+"WNMs of predicted ET, NP, CT and L6b MET-types, paragraph 2; Extended Data Fig. 1",
 "in the Patch-seq dataset, 22 out of 24 neurons from the Chrna6 -IRES2-FlpO mice mapped to the L5 ET VISp Chrna6 T-type",
 data='with_labels',exp=[E('Chrna6 T-type cells from the Chrna6 line',22),E('cells from the Chrna6 line',24)],
 criterion="""Cells whose donor genotype contains Chrna6-IRES2-FlpO (from the dataset if it gives genotypes, otherwise Supplementary Table 1), by T-type label. Reproduced
 when both counts are within tolerance.""")
add('ed4-car3-lateral',"Only the L5/L6 IT Car3 MET-type is distributed over visual cortex differently from the sampled cells as a whole; it is found more often laterally.",
 R+"Integrated taxonomy of MET excitatory neuron types, paragraph 7; Extended Data Fig. 4c",
 "This MET-type was more frequently found in the lateral VISp and lateral higher visual areas (HVAs) such as the lateral VIS",
 data='elsewhere',where=GH+", derived_data/exc_met_flatmap_coords.csv (CCFv3 flat map positions of the Patch-seq cells) and inferred_met_types.csv",
 criterion="""As Extended Data Fig. 4 and flatmap_dist_test.py. A Gaussian kernel density of all pinned cells (n = 1,510 in the legend); for each MET-type, the summed log
 likelihood of its cells against 20,000 random draws of as many cells, one-sided; Benjamini-Hochberg over the 17 types. Reproduced when Car3 alone has adjusted p <
 0.05 and its mean position is lateral to that of all cells; partially reproduced when Car3 is significant but not alone.""")
add('fig2j-car3-ion-channels',"L5/L6 IT Car3 cells express Trpc3, Trpc5 and Trpc6, unlike L6 IT-1 cells, and lack Cacna1a, Kcnc4 and Kcnf1, which the L6 IT MET-types express.",
 R+"IT MET-types, paragraph 5; Figure 2j",
 "L5/L6 IT Car3 cells expressed different ion channels compared with L6 IT-1 cells, including several Trpc channels ( Trpc3 , Trpc5 and Trpc6 ; Fig. 2j ). L5/L6 IT Car3 cells did not express genes for P/Q-type calcium channels ( Cacna1a ), Kv3.4 channels ( Kcnc4 ) or Kv5.1 channels ( Kcnf1 ) unlike the L6 IT MET-types",
 data='elsewhere',where=TX+"; reference cells of Tasic et al. (reference 16)",
 criterion="""scrattch.hicat differential expression with q.diff.th = 0, keeping genes found in both the reference and the Patch-seq data (Methods, Differential gene
 expression analysis; ref_de_ion_channels.R). The legend compares Car3 with L6 IT-1, while the code's Patch-seq pair is L6 IT-2 against Car3. Readings, (a) L6
 IT-1; (b) L6 IT-2. Reproduced when, under one reading, all six genes are differentially expressed in the stated direction; partially reproduced for
 three to five.""")
add('ed15-l23-pc1-activity-genes',"The first transcriptomic principal component of L2/3 IT neurons is highly correlated with activity-dependent gene expression.",
 R+"Transcriptomic variation and cross-modal correspondence, paragraph 4; Extended Data Fig. 15b",
 "the first Tx PC of L2/3 IT neurons did not have a latent factor counterpart but was highly correlated with activity-dependent gene expression",
 data='elsewhere',where=GH+", derived_data/exc_response_gene_pcs.csv and derived_data/ref_tx_pca_results (computed on the reference cells of Tasic et al., reference 16)",
 criterion="""Spearman correlation (fig_resp_gene.py) over the reference L2/3 IT cells of transcriptomic PC-1 with the first component of the 108 visual-response genes
 (Extended Data Fig. 15a legend). Reproduced when its absolute value is above 0.7, the legend's limit for a high correlation in panel d.""")
add('ed15e-activity-genes-higher-patchseq',"Several activity-dependent genes, such as Fos, Fosb and Npas4, are expressed more in Patch-seq cells than in the reference dissociated cells.",
 R+"Transcriptomic variation and cross-modal correspondence, paragraph 4; Extended Data Fig. 15e,f",
 "Several activity-dependent genes (for example, Fos , Fosb and Npas4 ) exhibited increased expression in Patch-seq cells compared with the reference dissociated dataset",
 data='elsewhere',where=TX+"; reference cells of Tasic et al. (reference 16)",
 criterion="""Mean log expression per subclass in the two datasets (Extended Data Fig. 15e legend). Reproduced when Fos, Fosb and Npas4 are each higher in the Patch-seq data
 in at least six of the eight subclasses; partially reproduced for one or two genes. The legend's "consistently across subclasses" gives no number; six is
 fixed here.""")
# ---------- Patch-seq morphology
add('met-type-morphology-classifier',"A random forest trained on dendritic and soma features predicts the MET-type of held-out Patch-seq cells with more than 90% accuracy.",
 R+"Integrated taxonomy of MET excitatory neuron types, paragraph 4; Extended Data Fig. 3c (cited in the text as Extended Data Fig. 2)",
 "Application of this classifier to the data excluded from training showed that MET-types could be predicted with more than 90% accuracy",
 data='elsewhere',where=PSM,
 criterion="""Classifiers per projection class with the aggregate classes and second-stage classifiers of the Methods (Training MET-type classifiers), cross-validated. The
 hyperparameters are in Supplementary Table 5 (not supplied here), and the code of this classifier is not in the repository. Open points and readings. The accuracy, (a)
 over all held-out cells, (b) the mean over MET-types; the classifier, (c) the class-specific set above, (d) one classifier over all types, as the sentence
 reads. Reproduced when (a) or (b) exceeds 0.90 with (c) or (d); all four are shown. MET-types with three or fewer cells are left out (Results, WNMs of predicted IT MET-types).""")
add('fig2k-car3-apical',"L5/L6 IT Car3 neurons have smaller apical dendrites than other L6 IT cells, with a vertical bias towards the white-matter side of the soma.",
 R+"IT MET-types, paragraph 5; Figure 2k",
 "could also be distinguished morphologically from other L6 IT cells by their smaller apical dendrites with a vertical bias towards the white-matter side of the soma",
 data='elsewhere',where=PSM,
 criterion="""Unnormalized features apical_dendrite_max_path_distance and apical_dendrite_bias_y (plot_l6it_morph_scatter in fig_met_it.py). No test is given; Kruskal-Wallis and
 Dunn tests (Methods) are used. Reproduced when Car3 has a shorter maximum path distance and a lower vertical bias (towards white matter) than L6 IT-1, L6 IT-2 and
 L6 IT-3, with Benjamini-Hochberg p < 0.05 against at least L6 IT-1 and L6 IT-2, and its median bias is towards white matter; partially reproduced for one of the two features.""")
add('fig4n-o-l6ct-morphology-latent-factors',"In L6 CT neurons, the first morphology latent factor calculated from gene expression predicts the maximum apical path distance, and the second predicts cortical depth.",
 R+"Transcriptomic variation and cross-modal correspondence, paragraph 6; Figure 4n,o",
 "the maximum path distance in the apical dendrite could be predicted well by L6 CT M-LF-1 (Fig. 4n ), whereas L6 CT M-LF-2 was predictive of cortical cell depth",
 data='elsewhere',where=PSM+"; "+TX,
 criterion=SR+""" Latent factors from expression, with the published weights. No statistic is given. Reproduced when M-LF-1 correlates with maximum apical path distance, and M-LF-2 with
 soma depth, each with Spearman p < 0.05; partially reproduced for one.""")
# ---------- WNM
TG=""" A target is a CCF leaf structure holding both a branch node and a tip, with cortical layers summed into their area (Methods, Calculating the WNM projection matrix)."""
KWW=""" Kruskal-Wallis and post-hoc Dunn tests with Benjamini-Hochberg adjustment over the VISp neurons' predicted MET-types (Methods; Supplementary Table 4 description). The code of
 these tests is not in the repository and the table was not supplied, so the set of types tested is open. Readings, (a) all predicted types with more than two VISp cells; (b) all types."""
add('wnm-cell-count',"The whole-neuron morphology dataset holds 341 excitatory neurons, 140 of them IT neurons (58 in VISp and 82 in higher visual areas).",
 R+"Integrated taxonomy of MET excitatory neuron types, paragraph 2; Results, WNMs of predicted IT MET-types, paragraph 1",
 "the complete dendritic and axonal morphology of 341 neurons was reconstructed",data='elsewhere',where=WNM,
 exp=[E('whole-neuron morphologies',341),E('IT neurons',140),E('IT neurons in VISp',58),E('IT neurons in higher visual areas',82)],
 criterion="Reproduced when all four counts are within tolerance. The text also gives 202 ET, NP, CT and L6b neurons, which with 140 makes 342, one more than 341.")
add('wnm-it-met-types-visp',"Eight of the ten Patch-seq IT MET-types are found in the whole-neuron dataset, L6 IT-3 only in VISli; L5 IT-1 and L5 IT-3 Pld5 are missing.",
 R+"WNMs of predicted IT MET-types, paragraph 3",
 "we identified eight of the ten Patch-seq-defined IT MET-types in the VISp WNM dataset, although L6 IT-3 was only found in VISli",data='elsewhere',where=WNM,
 exp=[E('IT MET-types predicted',8,0)],
 criterion="""Count of distinct IT labels among predicted MET-types over all areas (a count of categories, so no tolerance), with the soma area of L6 IT-3 cells. Reproduced when
 there are eight and L6 IT-3 occurs only in VISli.""")
add('wnm-chrna6-line-validation',"Of 14 whole neurons from Chrna6-IRES2-FlpO mice, 11 are predicted to be L5 ET-1 Chrna6, although the mouse line was not used in the prediction.",
 R+"WNMs of predicted ET, NP, CT and L6b MET-types, paragraph 2; Extended Data Fig. 1",
 "11 out of 14 neurons reconstructed in the T-type-specific Chrna6 -IRES2-FlpO mice mapped to the L5 ET-1 Chrna6 MET-type",data='elsewhere',where=WNM,
 exp=[E('Chrna6-line neurons predicted L5 ET-1 Chrna6',11),E('Chrna6-line neurons',14)])
add('ed8d-local-axon-classifier',"Local axon morphology alone predicts the predicted MET-type of whole neurons with 70% accuracy.",
 R+"WNMs of predicted IT MET-types, paragraph 5; Extended Data Fig. 8d",
 "We tested how well local axon alone could predict predicted MET-types in the WNM data; the classifier achieved 70% accuracy",data='elsewhere',where=WNM,
 exp=[E('classifier accuracy',0.70)],
 criterion="""Random forest with 25 trees, minimum split 5, minimum leaf 5, maximum depth 30 and balanced weights; five stratified folds, repeated 100 times; types with more than four cells
 (local_axon_predicts_predicted_met_type_confmat.py). Readings, (a) local axon features only, as the text and the Extended Data Fig. 8d legend say; (b) local and ten complete-axon
 features, as the code has it. Accuracy is the mean over folds.""")
add('l23-l4-it-few-targets',"In VISp, predicted L2/3 IT neurons target three higher visual areas on average, and most predicted L4 IT neurons project outside VISp, to one or two.",
 R+"WNMs of predicted IT MET-types, paragraph 6; Figure 2r",
 "Predicted L2/3 IT MET-types sparsely targeted three HVAs on average ... most predicted L4 IT neurons projected outside VISp 16 , 43 , contacting 1–2 HVAs",data='elsewhere',where=WNM,
 exp=[E('mean higher visual areas targeted, L2/3 IT',3,0.5)],
 criterion=TG+""" The tolerance is 0.5 because the text rounds to a whole number. Areas counted are the VIS areas other than VISp, (a) ipsilateral, (b) in both hemispheres. Reproduced when, under
 one reading, the L2/3 IT mean is within tolerance, more than half of L4 IT neurons project outside VISp, and the median number of areas for those is one or two.""")
add('l23-l4-it-rarely-contralateral',"Predicted L2/3 IT and L4 IT neurons in VISp rarely project contralaterally, and L4 IT neurons that do contact only VISp there.",
 R+"WNMs of predicted IT MET-types, paragraph 6; Figure 2r",
 "Like L2/3 ITs, predicted L4 IT neurons rarely projected contralaterally; when they did, they exclusively contacted VISp",data='elsewhere',where=WNM,
 criterion=TG+""" "Rarely" is not defined. Reproduced when fewer than a quarter of the VISp neurons of each type have a contralateral cortical target (a limit fixed here, against "over 50%" for
 L4/L5 IT), and contralateral targets of L4 IT neurons are VISp only; partially reproduced when one part holds.""")
add('l4l5-it-broad-projections',"Predicted L4/L5 IT neurons in VISp project broadly, to 9.33 structures on average, and over half of them project contralaterally.",
 R+"WNMs of predicted IT MET-types, paragraph 7; Figure 2r; Extended Data Fig. 9",
 "targeting 9.33 structures on average ... Over 50% of predicted L4/L5 IT neurons projected contralaterally, most consistently targeting VISp",data='elsewhere',where=WNM,
 exp=[E('mean number of targets, L4/L5 IT',9.33)],
 criterion=TG+""" Readings of the set, (a) VISp neurons, (b) all visual areas. Reproduced when, under one reading, the mean is within tolerance and more than half of the neurons have a contralateral
 target, contralateral VISp being the commonest.""")
add('l5it2-no-contralateral',"Predicted L5 IT-2 neurons in VISp mainly target ipsilateral higher visual areas, always including VISl, and do not project contralaterally.",
 R+"WNMs of predicted IT MET-types, paragraph 7; Figure 2r",
 "They targeted VISl regardless of their visuotopic location. Unlike L4/L5 IT predicted MET-types, VISp L5 IT-2 neurons did not project contralaterally",data='elsewhere',where=WNM,
 criterion=TG+""" Reproduced when every VISp L5 IT-2 neuron targets ipsilateral VISl and none has a contralateral target; partially reproduced when one part holds. The paper gives no test.""")
add('it-axon-fraction-in-visp',"Most IT MET-types in VISp keep 80 to 90% of their axon in ipsilateral VISp, while L4/L5 IT and L5/L6 IT Car3 neurons have more than 50% outside it.",
 R+"WNMs of predicted IT MET-types, paragraph 10; Supplementary Table 4",
 "the bulk of their axons remained in the ipsilateral VISp (80–90%; Supplementary Table 4 ). By contrast, the predicted VISp L4/L5 IT and L5/L6 IT Car3 types had the opposite pattern; more than 50% of their axon projected outside the ipsilateral VISp",data='elsewhere',where=WNM,
 criterion="""Per VISp neuron, the fraction of complete axon in the soma's structure (fraction_of_complete_axon_in_soma_structure in the code's table), averaged by type. The denominator is, (a) total axon
 length, or (b) total projection length in the matrix. Reproduced when, under one reading, L2/3 IT, L4 IT, L5 IT-2, L6 IT and L6b means lie in 0.72 to 0.99 (the range widened by 10% of each
 bound) and the L4/L5 IT and Car3 means are below 0.5; partially reproduced when the second part holds with at least three types of the first.""")
add('ed10-car3-more-contralateral-axon',"Among contralaterally projecting neurons, L5/L6 IT Car3 neurons have a larger share and length of axon in contralateral cortex than L4/L5 IT neurons.",
 "Extended Data Fig. 10d,e legend; Discussion, paragraph 2",
 "Compared with other contralaterally projecting types, such as L4/L5 IT, they had significantly more of their total axon in the contralateral cortex",data='elsewhere',where=WNM,
 stats=[S(0.02,'Kruskal-Wallis test',about='fraction of axon in contralateral cortex, four groups of type by area',n='L4/L5 IT, 8 VISp and 17 HVA cells; L5/L6 IT Car3, 2 VISp and 4 HVA cells'),
  S(0.0162,'Kruskal-Wallis test',about='contralateral axon length, same groups'),
  S(0.0359,"post-hoc Dunn's test",about='fraction, Car3 (HVA) against L4/L5 IT (HVA)'),S(0.0465,"post-hoc Dunn's test",about='length, Car3 (HVA) against L4/L5 IT (HVA)'),S(0.0105,"post-hoc Dunn's test",about='length, Car3 (HVA) against L4/L5 IT (VISp)')],
 criterion="""Cells with axon in contralateral cortex, in four groups (type by VISp or HVA), Kruskal-Wallis then unadjusted Dunn tests at 0.05 (plot_SuppFig_ContraCellTypes.py calls posthoc_dunn without an
 adjustment; the legend gives none). Reproduced when both Kruskal-Wallis tests have p < 0.05 and the three reported pairs have p < 0.05 with Car3 higher; partially reproduced for one measure.
 The Methods' Benjamini-Hochberg adjustment is shown as a variant.""")
add('ed10-contralateral-layers',"In contralateral cortex, L4/L5 IT neurons innervate mostly L1 and the L4 and L5 border, and L5/L6 IT Car3 neurons mostly L2/3 and upper L4.",
 R+"WNMs of predicted IT MET-types, paragraph 10; Extended Data Fig. 10f,g",
 "predicted L4/L5 IT neurons strongly innervated L1 and the border region of L4 and L5, whereas predicted L5/L6 IT Car3 neurons more strongly innervated L2/3 and upper L4",data='elsewhere',where=WNM,
 criterion="""Mean laminar profile of contralateral cortical axon by type, aligned to average layers (Extended Data Fig. 10 legend). No test is given, so a comparison is fixed here. Reproduced when the share of
 contralateral axon in L1 is higher for L4/L5 IT, the share in L2/3 is higher for Car3, and the L4/L5 IT profile has a local peak within 100 um of the L4 and L5 border; partially reproduced
 when the first two hold.""")
add('ed6e-hva-local-axon-targets',"IT neurons in higher visual areas have less local axon and more projection targets than their VISp counterparts.",
 R+"WNMs of predicted IT MET-types, paragraph 11; Extended Data Fig. 6e",
 "there was an inverse relationship between the amount of local axon and the number of projection targets across the VISp and HVAs",data='elsewhere',where=WNM,
 criterion="""Per IT MET-type, the Spearman correlation of local axon length with the number of targets, and two-sided Mann-Whitney tests of VISp against HVA for each (Extended Data Fig. 6e legend;
 plot_SuppFig_ITLocalLongRangeScatter.py). The text does not say in how many types it holds. Reproduced when, in at least two of the types with enough cells for the plot, the correlation is
 negative with p < 0.05 or both Mann-Whitney tests have p < 0.05 in the stated direction; partially reproduced for one.""")
add('et1-fewer-targets-than-et2',"Predicted L5 ET-1 Chrna6 neurons have significantly fewer projection targets per neuron than predicted L5 ET-2 neurons, largely because of fewer cortical targets.",
 R+"WNMs of predicted ET, NP, CT and L6b MET-types, paragraph 4; Extended Data Fig. 6",
 "predicted L5 ET-1 Chrna6 neurons had significantly fewer projection targets per neuron on average than predicted L5 ET-2",data='elsewhere',where=WNM,
 stats=[S(3.54e-8,'Kruskal-Wallis test',about='printed after the sentence on cortical targets'),S(0.0125,"post-hoc Dunn's test",about='L5 ET-1 Chrna6 against L5 ET-2')],
 criterion=TG+KWW+""" The P values can be read as tests of (c) all targets or (d) cortical targets. Reproduced when L5 ET-1 has fewer than L5 ET-2, with adjusted p < 0.05, for (c) or (d), and the mean
 difference in cortical targets is more than half of the difference in all targets.""")
add('et2-hypothalamus',"Among L5 ET types, predicted L5 ET-2 neurons more often target the hypothalamus, caudoputamen and pons.",
 R+"WNMs of predicted ET, NP, CT and L6b MET-types, paragraph 4; Figure 3q",
 "predicted L5 ET-2 neurons tended to have a higher proportion of hypothalamus-targeting, caudoputamen-targeting and pons-targeting neurons",data='elsewhere',where=WNM,
 stats=[S(0.00585,'Monte-Carlo permutation test',about='proportion of hypothalamus-targeting neurons',corr='Benjamini-Hochberg')],
 criterion=TG+""" Fractions of VISp neurons of each ET type with a target in each division, compared by Monte-Carlo permutation of labels, 10,000 iterations, Benjamini-Hochberg (Supplementary Table 4 description;
 Extended Data Fig. 10c legend for the iterations). The pair behind the P value is not named; (a) L5 ET-2 against L5 ET-3, (b) against L5 ET-1. Reproduced when L5 ET-2 has the highest fraction for all three
 and the hypothalamus test has p < 0.05 under (a) or (b); partially reproduced for the fractions alone.""")
add('l6ct-fewer-targets-than-et',"Predicted L6 CT-1 and L6 CT-2 neurons have significantly fewer targets than all L5 ET types.",
 R+"WNMs of predicted ET, NP, CT and L6b MET-types, paragraph 6; Supplementary Table 4",
 "The L6 CT-1-predicted and CT-2-predicted MET-types had significantly fewer targets than all L5 ET-types",data='elsewhere',where=WNM,
 stats=[S(8.49e-13,'Kruskal-Wallis test',about='number of targets across MET-types'),S(8.16e-4,"post-hoc Dunn's test",about='L6 CT types against L5 ET types, largest P (printed "≤")')],
 criterion=TG+KWW+""" Reproduced when all six pairs of an L6 CT with an L5 ET type have fewer targets in the CT type with adjusted p < 0.05; partially reproduced for three to five.""")
add('l6ct2-more-lp',"Predicted L6 CT-2 neurons tend to target the lateral posterior nucleus of the thalamus more often than L6 CT-1 neurons.",
 R+"WNMs of predicted ET, NP, CT and L6b MET-types, paragraph 6; Figure 3q",
 "The predicted L6 CT-2 neurons tended to target the lateral posterior nucleus of the thalamus (LP) more frequently than the predicted L6 CT-1 neurons",data='elsewhere',where=WNM,
 criterion=TG+""" The sentence states a tendency and no test. Reproduced when the fraction of VISp neurons targeting ipsilateral LP is higher in L6 CT-2. The Monte-Carlo permutation p of the previous
 comparisons is reported.""")
add('np-few-targets',"Predicted L5 NP neurons, found only in higher visual areas, contact VISp and two to five other visual areas.",
 R+"WNMs of predicted ET, NP, CT and L6b MET-types, paragraph 5","predicted L5 NP neurons contacted the VISp and 2–5 other VIS regions",data='elsewhere',where=WNM,
 criterion=TG+""" Areas other than VISp are counted, (a) ipsilateral, (b) in both hemispheres, and with or without the soma's own area. Reproduced when, under one reading, no L5 NP soma is in VISp, every
 L5 NP neuron targets VISp, and each has two to five other visual areas (counts, so the range is not widened).""")
add('l6b-local-axon-visp-vs-hva',"Predicted L6b neurons in VISp have significantly more local axon than those in higher visual areas.",
 R+"WNMs of predicted ET, NP, CT and L6b MET-types, paragraph 7; Extended Data Fig. 6e",
 "VISp-predicted L6b neurons had significantly more local axon than predicted L6b neurons in HVAs",data='elsewhere',where=WNM,
 stats=[S(0.00487,'Mann-Whitney test',about='local axon length, VISp against HVA L6b neurons',corr='Benjamini-Hochberg false discovery rate')],
 criterion="""Local axon is that within 500 um of the soma (Methods, Generating local morphology). Two-sided Mann-Whitney test. The family of the adjustment is not given; (a) VISp against HVA for all types, on
 local axon length, (b) the same over all morphometric features. Reproduced when VISp is higher with adjusted p < 0.05 under both; partially reproduced when only the unadjusted p is below 0.05.""")
add('l6b-target-number-no-difference',"The number of projection targets does not differ significantly between L6b neurons in VISp and in higher visual areas.",
 R+"WNMs of predicted ET, NP, CT and L6b MET-types, paragraph 7; Extended Data Fig. 6e",
 "There were no significant differences in the number of targets for the VISp-predicted and HVA-predicted L6b neurons",data='elsewhere',where=WNM,
 criterion="""A claim of absence, judged on the two-sided Mann-Whitney test of Extended Data Fig. 6e at 0.05, unadjusted as the code has it. Reproduced when p is 0.05 or more; not reproduced when it is below. The difference
 of medians is reported.""")
# ---------- Fig 5
F5="""Latent factors of whole neurons from the sparse RRR weights applied to the matched dendritic features (Methods, Sparse RRR; sp_rrr_full_morph_latent_factors.csv), for all whole neurons of the subclass
 (VISp and HVA, as fig_wnm_lf.py selects). Two-sided Spearman test; Benjamini-Hochberg over all pairs of latent factor and axon feature in all subclasses with at least 10 cells (fig_wnm_lf.py)."""
def f5(id,st,panel,q,r,p,para,extra=''):
    add(id,st,R+f"Linking multimodal properties across datasets, paragraph {para}; Figure {panel} legend",q,data='elsewhere',where=WNM,
     stats=[S(p,'two-sided Spearman correlation',stat=f"r = {r:.2f}",corr='adjusted for multiple comparisons')],exp=[E('Spearman r',r)],
     criterion=F5+extra+" Reproduced when r is within tolerance and the adjusted p < 0.05; partially reproduced when the sign and significance hold and r is outside it.")
f5('fig5c-l23-local-axon-depth',"In L2/3 IT neurons, the first morphology latent factor correlates negatively with the second principal component of the local axon's depth profile.",'5c',"Correlation between M-LF-1 and depth PC-2 for L2/3 IT WNM neurons (Spearman r = −0.52; adjusted P = 0.000392)",-0.52,0.000392,2)
f5('fig5e-l4l5-local-axon-depth',"In L4 and L5 IT neurons, the second morphology latent factor correlates negatively with the third principal component of the local axon's depth profile.",'5e',"Correlation between M-LF-2 and depth PC-3 for L4 and L5 IT WNM neurons (Spearman r = −0.67; adjusted P = 2.94 × 10 −8 )",-0.67,2.94e-8,2)
f5('fig5g-l23-visual-axon-length',"In L2/3 IT neurons, the first morphology latent factor correlates with the length of axon in visual areas.",'5g',"Correlation between M-LF-1 and length of axon in visual areas for L2/3 IT WNMs (Spearman r = 0.60; adjusted P = 0.000027)",0.60,0.000027,3," The feature is complete_axon_VIS_length; its ipsilateral version is shown as a variant.")
f5('fig5i-l4l5-axon-length',"In L4 and L5 IT neurons, the first morphology latent factor correlates with the total length of the axonal arbor.",'5i',"Correlation between M-LF-1 and length of complete axonal arbor for L4 and L5 IT WNMs (Spearman r = 0.70; adjusted P = 2.55 × 10 − 9 )",0.70,2.55e-9,3)
# ---------- GLM
GL="""Models as in the Methods (Logistic regression models) and glmnet_lf_fitting_subclass.R. VISp neurons, regions targeted by at least four cells of a subclass with at least 10 cells; ridge logistic regression with the
 penalty at the minimum of 5-fold cross-validation (plain logistic regression for a single latent factor); AICc against an intercept-only model. The Methods say "binomial generalized linear models" and do not
 mention the penalty; the code's ridge is followed, since the Methods leave it open, and an unpenalized fit is shown as a variant."""
P6=R+"Predicting projection probabilities from individual cell characteristics, "
add('ed16a-latent-factor-models',"Models of projection probability based on latent factors do better for L4 and L5 IT and L5 ET neurons than for L2/3 IT and L6 CT neurons.",
 P6+"paragraph 2; Extended Data Fig. 16a",
 "Models based on latent factors generally performed better for the L4 and L5 IT and L5 ET subclasses than for the L2/3 IT and L6 CT subclasses",data='elsewhere',where=WNM+"; derived_data/data_for_glm_lf.csv",
 criterion=GL+""" The change in AICc of the latent factor model by subclass. Reproduced when the share of regions with a change below zero, and the median change, both favour L4 and L5 IT and L5 ET over each
 of L2/3 IT and L6 CT; partially reproduced when one of the two measures does.""")
add('ed16c-location-models',"The surface location of a cell in VISp often predicts its projections to cortical regions, especially for L4 and L5 IT and L5 ET neurons.",
 P6+"paragraph 3; Extended Data Fig. 16c",
 "Projections to cortical regions could frequently be predicted by the projected surface location in VISp, especially for the L4 and L5 IT and L5 ET subclasses",data='elsewhere',where=WNM+"; derived_data/data_for_glm_lf.csv",
 criterion=GL+""" The predictors are the three CCF coordinates of the cell's surface position. "Frequently" is not defined. Reproduced when the location model has a lower AICc than the null model for more than half
 of the cortical regions in both L4 and L5 IT and L5 ET, and for a larger share there than in L2/3 IT and L6 CT; partially reproduced when the first part holds.""")
add('ed16d-nearer-regions',"Cells are more likely to project to the cortical regions they lie nearer to, for example medial VISp cells to VISpm.",
 P6+"paragraph 3; Extended Data Fig. 16d,g",
 "we generally observed higher probabilities of projection for locations nearer the target region (Extended Data Fig. 16d,g ): for example, cells in medial VISp were more likely to project to VISpm",data='elsewhere',where=WNM+"; derived_data/data_for_glm_lf.csv",
 criterion=GL+""" For each subclass and higher visual area whose location model beats the null model, the Spearman correlation across cells of the predicted probability with the distance from the cell's surface position to
 the area's centre (a measure fixed here; the paper shows maps). Reproduced when it is negative for at least three quarters of them, and for VISpm the probability rises towards medial VISp.""")
add('ed16f-cortical-best-predicted',"Projections to cortical regions are predicted best, and models of midbrain targets rarely beat the null model by much.",
 "Extended Data Fig. 16f legend",
 "Projections to cortical regions could be predicted the best, followed by CP, zona incerta (ZI), and PG, then thalamus. Models projecting to midbrain structures rarely outperformed the null models by much",data='elsewhere',where=WNM+"; derived_data/data_for_glm_lf.csv",
 criterion=GL+""" The best model by AICc for each region, and its pseudo R2 by leave-one-out cross-validation (Methods; glm_lf_subclass_loo.R). Reproduced when the median pseudo R2 of cortical regions is above that of
 thalamic and of midbrain regions, and the midbrain median is the lowest of the three; partially reproduced when cortex is highest only.""")
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a: True
D.add_representer(float,lambda d,v: d.represent_scalar('tag:yaml.org,2002:float', (lambda r: r if ('.' in r or 'e' not in r) else r.replace('e','.0e'))(repr(v))))
body=yaml.dump({'schema_version':2,'paper':'doi:10.1038/s41586-026-10424-8','claims':C},Dumper=D,sort_keys=False,allow_unicode=True,width=98)
open(sys.argv[2],'w').write(HEAD+body)
from collections import Counter
print(len(C),'quotes',sum('quote' in c for c in C),'stats',sum('statistics' in c for c in C),'criteria',sum('criterion' in c for c in C),'expected',sum('expected' in c for c in C),Counter(c.get('data','dataset') for c in C))
EOF
cat > $TMPDIR/gen/head.txt <<'EOF'
# Claims for Sorensen, Gouwens, Wang et al. (2026), "Connecting single-cell transcriptomes to
# projectomes in the mouse visual cortex", Nature, doi:10.1038/s41586-026-10424-8.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The reader did not open the
# dataset's files. It saw the archive's version listing for the dandiset (title, versions, number of
# assets).
#
# Text read: the version of record, full text from PubMed Central (PMC13877491): main text, figure
# legends, Methods and Extended Data legends. The supplement supplied is the Reporting Summary
# (three pages, read as images). Supplementary Tables 1 to 5, the Supplementary Data gallery and the
# Source Data files were not supplied. The text describes them, and no finding here is taken from
# them. Table 1 holds the per-cell T-type and MET-type labels, Table 4 the projection
# statistics and Table 5 the classifier hyperparameters. The figures themselves were not seen.
# The text's citations of Extended Data Figs. 2 and 3 are swapped against the legends (the
# classifier workflow is the legend of Fig. 3).
#
# Code read: github.com/AllenInstitute/exc_vis_manuscript at commit
# 7f187ac1efdc0d81b18b5d539fa602b3bae1a550 (2025-11-25), scripts/ and figures/. It also holds
# processed per-cell tables (data/, derived_data/), of which only column names were looked at, and
# exc_patchseq_file_manifest.csv, which ties each specimen ID to its NWB file on DANDI. The features
# come from github.com/AllenInstitute/ipfx; the README pins version 1.0.2, read at that tag and at
# commit 9f76cda0913a5dc207dd51e2527f6897fd0f8657 (later than the paper). Sag and the time constant
# are computed a little differently in later versions, so 1.0.2 is the one to follow.
#
# The data the paper used. Patch-seq recordings of 1,528 excitatory neurons in slices of visual
# cortex from adult mice of both sexes (P45 to P70, several transgenic lines), 75 of them L2/3 neurons
# published before. Whole-cell current clamp at 34 C with synaptic blockers, digitized at 50 kHz, a bias
# current holding the initial resting potential, not corrected for a -14 mV junction potential. Stimuli
# are 3 ms pulses and 1 s current steps (-90 pA upwards). Each cell also has a transcriptome; 689 have an
# image-based dendritic reconstruction, and 389 are used with all three modalities. 384 cells were
# assigned to 17 MET-types by clustering, and 1,053 more were given an inferred MET-type. Separately,
# 341 whole-neuron morphologies from fMOST imaging.
#
# Where the data are (Data availability). Electrophysiology, DANDI 001455. Transcriptomes, the
# NeMO archive. Reconstructions and fMOST images, BIL doi:10.35077/g.1177. So the electrophysiology
# claims rest on the dandiset. Those that group cells by type need the published T-type or MET-type labels
# (with_labels). Those that relate electrophysiology to gene expression or morphology are with_inputs.
# Claims on expression, morphology or whole neurons alone are elsewhere.
#
# Common electrophysiology method, cited by the criteria.
#   Features are those of ipfx 1.0.2 (bin/run_feature_collection.py), whose column names the paper's
#   feature table uses, on current-clamp 1 s steps ("long squares"). Rheobase is the
#   smallest depolarizing step with a spike (stimulus_amplitude_0_long_square); input resistance is the
#   slope of peak deflection against current for steps between -100 and 0 pA, the last sweep at each
#   amplitude; the time constant is the mean of single-exponential fits from 10% of the deflection to its
#   peak on the same steps; sag is (peak - steady state) / (peak - baseline) on the sweep whose
#   peak is nearest -100 mV; resting potential is the mean baseline voltage. Spikes need a peak
#   above -25 mV.
#   Sweep quality is open. The Methods keep sweeps with bridge balance under 20 MOhm and 15% of input
#   resistance, bias current within 100 pA, and RMS noise under 0.07 mV (1.5 ms window) and 0.5 mV (500
#   ms). The code asks an internal database for sweeps that passed, or failed only for a shift in Vm,
#   and drops those listed in data/patchseq/manually_failing_sweeps.csv; the command that made the feature
#   table is not in the repository. Readings, (a) the Methods' criteria, from what the files
#   record, less the listed sweeps; (b) all long-square sweeps less the listed ones. An outcome should
#   be the one both give.
#   Multiple comparisons. The Methods adjust by Benjamini-Hochberg; the code for the Dunn tests of
#   Figure 2i and Extended Data Fig. 5 uses Holm. The Methods come first; Holm is a variant.
#   The labels of some L5 ET cells (T-types Krt80 and Lgr5) and L6 IT cells were inferred by a classifier
#   that used electrophysiology (infer_met_types.py), so comparisons among those types are not fully
#   independent of the labels. Results on the 384 cells assigned by clustering use it too.
#
# Expected values carry a tolerance of 10% unless the criterion gives another reason. Limits that a
# criterion says are "fixed here" are the reader's, set before any analysis because the paper gives none.
EOF
python3 $TMPDIR/gen/gen.py $TMPDIR/gen/head.txt claims/sorensen-2026.yaml && python tools/claims_check.py claims/sorensen-2026.yaml paper/10.1038-s41586-026-10424-8.txt; grep -n -i "—\|\brather\b" claims/sorensen-2026.yaml; grep -n "p: " claims/sorensen-2026.yaml | head -60; awk 'length>100' claims/sorensen-2026.yaml | wc -l; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen/patch.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
s=s.replace("""The Monte-Carlo permutation p of the previous
 comparisons is reported.""","""A Monte-Carlo permutation p, as the Supplementary Table 4 description has it for binary
 targeting, is reported.""")
new='''
add('car3-contralateral-over-ipsilateral',"Predicted L5/L6 IT Car3 neurons project more strongly to contralateral than to ipsilateral targets, in axon length and in number of targets.",
 R+"WNMs of predicted IT MET-types, paragraph 9; Figure 2r; Extended Data Figs. 6a,b and 10d,e",
 "These neurons had stronger contralateral than ipsilateral projections based on total axon length and number of targets",data='elsewhere',where=WNM,
 criterion=TG+""" All six Car3 neurons (two in VISp, four in higher visual areas). The text does not say whether the soma's own area counts as an ipsilateral target. Readings, (a) left out, (b) included. Reproduced
 when, under one reading, the mean contralateral length and the mean number of contralateral targets both exceed the ipsilateral ones; partially reproduced for one of the two. No test is given.""")
add('et3-thalamus-apical',"Predicted L5 ET-3 neurons have the largest apical dendrites of the L5 ET types and target thalamic structures more reliably than L5 ET-2 neurons.",
 R+"WNMs of predicted ET, NP, CT and L6b MET-types, paragraph 4; Figure 3q; Extended Data Fig. 11",
 "Predicted L5 ET-3 neurons had the largest apical dendrites and more reliably targeted thalamic structures than predicted L5 ET-2",data='elsewhere',where=WNM,
 criterion=TG+""" No test is given. "Largest" can be read as (a) apical total length or (b) apical extent. "Reliably" is read as the fraction of VISp neurons of the type targeting a structure, averaged over the thalamic
 structures that at least one L5 ET neuron targets. Reproduced when L5 ET-3 has the largest mean apical dendrite of the three types under (a) or (b), and the higher fraction; partially reproduced for one.""")
add('fig2m-3l-local-axon-layers',"Local axons differ by predicted MET-type; L4 IT axons lie mainly in L2/3 and L4, L5 IT-2 axons in L2/3 and deep L5, L5 NP axons are abundant in L6, L6 CT axons stay in L4 to L6, and L6b axons most strongly innervate L1.",
 R+"WNMs of predicted IT MET-types, paragraph 4; Figure 2m; Results, WNMs of predicted ET, NP, CT and L6b MET-types, paragraph 3; Figure 3l",
 "L4 IT neurons had notably dense and highly columnar local axons, predominantly in L2/3 and L4 ... predicted L5 IT-2 neurons densely innervated L2/3 and deep L5 ... Predicted L5 NP neurons had abundant local axon in L6. Predicted L6 CT neurons had wedge-shaped or very narrow local axons restricted to L4–L6 ... Predicted L6b neurons most strongly innervated L1",data='elsewhere',where=WNM,
 criterion="""Local axon within 500 um of the soma (Methods, Generating local morphology), layer-aligned and averaged by type, as share of length per layer. No test is given, so comparisons are fixed here. (a) L2/3 and L4 hold more
 than half of the L4 IT axon; (b) L2/3 and L5 are the two largest shares in L5 IT-2; (c) L6 is the largest or second largest share in L5 NP; (d) L4 to L6 hold more than 80% in L6 CT; (e) L1 has the highest axon density per um of
 depth in L6b. Reproduced when all five hold; partially reproduced for two to four.""")
'''
new2='''
add('fig6a-l4l5-latent-factor-predictions',"Among L4 and L5 IT neurons, latent factor values typical of L4 IT cells predict lower projection probabilities than values typical of L4/L5 IT cells.",
 P6+"paragraph 4; Figure 6a",
 "latent factor values similar to L4 IT cells (lower left subpanel) predicted lower projection probabilities in the target regions, whereas latent factors similar to L4/L5 IT (upper right subpanel) neurons predicted higher projection probabilities",data='elsewhere',where=WNM+"; derived_data/data_for_glm_lf.csv",
 criterion=GL+""" Best model per region, at the subclass's average cortical location (Methods). The latent factor points of the figure are markers without printed values; the median latent factors of the L4 IT and of the L4/L5 IT neurons are
 used in their place. Reproduced when the probability is higher at the L4/L5 IT point for at least three quarters of the regions whose best model uses latent factors.""")
add('fig6c-l5et-lgd-lp-latent-factors',"For L5 ET neurons, the probability of projecting to LGd-co depends most on the second morphology latent factor, and that of projecting to LP on the first and second.",
 P6+"paragraph 6; Figure 6c; Extended Data Fig. 16g",
 "the probability of projecting to LGd-co depended most on M-LF-2, whereas the probability of projecting to the LP varied with both M-LF-1 and M-LF-2",data='elsewhere',where=WNM+"; derived_data/data_for_glm_lf.csv",
 criterion=GL+""" Coefficients of the best model for ipsilateral LGd-co and LP, as odds per unit of latent factor (Extended Data Fig. 16g legend). Reproduced when M-LF-2 has the largest absolute log odds for LGd-co, and M-LF-1 and
 M-LF-2 each have a larger absolute log odds than M-LF-3 for LP; partially reproduced for one region.""")
'''
s=s.replace("# ---------- Fig 5\n",new+"# ---------- Fig 5\n").replace("class D(yaml.SafeDumper)",new2.lstrip()+"class D(yaml.SafeDumper)").replace("width=98","width=88")
open(p,'w').write(s)
EOF
python3 $TMPDIR/gen/patch.py $TMPDIR/gen/gen.py
python3 $TMPDIR/gen/gen.py $TMPDIR/gen/head.txt claims/sorensen-2026.yaml && python tools/claims_check.py claims/sorensen-2026.yaml paper/10.1038-s41586-026-10424-8.txt; grep -n -i "—\|\brather\b" claims/sorensen-2026.yaml; grep -nE "^\s+(- )?[a-z_]+: ['\"]" claims/sorensen-2026.yaml | head; ls -la scripts | head -4; sed -n 395,425p claims/sorensen-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/ipfx && git show v1.0.2:ipfx/stimulus_protocol_analysis.py | sed -n '/class LongSquareAnalysis/,/^class ShortSquare/p' | grep -n "SUBTHRESH_MAX\|SAG_TARGET\|min_amp\|drop_dup\|median_peak\|tau\|v_baseline\|rheobase" ; for f in time_constant input_resistance voltage_deflection; do git diff v1.0.2 HEAD --stat -- ipfx/subthresh_features.py | tail -1; git show v1.0.2:ipfx/subthresh_features.py | sed -n "/^def $f/,/^def /p" | grep -v '^ *#' | tail -42; done
```

```
3:    SUBTHRESH_MAX_AMP = 0
4:    SAG_TARGET = -100.
8:    def __init__(self, spx, sptx, subthresh_min_amp, tau_frac=0.1,
11:        self.subthresh_min_amp = subthresh_min_amp
13:        self.tau_frac = tau_frac
19:        extra_sweep_feature_names = ['peak_deflect','stim_amp','v_baseline','sag']
22:        features["v_baseline"] = np.nanmean(self._sweep_features["v_baseline"].values)
43:        rheobase_sweep_features = self.find_rheobase_sweep(spiking_sweep_features)
45:        rheobase_i = rheobase_sweep_features["stim_amp"]
47:        features["rheobase_i"] = rheobase_i
48:        features["rheobase_sweep"] = rheobase_sweep_features
55:        hero_sweep_features = self.find_hero_sweep(rheobase_i, spiking_sweep_features)
75:        closest_index = np.argmin(np.abs(sag_eval_levels - self.SAG_TARGET))
81:        calc_subthresh_features = subthreshold_sweep_features[ (subthreshold_sweep_features["stim_amp"] < self.SUBTHRESH_MAX_AMP) & \
82:                                                            (subthreshold_sweep_features["stim_amp"] > self.subthresh_min_amp) ].copy()
86:                           F"in range [{self.subthresh_min_amp,self.SUBTHRESH_MAX_AMP}] " \
95:        median_peak_time = np.median([s.t[subf.voltage_deflection(s.t, s.v, s.i, self.spx.start, self.spx.end, "min")[1]]
97:        taus = [ subf.time_constant(s.t, s.v, s.i, self.spx.start, self.spx.end, median_peak_time, self.tau_frac, self.sptx.baseline_interval) for s in calc_subthresh_ss.sweeps ]
99:        calc_subthresh_features['tau'] = taus
108:        features["tau"] = np.nanmean(calc_subthresh_features['tau'])
[... 118 more lines not kept]
```

**Agent**

IPFX 1.0.2 differs from my header in two places: input resistance uses peak voltage, not deflection, and it doesn't drop repeated amplitudes. Correcting both.

**Agent calls Bash**

```bash
python3 - $TMPDIR/gen/head.txt <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
a="""input resistance is the
#   slope of peak deflection against current for steps between -100 and 0 pA, the last sweep at each
#   amplitude; the time constant is the mean of single-exponential fits from 10% of the deflection to its
#   peak on the same steps;"""
b="""input resistance is the
#   slope of peak voltage against current for steps between -100 and 0 pA (both excluded); the time
#   constant is the mean of single-exponential fits on the same steps, from 10% of the deflection to its
#   peak or the steps' median peak time if earlier, leaving out signal-to-noise ratios below 20;"""
assert a in s; s=s.replace(a,b)
a2="""Sag and the time constant
# are computed a little differently in later versions, so 1.0.2 is the one to follow."""
assert a2 in s; s=s.replace(a2,"""Input resistance,
# sag and the time constant are computed a little differently in later versions, so 1.0.2 is the one
# to follow.""")
open(p,'w').write(s)
EOF
python3 $TMPDIR/gen/gen.py $TMPDIR/gen/head.txt claims/sorensen-2026.yaml && python tools/claims_check.py claims/sorensen-2026.yaml paper/10.1038-s41586-026-10424-8.txt; echo exit $?; head -95 claims/sorensen-2026.yaml | tail -45; git status --short | grep claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/sorensen-2026.yaml` with 70 claims, and the quote checker reports 0 problems. A second reader still needs to check it. Nothing was committed.

**Text read**
- I read the version of record (PMC13877491): main text, legends, Methods and Extended Data legends.
- The supplied supplement PDF is only the Reporting Summary.
- I read the paper's code (`exc_vis_manuscript` at `7f187ac`) and IPFX 1.0.2, the version it pins.
- I looked at column names only in the code's per-cell tables. For the dataset, I saw only the archive's version listing (title, versions, asset count).

**Claims**

| | Count |
|---|---|
| Claims, all with quotes | 70 |
| With statistics | 18 (35 P values) |
| With expected values | 16 |
| With criteria | 69 |

One claim, `wnm-chrna6-line-validation`, is settled by its expected values alone. By data used:
- **DANDI recordings alone:** 2
- **Recordings plus published cell-type labels:** 19
- **Recordings plus gene expression or morphology:** 7
- **Data in other archives (NeMO, BIL, the code repository):** 42

**Left open by the paper, with the readings named**
- **Sweep quality:** the Methods' criteria, or all long-square sweeps. Both drop the code's list of failed sweeps.
- **Bursting:** a test on maximum instantaneous rate, or a limit of 100 spikes/s, which is a convention and not the paper's.
- **Depth trend, hump timing and electrophysiology UMAP start:** two readings each.
- **Sparse PCA settings:** not given, so the DRCME defaults are used.
- **Ion channels:** the legend compares Car3 with L6 IT-1, but the code uses L6 IT-2.
- **MET-type classifier:** how accuracy is averaged, and one classifier or several.
- **Whole-neuron tests:** which types are tested, which areas count as targets, the denominator for axon fraction, and which comparison or test family a P value belongs to.
- **"Similar", "often", "rarely":** the paper gives no limits, so I set them and marked most as "fixed here"; a few, such as "at least half", are stated without that mark.

For multiple comparisons, the Methods (Benjamini-Hochberg) come first, and the code's Holm adjustment is a variant.

**Missing**
- Supplementary Tables 1 to 5 and the Source Data were not supplied. No claim is taken from them.
- **Table 1** has the cell labels, which are also in the code repository.
- **Table 4** has the projection statistics.
- **Table 5** has the classifier settings. The classifier's code is not in the repository either.

**Inconsistencies in the paper**
- Inferred MET-type labels are given as 1,053 in the Results and 1,090 in the Methods. The figure legends support 1,053.
- The whole-neuron groups of 140 and 202 add up to 342, not 341.
- The text's citations of Extended Data Figs. 2 and 3 are swapped.

## End of run

43 turns, 8 minutes, $4.01 at API prices, result: success.
