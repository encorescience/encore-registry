# bullock-2026 · claims · run 51916806203

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims | head -40; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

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

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-77937-8.txt",
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat tools/claims_check.py | head -80; ls schemas; cat papers/datasets/bullock-2026.yaml; ls paper/*; cut -c1-150 paper/*.txt | sed -n '130,410p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '130,300p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '300,410p' paper/*.txt; grep -o -i '[^.]*supplementary [^.]*\.[^.]*' paper/*.txt | sort -u | cut -c1-260
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rln -i 'supplement' claims/*.yaml | wc -l; grep -rh -i -E '^#.*supplement.*(not|missing|absent)' claims/*.yaml | head -40; git log --oneline | head -3; grep -rn -i 'supplement' docs/*.md docs/agents/*.md | head -40
```

```
537
# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
# supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in
# S2 Figs. Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not
# Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not
# printed in the text or a legend. The online supplement (Supplemental Figures S1 to S10) was not
# only supplementary file is the transparent reporting form, which was not read. The paper links no
# of the Supplemental Methods) and a PDF manual that could not be read here (no PDF renderer).
# under "Supplemental information". No PDF was supplied. The figures themselves were not seen, so
# and [44] for eplimited cannot be identified). The supplement (S1 to S5 Figs) was not
# garbles. Supplementary Videos 1 and 2 (illustrations of the model) were not supplied; no claim
# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
# Figure 3, figure supplement 1) could not be read and are not used.
# The supplement (Document S1, Figures S1 to S7 and their legends) is not in the text, and no PDF
# availability. The paper has no supplement and cites none. The PDF could not be rendered in this
# Supplementary Table 5 (the 447 screened variants) was not needed for any claim.
# Supplementary Figures 3 to 5; purified protein, Supplementary Table 2) are not in the data set;
# - Rise and decay times in vivo (Supplementary Table 3) are not defined: rise is the time from the
# The supplementary movies were not seen. Some p-values of the supplement (Supplementary Figs. 1c,
# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '134,205p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '206,300p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone --depth 1 https://github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN r 2>&1 | tail -3; cd r && git log -1 --format='%H %ad' && du -sh . && git ls-files | grep -v -i -E '\.(png|jpg|svg|pdf|wav)$' | head -200; git ls-files | wc -l
```

```
Cloning into 'r'...
5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320 Thu May 7 20:06:20 2026 -0400
5.6M	.
.gitignore
20210922-beh-lombard-effect-PLB/B01_group_analyze.R
20220922-behavior-overview-PLB/B00_combine_tables.R
20220922-behavior-overview-PLB/B01_trials_sentences_distribution copy.Rmd
20220922-behavior-overview-PLB/B01_trials_sentences_distribution.R
20220922-behavior-overview-PLB/B02_plot_sp_duration.R
20220922-behavior-overview-PLB/B03_plot_word_by_word_durations.R
20230524-subctx-lfp-group-PLB/.DS_Store
20230524-subctx-lfp-group-PLB/.Rhistory
20230524-subctx-lfp-group-PLB/A01_00_subject-metadata.tsv
20230524-subctx-lfp-group-PLB/A01_prepare_subject_TFR.asv
20230524-subctx-lfp-group-PLB/A01_prepare_subject_TFR.m
20230524-subctx-lfp-group-PLB/A01_prepare_subject_TFR.txt
20230524-subctx-lfp-group-PLB/A02_batch-A01_prepare_subject_TFR_20250723_1459.tsv
20230524-subctx-lfp-group-PLB/A02_batch_process.m
20230524-subctx-lfp-group-PLB/A02b_compile_group_annot_tables.R
20230524-subctx-lfp-group-PLB/A03_group_TFR.asv
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.figshare.com/v2/articles/32209947 | python3 -I -c "import json,sys;d=json.load(sys.stdin);print(d.get('title'));print(d.get('description'));print(d.get('version'),d.get('doi'),d.get('published_date'))"
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1)[:9000])"; sed -n 80,200p tools/claims_check.py; ls papers | head; ls papers/*/ | grep -i bullock
```

Result: the fetched text is not kept.

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "paper",
  "claims"
 ],
 "properties": {
  "schema_version": {
   "const": 2
  },
  "dataset": {
   "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
   "type": "object",
   "additionalProperties": false,
   "required": [
[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat README.md; wc -l 20*/*.R 20*/*.m; cat -n 20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R | sed -n '1,520p'
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ec3e005-1251-4196-8979-4e67dc62cbd1/tool-results/b63gytuhu.txt

Preview (first 2KB):
# Independent Basal Ganglia Neural Populations Encode Speech Production and Ambient-Noise Levels

This repository contains analysis code supporting the manuscript:

> *Independent Basal Ganglia Neural Populations Encode Speech Production and Ambient-Noise Levels*  
> by Latané Bullock, Matteo Vissani, Alan Bush, Jackie S. Kim, Lori L. Holt, Julie Fiez, Robert S. Turner, Todd M. Herrington, Jeffrey Schweitzer, Frank H. Guenther, R. Mark Richardson, submitted to *Nature Communications*

You can find the manuscript here: https://www.biorxiv.org/content/10.1101/2025.11.18.689157v1.

This README file was **partially generated by Claude Sonnet 4.6** and subsequently reviewed and edited by the authors.

---

## 1. System Requirements

### Operating systems
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat -n 20230524-subctx-lfp-group-PLB/A06_dpca.m
```

```
<persisted-output>
Output too large (36.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ec3e005-1251-4196-8979-4e67dc62cbd1/tool-results/bteeubf3l.txt

Preview (first 2KB):
     1	%% To do 
     2	% - compare DLPFC with and without loudness
     3	% - scan wider range of lambdas
     4	% - for SU data--can we decode? 
     5	%% Basic setup 
     6	clc;
     7	clear all;
     8	close all;
     9	tStart = tic;
    10	
    11	%initialize
    12	bml_defaults;
    13	ft_defaults;
    14	prettify_plots;
    15	
    16	
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n '60,400p' README.md; wc -l 20*/*.R 20*/*.m; sed -n '1,260p' 20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R | cut -c1-220
```

````
"RColorBrewer","lme4","lmerTest","ggpubr",
     "plotly","broom","arrow","testit","boot"
   ))
   ```

### Typical install time
- Package installation: 5–15 minutes  
- Repository setup: <1 minute

---

## 3. Demo

### Main analysis script
```
20230524-subctx-lfp-group-PLB/
└── A04v5_analyze_all_trials_bandpower_table.R
```

### Instructions to run
[... 329 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n '261,620p' 20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R | cut -c1-200
```

```
channel_notephys <- df %>% select(!matches("micro")) %>% colnames(.) 
  channel_notephys <- tibble(channel_notephys) %>%
    rename(channel = channel_notephys) %>%
    mutate(channel_orig = channel)
  
  lookup <- 
    bind_rows(channel, channel_notephys) %>%
    mutate(subject_id = df$subject_id[[1]], 
           run_id =     df$run_id[[1]])
  
  
  # Rename the columns in the data frame
  df <- df %>%
      rename_with(~ lookup$channel[match(., lookup$channel_orig)], .cols = everything())
  
  df <- 
    df %>% 
    select(where(~ !all(is.na(.))))
  
  list(data = df, channel_map = lookup)
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n '621,1000p' 20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R | cut -c1-200
```

```
fname <- "recordkeeping-and-tabulation_no-qualitycontrol"
write_tsv(cohort_tabulation, file=glue('{PATH_FIG}/A04v5_00_{fname}_{MODALITY}.tsv'))
fname <- "recordkeeping-and-tabulation_no-qualitycontrol"
write_tsv(cohort_tabulation %>% 
            summarize_all_stats() %>% 
            pivot_longer(everything()), 
          file=glue('{PATH_FIG}/A04v5_00_{fname}_{MODALITY}-stats.tsv'))
cohort_tabulation %>%
  group_by(target) %>%
  summarize(ns = sum(ns), nc = sum(nc), nr = sum(nr), nt = sum(nt))
# >> for LFP
# target    ns    nc    nr    nt
# GPi       11    51    18  1048
# STN       12    61    22  1375
}



if (MODALITY=="SU") {
  eeg_nest_test <-
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; grep -n -i -E '^#{2,}|^# .*----|wilcox|barnard|t\.test|sgolay|cor\.test|kendall|INC|DEC' 20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R | cut -c1-170; ls sub-DM-example/preproc 20210922-beh-lombard-effect-PLB
```

```
22:# Setup ---- 
130:    distinct() %>% 
131:    summarize(nc = n_distinct(interaction(subject_id, run_id, channel)), 
132:              ns = n_distinct(interaction(subject_id)), 
133:              nr = n_distinct(interaction(subject_id, run_id)), 
134:              nt = n_distinct(interaction(subject_id, run_id, trial_id)))
151:# Load tables ----
167:                                  str_detect(DISTAL_label_1, 'incerta') ~ 'ZI',
223:# -------------- for LFPs
311:# ------------- end LFP/SU 
338:# Extend data table with further annotations ----
471:eeg %>% group_by(subject_id, run_id) %>% select() %>% distinct()
482:#   # distinct(subject_id, run_id, time_GTC, .keep_all = TRUE) %>%
544:# Subset data table for relevant analyses ---- 
653:# Plot time-resolved warped behavioral data ----
672:  mutate(acousticspectrum_intensity = signal::sgolayfilt(acousticspectrum_intensity, p = 4, n = 51)) # p = polynomial order, n = window size (odd number)
690:# Fit a linear model with just global time and intercept ---- 
712:  # Fit full model including noise_type
819:      summarize(n_trial = n_distinct(trial_id)))) %>%
824:qc %>% select() %>% distinct() 
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n '1155,1240p;1297,1545p' 20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R | cut -c1-200
```

```
# Fit conditions LM: here we take the residuals from the time LM ----
fit_lm_conditions <- function(df, is_quality_control=FALSE) {
  # df <- lmtime_results_channelwise$data[[39]] ℹ In group 27: `subject_id = "DM1015"`, `run_id = 3`, `channel = "micro_m_2"`.
  # browser()
  
  
  # we have to massage the df to ensure that trials don't have more than 2 samples
  # --this interferes with the blockwise shuffle algorithm
  # also ensure here that we have enough trials for statistics
  ngrp_trl <- df %>% group_by(trial_id) %>% summarize(ngrp_trl = n())
  df <- df %>% 
    left_join(ngrp_trl, by = join_by(trial_id)) # %>% 
    # filter(!(ngrp_trl==3 & row_number()==1 & epoch=="BSLN")) %>%
    # filter(!(ngrp_trl==1))
  ngrp_trlepoch <- df %>% group_by(trial_id, epoch) %>% summarize(ngrp_trlepoch = n())
  df <- df %>% 
    left_join(ngrp_trlepoch, by = join_by(trial_id, epoch)) %>% 
    filter(ngrp_trlepoch==1) %>%
    select(-ngrp_trl, -ngrp_trlepoch)
  # now quality control--do we have enough data?
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n '1574,1845p' 20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R | cut -c1-200
```

```
# Plot channelwise permutation null distributions and actual values ----
n_obs <- nrow(lmcondition_results_channelwise) 
plot_top_n <- 20 # number of channels to plot,
var_str_coeffname <- "epochSPEECH" # noise_typeNOISE", "epochSPEECH", "noise_typeNOISExepochSPEECH
lmcondition_results_channelwise_subset <- 
  lmcondition_results_channelwise %>% 
  ungroup() %>% 
  arrange(desc(abs(across(glue("stat_{var_str_coeffname}"))))) %>% 
  slice_head(n=plot_top_n) %>%
  mutate(channel_id = paste(subject_id, channel, run_id, sep = "_")) %>%
  # select(-all_of(vars_channel_id)) %>%
  ungroup() %>%
  mutate(facet_order = fct_inorder(channel_id)) %>%
  group_by(facet_order)

ggplot() + 
  geom_histogram(data = lmcondition_results_channelwise_subset %>% 
                        select(all_of(c(glue("stat_permute_{var_str_coeffname}")))) %>% 
                        unnest(), 
                 aes(x = !!sym(glue("stat_{var_str_coeffname}")), y = ..density..), 
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n '1974,2265p' 20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R | cut -c1-200
```

```
# v1 Fit sliding window t-tests for each channel ---- 
# df <- lmtime_results_channelwise$data[[27]] # 93=DM1033 macro_Lc
winsize <- 0.250 # window size of data for the t-test
stride <- 0.1

# ----- option 1
tlock <- 'time_t0_SPEECH'
t_centers <- (seq(-2, 2, by = stride))
# # ----- option 2
# tlock <- 'timewarp_t0'
# t_centers <- (seq(2, 5, by = stride))

num_permutations <- 500
alpha = 0.01
min_cluster_size <- 5

apply_window_ttest <- function(t_center, df) {
  df2 <- 
    df %>%
    mutate(epoch = if_else(epoch!="BSLN", "SPEECH", epoch)) %>%
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n '2303,2590p' 20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R | cut -c1-190
```

```
# Plot over trialtime... two curves (color-by=noise_type), averaged first within channel (grand average or facet channel) ----
colorby <- "loudness_lvl" # or loudness_lvl or noise_type or fcr_lvl
facetby <- "region_all" # region_clean, region_all or channel
tmp_plot3 <-
  tmp_plot2 %>%
  filter(!is.na(!!sym(colorby))) %>%
  # mutate(region_clean = "region-all") %>%
  { if (facetby == "region_all") { mutate(., region_clean = "region-all")
    } else {.} } %>%
  # left join with a summary of the number of channels within each group
  mutate(noise_type = !!sym(colorby)) %>% # CAREFUL when this is uncommented...must change filename below manually
  left_join(. , get_nt_nc_ns_counts(., "region_clean") %>%
              mutate(region_clean_label = glue('{region_clean} ({nt}, {nc}, {ns})')), #region_clean, " (", n, ")")) %>%
            # select(-n), 
            by = join_by(region_clean)) %>% # %>% relocate(region_clean_label)
  # mutate(facet_label = paste0(region_clean, " (", n, ")")) %>%
  # mutate(noise_type = sample(noise_type)) %>% # DANGER shuffle noise type
  group_by(subject_id, run_id, channel, time, noise_type, region_clean_label) %>%
  summarise( # first summarize--across trials within each channel
    eeg_mean = mean(eeg_smoothed, na.rm = TRUE),
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n '2914,3225p' 20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R | cut -c1-190
```

```
# Plot sliding window statistics ---- 
channel_subset_name <- "active"
resp_type_filter <- c("INC") # , "DEC", "ns") # "INC", "DEC", "ns"
var_of_interest <- "peak_time" # earliest_time, peak_time, peak_amplitude, 
num_permutations <- 1000 

lmtime_results_channelwise3 <- 
  lmtime_results_channelwise_slttest %>%
  # filter(row_number() %in% sample.int(100, 15)) %>%
  {if (str_detect(channel_subset_name, "active")) 
  { semi_join(., lmcondition_results_channelwise %>% 
                filter(sig!="none"),
              by = join_by(subject_id, run_id, channel)) }
    else if (str_detect(channel_subset_name, "sig_epochSPEECH")) 
    { semi_join(., lmcondition_results_channelwise %>% 
                  filter(sig_epochSPEECH),
                by = join_by(subject_id, run_id, channel)) }
    else if (str_detect(channel_subset_name, "sig_noise_typeNOISE"))
    { semi_join(., lmcondition_results_channelwise %>% 
                  filter(sig_noise_typeNOISE),
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n '3227,3300p' 20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R | cut -c1-160; cat 20210922-beh-lombard-effect-PLB/B01_group_analyze.R | cut -c1-180
```

```
## Plot respiration signal, lombard vs quiet ----
# Load resp signals
resp <-
  tibble(subject_id_tmp=paste0('DM',subject_ids)) %>%
  mutate(path_annot=glue("{PATH_ANALYSIS}/data/resp/sub-{subject_id_tmp}_ses-intraop_task-lombard_resp.tsv")) %>%
  mutate(exists_annot=file.exists(path_annot)) %>%
  filter(exists_annot) %>%
  mutate(t = map(pull(., path_annot), function(x) read_tsv(x))) %>%
  unnest(t) %>%
  select(-path_annot, -exists_annot, -subject_id_tmp) %>%
  # rename(subject_id = subject_id_tmp) %>% # unnest the tibbles on each row
  group_by(subject_id) %>%
  mutate(noise_type=case_when(noise_type==0 ~ 'QUIET',
                              noise_type==1 ~ 'NOISE')) %>%
  mutate(noise_type=factor(noise_type, levels=c("QUIET", "NOISE")))

resp_plot <-
  resp %>% # filter(subject_id=="DM1033") %>% filter()
  # filter(any_of(c('rms', 'min', 'max', 'range')) >4) %>% (resp_value < 4 & resp_value >-4) %>%)
  pivot_longer(cols=c('rms', 'min', 'max', 'range'), names_to = 'resp_name', values_to = 'resp_value') %>%
[... 525 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n '54,420p' 20230524-subctx-lfp-group-PLB/A06_dpca.m | cut -c1-170
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n '420,783p' 20230524-subctx-lfp-group-PLB/A06_dpca.m | cut -c1-170
```

```
% PATH_DATA_INPUT = "Y:/DBS/groupanalyses/task-lombard/20230524-subctx-lfp-group-PLB/data/tlock-audio-on_chs-PMC/dpca_tensor_timewarped_withmeta_202505071709.h5";

% % SU
% loudness_lvls = 'lowhalf-loudhalf'; % 'lowhalf-loudhalf'
% PATH_DATA_INPUT = 'Y:\DBS/groupanalyses/task-lombard/20231122-firing-rate_rep/latane/data/dpca_tensor_timewarped_loudness-lowhalf-loudhalf_202505141138.h5';
% log_hash = [log_hash '_loudness-' loudness_lvls]
%% Set paths v1  
% % which task?
% TASK = 'lombard';
% level = 'sentence';
% 
% 
% PATH_DBS = fullfile(PATH_SERVER,'DBS');
% 
% if MODALITY=="SU"
%     PATH_DERIVATIVES = fullfile(PATH_DBS,'derivatives');
%     PATH_GROUPANALYSES = fullfile(PATH_DBS,'groupanalyses');
%     PATH_ANALYSIS = fullfile(PATH_GROUPANALYSES,'task-lombard','20231122-firing-rate_rep', 'latane');
%     PATH_ANNOTOUTPUT = fullfile(PATH_ANALYSIS,'annot');
%     PATH_RESULTSOUTPUT = fullfile(PATH_ANALYSIS,'results','output');
[... 347 more lines not kept]
```

```
for n = 1:size(X,1)
        for s = 1:size(X,2)
            assert(isempty(find(isnan(X(n,s,:,1:trialNum_all(n,s))), 1)), 'Something is wrong!')
        end
    end
else assert(0, 'X data dims not recognized') 
end

% aa = squeeze(X(n,s,d,:,1:trialNum_all(n,s,d))); 
%% run dPCA
% *** Don't change this if you don't know what you are doing! ***
% firingRates array has [N S D T E] size; herewe ignore the 1st dimension
% (neurons), i.e. we have the following parameters:
%    1 - NOISE/QUIET
%    2 - low3rd/mid3rd/loud3rd
%    3 - time
% There are three pairwise interactions:
%    [1 3] - lombard/time interaction

%    [2 3] - auditory|task/time interaction
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
from scipy.stats import barnard_exact as b
for n,t in {'LFP':[[37,3],[44,6]],'SU speech-only 23':[[23,6],[15,11]],'SU speech-total 23':[[17,6],[21,11]]}.items():
  for a in ('two-sided','less','greater'): print(n,a,round(b(t,alternative=a).pvalue,4))
"; ls claims | grep -i -E 'vissani|bush|chrab|lipski'; grep -c '' claims/adams-2017.yaml
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy.stats import barnard_exact as b
ModuleNotFoundError: No module named 'scipy'
440
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b.py <<'E'
from math import comb,sqrt
def T(a,n1,b,n2):
    p=(a+b)/(n1+n2); v=p*(1-p)*(1/n1+1/n2)
    return 0 if v==0 else (a/n1-b/n2)/sqrt(v)
def barn(a,n1,b,n2):
    t=T(a,n1,b,n2); two=[];one=[]
    for i in range(n1+1):
        for j in range(n2+1):
            s=T(i,n1,j,n2)
            if abs(s)>=abs(t)-1e-9: two.append((i,j))
            if (s<=t+1e-9 if t<0 else s>=t-1e-9): one.append((i,j))
    f=lambda S:max(sum(comb(n1,i)*comb(n2,j)*p**(i+j)*(1-p)**(n1+n2-i-j) for i,j in S) for p in [k/500 for k in range(1,500)])
    return t,f(one),f(two)
for n,x in {'LFP both3 of 40, 6 of 50':(3,40,6,50),'SU 6/29, 11/26 (code cells)':(6,29,11,26),'SU 6/23, 11/32 (text)':(6,23,11,32)}.items():
    print(n,[round(v,4) for v in barn(*x)])
E
python3 $TMPDIR/b.py
```

```
LFP both3 of 40, 6 of 50 [-0.7071, 0.3125, 0.6044]
SU 6/29, 11/26 (code cells) [-1.7321, 0.0483, 0.0934]
SU 6/23, 11/32 (text) [-0.6561, 0.3375, 0.6036]
```

**Agent calls Bash**

```bash
cat > claims/bullock-2026.yaml <<'EOF'
# Claims for Bullock, Vissani, Bush et al. (2026), "Independent basal ganglia neural populations
# encode speech production and ambient-noise levels", Nature Communications,
# doi:10.1038/s41467-026-77937-8.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record, full text from PubMed Central (PMC13710957, JATS XML
# flattened), with the main text, figure legends and Methods. No PDF was supplied, so no figure was
# seen. The Supplementary Information (Supplementary Figs. 1 to 11, Supplementary Tables 1 and 2),
# the Source Data files and the peer review file are cited but were not supplied and were not read.
# Claims on supplementary figures rest on the sentences and p-values the main text prints for them.
# Findings whose numbers are only in the supplement (unit quality in GP against STN, and waveform
# shape of INC against DEC units, Supplementary Fig. 7) have no claim.
#
# CODE READ. github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit
# 5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320. It holds preprocessing and figure scripts. Those used
# below are "A04v5" (20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R, for
# LFP and units), "A06" (A06_dpca.m in the same folder) and "B01"
# (20210922-beh-lombard-effect-PLB/B01_group_analyze.R). Its README says sections of A04v5 "must be
# run and hand-tweaked" for each figure, so a setting in the script need not be the one behind a
# printed number. The repository also holds an annotation table of one participant, not opened.
#
# DATA THE PAPER USED. 23 patients (17 men, 6 women, age 16 to 82) with Parkinson's disease or
# dystonia, awake during DBS surgery; 12 with STN and 11 with GPi targets. In each trial a sentence
# (one of ten) was heard and read, then repeated aloud after a go cue. Epochs are BSLN (1 s
# intertrial gap), STIMULUS (about 2 s), PREP (go cue to speech onset, called RT in the code) and
# SPEECH. Blocks of 10 trials alternate in pseudorandom order between NOISE (70 dB multitalker
# babble, on through the whole block) and QUIET; up to 8 blocks per run, 1 to 3 runs, 105 +/- 56
# trials per participant (range 18 to 237). Left hemisphere only. LFPs come from macroelectrode rings
# 3 mm above the microelectrode tip, units from the microelectrode. The final statistics used 51 GP
# and 49 STN LFP sites, and 23 GP and 35 STN units; the channel models used 90 sites and 55 units.
# Other variables are the timed voice intensity (Praat), F0, vowel duration, formants, respiration
# belt, MNI coordinates and MDS-UPDRS III scores.
# The paper names DABI, project U01NS117836 (https://dabi.loni.usc.edu/projects/U01NS117836), as the
# deposit of the recordings, without audio, and says the plotted points are in its Source Data
# files. It does not name the figshare item. That item's title and description say it holds LFP
# high-gamma activity and unit firing rate for 3 subjects. Every number below is for the cohort.
#
# COMMON METHODS, cited by name in the criteria.
# LFP measure. Broadband gamma activity (BGA): multitaper DPSS power (FieldTrip mtmconvol, foi 130,
#   tapsmofreq 65, 10 ms steps), log-transformed (Methods, Local field potentials; log10 in A04v5).
#   The paper names the band as 60 to 250 Hz (Results) and 60 to 200 Hz (Methods); the parameters
#   give 65 to 195 Hz. The Methods' parameters are used.
# Unit measure. Firing rate at 100 Hz, all quality grades (Methods, Single-units). How spikes
#   became a rate (kernel or bin) is open; the code reads rates computed elsewhere. A deposited
#   rate is used as it is.
# Smoothing for traces. 3rd-order, 51-point Savitzky-Golay filter (Methods, Statistics; A04v5).
#   The Methods also name 50 ms bins, A04v5 uses 20 ms bins; a plotting choice.
# Trial and channel selection. Artifact trials removed, and channels with more than 30% artifactual
#   bins (Methods, Data selection). Units need at least 10 trials in each of NOISE and QUIET (same
#   section). A04v5 applies the 10-trial rule to LFP sites too, and also drops trials 0 and 1 and,
#   per channel, trials whose mean lies over 1.5 IQR outside the quartiles. The Methods do not
#   state these last two; they are the code's choice, shown as a variant.
# Drift removal. Methods, Permutation tests: residuals of A ~ 1 + time + time^2 per channel and run.
#   A04v5 fits time, time^2 and NOISE_TYPE together, subtracts the time part only, then subtracts
#   the mean of the QUIET baseline. The two can differ for NOISE effects, so both are readings
#   wherever a criterion says "drift removal, both readings".
# Time warping. STIMULUS onset 0, STIMULUS offset 2, SPEECH onset 3, SPEECH offset 5.3 s, linear
#   between events (Results; Fig. 1F; A04v5). The Methods print 5 s for the offset; every window
#   used below ends before it, so it is a variant.
# Region. By DBS target, all pallidal sites pooled as GP (Results, STN and GP are modulated,
#   paragraph 3; A04v5 assigns region by target).
# Channel model. A ~ 1 + time + time^2 + NOISE_TYPE + EPOCH + NOISE_TYPE x EPOCH on trial-window
#   means, SPEECH = mean of 0 to 0.5 s from speech onset, BSLN = mean of -0.5 to 0 s from stimulus
#   onset (Fig. 3E,F legend). Null by permuting the residuals of the model without the factor,
#   within noise blocks and then across blocks, added back to its prediction, 1000 times (Methods).
#   Open: the statistic and threshold. Reading (a), the Methods: the coefficient outside the 2.5 to
#   97.5 percentile of its null. Reading (b), Results and Fig. 3 legend with A04v5: the ANOVA
#   F-statistic above the 95th percentile of its null. The code's other settings are one variant:
#   500 unblocked residual shuffles, SPEECH as the first 1 s, BSLN as the whole epoch, and the first
#   1 s of STIMULUS as a third level of EPOCH.
# Task-active channel. One with a significant SPEECH or NOISE effect in the channel model (A04v5,
#   "active").
#
# EXPECTED VALUES. Tolerance is 10% of the value unless the paper prints an interval; for bootstrap
# means it is half the width of the printed 95% interval. Counts printed as "n of N" are given as
# percentages.
#
# INCONSISTENCIES IN THE PAPER, each handled in the claim named.
# - Lombard effect p is 2.22e-16 in the Results and 1.8e-15 in the Fig. 1D legend
#   (fig1d-lombard-intensity).
# - The text gives 23 of 55 units as SPEECH modulated with 6 of them also NOISE modulated. A04v5
#   passes 15, 23, 11 and 6 to Barnard's test, where 23 is the SPEECH-only cell, so 29 of 55 would be
#   SPEECH modulated. Recomputed from the counts, the printed p = 0.048 follows (one-sided) from the
#   code's table and not from the text's, which gives about 0.34 (fig3f-su-proportions,
#   fig3f-su-anticorrelated).
# - The GP unit centroids printed show task-active units more medial, not more lateral
#   (fig2g-gp-su-centroid).
# - The Fig. 4 legend gives both angles as LFP-BGA; the text shows that the second is for units.
# - Mean SPL rises from 67.6 to 70.9 dB, a difference of 3.3 dB, but the increase is given as 3.6 dB
#   (lombard-spl-increase).
schema_version: 2
paper: doi:10.1038/s41467-026-77937-8
claims:
- id: fig1d-lombard-intensity
  statement: Participants spoke louder in the NOISE than in the QUIET condition, at the level of the
    cohort.
  source: Results, Participants spoke louder in the presence of ambient noise, paragraph 2; Figure 1D
  quote: At the cohort level, participants spoke louder in the NOISE condition (one-side paired
    t-test, p = 2.22e-16)
  statistics:
  - about: NOISE against QUIET, Results
    test: one-sided paired t-test
    p: 2.22e-16
    n: 23 participants
  - about: NOISE against QUIET, Figure 1D legend
    test: one-sided paired t-test
    p: 1.8e-15
    n: 23 participants
  criterion: Per trial, the mean voice intensity in the SPEECH window; per participant, the mean over
    NOISE and over QUIET trials (Methods, Behavioral analyses). Reproduced when a one-sided paired
    t-test over participants (NOISE above QUIET) has p < 0.05. The two printed p-values differ and
    neither is a target.
- id: fig1e-lombard-every-participant
  statement: Every one of the 23 participants showed the increase in voice intensity in NOISE.
  source: Results, Participants spoke louder in the presence of ambient noise, paragraph 2; Figure 1E
  quote: All (23/23) participants showed the effect (unpaired t-test within participant, alpha = 0.05
    threshold
  expected:
    quantity: participants with a significant increase
    value: 100
    tolerance: 0
    unit: percent
  criterion: Per participant, an unpaired t-test of the per-trial mean voice intensity in the SPEECH
    window, NOISE against QUIET trials, alpha 0.05 (Methods, Behavioral analyses). The Methods run it
    on the trials of "a given run", the Results per participant. The readings are (a) trials pooled
    over a participant's runs and (b) each run by itself. Whether it is one-sided is open; two-sided is
    used, with the mean higher in NOISE. Reproduced when every participant passes under one
    reading. No tolerance, as the claim is that all do.
- id: lombard-spl-increase
  statement: In the first 12 participants, with calibrated audio, speech averaged 67.6 dB SPL in QUIET
    and 70.9 dB SPL in NOISE, a mean increase of 3.6 dB.
  source: Methods, Acoustic echo cancellation, paragraph 2
  quote: The mean SPL was 67.6 ± 4.3 dB in the quiet condition and 70.9 ± 4.0 dB in the noisy
    condition. The mean increase in vocal intensity from the quiet to noisy condition was 3.6 dB
  expected:
  - quantity: mean SPL of speech, QUIET
    value: 67.6
    tolerance: 4.3
    unit: dB SPL
  - quantity: mean SPL of speech, NOISE
    value: 70.9
    tolerance: 4.0
    unit: dB SPL
  - quantity: mean increase from QUIET to NOISE
    value: 3.6
    tolerance: 0.36
    unit: dB
  criterion: Uses the audio after echo cancellation, calibrated by the three beeps of known intensity
    at the start of each run (Methods, same paragraph). The tolerances of the two levels are the
    printed spreads. The increase can be read as (a) the mean of participants' differences or (b) the
    difference of the two means, which the printed values put at 3.3 dB. Reproduced when both levels
    and the increase, under one reading, are within tolerance.
- id: figs1-f0-increase
  statement: Fundamental frequency was higher in NOISE than in QUIET.
  source: Results, Participants spoke louder in the presence of ambient noise, paragraph 3;
    Supplementary Figure 1
  quote: In the NOISE condition we observed increased fundamental frequency (Supplementary Fig. 1 ;
    one-sided paired t-test p = 5.4e-9)
  statistics:
  - test: one-sided paired t-test
    p: 5.4e-9
  criterion: Per participant, the mean F0 of the produced vowels, averaged within trial and then over
    the trials of each condition (B01). Reproduced when a one-sided paired t-test over participants
    (NOISE above QUIET) has p < 0.05.
- id: figs1-vowel-duration-increase
  statement: Vowels were longer in NOISE than in QUIET.
  source: Results, Participants spoke louder in the presence of ambient noise, paragraph 3;
    Supplementary Figure 1
  quote: increased vowel duration (Supplementary Fig. 1 ; one-sided paired t-test p = 2.1e-6)
  statistics:
  - test: one-sided paired t-test
    p: 2.1e-6
  criterion: Per participant, the mean duration of the produced vowels, averaged within trial and then
    over the trials of each condition (B01). Reproduced when a one-sided paired t-test over
    participants (NOISE above QUIET) has p < 0.05.
- id: figs1-vowel-space-expansion
  statement: The vowel space was larger in NOISE than in QUIET, measured by the formant centralization
    ratio.
  source: Results, Participants spoke louder in the presence of ambient noise, paragraph 3;
    Supplementary Figure 1
  quote: expanded vowel space as measured by the formant centralization ratio 17 (Supplementary Fig. 1
    ; one-sided paired t-test p = 0.001)
  statistics:
  - test: one-sided paired t-test
    p: 0.001
  criterion: The ratio is computed per trial from the mean formants of the vowels IY, UW and AA as
    (F2_UW + F2_AA + F1_IY + F1_UW) / (F2_IY + F1_AA) (B01), then averaged per participant and
    condition. A larger vowel space is a lower ratio. Reproduced when a one-sided paired t-test over
    participants (NOISE below QUIET) has p < 0.05.
- id: figs2-respiration-depth
  statement: Respiratory depth, measured by a belt over the rib cage, was larger in NOISE than in
    QUIET.
  source: Results, Participants spoke louder in the presence of ambient noise, paragraph 3;
    Supplementary Figure 2
  quote: respiratory depth, as measured by a force transduction belt over the rib cage, was larger in
    the NOISE vs QUIET condition (Supplementary Fig. 2 )
  criterion: The main text and Methods name no test. A04v5 (Plot respiration signal) takes the range
    of the normalized respiration trace in each trial, drops ranges of 7 or more, averages per
    participant and condition, and compares conditions with a paired Wilcoxon signed-rank test.
    Reproduced when that test, two-sided, has p < 0.05 with the range larger in NOISE. The window and
    normalization of the trace are computed outside the code and are open; the readings are the whole
    trial and the SPEECH epoch, each on the trace z-scored within run.
- id: epoch-durations
  statement: The STIMULUS period lasted 1.97 s, the reaction time 0.97 s and SPEECH 2.3 s on average.
  source: Results, Participants spoke louder in the presence of ambient noise, paragraph 4; Figure 1B
    and 1C
  quote: The STIMULUS period was 1.97 ± 0.21 s (mean ± sd), RT was 0.97 ± 0.26 s, and SPEECH was 2.3 ±
    0.38 s
  expected:
  - quantity: mean STIMULUS duration
    value: 1.97
    tolerance: 0.21
    unit: s
  - quantity: mean reaction time (PREP duration)
    value: 0.97
    tolerance: 0.26
    unit: s
  - quantity: mean SPEECH duration
    value: 2.3
    tolerance: 0.38
    unit: s
  criterion: Durations between event times, averaged within run and then over runs, as A04v5 does
    (summarize behavioral data). The tolerances are the printed standard deviations. The mean over
    participants is shown as a variant.
- id: fig1f-warping-aligns-intensity
  statement: Linear time warping to the task events sharpens the rise of voice intensity at speech onset
    and its fall at speech offset, compared with locking to stimulus onset alone.
  source: Results, Participants spoke louder in the presence of ambient noise, paragraph 4; Figure 1F
  quote: the time warping approach effectively aligned signals across trials and subjects, sharpening
    the increase of acoustic intensity at SPEECH onset and sharpening the decrease at SPEECH offset
  criterion: Grand average voice intensity in QUIET and NOISE (mean within participant, then over
    participants), locked to stimulus onset, before and after warping (Fig. 1F legend). The paper
    shows this by eye and gives no measure. "Sharper" is read as a steeper slope. Reproduced when, in
    both conditions, the largest positive slope around speech onset and the largest negative slope
    around speech offset are both steeper after warping.
- id: figs4-updrs-off-no-correlation
  statement: Among participants with Parkinson's disease, the size of the Lombard effect was not related
    to preoperative off-medicine MDS-UPDRS part III scores.
  source: Results, Participants spoke louder in the presence of ambient noise, paragraph 5;
    Supplementary Figure 4
  quote: We found no relationship between preoperative off-medicine MDS-UPDRS part III scores and
    Lombard effect size (Spearman correlation, p = 0.73)
  statistics:
  - test: Spearman correlation
    p: 0.73
  criterion: A claim of absence. Effect size is mean voice intensity in NOISE minus QUIET per
    participant, in the participants with Parkinson's disease. Reproduced when the Spearman
    correlation has p >= 0.05. Report rho.
- id: figs4-updrs-medication-no-correlation
  statement: Among participants with Parkinson's disease, the size of the Lombard effect was not related
    to the change in MDS-UPDRS part III with dopaminergic medicine.
  source: Results, Participants spoke louder in the presence of ambient noise, paragraph 5;
    Supplementary Figure 4
  quote: nor between the dopaminergic medicine MDS-UPDRS part III change (off-medicine minus
    on-medicine) and Lombard effect size as measured by speech loudness (Spearman correlation, p = 0.42)
  statistics:
  - test: Spearman correlation
    p: 0.42
  criterion: A claim of absence. As figs4-updrs-off-no-correlation, with the off-medicine minus
    on-medicine score. Reproduced when the Spearman correlation has p >= 0.05. Report rho.
- id: figs5-targets-similar-behavior
  statement: Participants with STN and GP targets had similar reaction times and utterance durations.
  source: Results, Participants spoke louder in the presence of ambient noise, paragraph 6;
    Supplementary Figure 5
  quote: Participants with STN and GP targets exhibited similar reaction times and utterance durations
    (Supplementary Fig. 5 ; Wilcoxon rank-sum, reaction time p = 0.27, utterance duration p = 1.0)
  statistics:
  - about: reaction time, STN against GP
    test: Wilcoxon rank-sum
    p: 0.27
  - about: utterance duration, STN against GP
    test: Wilcoxon rank-sum
    p: 1.0
  criterion: A claim of absence. One value per participant for each measure, compared between target
    groups by a two-sided Wilcoxon rank-sum test. Reproduced when both have p >= 0.05. Whether the value
    is a mean or a median over trials is open (Fig. 1B sorts participants by median); the median is
    used and the mean is shown.
- id: figs7-beta-desynchronization
  statement: The basal ganglia LFPs showed strong beta-band desynchronization during the task.
  source: Results, STN and GP are modulated by speech production, paragraph 4; Supplementary Figure 7
  quote: We verified that the LFPs exhibited strong beta-band desynchronization
  criterion: Power from 7-cycle Morlet wavelets at 40 log-spaced frequencies from 4 to 250 Hz, each time
    baselined to the 1 s before stimulus onset (Methods, Local field potentials, paragraph 4),
    averaged over trials and channels. The text gives no band edges, window or test. The band is
    taken as the conventional 13 to 30 Hz, a standard choice. The windows allowed are (a) SPEECH and
    (b) PREP to the end of SPEECH. Reproduced when, under one window, mean beta power is below
    baseline over channels by a two-sided Wilcoxon signed-rank test at p < 0.05, the test the paper
    uses for its other channel averages.
- id: fig2b-lfp-positive-only
  statement: Speech-related deflections of LFP broadband gamma activity were positive, with no
    decreases, at the task-active sites.
  source: Discussion, Single unit-LFP relationship, paragraph 4; Figure 2B
  quote: we observed exclusively positive speech-related deflections in LFP-BGA
  depends_on:
  - fig3e-lfp-proportions
  criterion: Each task-active LFP site is typed by the sliding-window t-tests of Methods, Determining
    significant activation (250 ms windows every 100 ms from -2 to 2 s around speech onset, against
    baseline), as INC or DEC by the sign of the largest absolute coefficient. A04v5 fixes what the
    Methods leave out; baseline is the 0.75 s before stimulus onset, windows end at the stated time, and
    only windows with p < 0.01 in runs of more than 5 count. Reproduced when no task-active site is
    DEC. The legend of Fig. 2D speaks of DEC channels, so the count and size of any is reported.
- id: fig2c-su-inc-dec-counts
  statement: Of 58 single units, 26 increased and 12 decreased their firing rate around speech, and 20
    were not significantly modulated.
  source: Results, STN and GP are modulated by speech production, paragraph 6; Figure 2C and 2E
  quote: There were 26/58 INC SUs and 12/58 DEC SUs, leaving 20/58 SUs that were not significantly
    task-modulated
  expected:
  - quantity: units of increasing type
    value: 44.8
    tolerance: 4.5
    unit: percent
  - quantity: units of decreasing type
    value: 20.7
    tolerance: 2.1
    unit: percent
  - quantity: units not modulated
    value: 34.5
    tolerance: 3.4
    unit: percent
  criterion: Units are typed by the sign of the largest absolute coefficient in the -2 to 2 s window
    around speech onset (Results, same paragraph). Two readings of the test. (a) The sliding-window
    unpaired t-tests of the Methods with A04v5's settings, as in fig2b-lfp-positive-only. (b)
    The "sliding-window bootstrapped mean differences" of the Results, with the same windows and 500
    draws, a window being significant when its 95% interval excludes 0. Reproduced when all three
    percentages are within tolerance under one reading; partially reproduced when both types occur and
    INC outnumbers DEC.
- id: fig2d-stimulus-no-lfp-response
  statement: Neither STN nor GP broadband gamma activity increased in response to the stimulus.
  source: Results, STN and GP are modulated by speech production, paragraph 5; Figure 2D
  quote: Neither STN or GP LFP-BGA activated in response to the stimulus
  depends_on:
  - fig3e-lfp-proportions
  criterion: A claim of absence for which the paper names no test. The test used for its other
    time courses is taken, a bootstrap over channels at each time point with a two-sided 95% interval
    (Methods, Determining significant activation; A04v5), applied to the mean of INC task-active sites
    in each region against the QUIET and NOISE baseline mean. Reproduced when in neither region the
    interval lies above 0 in the STIMULUS epoch (0 to 2 s, warped) for 5 or more consecutive 50 ms
    bins. The number of bins above 0 is reported; the run length is not in the paper.
- id: fig2d-stn-gp-divergence
  statement: STN broadband gamma activity rose just after stimulus offset, while GP ramped up more slowly,
    so that the two differed from stimulus offset for about 1 s.
  source: Results, STN and GP are modulated by speech production, paragraph 5; Figure 2D, top right
  quote: In a direct comparison (sliding window bootstrap across-channels, two-sided alpha<0.05), GP and
    STN LFP-BGA diverged immediately at STIMULUS offset for approximately 1 s thereafter
  depends_on:
  - fig3e-lfp-proportions
  criterion: Unwarped traces of INC sites, averaged over trials within a channel. At each time point the
    GP minus STN difference is bootstrapped. The readings are (a) the Methods, one GP and one STN
    channel mean drawn per sample, and (b) A04v5, the difference of means over channels resampled with
    replacement (100 draws). The locking event is STIMULUS offset in the Methods and SPEECH onset in
    the legend; the first is used and the second is a variant. A04v5 takes task-active sites.
    Reproduced when, under one reading, STN exceeds GP with the 95% interval excluding 0 for most time
    points from 0 to 1 s after stimulus offset, starting within 0.25 s of it; partially reproduced
    when the difference is significant for part of that second only.
- id: fig2d-lfp-peak-times
  statement: Broadband gamma activity peaked after speech onset in both nuclei, at 0.85 s in STN and 1.3
    s in GP.
  source: Results, STN and GP are modulated by speech production, paragraph 5; Figure 2D, bottom right
  quote: both STN (95% CI [0.58, 1.13] s, mean 0.85 s) and GP (95% CI [1.18, 1.54] s, mean 1.3 s) peaked
    after speech onset
  depends_on:
  - fig3e-lfp-proportions
  statistics:
  - about: STN time of peak from speech onset
    test: bootstrap across channels
    ci:
      level: 0.95
      low: 0.58
      high: 1.13
      unit: s
  - about: GP time of peak from speech onset
    test: bootstrap across channels
    ci:
      level: 0.95
      low: 1.18
      high: 1.54
      unit: s
  expected:
  - quantity: STN mean time of peak
    value: 0.85
    tolerance: 0.28
    unit: s
  - quantity: GP mean time of peak
    value: 1.3
    tolerance: 0.18
    unit: s
  criterion: Per channel, unpaired t-tests of 250 ms windows against baseline, every 100 ms from -2 to 2
    s around speech onset; the peak is the window with the largest coefficient; 500 bootstrap samples
    over channels (Methods, Determining significant activation). A04v5 fixes the baseline (0.75 s
    before stimulus onset), windows that end at the stated time, INC task-active channels only, peaks
    among significant windows only, and a sample as the mean of 20 channels drawn with replacement. The
    readings of a sample are (a) one channel, as the Methods word it for the difference, and (b) the
    mean of resampled channels, as in A04v5. Reproduced when, under one reading, both means are within
    tolerance and both intervals lie above 0.
- id: fig2d-gp-lfp-peaks-later
  statement: Broadband gamma activity peaked later in GP than in STN, by 0.52 s.
  source: Results, STN and GP are modulated by speech production, paragraph 5; Figure 2D, bottom right
  quote: GP peaked after STN (95% CI [0.13, 0.82] s, mean 0.52 s)
  depends_on:
  - fig2d-lfp-peak-times
  statistics:
  - about: GP minus STN time of peak
    test: bootstrap across channels
    ci:
      level: 0.95
      low: 0.13
      high: 0.82
      unit: s
  expected:
    quantity: mean GP minus STN time of peak
    value: 0.52
    tolerance: 0.35
    unit: s
  criterion: The difference of the bootstrap samples of fig2d-lfp-peak-times, under the same two
    readings. Reproduced when, under one reading, the 95% interval lies above 0 and the mean is within
    tolerance; partially reproduced when the mean is within tolerance and the interval includes 0.
- id: fig2c-su-stimulus-modulation
  statement: Unlike broadband gamma activity, single-unit firing rates changed during the stimulus, some
    units decreasing and some increasing.
  source: Results, STN and GP are modulated by speech production, paragraph 6; Figure 2C
  quote: Unlike LFP-BGA responses, SU-FR displayed a clear STIMULUS epoch modulation, with SUs
    decreasing or increasing firing rate coincident with stimulus presentation
  criterion: The paper shows this in a raster and names no test for the STIMULUS epoch. The paper's
    sliding-window test (fig2b-lfp-positive-only, with A04v5's p < 0.01 in runs of more than 5 windows)
    is applied locked to stimulus onset, with windows from 0 to 2 s. Reproduced when at least one unit
    increases and at least one decreases, and the fraction of units modulated is above that of LFP
    sites. The fractions are reported, as the paper gives none.
- id: fig2e-su-peak-times
  statement: The firing-rate peak of increasing units coincided with speech onset in STN (0.33 s, interval
    including 0) and came after it in GP (0.64 s).
  source: Results, STN and GP are modulated by speech production, paragraph 6; Figure 2E, right
  quote: STN SU-FR time-to-peak was coincident with SPEECH onset (bootstrap across units, 95% CI [−0.11,
    0.77] s, mean 0.33 s). GP SU-FR time-to-peak was after SPEECH onset (Fig. 2E , right; bootstrap
    across units, 95% CI [0.29, 1.01] s, mean 0.64 s)
  depends_on:
  - fig2c-su-inc-dec-counts
  statistics:
  - about: STN time of peak from speech onset
    test: bootstrap across units
    ci:
      level: 0.95
      low: -0.11
      high: 0.77
      unit: s
  - about: GP time of peak from speech onset
    test: bootstrap across units
    ci:
      level: 0.95
      low: 0.29
      high: 1.01
      unit: s
  expected:
  - quantity: STN mean time of peak
    value: 0.33
    tolerance: 0.44
    unit: s
  - quantity: GP mean time of peak
    value: 0.64
    tolerance: 0.36
    unit: s
  criterion: As fig2d-lfp-peak-times, on INC units, under the same two readings. Reproduced when, under
    one reading, both means are within tolerance, the STN interval includes 0 and the GP interval lies
    above 0.
- id: fig2e-su-peak-no-region-difference
  statement: The time of the firing-rate peak did not differ significantly between GP and STN units.
  source: Results, STN and GP are modulated by speech production, paragraph 6; Figure 2E, right
  quote: GP SU-FR was not significantly different from STN SU-FR time-to-peak when time-locking to SPEECH
    onset (Fig. 2E , right; bootstrap across units, 95% CI [−0.25, 0.89] s, mean 0.31 s)
  depends_on:
  - fig2e-su-peak-times
  statistics:
  - about: GP minus STN time of peak
    test: bootstrap across units
    ci:
      level: 0.95
      low: -0.25
      high: 0.89
      unit: s
  criterion: A claim of absence. The GP minus STN difference drawn as the Methods word it, one GP and one
    STN unit per sample, 500 samples. Reproduced when the 95% interval includes 0. A04v5's version
    (means of resampled units) is a variant. Report the mean against the paper's 0.31 s.
- id: fig2f-lfp-not-clustered
  statement: LFP sites active in speech were not spatially concentrated within STN or GP, compared with
    all sampled sites.
  source: Results, STN and GP are modulated by speech production, paragraph 7; Figure 2F, right
  quote: LFP-BGA activations were not spatially concentrated in any subregion of either STN or GP
    relative to the overall distribution of sampled sites (Fig. 2F ; spatial aggregation permutation
    test, p = 0.995 and p = 0.802 for STN and GP respectively)
  depends_on:
  - fig3e-lfp-proportions
  statistics:
  - about: STN
    test: spatial aggregation permutation test
    p: 0.995
  - about: GP
    test: spatial aggregation permutation test
    p: 0.802
  criterion: A claim of absence. The mean pairwise Euclidean distance between SPEECH-significant sites (MNI
    coordinates, by target) against 500 bootstrap resamples of all sites of that target (Methods,
    Spatial clustering; A04v5 draws 1000). p is the fraction of resamples at or below the actual
    distance (A04v5). Reproduced when p >= 0.05 in both nuclei. The legend describes the null as
    shuffled active and inactive labels; that is a variant.
- id: fig2g-su-clustered
  statement: Units active in speech were spatially concentrated within both STN and GP, compared with all
    sampled units.
  source: Results, STN and GP are modulated by speech production, paragraph 7; Figure 2G, right
  quote: SU-FR task-active sites, on the other hand, were spatially concentrated relative to the overall
    distribution of sampled sites (Fig. 2G ; spatial aggregation permutation test, STN p = 0.026 and GP
    p = 0.007)
  depends_on:
  - fig3f-su-proportions
  statistics:
  - about: STN
    test: spatial aggregation permutation test
    p: 0.026
  - about: GP
    test: spatial aggregation permutation test
    p: 0.007
  criterion: The test of fig2f-lfp-not-clustered on units. Two readings of the null, (a) bootstrap resamples
    of all units (Methods, A04v5) and (b) shuffled active and inactive labels (Fig. 2 legend).
    Reproduced when, under one reading, p < 0.05 in both nuclei; partially reproduced when in one. The
    Methods' bound, below the 95% interval of the null, would be p < 0.025, which the printed STN
    value does not meet, so 0.05 is used.
- id: fig2g-stn-su-centroid
  statement: In STN, task-active units lay more lateral and dorsal than the sampled units as a whole.
  source: Results, STN and GP are modulated by speech production, paragraph 7; Figure 2G
  quote: In STN, task-active sites (centroid MNI (x,y,z) =(−14.2, −14.3, −7.5)) trended more laterally and
    dorsally than would be expected by chance (Fig. 2G ; all sites centroid (−13.2, −14.5, −8.3))
  depends_on:
  - fig3f-su-proportions
  criterion: Mean MNI coordinates of SPEECH-significant STN units and of all STN units (A04v5, spatial
    aggregation). The paper gives no test for the shift. Reproduced when the active centroid is more
    lateral (more negative x, left hemisphere) and more dorsal (higher z) than that of all units;
    partially reproduced when one holds. Report the shifts against the paper's 1.0 mm lateral and 0.8
    mm dorsal.
- id: fig2g-gp-su-centroid
  statement: In GP, task-active units lay more lateral than the sampled units as a whole.
  source: Results, STN and GP are modulated by speech production, paragraph 7; Figure 2G
  quote: In GP, task-active sites (centroid MNI (x,y,z) =(−16.3, −12.2, −5.7)) trended more laterally than
    would be expected by chance (Fig. 2G ; all sites centroid (−16.6, −11.4, −5.8))
  depends_on:
  - fig3f-su-proportions
  criterion: As fig2g-stn-su-centroid, for GP. The printed coordinates contradict the sentence, since x =
    -16.3 is 0.3 mm more medial than x = -16.6. The claim is judged on the sentence. Reproduced when the
    active centroid has the more negative x. If it is more medial, the notes say whether it agrees with
    the printed coordinates.
- id: fig3a-lfp-no-loudness-scaling
  statement: In the first 500 ms of speech, broadband gamma activity did not scale with voice intensity
    (loud above middle above soft) in GP or STN.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 1; Figure
    3A inset
  quote: Neither LFP-BGA nor SU-FR showed the hypothesized robust loud > middle > soft encoding (Fig. 3A,B
    insets, two-sided Wilcoxon signed-rank p = 0.08)
  statistics:
  - about: GP, softest against loudest third
    test: two-sided Wilcoxon signed-rank
    p: 0.08
    n: 26 channels, 8 participants
  - about: STN, softest against loudest third
    test: two-sided Wilcoxon signed-rank
    p: 0.62
    n: 19 channels, 8 participants
  - about: GP, middle against loudest third
    test: two-sided Wilcoxon signed-rank
    p: 0.47
    n: 26 channels, 8 participants
  - about: STN, middle against loudest third
    test: two-sided Wilcoxon signed-rank
    p: 0.73
    n: 19 channels, 8 participants
  criterion: A claim of absence. Trials are split into thirds of voice intensity within each run, by the
    mean intensity over the first 1 s of speech (A04v5; the text says only that trials were sorted).
    Drift-corrected BGA is averaged over 3 to 3.5 s (warped) per third and compared by paired two-sided
    Wilcoxon signed-rank tests per region. Judged on softest against loudest; reproduced when p >= 0.05
    in both regions. What a pair is stays open. The legend says a point is "a single run of the task for
    a participant", A04v5 pairs each channel of each run. The legend's is used and the code's is
    a variant. Channels are the task-active ones in A04v5, which the legend's counts do not say.
- id: fig3a-gp-inverted-u
  statement: In GP, broadband gamma activity at speech onset was highest for middle loudness, then loud,
    then soft speech, with middle above soft.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 1; Figure
    3A inset
  quote: In LFP-BGA, we observed a middle > loud > soft trend in GP (Fig. 3A inset)
  statistics:
  - about: GP, softest against middle third
    test: two-sided Wilcoxon signed-rank
    p: 0.015
    n: 26 channels, 8 participants
  criterion: The measure of fig3a-lfp-no-loudness-scaling, in GP. Two readings of the pair, (a) run
    averages (legend) and (b) channels within runs (A04v5). Reproduced when, under one reading, the
    means are ordered middle, loud, soft and the middle against softest test has p < 0.05; partially
    reproduced when only the order holds.
- id: fig3b-su-no-loudness-scaling
  statement: In the first 500 ms of speech, single-unit firing rates did not scale with voice intensity in
    GP or STN.
  source: Figure 3A legend (tests for SU-FR) and Figure 3B; Results, Distinct Speech- and
    ambient-noise-modulated neural populations, paragraph 1
  quote: or in SU-FR (low3rd vs mid3rd p = 0.064, mid3rd vs loud3rd p = 0.85, low3rd vs loud3rd p = 0.27
    for GP; low3rd vs mid3rd p = 1, mid3rd vs loud3rd p = 0.1, low3rd vs loud3rd p = 0.052 for STN)
  statistics:
  - about: GP, softest against loudest third
    test: two-sided Wilcoxon signed-rank
    p: 0.27
    n: 12 units, 4 participants
  - about: STN, softest against loudest third
    test: two-sided Wilcoxon signed-rank
    p: 0.052
    n: 25 units, 9 participants
  criterion: A claim of absence. As fig3a-lfp-no-loudness-scaling, on firing rates. Reproduced when the
    softest against loudest test has p >= 0.05 in both regions. The other pairs are reported.
- id: figs10-gp-loudness-mid-sentence
  statement: Broadband gamma activity differed between loud and soft speech in the middle of the sentence
    (3.5 to 4 s) in GP, and not in STN.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 2;
    Supplementary Figure 10
  quote: 1) GP, and not STN, showed evidence of loudness encoding and 2) these effects were most prominent
    in the mid-sentence time window (Wilcoxon signed-rank, low3rd vs loud3rd in the 3.5–4 s time
    window, GP p = 0.0036 vs STN p = 0.97)
  statistics:
  - about: GP, softest against loudest third, all data
    test: Wilcoxon signed-rank
    p: 0.0036
  - about: GP, softest against loudest third, outliers removed
    test: Wilcoxon signed-rank
    p: 0.0072
  - about: STN, softest against loudest third
    test: Wilcoxon signed-rank
    p: 0.97
  criterion: As fig3a-lfp-no-loudness-scaling, over 3.5 to 4 s (warped). Two readings of the pair, (a) run
    averages (Fig. 3 legend) and (b) channels within runs (A04v5). Reproduced when, under one reading,
    softest against loudest has p < 0.05 with loud higher in GP and p >= 0.05 in STN; partially
    reproduced when the GP effect holds and STN shows one too. The outliers the Discussion removes are not
    named; A04v5 has a version without participant DM1015, shown as a variant.
- id: fig3c-gp-noise-baseline
  statement: GP broadband gamma activity was higher in NOISE than in QUIET even in the baseline before the
    stimulus.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 3; Figure
    3C, bottom left
  quote: In GP, but not STN, NOISE was greater in both tested time windows (two-sided Wilcoxon signed-rank
    in GP, BSLN p = 0.027 and SPEECH p = 0.049)
  statistics:
  - about: GP, NOISE against QUIET, BSLN window
    test: two-sided Wilcoxon signed-rank
    p: 0.027
  criterion: Drift-corrected BGA (drift removal, both readings) averaged over -0.5 to 0 s in each condition
    (Fig. 3C legend) and compared by a paired two-sided Wilcoxon signed-rank test in GP. The pair is
    (a) a run's average (Fig. 3 legend) or (b) a channel within a run (A04v5). Channels are the
    task-active ones (A04v5). Reproduced when, under one combination of readings, p < 0.05 with NOISE
    higher. A04v5's own baseline window is -0.9 to 0 s, a variant.
- id: fig3c-gp-noise-speech
  statement: GP broadband gamma activity was higher in NOISE than in QUIET in the first 0.5 s of speech.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 3; Figure
    3C, bottom right
  quote: the effect was present whether we looked in the BSLN, STIMULUS, or SPEECH window (Fig. 3C , bottom
    left and bottom right, SPEECH window Wilcoxon signed-rank p = 0.049 in GP)
  statistics:
  - about: GP, NOISE against QUIET, SPEECH window
    test: two-sided Wilcoxon signed-rank
    p: 0.049
  criterion: As fig3c-gp-noise-baseline, over 3 to 3.5 s (warped, Fig. 3C legend), under the same readings.
    Reproduced when, under one of them, p < 0.05 with NOISE higher. The sentence also names the STIMULUS
    window without a p-value; the 0 to 2 s result is reported and does not decide.
- id: fig3c-stn-no-noise-effect
  statement: STN broadband gamma activity did not differ between NOISE and QUIET.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 3; Figure 3C
  quote: 1) there was indeed a NOISE vs QUIET effect and 2) the effect was specific to the GP (Fig. 3C
    bottom left, p = 0.027 in GP, p = 0.9 in STN)
  statistics:
  - about: STN, NOISE against QUIET, BSLN window
    test: two-sided Wilcoxon signed-rank
    p: 0.9
  criterion: A claim of absence. The test of fig3c-gp-noise-baseline in STN, on run averages (Fig. 3
    legend) with the Methods' drift removal. Reproduced when p >= 0.05 in the BSLN window (-0.5 to 0 s)
    and in the SPEECH window (3 to 3.5 s), as the legend says neither shows it. The code's versions are
    variants.
- id: figs11-shuffled-labels-no-effect
  statement: The NOISE against QUIET difference in broadband gamma activity disappeared when the condition
    labels of the trials were shuffled.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 3;
    Supplementary Figure 11
  quote: we verified that this NOISE vs QUIET effect was abolished when we shuffled NOISE and QUIET trial
    labels (Supplementary Fig. 11 , GP p = 0.58 and STN p = 0.73)
  depends_on:
  - fig3c-gp-noise-baseline
  statistics:
  - about: GP, shuffled labels
    test: Wilcoxon signed-rank
    p: 0.58
  - about: STN, shuffled labels
    test: Wilcoxon signed-rank
    p: 0.73
  criterion: A claim of absence. The test of fig3c-gp-noise-baseline after shuffling the labels over trials
    within each run. The paper reports one shuffle and does not say its window; BSLN is used.
    Reproduced when p >= 0.05 in both regions under the claim's seed. The fraction of 1000 shuffles with p <
    0.05 is reported. A04v5's commented line shuffles labels over samples, not trials, a variant.
- id: fig3d-su-no-group-noise-effect
  statement: Averaged over units, firing rate did not differ between NOISE and QUIET in STN or GP.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 4; Figure 3D
  quote: At the group average level, there was no consistent SU-FR modulation for the NOISE condition in
    either the STN or GPi (Fig. 3D ; Wilcoxon signed-rank p > 0.05 for all comparisons)
  statistics:
  - about: NOISE against QUIET, both regions and both windows
    test: two-sided Wilcoxon signed-rank
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence. As fig3c-stn-no-noise-effect, on firing rates, in GP and STN, for the
    BSLN and SPEECH windows. Reproduced when all four tests have p >= 0.05.
- id: fig3e-lfp-proportions
  statement: Of 90 LFP sites, 44% (40) were modulated by speech and 10% (9) by ambient noise.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 5; Figure 3E
  quote: we identified 44% (40/90) channels activated during SPEECH relative to BSLN (Fig. 3E ). 10%
    (9/90) showed a difference for NOISE relative to QUIET trials
  expected:
  - quantity: LFP sites modulated by SPEECH
    value: 44
    tolerance: 4.4
    unit: percent
  - quantity: LFP sites modulated by NOISE
    value: 10
    tolerance: 1
    unit: percent
  criterion: The channel model of the opening comment, per LFP site and run, under its readings (a) and
    (b). Reproduced when both percentages are within tolerance under one reading; partially reproduced
    when one is, or when both kinds occur with SPEECH the more common. The code's settings are a
    variant. Report the false-positive rate the shuffles imply (5% per factor).
- id: fig3e-lfp-independent
  statement: Among LFP sites, being modulated by speech and being modulated by ambient noise were
    statistically independent.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 5; Figure
    3E, top right
  quote: We found no significant dependence between the likelihood any given channel was SPEECH-modulated
    and the likelihood it was NOISE-modulated, suggesting these two populations are independent
    (Barnard’s test, p = 0.37)
  depends_on:
  - fig3e-lfp-proportions
  statistics:
  - test: Barnard's test
    p: 0.37
    n: 90 LFP sites
  criterion: A claim of absence. Barnard's test on the 2 by 2 table of SPEECH and NOISE significance
    from fig3e-lfp-proportions, with the pooled statistic. The text does not say how many sides; A04v5
    takes the first p-value of R's barnard.test, the one-sided one, which is used. Reproduced when p >=
    0.05. The two-sided value is a variant.
- id: fig3f-su-proportions
  statement: Of 55 single units, 41% (23) were modulated by speech and 31% (17) by ambient noise, 6 by
    both.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 6; Figure 3F
  quote: The same analyses with SU-FR revealed that 41% (23/55) of neurons were SPEECH modulated
    (consistent with the LFP-BGA results). However, a higher proportion of neurons showed a difference
    for NOISE relative to QUIET trials ... 31% (17/55) compared to 10% in LFP-BGA ... Six neurons were
    both SPEECH and NOISE modulated, leaving eleven that were NOISE-only modulated
  expected:
  - quantity: units modulated by SPEECH, as the text has it
    value: 41
    tolerance: 4.1
    unit: percent
  - quantity: units modulated by NOISE
    value: 31
    tolerance: 3.1
    unit: percent
  criterion: The channel model of the opening comment on firing rates, under its readings (a) and (b). The
    23 units can be read as (i) all SPEECH-modulated units, as the text says, or (ii) those modulated
    by SPEECH only, as the counts in A04v5 have it (15 neither, 23 SPEECH only, 11 NOISE only, 6 both).
    Reproduced when, under one reading of the test, the NOISE percentage is within tolerance and the
    SPEECH percentage is, counted as (i) or (ii); partially reproduced when one of the two
    percentages is.
- id: noise-coding-more-common-in-units
  statement: Ambient noise modulated a larger share of single units (31%) than of LFP sites (10%).
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 6; Figure 3E
    and 3F
  quote: a higher proportion of neurons showed a difference for NOISE relative to QUIET trials ... 31%
    (17/55) compared to 10% in LFP-BGA
  depends_on:
  - fig3e-lfp-proportions
  - fig3f-su-proportions
  criterion: The paper compares the two percentages without a test. Reproduced when the percentage of
    NOISE-modulated units is higher than that of LFP sites under both readings of the channel model;
    partially reproduced when under one.
- id: figs9-su-noise-both-signs
  statement: Some noise-modulated units fired more in NOISE and others fired more in QUIET.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 6;
    Supplementary Figure 9
  quote: SU-FR traces confirmed these results and also revealed the variability in the sign of the effect
    (Supplementary Fig. 9 ), with some neurons characterized by a NOISE > QUIET offset and others
    characterized by a QUIET > NOISE offset
  depends_on:
  - fig3f-su-proportions
  criterion: The sign of the NOISE_TYPE coefficient of the channel model for the NOISE-significant units.
    Reproduced when at least one unit has each sign. Report the counts, which the text does not give.
- id: fig3f-su-anticorrelated
  statement: Single units modulated by speech were less likely to be modulated by ambient noise than other
    units.
  source: Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 6; Figure
    3F, top right
  quote: SU-FR NOISE modulations were significantly more likely in neurons that were not SPEECH modulated
    (Barnard’s test, p = 0.048)
  depends_on:
  - fig3f-su-proportions
  statistics:
  - test: Barnard's test
    p: 0.048
    n: 55 units
  criterion: Barnard's test, pooled statistic, on the table from fig3f-su-proportions. The text gives no
    sides; the readings are (a) one-sided, the first p-value of R's barnard.test as in A04v5, and (b)
    two-sided. The printed 0.048 is the one-sided value for the counts in A04v5. Reproduced when, under
    one reading, p < 0.05 and the share of NOISE-modulated units is lower among SPEECH-modulated units;
    partially reproduced when only the direction holds.
- id: fig4-first-component-condition-independent
  statement: The component explaining the most variance was condition-independent (task-related) in both
    LFP (26.3%) and single units (35.6%).
  source: Results, Population analysis demixes and decodes, paragraph 4; Figure 4A and 4F
  quote: The component that explained the largest portion of variance in the data was the speech-related
    component (“condition-independent” in dPCA terminology) in both LFP-BGA (26.3%) and SU-FR (35.6%
  expected:
  - quantity: variance explained by the first condition-independent component, LFP
    value: 26.3
    tolerance: 2.63
    unit: percent
  - quantity: variance explained by the first condition-independent component, units
    value: 35.6
    tolerance: 3.56
    unit: percent
  criterion: dPCA (github.com/machenslab/dPCA) on all regions and participants as a pseudo-population,
    LFP and units apart. Input is warped, drift-corrected activity in 100 time bins from -1 to 5.3 s,
    as channel by condition (QUIET, NOISE) by time by trial (Methods, Demixing PCA; A04v5 builds it).
    Two marginalizations, condition with its interaction with time, and time; 10 components; sites need 5
    trials per condition; at most 40 trials per condition (A06, A04v5). Lambda is chosen by the toolbox's
    cross-validation from 1e-7 to 1e2; the paper found 6.95e-5 for units and 0.0483 for LFP, and a run
    with those values is a variant. Drift removal, both readings; the code's joint fit is what A06
    loads. Reproduced when, under one reading, the top component is condition-independent in both and
    both percentages are within tolerance; partially reproduced when only the ranking holds.
- id: fig4-secondary-components
  statement: The second and third condition-independent components explained little variance in LFP (3.0% and
    2.1%) and more in single units (10.4% and 4.6%).
  source: Results, Population analysis demixes and decodes, paragraph 4; Figure 4A and 4F
  quote: the second and third condition-independent components accounted for little variance (3.0% and
    2.1%) ... SU-FR responses, in contrast, relied more on the second and third condition-independent
    time course to account for variability in responses (at 10.4% and 4.6% variance, respectively)
  depends_on:
  - fig4-first-component-condition-independent
  expected:
  - quantity: second condition-independent component, LFP
    value: 3.0
    tolerance: 0.3
    unit: percent
  - quantity: third condition-independent component, LFP
    value: 2.1
    tolerance: 0.21
    unit: percent
  - quantity: second condition-independent component, units
    value: 10.4
    tolerance: 1.04
    unit: percent
  - quantity: third condition-independent component, units
    value: 4.6
    tolerance: 0.46
    unit: percent
  criterion: From the dPCA of fig4-first-component-condition-independent. Reproduced when all four are
    within tolerance under one reading; partially reproduced when the second and third components each
    explain more in units than in LFP.
- id: fig4a-lfp-component-time-course
  statement: The first condition-independent LFP component falls weakly during the stimulus, rises from about
    500 ms before speech onset, peaks in the middle of speech and declines towards its end.
  source: Results, Population analysis demixes and decodes, paragraph 4; Figure 4A
  quote: 1) weak deactivation in the STIMULUS epoch, 2) activation in the PREP epoch starting ~500 ms prior
    to SPEECH onset, 3) peak activation in the middle of SPEECH production, and 4) a steady ramp down of
    activity towards the end of SPEECH (Fig. 4A )
  depends_on:
  - fig4-first-component-condition-independent
  criterion: The projection of the data on the component, averaged over conditions, signed so that SPEECH is
    positive, relative to its mean over -1 to 0 s. The paper describes it by eye. Its four parts are read
    as (1) mean over 0 to 2 s below 0; (2) the last crossing from below to above 0 before 3 s falls
    between 2.25 and 2.75 s; (3) the maximum falls in the middle third of 3 to 5.3 s; (4) the mean of the
    last third of SPEECH is below that of the middle third. The bounds in (2) and (3) are readings of
    "~500 ms" and "middle", not the paper's numbers. Reproduced when all four hold, partially reproduced
    when two or three do.
- id: fig4-noise-component-variance
  statement: The first noise-related component explained about twice as much variance in single units
    (20.4%) as in LFP (9.8%).
  source: Results, Population analysis demixes and decodes, paragraph 6; Figure 4B, 4D, 4G and 4I
  quote: the first NOISE-related component accounted for only 9.8% of overall variance for LFP-BGA (Fig.
    4B , D), while it accounted for 20.4% of variance for SU-FR
  depends_on:
  - fig4-first-component-condition-independent
  expected:
  - quantity: variance explained by the first NOISE component, LFP
    value: 9.8
    tolerance: 0.98
    unit: percent
  - quantity: variance explained by the first NOISE component, units
    value: 20.4
    tolerance: 2.04
    unit: percent
  criterion: From the dPCA of fig4-first-component-condition-independent, under the same readings.
    Reproduced when both are within tolerance under one reading; partially reproduced when the units'
    value is the higher under both.
- id: fig4-noise-component-stable
  statement: The first noise-related component was a stable offset between conditions, largely independent of
    time in the trial, in both LFP and single units.
  source: Results, Population analysis demixes and decodes, paragraph 5; Figure 4B and 4G
  quote: The first NOISE component was a stable offset that was largely independent of time in both
    modalities
  depends_on:
  - fig4-first-component-condition-independent
  criterion: The paper shows this by eye and names no measure. "Stable offset" is read as a NOISE minus QUIET
    difference of the trial-averaged projection that keeps one sign in all 100 time bins. Reproduced
    when that holds in both modalities, partially reproduced when in one. The standard deviation of the
    difference over time divided by its mean is reported.
- id: fig4-su-noise-decoding
  statement: From the population of single units, NOISE against QUIET could be decoded above chance through
    the whole trial, with a mean accuracy of 77%.
  source: Results, Population analysis demixes and decodes, paragraph 7; Figure 4, decoding accuracy panel
    for SU-FR
  quote: In SU-FR, decoding accuracy was higher and more consistent than for LFP-BGA, exceeding the
    significance threshold for the entire duration of the trial window (Fig. 4G ). Average decoding
    accuracy was 77% across the trial
  depends_on:
  - fig4-first-component-condition-independent
  expected:
    quantity: mean decoding accuracy over the trial, units
    value: 77
    tolerance: 7.7
    unit: percent
  criterion: The toolbox's dpca_classificationAccuracy on the first NOISE component, with held-out
    pseudo-trials, units not recorded simultaneously, 101 repetitions, and dpca_classificationShuffled
    with 123 shuffles (A06; the Methods say standard parameters). Two readings of the threshold, (a) the
    upper 95% confidence bound of the shuffles (Fig. 4 legend; the 97.5th percentile), and (b) A06's
    plot, their 95th percentile. Reproduced when the mean is within tolerance and accuracy is above the
    threshold in all 100 bins under one reading; partially reproduced when the mean is within tolerance
    or most bins are above it. The introduction gives about 75%, which is inside the tolerance.
- id: fig4c-lfp-noise-decoding-weak
  statement: From LFP sites, decoding of NOISE against QUIET stayed above 50% for nearly the whole trial but
    few time points were significant.
  source: Results, Population analysis demixes and decodes, paragraph 7; Figure 4C
  quote: In LFP-BGA, despite decoding accuracy of NOISE vs QUIET staying >50% for nearly the whole
    timecourse of the trial, few individual timepoints reached the 95% significance threshold determined
    by shuffled data (Fig. 4C )
  depends_on:
  - fig4-su-noise-decoding
  criterion: The decoding of fig4-su-noise-decoding on LFP sites, judged at the legend's threshold (the
    97.5th percentile of the shuffles), with A06's 95th percentile as a variant. "Nearly the whole" and
    "few" have no numbers in the paper; they are read as at least 90 of 100 bins above 50%, and fewer
    than half of the bins above the threshold. Reproduced when both hold, partially reproduced when
    one does.
- id: fig4-su-encoding-independent
  statement: Across single units, the weights of the speech-related and the noise-related components were not
    correlated (angle between them 96 degrees).
  source: Results, Population analysis demixes and decodes, paragraph 8; Figure 4, encoding weights for
    SU-FR
  quote: In SU-FR, we observed no significant relationship between SPEECH and NOISE encoding (Fig. 4J ;
    Kendall rank correlation, p = 0.17)
  depends_on:
  - fig4-first-component-condition-independent
  statistics:
  - test: two-sided Kendall rank correlation
    p: 0.17
  expected:
    quantity: angle between the two encoding vectors, units
    value: 96
    tolerance: 9.6
    unit: degrees
  criterion: A claim of absence. Kendall correlation between the encoder weights of the first
    condition-independent and the first NOISE component, at the paper's threshold of p < 0.001 (Results,
    same paragraph; A06). Reproduced when p >= 0.001. The angle is the arccosine of the normalized dot
    product (A06); the sign of a dPCA axis is arbitrary, so 84 degrees is the same angle. It is
    compared with its expected value and does not decide.
- id: fig4e-lfp-encoding-independent
  statement: Across LFP sites, the weights of the speech-related and the noise-related components showed only
    a weak relationship that did not reach the paper's threshold (angle 67 degrees).
  source: Results, Population analysis demixes and decodes, paragraph 8; Figure 4E
  quote: In LFP-BGA, we observed weak, insignificant relationship the two encoding vectors (Fig. 4E ;
    Kendall correlation, p = 0.01)
  depends_on:
  - fig4-first-component-condition-independent
  statistics:
  - test: two-sided Kendall rank correlation
    p: 0.01
  expected:
    quantity: angle between the two encoding vectors, LFP
    value: 67
    tolerance: 6.7
    unit: degrees
  criterion: A claim of absence. As fig4-su-encoding-independent, on LFP sites. Reproduced when p >= 0.001,
    the paper's threshold. A p between 0.001 and 0.05, as the paper found, is reported as such. The
    angle (67 or, with one axis flipped, 113 degrees) is compared and does not decide.
EOF
python tools/claims_check.py claims/bullock-2026.yaml paper/10.1038-s41467-026-77937-8.txt
grep -n -i -E '—|\brather\b' claims/bullock-2026.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/bullock-2026.yaml'))['claims'];ids=[c['id'] for c in d]
print(len(ids),len(set(ids)),[k+':'+str(sum(k in c for c in d)) for k in('quote','inferred','statistics','criterion','expected')])
print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
for c in d:
  for k in ('statement','source','quote','criterion'):
    assert isinstance(c.get(k,''),str)"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/bullock-2026.yaml';s=open(p).read()
a="""    normalization of the trace are computed outside the code and are open; the readings are the whole
    trial and the SPEECH epoch, each on the trace z-scored within run."""
b="""    normalization of the trace are computed outside the code and are open. The windows allowed are the
    whole trial and the SPEECH epoch, each run. A trace deposited as normalized is used as it is;
    otherwise it is z-scored within run, a standard choice the paper does not state. Reproduced when
    the test holds under one window."""
assert a in s; s=s.replace(a,b)
s=s.replace("    Reproduced when that test, two-sided, has p < 0.05 with the range larger in NOISE. The window and\n","    The test holds when, two-sided, it has p < 0.05 with the range larger in NOISE. The window and\n")
open(p,'w').write(s)
E
python tools/claims_check.py claims/bullock-2026.yaml paper/10.1038-s41467-026-77937-8.txt; grep -n -A14 'id: figs2-resp' claims/bullock-2026.yaml | tail -4; git status --short claims scripts; ls -la scripts | head -4
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/bullock-2026.yaml` with 50 claims. The quote checker finds all 50 quotes and all 45 recorded statistical values in the text, with 0 problems. Nothing was committed.

**Text read**
- I read the version of record (PMC13710957): main text, figure legends and Methods. No PDF was supplied, so I saw no figures.
- **The supplement was not supplied:** Supplementary Figs. 1 to 11, Tables 1 and 2, and the Source Data files are missing. I went ahead because the main text prints the result for each supplementary claim, and the Methods are complete. If you count this as a supplement the results rest on, the affected claims are the ones whose ids start with `figs`.
- I read the linked code at commit `5172e0b`. Its README says sections are hand-tweaked for each figure, so its settings may not be the ones behind a printed number.
- For the dataset I read only the archive title and description, which say it holds 3 subjects. The paper reports on 23.

**Counts**

| Claims with | Number |
|---|---|
| Quote | 50 |
| Criterion | 50 |
| Statistics | 26 |
| Expected values | 15 |

**Details the paper leaves open, with the readings named**
- **Channel model:** either the coefficient outside the 2.5 to 97.5 percentile range (Methods), or the F-statistic above the 95th percentile (Results and code).
- **Slow drift removal:** time terms fitted alone (Methods), or fitted together with the noise condition (code).
- **Wilcoxon pairs:** averages per run (legend), or channels within runs (code). Claims of absence are judged on the legend's version.
- **Peak-time and GP-against-STN bootstraps:** one channel per draw, or the mean of resampled channels.
- **Typing units as increasing or decreasing:** sliding t-tests, or bootstrapped differences.
- **Spatial clustering null:** resampled sites, or shuffled labels.
- **Barnard's test:** one-sided or two-sided.
- **Decoding threshold:** the 97.5th or 95th percentile of the shuffles.
- **Smaller choices:** pooling of runs in the per-participant test, how the dB increase is computed, and the beta and respiration windows.
- **Findings shown only by eye or without a test:** the criterion states my reading and says the paper gives no measure. Examples are warping sharpness, the stable noise offset, and "few" or "nearly the whole" time points.

**Inconsistencies in the paper, recorded in the file**
- **Speech-modulated units:** the text gives 23 of 55 in total. The code's counts make 23 the speech-only group, which would be 29 of 55. My recalculation gets the printed p = 0.048 only from the code's counts; the text's counts give about 0.34.
- **GP unit centroid:** the printed coordinates show active units more medial, but the sentence says more lateral.
- **Lombard effect:** the p-value is 2.22e-16 in the Results and 1.8e-15 in the legend.
- **Loudness increase:** the printed mean levels differ by 3.3 dB, but the increase is given as 3.6 dB.
- **Smaller mismatches:** the gamma band limits, the warped speech offset time and a Fig. 4 legend label also disagree.

**Missing from the paper**
- How spikes were turned into firing rates.
- The respiration test, which appears only in the code, and how the respiration trace was normalized.
- Numbers for unit quality by region and for waveform shape by response type. These are only in the supplement, so they have no claim.

## End of run

32 turns, 5 minutes, $2.85 at API prices, result: success.
