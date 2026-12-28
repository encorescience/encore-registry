# arbabi-2023 · claims · run 48147218680

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md | head -50; ls paper/ claims/ | head -50
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1,200p docs/protocol.md; ls paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat claims/fouke-2025.yaml | head -150; cat papers/datasets/arbabi-2023.yaml; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  f=$(grep -l "^  datasets:" claims/*.yaml | head -1); echo $f; sed -n 1,60p $f; grep -n "datasets" $f | head; sed -n 150,400p claims/fouke-2025.yaml | grep -n "checks\|deviation\|open" | head
```

```
claims/carrier-2026.yaml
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
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,150p claims/carrier-2026.yaml; tail -30 claims/carrier-2026.yaml
```

```
#   log10 F on T. The F test compares a model with one shared slope (separate intercepts) against
#   separate slopes; the paper says it compares slopes, so the intercepts are left free. The
#   degrees of freedom printed (for example F(1,171) with n = 11 over 10 to 24 C) fit a regression
#   on every preparation's value at every step, not on step means; Fig. 3B (F(1,8)) is the
#   exception, named in its claim.
# - Crash. "the point at which two of the three pyloric motor neurons failed to rhythmically
#   burst" (Methods); a neuron's crash is the loss of its bursts in the extracellular recording.
#   The crash temperature is the ramp step at which this is seen (Fig. 2A, "At 26 C, this
#   preparation crashed"). The burst detection criteria are not given (open); the analysis files
#   the Part I description lists may hold the authors' per-preparation values, which are the
#   paper's own reading of the recordings.
# - Frequency. PD burst frequency over the final 30 s of the step. Whether it is the mean of
#   1/period over the cycles or the number of PD bursts over 30 s is not given (open; it cannot
#   change a mean by much, so mean of 1/period is the standard choice and the count is shown).
# - Two-sample tests as each claim names (Shapiro-Wilk first, then paired or Welch t test,
#   Wilcoxon signed-rank or Mann-Whitney U, alpha 0.05).
# - Tolerances. Means are printed as mean plus or minus SD across preparations. The SD is the
#   spread of preparations, not the uncertainty of the mean, so tolerances on means are the SEM
#   computed from the stated SD and n, rounded up to two decimals. Q10 tolerances are half the
#   width of the paper's 95% CI, and a Q10 also holds when it falls inside the printed CI.
[... 101 more lines not kept]
```

**Agent**

Now the paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2023.107329.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2023.107329.txt",
 "offset": 286
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -il "supplement.*not\b\|supplement was not\|supplement is not\|without the supplement" claims/*.yaml | head; grep -ih "^# .*supplement" claims/*.yaml | grep -i "not\|missing\|absent" | head -20; ls transcripts/ 2>/dev/null | head -3
```

```
claims/allen-2026.yaml
claims/alonso-2020.yaml
claims/asari-2009.yaml
claims/ashworth-2025.yaml
claims/bakalar-2023.yaml
claims/bech-2026.yaml
claims/blasing-2022.yaml
claims/boran-2019.yaml
claims/bouchard-2013.yaml
claims/buccino-2020.yaml
# supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in
# ST6). The version of record was not read. The text cross-references its supplementary tables
# printed in the text or a legend. The online supplement (Supplemental Figures S1 to S10) was not
# and notebooks/Supplementary_Analyses (phase_analysis for Figure S2). No code for the heart-rate
# of the Supplemental Methods) and a PDF manual that could not be read here (no PDF renderer).
# under "Supplemental information". No PDF was supplied. The figures themselves were not seen, so
# and [44] for eplimited cannot be identified). The supplement (S1 to S5 Figs) was not
# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
# not the version of record: main text, figure legends and Methods, with the supplement
# Not made into claims: the three-neuron model of Figure 1, figure supplement 1 (a simulation, no
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/keon-arbabi/patch-seq-microglia && cd patch-seq-microglia && git log -1 --format="%H %cd" && git ls-files
```

```
bb5c0e206c6f01a0a5639fa3ef843641ecf4cb7e Tue Apr 11 17:35:35 2023 -0400
.gitignore
1-calculate-qc-metrics-scala.Rmd
1-calculate-qc-metrics.Rmd
2-variable-analysis-orig.Rmd
2-variable-analysis-scala.Rmd
2-variable-analysis.Rmd
3-differential-expression-analysis.Rmd
4a-ephys-analysis-scala.Rmd
4a-ephys-analysis.Rmd
4b-ephys-analysis.ipynb
Biorxiv_Draft.docx
Biorxiv_Draft.pdf
README.md
data/ephys/sub-731978186_ses-732048771_icephys.nwb
data/ephys/sub-731978186_ses-732091715_icephys.nwb
data/ephys/sub-885375443_ses-892424119_icephys.nwb
data/ephys/sub-885375443_ses-892441714_icephys.nwb
data/markers/human_MTG_markers.csv
data/markers/mouse_class_markers.csv
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/patch-seq-microglia && cat README.md && wc -l *.Rmd && python3 -c "
import json;nb=json.load(open('4b-ephys-analysis.ipynb'))
for c in nb['cells']:
  print('----',c['cell_type']); print(''.join(c['source']))
"
```

```
# Investigating microglia-neuron crosstalk by characterizing microglial contamination in human and mouse Patch-seq datasets

https://www.biorxiv.org/content/10.1101/2022.09.07.507009v1

Microglia are dynamic immune cells with diverse functional roles, including the regulation of neuronal excitability. Here, we leveraged an inconvenient truth of neuronal Patch-seq datasets — that they routinely display evidence of contamination by surrounding microglia — to better understand aspects of microglia-neuronal crosstalk. We first quantified the presence of microglial transcripts in three Patch-seq datasets of human and mouse neocortical neurons and observed extensive off-target contamination by microglia in each. Variation in microglial contamination was explained foremost by donor identity, especially in human samples, and neuronal cell type identity. Differential expression testing and enrichment analyses suggest that microglial contamination in Patch-seq is reflective of activated microglia and that these transcriptional signatures are distinct from those captured via single-nucleus RNAseq. Finally, neurons with greater microglial contamination differed markedly in their electrophysiological characteristics, including lowered input resistances and more depolarized action potential thresholds. Our results suggest microglial contamination contributes to cell- and donor-related electrophysiological variability and sheds light on how microglia might impact neurons in vivo.

   535 1-calculate-qc-metrics-scala.Rmd
   968 1-calculate-qc-metrics.Rmd
   495 2-variable-analysis-orig.Rmd
   313 2-variable-analysis-scala.Rmd
   711 2-variable-analysis.Rmd
  1169 3-differential-expression-analysis.Rmd
   332 4a-ephys-analysis-scala.Rmd
   366 4a-ephys-analysis.Rmd
  4889 total
---- code
import numpy as np
import pandas as pd
from pathlib import Path
---- code
[... 471 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/patch-seq-microglia && cat 4a-ephys-analysis.Rmd
```

````
---
title: "4-ephys-analysis"
author: "Keon Arbabi"
date: "19/01/2022"
output: html_document
editor_options: 
  chunk_output_type: console
---

```{r setup, include=FALSE}
knitr::opts_chunk$set(echo = TRUE)
```

# load libraries 
```{r}
suppressPackageStartupMessages({
  library(tidyverse)
  library(tidytext)
  library(magrittr)
  library(here)
[... 344 more lines not kept]
````

**Agent calls Bash**

```bash
cd  grep -n "with_labels\|with_inputs\|elsewhere" docs/protocol.md | head -30
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
```

**Agent calls Bash**

```bash
cd  sed -n 230,305p docs/protocol.md
```

```
unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
   problem that a later version fixed matters for the paper, and no longer
   for someone who takes the dataset today.
4. Decide what comes from outside the dataset. Data from elsewhere may be
   used only when the claims file says the paper relies on it, it is public,
   and it is pinned: a DOI, or a repository at a commit. Record each under
   `inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
   - Each claim says what its test uses: `data: dataset` (the default),
     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
     `with_inputs` and `elsewhere` claims are counted apart, each group on
     its own; the others count towards what is said about the dataset.
   - `with_labels` is for outside sources that only name or map codes the
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls; ls datasets 2>/dev/null | grep -E "000020|000209"; grep -rl "000209\|000020\b" --include=*.yaml . 2>/dev/null | grep -v transcripts | head
```

```
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
protocol.lock
questions
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for d in 000020 000209; do curl -s https://api.dandiarchive.org/api/dandisets/$d/ | python3 -c "import json,sys;d=json.load(sys.stdin);v=d['most_recent_published_version'] or d['draft_version'];print(d['identifier'],v['version'],v['name'])"; curl -s https://api.dandiarchive.org/api/dandisets/$d/versions/draft/info/ | python3 -c "import json,sys;d=json.load(sys.stdin)['metadata'];print(d.get('description','')[:1500])"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/patch-seq-microglia && grep -n "kruskal\|wilcox\|cor(\|stat_cor\|lmer\|r.squaredGLMM\|seal\|break\|rel_recording\|recording_date\|filter(\|n < \|n()\|mean(\|sd(\|Microglia =\|calcContam\|contam\|quantile" 2-variable-analysis.Rmd | head -120
```

```
49:metadata_h = merge(metadata_h, qcMetrics_h %>% dplyr::select(c("sample_id","major_type","contam_type","quality_score","Microglia")), by = "sample_id")
94:  arrange(qc_recording_date) %>%
95:  mutate(first_cell_time = first(qc_recording_date), 
96:         rel_recording_time = as.numeric(difftime(qc_recording_date, first_cell_time, units = "hours")))
104:metadata_h = metadata_h %>% group_by(cluster_label) %>% mutate(median_cluster_label_Microglia = median(Microglia)) %>% ungroup()
117:  stat_compare_means(method = "kruskal.test", label.y = 1, label.x = 1.2, size = 4)
127:#   stat_cor(method = "pearson", label.y = 1, size = 5)
137:  stat_compare_means(method = "wilcox", label.y = 1, label.x = 0.95, size = 4)
148:  stat_compare_means(method = "wilcox", label.y = 1, label.x = 0.95, size = 4)
150:metadata_h = metadata_h %>% group_by(donor_id) %>% mutate(median_donor_id_Microglia = median(Microglia), cells_per_donor = n()) %>% ungroup()
153:h5 = metadata_h %>% filter(cells_per_donor > 2) %>% ggplot(aes(x = donor_id, y = Microglia)) + 
161:  stat_compare_means(method = "kruskal.test", label.y = 1, label.x = 3.5, size = 4)
163:h6 = metadata_h %>% filter(cells_per_donor > 2) %>% ggplot(aes(x = as.factor(slice_num), y = Microglia)) + 
175:  stat_compare_means(method = "kruskal.test", label.y = 1, label.x = 3.5, size = 4)
177:h7 = metadata_h %>% filter(cells_per_donor > 2) %>% ggplot(aes(x = qc_recording_date, y = Microglia, color = donor_id)) + 
190:  stat_compare_means(method = "kruskal.test", label.y = 1, label.x = 3.5, size = 4)
192:h7 = metadata_h %>% filter(cells_per_donor > 2) %>% ggplot(aes(x = rel_recording_time, y = Microglia)) + 
205:  stat_cor(method = "pearson", label.y = 1, size = 4)
209:h8 = metadata_h %>% filter(cells_per_donor > 4) %>% ggplot(aes(x = rel_recording_time, y = Microglia, group = donor_id)) + 
223:  stat_cor(method = "pearson", label.y = .9, size = 4)
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/patch-seq-microglia && sed -n 30,300p 2-variable-analysis.Rmd
```

````
library(stringr)
  library(svglite)
  library(performance)
  library(RColorBrewer)
  library(ggsci)
})

```

# human
## load data
```{r}
# patch-seq human
qcMetrics_h = read.csv(file = here("output","human_qcMetrics.csv"))
patho_scores_h = read.csv(file = here("data","patchseq","pathology_scoring.csv")) %>% 
  mutate(donor_id = str_extract(donor_id, 'H\\d+\\.\\d+.\\d+'))

metadata_h = fread(file = here("data","patchseq","20200625_patchseq_metadata_human.csv"), data.table = FALSE) %>% 
  dplyr::rename(sample_id = transcriptomics_sample_id, cluster_label = corresponding_AIT2.3.1_alias)
metadata_h = merge(metadata_h, qcMetrics_h %>% dplyr::select(c("sample_id","major_type","contam_type","quality_score","Microglia")), by = "sample_id")
[... 252 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/patch-seq-microglia && sed -n 300,560p 2-variable-analysis.Rmd
```

````
"medical_conditions","scale(age)","Iba1.bin","Gfap.bin","biological_sex"),
                      labels = c("Donor","T-type","Pial depth", "Break-in time",
                                 "Seal res.",
                                 "Medical condition","Age","IBA1 protein","GFAP protein","Biological sex"))
res$group = "human"
res_h = res %>% as_tibble()



```

# mouse
## load data
```{r}

# patch-seq mouse
qcMetrics_m = read.csv(file = here("output","mouse_qcMetrics.csv"))

metadata_m = fread(file = here("data","patchseq","20200711_patchseq_metadata_mouse.csv"), data.table = FALSE) %>%
  dplyr::rename(sample_id = transcriptomics_sample_id)
[... 242 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/patch-seq-microglia && grep -n "calculate\|markers\|Microglia\|filter\|mean\|sd(\|class_label\|subset\|nrow\|cpm\|log2" 1-calculate-qc-metrics.Rmd | head -80
```

```
2:title: "1-calculate-qc-metrics"
54:if(file.exists("./local/20200513_Mouse_PatchSeq_Release_cpm.v2/20200513_Mouse_PatchSeq_Release_cpm.v2.csv") == FALSE){
56:  url = 'http://data.nemoarchive.org/other/AIBS/AIBS_patchseq/transcriptome/scell/SMARTseq/processed/analysis/20200611/20200513_Mouse_PatchSeq_Release_cpm.v2.csv.tar'
64:  Expr.datp = fread(file = here("local","20200513_Mouse_PatchSeq_Release_cpm.v2","20200513_Mouse_PatchSeq_Release_cpm.v2.csv"), data.table = FALSE) %>%
86:  Expr.datp = fread(file = here("data","patchseq","20200512_Human_PatchSeq_Release_cpm.csv"), data.table = FALSE) %>%
127:  CPM = cpm(introns+exons)
157:  kpSamp2 = subsampleCells(Samp.dat$subclass_label,100)
164:  annoFACs2$subclass_label = make.names(annoFACs2$subclass_label)
166:    relocate(subclass_label, .after = sample_name) %>%
167:    relocate(class_label, .after = subclass_label)
170:  classBr = annoFACs2$subclass_label
171:  classBr[annoFACs2$class_label!="Non-Neuronal"] = annoFACs2$class_label[annoFACs2$class_label!="Non-Neuronal"]
173:  clustersF = factor(annoFACs2$subclass_label)
183:    filter(region_label == "MTG") %>%
184:    filter(!(subclass_label == "" | is.na(subclass_label))) %>%
185:    relocate(subclass_label, .after = sample_name)
188:  table(Samp.dat$subclass_label)
189:  leaveout = Samp.dat %>% dplyr::count(subclass_label, sort = TRUE) %>% filter(n < 20) %>% pull(subclass_label)
190:  kpSamp2 = Samp.dat %>% filter(!(subclass_label %in% leaveout)) %>% pull(sample_name)
197:  datFACs2 = edgeR::cpm(t(datFACs2))
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas tools; python3 -c "
import json,glob
for f in glob.glob('schemas/*claims*'):
    print(f); print(open(f).read()[:6000])
"
```

```
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

tools:
__pycache__
agent_run.py
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_reuse_targets.py
build_site.py
build_targets.py
bump_protocol.sh
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
print(open('schemas/claims.schema.json').read()[6000:12000])"
```

```
folder names of those this claim rests on.",
            "type": "array",
            "items": {
              "type": "string"
            },
            "minItems": 1
          }
        },
        "allOf": [
          {
            "not": {
              "required": [
                "quote",
                "inferred"
              ]
            }
          },
          {
            "if": {
              "properties": {
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/patch-seq-microglia && grep -n "FindMarkers\|test.use\|quantile\|ntile\|logfc\|p_val\|2.5\|0.01\|hypeR\|fdr\|enrich\|Micro-PVM\|Exc L2\|GABAergic" 3-differential-expression-analysis.Rmd | head -60; grep -n "stat_cor\|kruskal\|cor.test\|lmer(\|leaveout\|n < 10\|filter(n" 2-variable-analysis-scala.Rmd | head
```

```
28:  library(hypeR)
86:plot_enrichments_1 = function(plot_res){
89:             aes(x = reorder(label, -patch_fdr), y = ref_fdr, size = log10(geneset)),
92:             aes(x = reorder(label, -patch_fdr), y = patch_fdr, color = patch_fdr, size = log10(geneset)),
110:plot_enrichments_2 = function(res, title, rlimit){
111:  p = ggplot(res, aes(x = label, y = fdr, size = log10(geneset), color = group)) +
119:    geom_hline(yintercept = 0.01, linetype = "dotted") +
131:# plot_enrichments_2 = function(res){
134:#                aes(x = label, y = fdr, size = log10(geneset)),
137:#                aes(x = label, y = fdr, color = fdr, size = log10(geneset)),
143:#     geom_hline(yintercept = 0.01, linetype = "dotted") +
187:  filter(str_detect(cluster_label, "Exc L2-3|Exc L2-4|Exc L3-4") | subclass_label == "Microglia")
198:  filter(region_label %in% c("VIS","VISp") & class_label == "GABAergic" | subclass_label == "Micro-PVM")
323:#ggsave(filename = "./output/figure_1.svg", device = "svg", width = 14, height = 12.5, units = "in", dpi = 500, limitsize = F)
333:  high = metadata_h %>% filter(Microglia > quantile(metadata_h$Microglia, probs = 0.75)) %>% pull(sample_id)
334:  low = metadata_h %>%  filter(Microglia < quantile(metadata_h$Microglia, probs = 0.25)) %>% pull(sample_id)
336:  de_h = FindMarkers(seu_h, ident.1 = high, ident.2 = low, test.use = "DESeq2")
339:  hist(de_h$p_val, 50)
340:  hist(de_h$p_val_adj, 50)
341:  median(de_h$p_val, na.rm = T)
[... 51 more lines not kept]
```

**Agent**

I've read the paper and its code (repo keon-arbabi/patch-seq-microglia at commit bb5c0e2). Now writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/arbabi-2023.yaml",
 "content": "# Claims for Arbabi, Jiang, Howard, Inoue, Gonzalez, Felsky & Tripathy (2023), \"Investigating\n# microglia-neuron crosstalk by characterizing microglial contamination in human and mouse\n# patch-seq datasets\", iScience 26: 107329, doi:10.1016/j.isci.2023.107329, tested on DANDI:000020\n# (mouse visual cortex Patch-seq, Gouwens et al. 2020) and DANDI:000209 (human MTG Patch-seq,\n# Berg et al. 2021).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol as stated in docs/protocol.md (version pilot-20, Reader).\n#\n# Text read. The version of record, open access JATS from Europe PMC (PMC10374462), in\n# paper/10.1016-j.isci.2023.107329.txt: Summary, Results, figure legends 1 to 4, Table 1, Discussion,\n# STAR Methods. No PDF was supplied. Missing: the supplement. Document S1 (Figures S1 to S7 and\n# Tables S3 and S4) and Tables S1 and S2 appear only as titles. Every claim below rests on numbers\n# the main text states; the full tables of mixed-model results (Table S3, Berg and Gouwens; Table S4,\n# Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not\n# name have no claim.\n#\n# Code read. github.com/keon-arbabi/patch-seq-microglia at commit bb5c0e2 (2023-04-11). It holds R\n# Markdown for the contamination scores (1-calculate-qc-metrics*.Rmd), the associations and variance\n# partitioning (2-variable-analysis*.Rmd), differential expression and enrichment\n# (3-differential-expression-analysis.Rmd), the electrophysiology mixed models\n# (4a-ephys-analysis*.Rmd), and a notebook that extracts IPFX features from four example NWB files\n# (4b-ephys-analysis.ipynb). It also holds the paper's per-cell outputs (output/human_qcMetrics.csv,\n# output/mouse_qcMetrics.csv, output/scala_qcMetrics.csv: microglial contamination scores per\n# transcriptomic sample), the Allen metadata sheets it used (data/patchseq/20200625_patchseq_metadata_\n# human.csv, 20200711_patchseq_metadata_mouse.csv), donor histology scores\n# (data/patchseq/pathology_scoring.csv), its model outputs (output/aibs_ephys_assocs.csv,\n# output/supplementary_tables/) and a bioRxiv draft. The per-cell IPFX feature tables for all cells\n# (ephys_features_berg_w_QC.csv, ephys_features_gouwens_w_QC.csv) are read from a lab server path and\n# the script that made them is not in the repository. None of the data files were opened here.\n#\n# The datasets, from their archive descriptions. DANDI:000020, \"Patch-seq recordings from mouse\n# visual cortex\", whole-cell Patch-seq recordings from the Allen Institute released June 2020, mostly\n# GABAergic interneurons with a few layer 2/3 glutamatergic neurons. DANDI:000209,\n# \"20211223_AIBS_Patchseq_human\", the Allen human Patch-seq upload of December 2021. The paper names\n# these two as the sources of its raw human and mouse traces (STAR Methods, Electrophysiology\n# analyses). They hold the electrophysiology only. The transcriptomes, the contamination scores, the\n# t-type labels and the donor histology are outside them, so claims on electrophysiology are\n# data: with_inputs and claims on transcriptomes alone are data: elsewhere. The Scala et al. mouse\n# motor cortex data are in neither dataset (data: elsewhere).\n#\n# Data the paper used, as it reports them (STAR Methods; Table 1).\n# - Berg (human). 278 supragranular glutamatergic neurons of middle temporal gyrus from 48\n#   neurosurgical donors (37.1 plus or minus 14.3 years, 18 female), recorded at 32 to 34 C with\n#   synaptic blockers; SMART-Seq v4; t-types mapped to the Hodge MTG taxonomy (LTK, GLP2R, FREM3,\n#   CARM1P1, COL22A1 in the code). IBA1 and GFAP immunohistochemistry scores per donor, binned low\n#   (1 or less) and high (above 1). Allen counts and metadata accessed 05/10/2021.\n# - Gouwens (mouse). 4,270 GABAergic interneurons of primary visual cortex from 985 mice (445\n#   female, P54.2 plus or minus 6.4), recorded at 34 C with blockers; release v2 of 07/01/2020.\n# - Scala (mouse). 1,329 glutamatergic and GABAergic motor cortex neurons from 266 mice, room\n#   temperature, no blockers; features from the original authors (github.com/berenslab/mini-atlas).\n# - Reference data. Hodge et al. human MTG snRNA-seq and Yao et al. mouse cortex scRNA-seq (Allen\n#   Cell Types Database, SMART-seq, accessed 09/25/2021).\n# - Measured variables. Per cell, a microglial contamination score between 0 and 1; IPFX features\n#   from long-square current steps (input resistance, rheobase, resting potential as v_baseline,\n#   sag, AP threshold and trough of the rheobase spike, AP width, f-I slope, adaptation); seal\n#   resistance (qc_seal_gohm) and recording time from the files' QC features; soma depth from pia;\n#   donor, sex, age, medical condition.\n#\n# Method details used throughout.\n# - Contamination score. Methods, Microglial contamination score: (summed log2 CPM of 50 microglia\n#   markers in the cell minus the median in dissociated cells of its type) over (the median in\n#   reference microglia minus that in its type), floored at 0. The code (1-calculate-qc-metrics.Rmd)\n#   uses patchseqtools calculatePatchSeqQCMetrics2 with the Lee et al. markers (\"Macrophage\" for\n#   mouse) and then rescales the scores of each dataset to 0 to 1 (range01), a step the Methods do\n#   not state. Claims use the paper's per-cell scores from the code repository at bb5c0e2 (the\n#   paper's own values); recomputing them from the Allen counts with the repository's code is a\n#   variant.\n# - Electrophysiology features. IPFX, failed sweeps dropped (Methods). The settings for the full\n#   feature tables are not given; the Methods say \"similar to as described previously\" (ref. 39).\n#   Open, with two readings: (F-a) the settings of 4b-ephys-analysis.ipynb (passed current-clamp\n#   long squares; SpikeFeatureExtractor filter = 1; SpikeTrainFeatureExtractor baseline_interval =\n#   0.05; LongSquareAnalysis subthresh_min_amp = -100); (F-b) IPFX defaults. The IPFX version is not\n#   pinned; the newest is a standard choice. Features come from the rheobase spike (threshold,\n#   trough as rheo_trough_v, width) and the hero sweep (adaptation), as in the Methods and\n#   4a-ephys-analysis.Rmd.\n# - Mixed models of electrophysiology (Methods; 4a-ephys-analysis.Rmd). scale(feature) ~ 1 +\n#   score + (1 | t-type) + (1 | donor), plus scale(depth_from_pia_um) for Berg and Scala; input\n#   resistance, rheobase and AP width log10-transformed first; score not standardised; lme4 with\n#   REML = FALSE; p from lmerTest (Satterthwaite t test of the score's beta, which for one degree of\n#   freedom equals the \"ANOVA\" of the Figure 4G legend). Gouwens t-types are the subclass with the\n#   first marker gene (Sst Hspe Sema3c becomes Sst Hspe), t-types with fewer than 20 cells dropped,\n#   and only cells with a recording date kept (code).\n# - Break-in time. Per donor, hours since the first recorded cell, from the recording date in the\n#   files' QC features (Methods; code uses qc_recording_date). In the NWB files the session start\n#   time is the standard choice for it.\n# - Variance partitioning (Methods, Quantification). Marginal R2 (Nakagawa, MuMIn) of the full model\n#   minus that of a reduced model; donor variance is conditional minus marginal R2 of the full model.\n#   Open, with two readings: (R-a) the Methods, the term \"replaced by a random intercept\"; (R-b) the\n#   code (2-variable-analysis.Rmd), the term replaced by 1, that is dropped. R-a is the main reading.\n# - Tolerances. Betas with SE get the half width of the 95% CI that Figure 4G draws (1.96 SE,\n#   rounded up to two decimals). Means of scores are printed with their SD, the spread of cells,\n#   which is about as wide as the mean and cannot test it; 10% of the value is used instead. Other\n#   numbers 10%. p-values and FDRs are recorded under statistics and judged by their threshold.\n#\n# Inconsistencies in the text, named in the claims they touch: the Gouwens variance model has seal\n# resistance in the Methods formula and the code, but the Results name access resistance; the DE test\n# is DESeq2 in Methods, Differential gene expression analysis, and Wilcoxon in Quantification and\n# statistical analysis (the code uses DESeq2); the Figure 3C legend puts the dotted line at FDR 0.05,\n# the code at 0.01.\nschema_version: 2\npaper: doi:10.1016/j.isci.2023.107329\nclaims:\n- id: fig1-microglial-markers-in-neurons\n  statement: Many human and mouse Patch-seq neuronal transcriptomes express high levels of several\n    microglia-specific markers (such as C3 and C1QB, and Tyrobp in mouse), while astrocyte markers are\n    generally rare.\n  source: Results, Microglial contamination is widely present, paragraph 1; Figure 1C and 1F\n  quote: However, many Patch-seq neuronal transcriptomes also express high levels of multiple\n    microglia-specific markers that are not expected to be expressed in neurons.\n  data: elsewhere\n  where: Allen Institute Cell Types Database, Patch-seq transcriptomes of Berg et al. (human, accessed\n    05/10/2021) and Gouwens et al. (mouse, release v2 of 07/01/2020), with the paper's per-cell scores\n    in github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n  criterion: For the Berg and Gouwens samples, log2(CPM + 1) of the first 20 microglia and astrocyte\n    markers of the Lee et al. lists, after removing LOC, LINC, KIAA, SLC, MT-, RP and BC genes, as in\n    1-calculate-qc-metrics.Rmd. Reproduced when, in both datasets, the fraction of cells expressing\n    (CPM above 0) at least five microglial markers exceeds the fraction expressing at least five\n    astrocyte markers. The paper gives no count; the threshold of five markers is a standard choice\n    and the outcome rests on it, so the fractions at one to ten markers are shown.\n- id: fig1-umap-clustering-by-contamination\n  statement: Unbiased clustering of human and mouse Patch-seq neuronal transcriptomes groups cells in\n    part by their microglial contamination.\n  source: Results, Microglial contamination is widely present, paragraph 3; Figures 1D and 1G\n  quote: we found that human and mouse Patch-seq neuronal samples exhibited strong visual evidence of\n    transcriptomic clustering, in part, according to their levels of microglial contamination\n  data: elsewhere\n  where: Allen Institute Cell Types Database, Berg et al. and Gouwens et al. Patch-seq transcriptomes\n  criterion: Seurat v3 standard workflow on all cells, mitochondrial genes and genes of uncertain\n    function removed, non-neuronal genes kept, 2000 variable features for human and 5000 for mouse,\n    default scaling, PCA, clustering and UMAP (Methods, Visualizing patch-seq gene expression). The\n    paper judges this by eye. Reproduced when the contamination scores differ between clusters, by a\n    Kruskal-Wallis test at p < 0.05, in each dataset; the test is a standard choice and the outcome\n    rests on it. Which genes are \"of uncertain function\" is not stated (open); the LOC, LINC and\n    KIAA prefixes the code removes for plotting are a standard choice.\n- id: fig1eh-mean-contamination-scores\n  statement: Human Patch-seq neurons are on average more contaminated by microglia than mouse neurons\n    (mean score 0.34 against 0.19 in Gouwens and 0.15 and 0.14 in Scala glutamatergic and GABAergic\n    cells).\n  source: Results, Microglial contamination is widely present, paragraph 3; Figures 1E, 1H and S1D\n  quote: 'On average, we found that human Patch-seq neuronal transcriptomes appeared considerably more\n    contaminated by microglia than in the mouse datasets ( Figures 1 E, 1H, and S1 D; human: 0.34 ±\n    0.25, mouse, Gouwens: 0.19 ± 0.22; mouse, Scala, glutamatergic: 0.15 ± 0.14; Scala, GABAergic:\n    0.14 ± 0.14, mean ± SD, normalized microglial contamination scores)'\n  data: elsewhere\n  where: the paper's per-cell scores, github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n    (output/human_qcMetrics.csv, output/mouse_qcMetrics.csv, output/scala_qcMetrics.csv)\n  expected:\n  - quantity: mean score, Berg human\n    value: 0.34\n    tolerance: 0.034\n  - quantity: mean score, Gouwens mouse\n    value: 0.19\n    tolerance: 0.019\n  - quantity: mean score, Scala glutamatergic\n    value: 0.15\n    tolerance: 0.015\n  - quantity: mean score, Scala GABAergic\n    value: 0.14\n    tolerance: 0.014\n  - quantity: SD of score, Berg human\n    value: 0.25\n    tolerance: 0.025\n  - quantity: SD of score, Gouwens mouse\n    value: 0.22\n    tolerance: 0.022\n  criterion: Mean and SD of the scores over the cells of Table 1 (278 Berg, 4,270 Gouwens, 1,329\n    Scala). Reproduced when all values are within tolerance and the human mean is the highest.\n- id: fig2a-donor-differences-human\n  statement: In human superficial pyramidal neurons, microglial contamination differs between\n    neurosurgical donors (Kruskal-Wallis p = 4.3e-6).\n  source: Results, Inter-donor differences, paragraph 1; Figure 2A\n  quote: we found samples collected from different neurosurgical donors varied considerably in the\n    levels of microglial contamination ( Figure 2 A, Kruskal-Wallis ANOVA p = 4.3 ∗ 10 −6 )\n  statistics:\n  - test: Kruskal-Wallis ANOVA\n    p: 4.3e-6\n    n: Berg cells from donors with more than two cells (code)\n  data: elsewhere\n  where: Allen Institute Cell Types Database, Berg et al. metadata (donor_id), with the paper's scores\n    in github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n  criterion: Kruskal-Wallis test of score across donors. The Methods do not say which donors; the\n    code (2-variable-analysis.Rmd, h5) keeps donors with more than two cells, which is followed; all\n    donors is shown as a variant. Reproduced when p < 0.05; p is reported against 4.3e-6.\n- id: fig2b-histology-iba1-gfap\n  statement: Donors with high GFAP or IBA1 protein staining tend to have neurons with higher microglial\n    contamination (Wilcoxon p = 0.067 and 0.10).\n  source: Results, Inter-donor differences, paragraph 1; Figure 2B\n  quote: IBA1 and GFAP protein expression (markers of microglia and astrocytes, respectively) was\n    associated with increased microglial contamination (GFAP. Figure 2 B left, Wilcoxon p = 0.067;\n    IBA1. Figure 2 B right, Wilcoxon p = 0.10)\n  statistics:\n  - about: GFAP high against low\n    test: Wilcoxon\n    p: 0.067\n  - about: IBA1 high against low\n    test: Wilcoxon\n    p: 0.10\n  data: elsewhere\n  where: donor histology scores in github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n    (data/patchseq/pathology_scoring.csv, Iba1.Cortex and GFAP.Cortex) with the paper's scores\n  criterion: Cells grouped by their donor's cortex score, low (1 or less) and high (above 1)\n    (Methods; code), two-sided Wilcoxon rank-sum test of scores. Reproduced when the high group has\n    the higher median for both markers; the p-values are reported against 0.067 and 0.10, which the\n    paper calls marginal.\n- id: fig2c-break-in-time\n  statement: Human neurons recorded later after the first cell of their donor show less microglial\n    contamination (Pearson R = -0.33, p = 2.3e-7).\n  source: Results, Inter-donor differences, paragraph 1; Figure 2C\n  quote: We found a strong negative association between a neuron’s relative time of recording and\n    microglial contamination, with later recorded cells showing less microglial contamination than\n    earlier recorded cells ( Figure 2 C; R = −0.33, p = 2.3 x 10 −7\n  statistics:\n  - test: Pearson correlation\n    statistic: R = -0.33\n    p: 2.3e-7\n  data: with_inputs\n  datasets:\n  - \"000209\"\n  expected:\n    quantity: Pearson R, score against break-in time\n    value: -0.33\n    tolerance: 0.033\n  criterion: Break-in time per cell is hours since the donor's first recorded cell, from each file's\n    recording time (Methods; the NWB session start time is the standard choice). Pearson correlation\n    with score over cells of donors with more than two cells (code, h7). Reproduced when R is within\n    tolerance and p < 0.05; partially when R is negative with p < 0.05 but outside tolerance.\n- id: figs2b-seal-resistance\n  statement: Human cells with higher seal resistance tend to show lower microglial contamination\n    (Pearson R = -0.15, p = 0.014).\n  source: Results, Inter-donor differences, paragraph 1; Figure S2B\n  quote: we found a trend for cells with higher electrophysiological seal resistances (i.e., a measure\n    of improved recording quality) to show lower amounts of microglial contamination (R = −0.15, p =\n    0.014, Figure S2 B)\n  statistics:\n  - test: Pearson correlation\n    statistic: R = -0.15\n    p: 0.014\n  data: with_inputs\n  datasets:\n  - \"000209\"\n  expected:\n    quantity: Pearson R, score against seal resistance\n    value: -0.15\n    tolerance: 0.015\n  criterion: Seal resistance in gigaohms from IPFX QC features (qc_seal_gohm, from the seal test sweep\n    with ipfx.qc_features.measure_seal, as 4b-ephys-analysis.ipynb shows), Pearson correlation with\n    score over all Berg cells with both (code, h9). Reproduced when R is within tolerance and p <\n    0.05; partially when R is negative with p < 0.05.\n- id: fig2d-gouwens-subclass\n  statement: In mouse GABAergic interneurons, contamination differs between subclasses, lower in Vip\n    and Lamp5 and higher in Sst, Sncg and Serpinf1 (Kruskal-Wallis p = 9.3e-9).\n  source: Results, Inter-donor differences, paragraph 2; Figure 2D\n  quote: We observed lower levels of microglial contamination among Vip and Lamp5 subclasses and\n    comparatively higher levels in Sst, Sncg, and Serpinf subclasses ( Figure 2 D, Kruskal-Wallis\n    ANOVA p = 9.3 ∗ 10 −9 )\n  statistics:\n  - test: Kruskal-Wallis ANOVA\n    p: 9.3e-9\n  data: elsewhere\n  where: Allen Institute Cell Types Database, Gouwens et al. metadata (T-type Label), with the paper's\n    scores in github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n  criterion: Subclass is the first word of the t-type; t-types (subclass with first marker) with fewer\n    than 20 cells and cells without a recording date dropped, as in 2-variable-analysis.Rmd.\n    Kruskal-Wallis test of score across subclasses. Reproduced when p < 0.05 and the medians of Vip\n    and Lamp5 are both below those of Sst, Sncg and Serpinf1; partially when p < 0.05 and four of the\n    six pairs are so ordered. Pvalb is not placed by the text.\n- id: fig2e-gouwens-ttype\n  statement: Among finer mouse t-types, contamination differs between clusters of the same subclass\n    (Kruskal-Wallis p = 1.9e-8).\n  source: Results, Inter-donor differences, paragraph 2; Figure 2E\n  quote: Even among more fine-grained neuronal subtypes (i.e., cluster t-type), we observed\n    considerably different levels of microglial contamination among clusters from the same parent\n    subclass ( Figure 2 E, Kruskal-Wallis ANOVA p = 1.9 ∗ 10 −8 )\n  statistics:\n  - test: Kruskal-Wallis ANOVA\n    p: 1.9e-8\n  data: elsewhere\n  where: Allen Institute Cell Types Database, Gouwens et al. metadata, with the paper's scores in\n    github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n  criterion: Cells and t-types as in fig2d-gouwens-subclass, t-types aggregated to subclass with first\n    marker (Methods, Associations). Kruskal-Wallis test across t-types. Reproduced when p < 0.05.\n    Whether the paper's test spans all t-types or is run within subclasses is not stated (open); the\n    code runs one test across all t-types, which is followed.\n- id: figs3-gouwens-layer\n  statement: In mouse GABAergic interneurons, contamination differs between cortical layers.\n  source: Results, Inter-donor differences, paragraph 2; Figure S3\n  quote: We further observed differences in microglial contamination stratified by the neocortical\n    layer ( Figure S3 ), although some of these differences are explained by the cell type\n    associations described above.\n  data: elsewhere\n  where: Allen Institute Cell Types Database, Gouwens et al. metadata (structure), with the paper's\n    scores in github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n  criterion: Layer from the metadata structure field; Kruskal-Wallis test of score across layers, as\n    in 2-variable-analysis.Rmd (m8). Reproduced when p < 0.05. The supplement with Figure S3 was not\n    read, so no value is expected.\n- id: figs5c-scala-ttype\n  statement: In the Scala mouse motor cortex data, t-type identity is associated with contamination\n    among glutamatergic neurons (Kruskal-Wallis p = 1.8e-12), less clearly among GABAergic neurons (p\n    = 0.097).\n  source: Results, Inter-donor differences, paragraph 3; Figure S5C\n  quote: we observed that transcriptomic cell type identity was also associated microglial\n    contamination ( Figure S5 C, GABAergic. Kruskal-Wallis ANOVA p = 0.097, glutamatergic.\n    Kruskal-Wallis ANOVA p = 1.8 ∗ 10 −12 )\n  statistics:\n  - about: GABAergic t-types\n    test: Kruskal-Wallis ANOVA\n    p: 0.097\n  - about: glutamatergic t-types\n    test: Kruskal-Wallis ANOVA\n    p: 1.8e-12\n  data: elsewhere\n  where: Scala et al. 2021 data, github.com/berenslab/mini-atlas, with the paper's scores in\n    github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n  criterion: T-types with fewer than 10 cells dropped (Methods; 2-variable-analysis-scala.Rmd).\n    Kruskal-Wallis test per class. Reproduced when the glutamatergic p < 0.05; the GABAergic p is\n    reported against 0.097, which the paper does not call significant.\n- id: figs5d-gouwens-scala-matched-types\n  statement: Contamination of matched GABAergic t-types correlates modestly between the Gouwens and\n    Scala datasets (Pearson R = 0.38, p = 0.055), and Pvalb Vipr2 (chandelier) cells are the most\n    contaminated in both.\n  source: Results, Inter-donor differences, paragraph 3; Figure S5D\n  quote: Moreover, we observed a modest correlation between levels of microglial contamination among\n    matched GABAergic cell types in both the Gouwens and Scala datasets ( Figure S5 D, Pearson’s R =\n    0.38, p = 0.055). Intriguingly, both datasets showed the highest levels of microglial\n    contamination among Pvalb Vipr2 cells\n  statistics:\n  - test: Pearson correlation\n    statistic: R = 0.38\n    p: 0.055\n  data: elsewhere\n  where: Gouwens et al. (Allen Institute Cell Types Database) and Scala et al. (github.com/berenslab/\n    mini-atlas), with the paper's scores in github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n  expected:\n    quantity: Pearson R across matched GABAergic t-types\n    value: 0.38\n    tolerance: 0.038\n  criterion: Per t-type present in both datasets after each one's size filter, a summary score per\n    dataset, Pearson correlation across t-types. Whether the summary is the mean or the median is not\n    stated (open; both are shown). Reproduced when, under one reading, R is within tolerance and\n    Pvalb Vipr2 has the highest summary score in both datasets.\n- id: figs5a-scala-depth\n  statement: In the Scala data, neurons deeper from the pia show less contamination (GABAergic R =\n    -0.15, p = 0.00012; glutamatergic R = -0.27, p = 5.4e-8).\n  source: Results, Inter-donor differences, paragraph 3; Figure S5A\n  quote: we found that neurons recorded deeper from the pial surface displayed less microglia\n    contamination ( Figure S5 A, GABAergic. Pearson’s R = −0.15, p = 0.00012; glutamatergic. Pearson’s\n    R = −0.27, p = 5.4 ∗ 10 −8 )\n  statistics:\n  - about: GABAergic\n    test: Pearson correlation\n    statistic: R = -0.15\n    p: 0.00012\n  - about: glutamatergic\n    test: Pearson correlation\n    statistic: R = -0.27\n    p: 5.4e-8\n  data: elsewhere\n  where: Scala et al. 2021 data, github.com/berenslab/mini-atlas, with the paper's scores in\n    github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n  expected:\n  - quantity: Pearson R, GABAergic\n    value: -0.15\n    tolerance: 0.015\n  - quantity: Pearson R, glutamatergic\n    value: -0.27\n    tolerance: 0.027\n  criterion: Pearson correlation of score with soma depth from pia, per class. Reproduced when both R\n    are within tolerance with p < 0.05; partially when both are negative with p < 0.05.\n- id: fig2f-human-variance-partition\n  statement: In human neurons, donor identity explains the most variance in contamination (R2 20.3%),\n    then break-in time (9.25%), t-type (2.40%), seal resistance (2.16%) and medical condition (1.66%);\n    age, sex and soma depth each explain under 1%, and the model as a whole 35.6%.\n  source: Results, Inter-donor differences, paragraphs 4 and 5; Figure 2F top\n  quote: Among the human pyramidal neuron samples ( Figure 2 F, top), donor identity explained the\n    most neuron-to-neuron variability in microglial contamination (R 2 = 20.3%), followed next by\n    break-in time (R 2 = 9.25%), transcriptomic cellular identity (R 2 = 2.40%), neuron seal\n    resistance (R 2 = 2.16), and donor medical condition (R 2 = 1.66).\n  data: with_inputs\n  datasets:\n  - \"000209\"\n  expected:\n  - quantity: R2 donor\n    value: 20.3\n    tolerance: 2.03\n    unit: \"%\"\n  - quantity: R2 break-in time\n    value: 9.25\n    tolerance: 0.93\n    unit: \"%\"\n  - quantity: R2 t-type\n    value: 2.40\n    tolerance: 0.24\n    unit: \"%\"\n  - quantity: R2 seal resistance\n    value: 2.16\n    tolerance: 0.22\n    unit: \"%\"\n  - quantity: R2 medical condition\n    value: 1.66\n    tolerance: 0.17\n    unit: \"%\"\n  - quantity: total R2, human\n    value: 35.6\n    tolerance: 3.56\n    unit: \"%\"\n  criterion: Model of the Methods, score ~ sex + medical condition + scale(age) + scale(break-in\n    time) + scale(seal resistance) + scale(soma depth) + t-type + IBA1 bin + GFAP bin + (1 | donor),\n    lme4 REML = FALSE, on cells with every variable (code). Partition by readings R-a and R-b\n    (header). The total is the conditional R2 of the full model (the Results' \"in total\" alongside\n    the per-factor values; open, the marginal plus donor share is the same number). Reproduced when,\n    under one reading, every value is within tolerance and age, sex, depth, IBA1 and GFAP are each\n    under 1%; partially when donor is the largest and break-in time second.\n- id: fig2f-gouwens-variance-partition\n  statement: In mouse Gouwens neurons, animal identity explains the most variance (R2 2.98%), then\n    t-type (2.05%), with sex, age, break-in time and recording resistance each under 1%; the model\n    explains 5.27% in total.\n  source: Results, Inter-donor differences, paragraph 5; Figure 2F bottom\n  quote: Among mouse samples in the Gouwens dataset ( Figure 2 F, bottom), we found that the most\n    important factor associated with microglial contamination was donor/animal identity (R 2 = 2.98%)\n    followed by cell type identity (R 2 = 2.05)\n  data: with_inputs\n  datasets:\n  - \"000020\"\n  expected:\n  - quantity: R2 animal\n    value: 2.98\n    tolerance: 0.30\n    unit: \"%\"\n  - quantity: R2 t-type\n    value: 2.05\n    tolerance: 0.21\n    unit: \"%\"\n  - quantity: total R2, Gouwens\n    value: 5.27\n    tolerance: 0.53\n    unit: \"%\"\n  criterion: Model of the Methods, score ~ sex + scale(age) + scale(break-in time) + scale(seal\n    resistance) + t-type + (1 | animal), REML = FALSE, cells with every variable, Serpinf1 removed\n    (code). The Results name access resistance where the Methods and code have seal resistance; seal\n    resistance is followed and access resistance shown as a variant. Partition by readings R-a and R-b\n    (header); total as in fig2f-human-variance-partition. Reproduced when, under one reading, the\n    three values are within tolerance and the other factors are each under 1%.\n- id: figs5e-scala-variance-partition\n  statement: In the Scala data, animal identity explains the most variance, more in glutamatergic\n    (15.1%) than GABAergic (4.99%) neurons, then t-type (4.45% and 3.55%), with age, sex and depth\n    each under 2%.\n  source: Results, Inter-donor differences, paragraph 5; Figure S5E\n  quote: with animal identity explaining the most variance, particularly in glutamatergic cells\n    (GABAergic R 2 = 4.99%; glutamatergic R 2 = 15.1%), followed next by cell type identity\n    (GABAergic R 2 = 3.55%; glutamatergic R 2 = 4.45%)\n  data: elsewhere\n  where: Scala et al. 2021 data, github.com/berenslab/mini-atlas, with the paper's scores in\n    github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n  expected:\n  - quantity: R2 animal, GABAergic\n    value: 4.99\n    tolerance: 0.50\n    unit: \"%\"\n  - quantity: R2 animal, glutamatergic\n    value: 15.1\n    tolerance: 1.51\n    unit: \"%\"\n  - quantity: R2 t-type, GABAergic\n    value: 3.55\n    tolerance: 0.36\n    unit: \"%\"\n  - quantity: R2 t-type, glutamatergic\n    value: 4.45\n    tolerance: 0.45\n    unit: \"%\"\n  criterion: Model score ~ sex + scale(age) + scale(soma depth) + t-type + (1 | animal) per class,\n    t-types under 10 cells dropped (Methods), partition by readings R-a and R-b. Reproduced when, under\n    one reading, all four are within tolerance and the other factors are each under 2%.\n- id: fig3a-patchseq-contamination-signature\n  statement: Comparing the most with the least contaminated neurons gives 567 genes increased in human\n    and 422 in mouse (log2 fold change above 2.5, p below 0.01), including TNF, IL1B, IL6 and CCL2.\n  source: Results, The microglial transcriptomic signature, paragraph 2; Figures 3A, 3B and S6\n  quote: Numerous genes had significantly increased transcript amounts in Patch-seq neurons with high\n    contamination (log2 fold-change >2.5; p value <0.01), with 567 genes in human samples ( Figure 3 A\n    and Table S1 ) and 422 genes in mouse samples ( Figure S6 and Table S2 ).\n  data: elsewhere\n  where: Allen Institute Cell Types Database, Berg et al. and Gouwens et al. Patch-seq counts, with the\n    paper's scores in github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n  expected:\n  - quantity: genes up in high against low contamination, human\n    value: 567\n    tolerance: 57\n  - quantity: genes up in high against low contamination, mouse\n    value: 422\n    tolerance: 42\n  criterion: High and low groups are the top and bottom quartiles of score in human and deciles in\n    mouse; Seurat v3 FindMarkers with test.use = DESeq2, genes with avg_log2FC above 2.5 and unadjusted\n    p below 0.01 (Methods; 3-differential-expression-analysis.Rmd). The Quantification section names\n    a Wilcoxon test; DESeq2 is followed and Wilcoxon shown as a variant. Reproduced when both counts\n    are within tolerance and TNF, IL1B, IL6 and CCL2 are among the human genes.\n- id: fig3a-general-and-distinct-signatures\n  statement: Microglia against neurons in the dissociated references gives 797 human and 1,276 mouse\n    genes; of the Patch-seq signature, 292 human and 46 mouse genes are not in these general\n    signatures.\n  source: Results, The microglial transcriptomic signature, paragraph 3; Figures 3A and S6A\n  quote: We identified 797 such genes in human and 1,276 genes overexpressed in mouse microglia.\n  data: elsewhere\n  where: Allen Institute Cell Types Database, Hodge et al. human MTG and Yao et al. mouse SMART-seq\n    (accessed 09/25/2021), and the Patch-seq counts\n  depends_on:\n  - fig3a-patchseq-contamination-signature\n  expected:\n  - quantity: general microglia genes, human\n    value: 797\n    tolerance: 80\n  - quantity: general microglia genes, mouse\n    value: 1276\n    tolerance: 128\n  - quantity: Patch-seq distinct genes, human\n    value: 292\n    tolerance: 29\n  - quantity: Patch-seq distinct genes, mouse\n    value: 46\n    tolerance: 5\n  criterion: References as in the Methods, Hodge Microglia (246 nuclei) against Exc L2-3, L2-4 and\n    L3-4 in MTG (3609), Yao Micro-PVM (178 cells) against GABAergic in VIS and VISp (6846), DESeq2 via\n    FindMarkers with the same thresholds; distinct genes are Patch-seq signature genes not in the\n    general signature. Reproduced when all four counts are within tolerance.\n- id: fig3c-human-enrichment\n  statement: The human Patch-seq contamination signature is more enriched than the general microglia\n    signature for LPS-related and neurodegeneration-related gene sets, and is highly enriched for\n    Olah cluster 5, late response genes and disease-associated microglia.\n  source: Results, The microglial transcriptomic signature, paragraph 4; Figure 3C\n  quote: Specifically, the transcriptomic signature of Patch-seq microglial contamination was\n    considerably more enriched for LPS-related (FDR = 1.0 ∗ 10 −17 ) and neurodegeneration-related (FDR\n    = 1.2 ∗ 10 −16 ) gene signatures defined in Friedman et al. 35 compared to the general microglia\n    transcriptional signature ( Figure 3 C).\n  statistics:\n  - about: LPS module, Friedman et al.\n    test: hypergeometric (hypeR)\n    p: 1.0e-17\n    corrected: FDR\n  - about: neurodegeneration module, Friedman et al.\n    test: hypergeometric (hypeR)\n    p: 1.2e-16\n    corrected: FDR\n  - about: Olah et al. cluster 5\n    test: hypergeometric (hypeR)\n    p: 8.7e-45\n    corrected: FDR\n  - about: late response genes\n    test: hypergeometric (hypeR)\n    p: 1.2e-60\n    corrected: FDR\n  - about: disease-associated microglia\n    test: hypergeometric (hypeR)\n    p: 4.9e-46\n    corrected: FDR\n  data: elsewhere\n  where: the Patch-seq and reference signatures above, and gene sets from the supplements of Friedman\n    et al. 2018, Keren-Shaul et al. 2017, Mathys et al. 2017 and Olah et al. 2020\n  depends_on:\n  - fig3a-patchseq-contamination-signature\n  - fig3a-general-and-distinct-signatures\n  criterion: Hypergeometric test in hypeR of each signature against each gene set, FDR as reported\n    (Methods); gene sets converted between species with biomaRt getLDS, Olah cluster genes filtered to\n    those down in more than six other clusters. Reproduced when all five Patch-seq FDRs are below 0.05\n    and the Patch-seq FDR is lower than the general signature's for the LPS and neurodegeneration\n    modules. The background gene universe of the test is not given (open): hypeR's default and the\n    genes measured in the Patch-seq data are both shown.\n- id: figs6c-mouse-enrichment-similar\n  statement: In mouse, enrichments of the Patch-seq and general microglia signatures differ little.\n  source: Results, The microglial transcriptomic signature, paragraph 4; Figure S6C\n  quote: In mouse, we observed few major differences in enrichments between the Patch-seq microglial\n    signature and the general microglial signature ( Figure S6 C)\n  data: elsewhere\n  where: as fig3c-human-enrichment, for the Gouwens and Yao data\n  depends_on:\n  - fig3a-patchseq-contamination-signature\n  - fig3a-general-and-distinct-signatures\n  criterion: Enrichment as in fig3c-human-enrichment. The paper gives no measure of \"few major\n    differences\" and Figure S6C was not read. Reproduced when, for most gene sets (over half), the\n    two mouse signatures fall on the same side of FDR 0.05; this rule is a standard choice and the\n    outcome rests on it.\n- id: fig4c-human-example-cells\n  statement: Two FREM3 pyramidal cells from one donor at similar depths (355 and 331 um), one with\n    score 0.06 and one with 1.00, differ; the more contaminated cell has lower input resistance (96\n    against 167 MOhm), larger rheobase (110 against 70 pA), a more depolarized resting potential\n    (-67.8 against -70.6 mV) and AP trough (-42.8 against -45.9 mV).\n  source: Results, Microglial contamination is associated with alterations in intrinsic\n    electrophysiology, paragraph 2; Figure 4C\n  quote: For example, the more contaminated cell had a lower input resistance (96 vs. 167 MOhms),\n    greater rheobase (110 vs. 70 pA), a more depolarized resting membrane potential (−67.8 vs. −70.6\n    mV), and more depolarized minimum voltage following an action potential (i.e., AP trough voltage,\n    −42.8 vs. -45.9 mV) than the less contaminated cell, among other differences.\n  data: with_inputs\n  datasets:\n  - \"000209\"\n  expected:\n  - quantity: input resistance, high-score cell\n    value: 96\n    tolerance: 9.6\n    unit: MOhm\n  - quantity: input resistance, low-score cell\n    value: 167\n    tolerance: 16.7\n    unit: MOhm\n  - quantity: rheobase, high-score cell\n    value: 110\n    tolerance: 11\n    unit: pA\n  - quantity: rheobase, low-score cell\n    value: 70\n    tolerance: 7\n    unit: pA\n  - quantity: resting potential, high-score cell\n    value: -67.8\n    tolerance: 6.78\n    unit: mV\n  - quantity: resting potential, low-score cell\n    value: -70.6\n    tolerance: 7.06\n    unit: mV\n  - quantity: AP trough, high-score cell\n    value: -42.8\n    tolerance: 4.28\n    unit: mV\n  - quantity: AP trough, low-score cell\n    value: -45.9\n    tolerance: 4.59\n    unit: mV\n  criterion: The cells are ephys sessions 732091715 (high) and 732048771 (low) of donor H18.03.314,\n    files sub-731978186_ses-732091715 and sub-731978186_ses-732048771 (4a-ephys-analysis.Rmd comments\n    and 4b-ephys-analysis.ipynb). Features by IPFX under readings F-a and F-b (header). Reproduced\n    when, under one reading, every value is within tolerance and each difference has the paper's\n    sign; 10% of a voltage is wider than the gaps between the cells, so the signs carry the claim for\n    the two voltages.\n- id: fig4ab-human-frem3-correlations\n  statement: Across human FREM3 pyramidal cells, higher contamination goes with lower input resistance\n    (Pearson R = -0.22, p = 0.011) and a more depolarized AP trough (R = 0.17, p = 0.047).\n  source: Results, Microglial contamination is associated with alterations in intrinsic\n    electrophysiology, paragraph 2; Figures 4A and 4B\n  quote: Across human FREM3 pyramidal cells, we also saw that higher microglial contamination scores\n    were associated with lower input resistances ( Figure 4 A, Pearson’s R = −0.22, p = 0.011) and\n    more depolarized action potential through voltages ( Figure 4 B, left, Pearson’s R = 0.17, p =\n    0.047).\n  statistics:\n  - about: input resistance\n    test: Pearson correlation\n    statistic: R = -0.22\n    p: 0.011\n  - about: AP trough\n    test: Pearson correlation\n    statistic: R = 0.17\n    p: 0.047\n  data: with_inputs\n  datasets:\n  - \"000209\"\n  expected:\n  - quantity: Pearson R, score against input resistance\n    value: -0.22\n    tolerance: 0.022\n  - quantity: Pearson R, score against AP trough\n    value: 0.17\n    tolerance: 0.017\n  criterion: Berg cells of t-type FREM3 with a score, IPFX features under F-a and F-b. The code plots\n    input resistance on a log10 axis, so its Pearson R is on log10 input resistance; raw input\n    resistance is the other reading the text allows. AP trough is rheo_trough_v. Reproduced when,\n    under one reading, both R are within tolerance with p < 0.05; partially when both have the\n    paper's sign with p < 0.05.\n- id: fig4a-human-variance-explained\n  statement: Contamination explains 5.2% of the variance in input resistance among human FREM3\n    cells, similar to the 5.1% explained by depth from the pia.\n  source: Results, Microglial contamination is associated with alterations in intrinsic\n    electrophysiology, paragraph 2\n  quote: To provide context for these associations, microglial contamination explained 5.2% of the\n    cell-to-cell variation in input resistance values among human FREM3 pyramidal cells. However,\n    this value is similar to the variance in input resistance explained by the depth of the recorded\n    neuron from the pial surface, 5.1%\n  data: with_inputs\n  datasets:\n  - \"000209\"\n  depends_on:\n  - fig4ab-human-frem3-correlations\n  expected:\n  - quantity: variance in input resistance explained by score\n    value: 5.2\n    tolerance: 0.52\n    unit: \"%\"\n  - quantity: variance in input resistance explained by depth from pia\n    value: 5.1\n    tolerance: 0.51\n    unit: \"%\"\n  criterion: Neither the paper nor the code says how these were computed (open). Readings, squared\n    Pearson R of input resistance with score and with depth_from_pia_um over FREM3 cells, on (a) log10\n    or (b) raw input resistance. Reproduced when, under one reading, both are within tolerance.\n- id: fig4def-mouse-pvalb-sema3e\n  statement: Among mouse Pvalb Sema3e cells, higher contamination goes with lower input resistance\n    (Pearson R = -0.19, p = 0.023) and a more depolarized resting potential (R = 0.19, p = 0.022), and\n    an example cell with score 0.64 fails to sustain high-frequency firing where a cell with score\n    0.005 from the same animal does not.\n  source: Results, Microglial contamination is associated with alterations in intrinsic\n    electrophysiology, paragraph 3; Figures 4D, 4E and 4F\n  quote: Among these examples and other cells from the same t-type, we observed that cells with higher\n    microglia contamination displayed decreased input resistances ( Figure 4 D, Pearson’s R = −0.19,\n    p = 0.023) and more depolarized resting membrane potentials ( Figure 4 E, Pearson’s R = 0.19, p =\n    0.022), and greater failure in sustaining high frequency firing during sustained depolarizing\n    current injection ( Figure 4 F)\n  statistics:\n  - about: input resistance\n    test: Pearson correlation\n    statistic: R = -0.19\n    p: 0.023\n  - about: resting potential\n    test: Pearson correlation\n    statistic: R = 0.19\n    p: 0.022\n  data: with_inputs\n  datasets:\n  - \"000020\"\n  expected:\n  - quantity: Pearson R, score against input resistance\n    value: -0.19\n    tolerance: 0.019\n  - quantity: Pearson R, score against resting potential\n    value: 0.19\n    tolerance: 0.019\n  criterion: Gouwens cells of t-type Pvalb Sema3e (after the code's aggregation), IPFX features under\n    F-a and F-b. The code (4a-ephys-analysis.Rmd) keeps cells with input resistance between 50 and 300\n    MOhm for 4D, on a log10 axis (readings log10 and raw, as in fig4ab-human-frem3-correlations), and\n    cells with v_baseline below -50 mV for 4E; these filters are followed and the unfiltered results\n    shown. The examples are sessions 892441714 (low) and 892424119 (high) of animal 885375443\n    (4b-ephys-analysis.ipynb), compared at the shared steps of 230 and 250 pA. Reproduced when, under\n    one reading, both R are within tolerance with p < 0.05 and the high-score cell's last spike ends\n    earlier in the step, or its rate is lower, than the low-score cell's at both steps; partially when\n    the correlations hold in sign with p < 0.05.\n- id: fig4g-human-mixed-models\n  statement: In human pyramidal neurons, controlling for t-type, donor and depth, higher contamination\n    is associated with lower input resistance (beta = -0.68, SE 0.19, p = 4.5e-4) and higher AP\n    threshold (beta = 0.59, SE 0.26, p = 0.024) and AP trough (beta = 0.65, SE 0.24, p = 0.0093).\n  source: Results, Microglial contamination is associated with alterations in intrinsic\n    electrophysiology, paragraph 4; Figure 4G\n  quote: Most strikingly, we found that increased microglial contamination was associated with\n    significantly decreased input resistances (Beta = −0.68, SE = ±0.19, p = 4.5 ∗ 10 −4 ). In\n    addition, a number of suprathreshold features, including action potential threshold and trough\n    voltages, were also significantly associated with microglial contamination (Beta = 0.59, SE =\n    ±0.26, p = 0.024; Beta = 0.65, SE = ±0.24, p = 0.0093).\n  statistics:\n  - about: input resistance (log10)\n    test: linear mixed model, lmerTest\n    statistic: Beta = -0.68, SE = 0.19\n    p: 4.5e-4\n  - about: AP threshold\n    test: linear mixed model, lmerTest\n    statistic: Beta = 0.59, SE = 0.26\n    p: 0.024\n  - about: AP trough\n    test: linear mixed model, lmerTest\n    statistic: Beta = 0.65, SE = 0.24\n    p: 0.0093\n  data: with_inputs\n  datasets:\n  - \"000209\"\n  expected:\n  - quantity: beta, input resistance\n    value: -0.68\n    tolerance: 0.38\n  - quantity: beta, AP threshold\n    value: 0.59\n    tolerance: 0.51\n  - quantity: beta, AP trough\n    value: 0.65\n    tolerance: 0.48\n  criterion: Model scale(feature) ~ 1 + score + (1 | t-type) + (1 | donor) + scale(depth_from_pia_um)\n    on Berg cells, as the header states, features under F-a and F-b. Reproduced when, under one\n    reading, each beta is within tolerance with p < 0.05; partially when each has the paper's sign\n    with p < 0.05 for input resistance and at least one other.\n- id: fig4g-gouwens-mixed-models\n  statement: In mouse Gouwens interneurons, higher contamination is associated with lower input\n    resistance (beta = -0.31, SE 0.04, p = 1.2e-11), higher AP threshold (0.21, SE 0.06, p = 0.0013)\n    and trough (0.29, SE 0.06, p = 1.12e-6), and a more depolarized resting potential (0.24, SE 0.07,\n    p = 3.5e-4).\n  source: Results, Microglial contamination is associated with alterations in intrinsic\n    electrophysiology, paragraph 4; Figure 4G\n  quote: Among GABAergic mouse neurons from the Gouwens dataset ( Figures 4 G and Table S3 ), we also\n    observed decreased input resistances (Beta = −0.31, SE = ±0.04, p = 1.2 ∗ 10 −11 ) and increased\n    action potential threshold and trough voltages (Beta = 0.21, SE = ±0.06, p = 0.0013; Beta = 0.29,\n    SE = ±0.06, p = 1.12 ∗ 10 −6 ).\n  statistics:\n  - about: input resistance (log10)\n    test: linear mixed model, lmerTest\n    statistic: Beta = -0.31, SE = 0.04\n    p: 1.2e-11\n  - about: AP threshold\n    test: linear mixed model, lmerTest\n    statistic: Beta = 0.21, SE = 0.06\n    p: 0.0013\n  - about: AP trough\n    test: linear mixed model, lmerTest\n    statistic: Beta = 0.29, SE = 0.06\n    p: 1.12e-6\n  - about: resting potential\n    test: linear mixed model, lmerTest\n    statistic: Beta = 0.24, SE = 0.07\n    p: 3.5e-4\n  data: with_inputs\n  datasets:\n  - \"000020\"\n  expected:\n  - quantity: beta, input resistance\n    value: -0.31\n    tolerance: 0.08\n  - quantity: beta, AP threshold\n    value: 0.21\n    tolerance: 0.12\n  - quantity: beta, AP trough\n    value: 0.29\n    tolerance: 0.12\n  - quantity: beta, resting potential\n    value: 0.24\n    tolerance: 0.14\n  criterion: Model scale(feature) ~ 1 + score + (1 | t-type) + (1 | animal) on Gouwens GABAergic cells\n    selected as the header states, features under F-a and F-b. Reproduced when, under one reading,\n    each beta is within tolerance with p < 0.05; partially when each has the paper's sign with p <\n    0.05 for at least three of the four.\n- id: fig4g-gouwens-fi-slope-trend\n  statement: In mouse Gouwens interneurons, higher contamination shows a trend toward lower f-I slope\n    (beta = -0.10, SE 0.05, p = 0.059).\n  source: Results, Microglial contamination is associated with alterations in intrinsic\n    electrophysiology, paragraph 4; Figure 4G\n  quote: We further saw increased microglial contamination associated with more depolarized resting\n    membrane potentials (Beta = 0.24, SE = ±0.07, p = 3.5 ∗ 10 −4 ) and a trend toward decreased\n    frequency-current (FI) curve slopes (Beta = −0.10, SE = ±0.05, p = 0.059).\n  statistics:\n  - test: linear mixed model, lmerTest\n    statistic: Beta = -0.10, SE = 0.05\n    p: 0.059\n  data: with_inputs\n  datasets:\n  - \"000020\"\n  expected:\n    quantity: beta, f-I slope\n    value: -0.10\n    tolerance: 0.10\n  criterion: As fig4g-gouwens-mixed-models for fi_fit_slope. Reproduced when, under one reading, the\n    beta is negative and within tolerance; p is reported against 0.059, as the paper calls it a trend.\n- id: figs7-scala-mixed-models\n  statement: In the Scala data, higher contamination is associated with lower input resistance in\n    glutamatergic (beta = -0.61, SE 0.29, p = 0.033) and GABAergic neurons (beta = -0.41, SE 0.20, p =\n    0.049), and with higher sag ratio in glutamatergic neurons (beta = 1.0, SE 0.31, p = 0.0015).\n  source: Results, Microglial contamination is associated with alterations in intrinsic\n    electrophysiology, paragraph 4; Figure S7\n  quote: including decreased input resistances (glutamatergic. Beta = −0.61, SE = ±0.29, p = 0.033,\n    GABAergic. Beta = −0.41, SE = ±0.20, p = 0.049) and increased sag ratios among glutamatergic cells\n    (Beta = 1.0, SE = ±0.31, p = 0.0015)\n  statistics:\n  - about: input resistance, glutamatergic\n    test: linear mixed model, lmerTest\n    statistic: Beta = -0.61, SE = 0.29\n    p: 0.033\n  - about: input resistance, GABAergic\n    test: linear mixed model, lmerTest\n    statistic: Beta = -0.41, SE = 0.20\n    p: 0.049\n  - about: sag ratio, glutamatergic\n    test: linear mixed model, lmerTest\n    statistic: Beta = 1.0, SE = 0.31\n    p: 0.0015\n  data: elsewhere\n  where: Scala et al. 2021 electrophysiology features, github.com/berenslab/mini-atlas, with the\n    paper's scores in github.com/keon-arbabi/patch-seq-microglia at bb5c0e2\n  expected:\n  - quantity: beta, input resistance, glutamatergic\n    value: -0.61\n    tolerance: 0.57\n  - quantity: beta, input resistance, GABAergic\n    value: -0.41\n    tolerance: 0.40\n  - quantity: beta, sag ratio, glutamatergic\n    value: 1.0\n    tolerance: 0.61\n  criterion: Model scale(feature) ~ 1 + score + scale(depth) + (1 | t-type) + (1 | animal) per class,\n    on the original authors' features (Methods). How they were \"standardized ... to be broadly\n    consistent\" is in 4a-ephys-analysis-scala.Rmd, which is followed. Reproduced when each beta is\n    within tolerance with p < 0.05.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/arbabi-2023.yaml paper/10.1016-j.isci.2023.107329.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Fixing the colon in that criterion and restoring the exact wording (with colons, single-quoted) in the four quotes I had altered.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
p='claims/arbabi-2023.yaml'
s=open(p).read()
reps=[
("is not given (open): hypeR's default and the\n    genes measured in the Patch-seq data are both shown.",
 "is not given (open); hypeR's default and the\n    genes measured in the Patch-seq data are both shown."),
("""  quote: IBA1 and GFAP protein expression (markers of microglia and astrocytes, respectively) was
    associated with increased microglial contamination (GFAP. Figure 2 B left, Wilcoxon p = 0.067;
    IBA1. Figure 2 B right, Wilcoxon p = 0.10)""",
"""  quote: 'IBA1 and GFAP protein expression (markers of microglia and astrocytes, respectively) was
    associated with increased microglial contamination (GFAP: Figure 2 B left, Wilcoxon p = 0.067;
    IBA1: Figure 2 B right, Wilcoxon p = 0.10)'"""),
("""  quote: we observed that transcriptomic cell type identity was also associated microglial
    contamination ( Figure S5 C, GABAergic. Kruskal-Wallis ANOVA p = 0.097, glutamatergic.
    Kruskal-Wallis ANOVA p = 1.8 ∗ 10 −12 )""",
"""  quote: 'we observed that transcriptomic cell type identity was also associated microglial
    contamination ( Figure S5 C, GABAergic: Kruskal-Wallis ANOVA p = 0.097, glutamatergic:
    Kruskal-Wallis ANOVA p = 1.8 ∗ 10 −12 )'"""),
("""  quote: we found that neurons recorded deeper from the pial surface displayed less microglia
    contamination ( Figure S5 A, GABAergic. Pearson’s R = −0.15, p = 0.00012; glutamatergic. Pearson’s
    R = −0.27, p = 5.4 ∗ 10 −8 )""",
"""  quote: 'we found that neurons recorded deeper from the pial surface displayed less microglia
    contamination ( Figure S5 A, GABAergic: Pearson’s R = −0.15, p = 0.00012; glutamatergic: Pearson’s
    R = −0.27, p = 5.4 ∗ 10 −8 )'"""),
("""  quote: including decreased input resistances (glutamatergic. Beta = −0.61, SE = ±0.29, p = 0.033,
    GABAergic. Beta = −0.41, SE = ±0.20, p = 0.049) and increased sag ratios among glutamatergic cells
    (Beta = 1.0, SE = ±0.31, p = 0.0015)""",
"""  quote: 'including decreased input resistances (glutamatergic: Beta = −0.61, SE = ±0.29, p = 0.033,
    GABAergic: Beta = −0.41, SE = ±0.20, p = 0.049) and increased sag ratios among glutamatergic cells
    (Beta = 1.0, SE = ±0.31, p = 0.0015)'"""),
]
for a,b in reps:
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/arbabi-2023.yaml paper/10.1016-j.isci.2023.107329.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

All quotes match. The nine flagged values are p-values the text prints as "4.3 ∗ 10 −6" and the like; I checked each against the text. Validating against the schema:

**Agent calls Bash**

```bash
cd  python3 -c "
import json,yaml,jsonschema
s=json.load(open('schemas/claims.schema.json'));d=yaml.safe_load(open('claims/arbabi-2023.yaml'))
jsonschema.validate(d,s);print('ok',len(d['claims']))
import collections;print(collections.Counter(c.get('data','dataset') for c in d['claims']))
print(sum('criterion' in c for c in d['claims']), sum('statistics' in c for c in d['claims']), sum('expected' in c for c in d['claims']))
"; grep -n "—\|rather" claims/arbabi-2023.yaml | head
```

```
ok 28
Counter({'elsewhere': 17, 'with_inputs': 11})
28 16 18
```

**Agent**

I wrote `claims/arbabi-2023.yaml`. It passes the schema check, and the quote checker matches all 28 quotes. The checker also flags 9 p-values as "VALUE NOT FOUND" because the text prints them as "4.3 ∗ 10 −6"; I checked each one against the text and they are correct.

**What I read**
- **Paper:** the version of record, as open-access text from Europe PMC (PMC10374462): main text, figure legends 1 to 4, Table 1 and STAR Methods. No PDF was supplied.
- **Supplement:** missing. Document S1 (Figures S1 to S7, Tables S3 and S4) and Tables S1 and S2 appear only as titles. I went ahead because every claim rests on numbers the main text states, as earlier readers in the registry did in the same situation. Because of the gap, the Figure 4G features the text doesn't name (rheobase, sag, AP width and others from Table S3) have no claim, and no values are expected from the S3, S5 or S6 panels.
- **Code:** github.com/keon-arbabi/patch-seq-microglia at commit bb5c0e2, the R analyses plus the IPFX notebook. The repository also holds the paper's per-cell contamination scores. The script that built the full electrophysiology feature tables is not in it; those tables are read from a lab server path.

**Claims**
- 28 claims, all with quotes, 16 with statistics, 18 with expected values, all with criteria.
- 11 are `with_inputs`: the electrophysiology claims, which combine the NWB recordings with outside contamination scores. 4 use `000020` (mouse) and 7 use `000209` (human).
- 17 are `elsewhere`. These rest on transcriptomes, histology or the Scala data, which are in neither dataset.

**Details the paper leaves open, with the readings named**
- **Feature extraction settings:** (F-a) the notebook's settings (filter = 1, baseline_interval = 0.05, subthresh_min_amp = -100), or (F-b) IPFX defaults. The IPFX version is not pinned.
- **Variance partitioning (Fig. 2F, S5E):** (R-a) the Methods replace the term by a random intercept; (R-b) the code drops the term. R-a is the main reading.
- **Correlations on input resistance (Fig. 4A, 4D):** log10 or raw values. The code plots on a log axis, so its correlation is on log10.
- **The 5.2% and 5.1% variance explained:** the method is not stated anywhere; readings are the squared Pearson R on log10 or on raw input resistance.
- **Donor Kruskal-Wallis test:** I followed the code's choice of donors with more than two cells; all donors is shown as a variant.
- **Gouwens against Scala t-type correlation:** whether each type's summary is the mean or the median.
- **Enrichment:** the background gene set for the hypergeometric test.
- **Clustering and the "few differences" claims (Fig. 1, S6C):** the paper judges these by eye, so the test or rule I chose is named as a standard choice.

**Inconsistencies in the paper, recorded in the claims**
- The Gouwens variance model names access resistance in the Results but seal resistance in the Methods and the code.
- The differential expression test is DESeq2 in one Methods section and Wilcoxon in another; the code uses DESeq2.
- The Figure 3C legend puts the significance line at FDR 0.05; the code uses 0.01.
- The code rescales the contamination scores of each dataset to 0 to 1, a step the Methods don't state.

**Missing data a claim needed**
- Only the supplement, as above. The contamination scores, t-type labels and histology needed for the `with_inputs` claims are public in the paper's code repository and the Allen Institute Cell Types Database, not in either dataset.

## End of run

27 turns, 6 minutes, $2.31 at API prices, result: success.
