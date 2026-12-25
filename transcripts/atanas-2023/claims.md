# atanas-2023 · claims · run 51733329000

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la . claims paper tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la claims paper tools; wc paper/*.txt; wc claims/fouke-2025.yaml tools/claims_check.py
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
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper tools; wc paper/*.txt; head -c 2500 paper/*.txt; cat schemas/claims.schema.json; ls claims/atanas* ; ls | head -50; grep -rl "776" --include=*.yaml --include=*.json --include=*.md . | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cell.2023.07.035.txt",
 "limit": 330,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/atanas-2023.yaml; grep -n -A6 atanas papers/keys.yaml | head -20; grep -n '^#' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cell.2023.07.035.txt",
 "offset": 326,
 "limit": 372,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cell.2023.07.035.txt",
 "offset": 695,
 "limit": 500,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && for r in AtanasKim-Cell2023 CePNEM.jl CePNEMAnalysis.jl; do timeout 300 git -c core.hooksPath=/dev/null clone --depth 1 https://github.com/flavell-lab/$r 2>&1 | tail -1; git -C $r log -1 --format='%H %cd'; find $r -path '*/.git' -prune -o -type f -size -400k -print | head -80; done; du -sh *
```

**Agent calls Bash**

```bash
curl -sS https://api.dandiarchive.org/api/dandisets/000776/ | head -c 1500; echo; curl -sS https://api.dandiarchive.org/api/dandisets/000776/versions/ | head -c 1500
```

```
Cloning into 'AtanasKim-Cell2023'...
f08dbd2eb85fbb97b759aa900f2bfdb05e9f14d3 Thu Mar 26 21:04:59 2026 +0000
AtanasKim-Cell2023/MIT Flavell lab logo.png
AtanasKim-Cell2023/.gitignore
AtanasKim-Cell2023/notebook/EWMA alternative comparison.ipynb
AtanasKim-Cell2023/notebook/CePNEM-analysis.ipynb
AtanasKim-Cell2023/notebook/decoding head curvature.ipynb
AtanasKim-Cell2023/notebook/PCA reconstruction and clustering.ipynb
AtanasKim-Cell2023/notebook/ANTSUN_NeuroPAL.ipynb
AtanasKim-Cell2023/notebook/NeuroPAL head curvature circuit.ipynb
AtanasKim-Cell2023/notebook/decoding velocity.ipynb
AtanasKim-Cell2023/notebook/NeuroPAL table.ipynb
AtanasKim-Cell2023/notebook/NeuroPAL circuit.ipynb
AtanasKim-Cell2023/notebook/joint encoding test
AtanasKim-Cell2023/README.md
AtanasKim-Cell2023/src/Instrumentation/StageControl.jl/Manifest.toml
AtanasKim-Cell2023/src/Instrumentation/StageControl.jl/src/common.jl
AtanasKim-Cell2023/src/Instrumentation/StageControl.jl/src/position.jl
AtanasKim-Cell2023/src/Instrumentation/StageControl.jl/src/StageControl.jl
AtanasKim-Cell2023/src/Instrumentation/StageControl.jl/src/velocity.jl
[... 119 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sS https://api.dandiarchive.org/api/dandisets/000776/versions/0.241009.1509/ | python3 -c "import sys,json;d=json.load(sys.stdin);print(d.get('description'))"
cd $TMPDIR/code; cat > ../nb.py <<'E'
import json,sys
d=json.load(open(sys.argv[1]))
for i,c in enumerate(d['cells']):
    s=''.join(c['source'])
    print(f"\n### [{i}] {c['cell_type']}\n{s}")
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
        if t: print('--> '+t[:500])
E
mkdir -p ../nb; for f in AtanasKim-Cell2023/notebook/*.ipynb CePNEMAnalysis.jl/notebook/*.ipynb; do python3 -I ../nb.py "$f" > "../nb/$(echo $f | tr '/ ' '__').txt"; done; wc ../nb/*; ls -R "AtanasKim-Cell2023/notebook"; cat AtanasKim-Cell2023/README.md | head -120; wc -l CePNEM.jl/src/* CePNEMAnalysis.jl/src/*; ls AtanasKim-Cell2023/src AtanasKim-Cell2023/src/*
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat CePNEM.jl/src/model.jl | head -400
```

Result: the fetched text is not kept.

```
zstd = FlavellBase.standardize
logistic(x,x0,k) = 1 / (1 + exp(-k * (x - x0)))
leaky_logistic(x,x0,k,m) = logistic(x,x0,k) + m * (x - x0)
lesser(x,x0) = leaky_logistic(x0,x,50,1e-3)

const s_MEAN = 10
const σ_MEAN = 0.25

# v_STD, vT_STD, θh_STD, P_STD are defined in FlavellConstants.jl

const ℓ_MEAN = 20
const ℓ_STD = 1
const α_MEAN = 1
const α_STD = 2
const σ_RQ_MEAN = 0.5
const σ_RQ_STD = 1.0
const σ_SE_MEAN = 0.5
const σ_SE_STD = 1.0
const σ_NOISE_MEAN = 0.125
const σ_NOISE_STD = 0.5
[... 324 more lines not kept]
```

**Agent**

The code settles both Equation 1 and the priors. Next I'll read the analysis code for the choices the Methods leave open.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cut -c1-900 AtanasKim-Cell2023_notebook_CePNEM-analysis.ipynb.txt
```

```
<persisted-output>
Output too large (53.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c0ffe3d-4d8d-43f5-b677-7d750613235f/tool-results/byy144rsw.txt

Preview (first 2KB):
### [0] markdown
# *CePNEM analysis notebook v1.0.0*

This notebook is a guide to interpreting CePNEM model fits on either NeuroPAL or other GCaMP data. It can compute a variety of statistics based on the CePNEM fits, including encoding categorization of neurons, encoding change, variability, and more. After running this notebook, check out the companion notebooks `CePNEM-plots.ipynb` for interactive plotting of the data, `CePNEM-UMAP.ipynb` to compute and visualize UMAP dimensionality reduction, and `CePNEM-auxiliary.ipynb` for other miscallaneous code, such as computing model validation statistics and other controls and small analyses.

This notebook is intended to be used after you have already fit the CePNEM model on all of your data; see `CePNEM-fit.ipynb` for an example notebook on how to do this.

Note that this notebook will use a lot of memory (1-3GB per dataset). Once you have run it once, you can save the output files to small `JLD2` files and load them in this or other notebooks (these files will use ~15MB per dataset).

For more information, see https://flavell-lab.github.io/CePNEMAnalysis.jl and https://flavell-lab.github.io/CePNEM.jl

### [1] markdown
# Initialization

This section imports the necessary packages, and initializes the plotting settings.

[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/AtanasKim-Cell2023/src/CePNEM; diff -rq CePNEMAnalysis.jl/src ../../../CePNEMAnalysis.jl/src; diff -rq CePNEM.jl/src ../../../CePNEM.jl/src; grep -v '^\s*#' FlavellConstants.jl/src/*.jl | cut -c1-250 | head -150; cat CePNEMAnalysis.jl/src/data.jl
```

```
Files CePNEMAnalysis.jl/src/data.jl and ../../../CePNEMAnalysis.jl/src/data.jl differ
Files CePNEMAnalysis.jl/src/encoding-categorization.jl and ../../../CePNEMAnalysis.jl/src/encoding-categorization.jl differ
Files CePNEMAnalysis.jl/src/plot.jl and ../../../CePNEMAnalysis.jl/src/plot.jl differ
FlavellConstants.jl/src/FlavellConstants.jl:module FlavellConstants
FlavellConstants.jl/src/FlavellConstants.jl:include("antsun_data.jl")
FlavellConstants.jl/src/FlavellConstants.jl:export v_STD,
FlavellConstants.jl/src/FlavellConstants.jl:    vT_STD,
FlavellConstants.jl/src/FlavellConstants.jl:    θh_STD,
FlavellConstants.jl/src/FlavellConstants.jl:    P_STD
FlavellConstants.jl/src/FlavellConstants.jl:
FlavellConstants.jl/src/FlavellConstants.jl:end # module
FlavellConstants.jl/src/antsun_data.jl:const v_STD = 0.06030961137253011 # velocity std
FlavellConstants.jl/src/antsun_data.jl:const vT_STD = 0.9425527026496543
FlavellConstants.jl/src/antsun_data.jl:const θh_STD = 0.49429038957075727 # head curvature std
FlavellConstants.jl/src/antsun_data.jl:const P_STD = 1.2772001409506841 # pumping std
"""
    load_CePNEM_output(
        datasets::Vector{String}, fit_ranges::Dict, path_output, path_h5, n_params, 
        n_particles, n_samples, is_mcmc; load_posterior::Bool=true
    )
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/AtanasKim-Cell2023/src/CePNEM/CePNEMAnalysis.jl/src; cat encoding-categorization.jl
```

```
<persisted-output>
Output too large (42KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c0ffe3d-4d8d-43f5-b677-7d750613235f/tool-results/b8nyehiv1.txt

Preview (first 2KB):
VALID_V_COMPARISONS = [(1,2), (2,1), (3,4), (4,3)]

"""
    deconvolved_model_nl8(params::Vector{Float64}, v::Float64, θh::Float64, P::Float64)

Evaluate model NL8, deconvolved, given `params` and `v`, `θh`, and `P`. Does not use the sigmoid.
Expression is equivalent to evaluating NL10d since this function does not include the residual model.
"""
function deconvolved_model_nl8(params::Vector{Float64}, v::Float64, θh::Float64, P::Float64)
    return ((params[1]+1)/sqrt(params[1]^2+1) - 2*params[1]/sqrt(params[1]^2+1)*(v/v_STD < 0)) * (
        params[2] * (v/v_STD) + params[3] * (θh/θh_STD) + params[4] * (P/P_STD) + params[5]) + params[8]
end

"""
    compute_range(beh::Vector{Float64}, beh_percent::Real, beh_idx::Int)

[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/AtanasKim-Cell2023/src/CePNEM/CePNEMAnalysis.jl/src; cat encoding-change.jl encoding-subcategorization.jl
```

```
<persisted-output>
Output too large (33.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c0ffe3d-4d8d-43f5-b677-7d750613235f/tool-results/b2uuxprn2.txt

Preview (first 2KB):
"""
    detect_encoding_changes(
        fit_results, p, θh_pos_is_ventral, threshold_artifact, rngs, 
        relative_encoding_strength, datasets; beh_percent=25
    )

Detects all neurons with encoding changes in all datasets across all time ranges.

# Arguments
- `fit_results`: Gen fit results.
- `p`: Significant `p`-value.
- `θh_pos_is_ventral`: Whether positive θh value corresponds to ventral (`true`) or dorsal (`false`) head bending.
- `threshold_artifact`: Motion artifact threshold for encoding change difference
- `rngs`: Dictionary of which ranges to use per dataset
- `beh_percent` (optional, default `25`): Location to compute behavior percentiles. 
- `relative_encoding_strength`: Relative encoding strength of neurons.
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -n 45,520p AtanasKim-Cell2023_notebook_CePNEM-analysis.ipynb.txt | cut -c1-700 | head -c 29000
```

```
# Load data

This section loads all necessary data, including CePNEM model fits.

Expected runtime: 5-20 minutes

### [6] markdown
## Load raw CePNEM 10d output data

### [7] markdown
This section loads the CePNEM output data. It is recommended to keep all parameters at default, but you should change the paths to the CePNEM fits and data files, as well as which datasets you want to use.

### [8] code
cepnem_fit_path = "/data1/prj_kfc/data/gen_data/neuropal_latest_all"
path_analysis_dict = "/data1/prj_kfc/data/analysis_dict/analysis_dict.jld2"
path_relative_encoding_strength_dict = "/data1/prj_kfc/data/analysis_dict/relative_encoding_strength.jld2"
path_fit_results = "/data1/prj_kfc/data/analysis_dict/fit_results.jld2"
path_fit_results_lite = "/data1/prj_kfc/data/analysis_dict/fit_results_lite.jld2"
path_h5_data = "/data1/prj_kfc/data/processed_h5"

[... 457 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -n 45,1159p AtanasKim-Cell2023_notebook_CePNEM-analysis.ipynb.txt | cut -c1-700 | tail -c +29000 | head -c 29500
```

```
��█████████████████| Time: 0:00:10[39m
[33m[1m┌ [22m[39m[33m[1mWarning: [22m[39mclass ASE is not in the orderling file
[33m[1m└ [22m[39m[90m@ NeuroPALData ~/.julia/packages/NeuroPALData/P9Wwv/src/class.jl:100[39m
[33m[1m┌ [22m[39m[33m[1mWarning: [22m[39mclass IL1 is not in the orderling file
[33m[1m└ [22m[39m[90m@ NeuroPALData ~/.julia/packages/NeuroPALData/P9Wwv/src/class.jl:100[39m
[33m[1m┌ [22m[39m[33m[1mWarning: [2
--> missing (in the ordering file but not in the matches): Any["AVG", "RIG", "DB02", "DD01", "VB01", "ADF"]
n(class): 97

--> (Any[(Dict{Any, Any}(5 => Dict{String, Any}("label" => "RMDL", "neuron_class" => "RMD", "LR" => "L", "region" => "Lateral Ganglion", "roi_id" => [120], "confidence" => 3.0, "DV" => "undefined"), 56 => Dict{String, Any}("label" => "SMDDR", "neuron_class" => "SMD", "LR" => "R", "region" => "Ventral Ganglion", "roi_id" => [59], "confidence" => 4.0, "DV" => "D"), 55 => Dict{String, Any}("label" => "ASHL", "neuron_class" => "ASH", "LR" => "L", "region" => "Lateral Ganglion", "roi_id" => [43], "confid

### [80] code
analysis_dict["list_class_dv_ordered"] = list_class_dv_ordered;

### [81] markdown
### Compute library of NeuroPAL neuron matches with encoding changes

### [82] code
analysis_dict["matches"], analysis_dict["matches_ec"] = neuropal_data_to_dict(fit_results, analysis_dict, collect(map(x->x[2], list_class_ordered)), list_match_dict, list_uid)
--> (Dict{Any, Any}("I5" => Any[("2022-07-20-01", 112), ("2023-01-19-01", 3), ("2023-01-19-08", 122), ("2023-01-16-08", 84)], "RID" => Any[("2022-06-14-01", 4), ("2022-06-14-13", 33), ("2022-06-28-01", 109), ("2022-06-28-07", 8), ("2022-07-15-06", 80), ("2022-07-15-12", 83), ("2022-07-20-01", 48), ("2022-07-26-01", 82), ("2022-08-02-01", 105), ("2023-01-09-28", 60)  …  ("2023-01-09-15", 108), ("2023-01-09-22", 79), ("2023-01-10-07", 3), ("2023-01-10-14", 89), ("2023-01-16-01", 120), ("2023-01-16-08"
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/AtanasKim-Cell2023/src/CePNEM/CePNEMAnalysis.jl/src; sed -n 75,480p encoding-categorization.jl | head -c 29000
```

```
θh_ranges_plot = Dict()
    P_ranges_plot = Dict()
    @showprogress for dataset in keys(fit_results)
        deconvolved_activity[dataset] = Dict()
        v_ranges[dataset] = Dict()
        θh_ranges[dataset] = Dict()
        P_ranges[dataset] = Dict()

        deconvolved_activity_plot[dataset] = Dict()

        dset = (isnothing(dataset_mapping) ? dataset : dataset_mapping[dataset])

        v_all = fit_results[dset]["v"]
        θh_all = fit_results[dset]["θh"]
        P_all = fit_results[dset]["P"]
        
        v_ranges_plot[dataset] = Dict()
        θh_ranges_plot[dataset] = Dict()
        P_ranges_plot[dataset] = Dict()

[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/AtanasKim-Cell2023/src/CePNEM/CePNEMAnalysis.jl/src; sed -n 480,767p encoding-categorization.jl | head -c 29000
```

```
fwd_θh_ventral = adjust([compute_AND(θh_p_rel_enc_str[n], neuron_cats[n]["fwd_θh_encoding_inh"]) for n in 1:max_n], BenjaminiHochberg())
        rev_θh_dorsal = adjust([compute_AND(θh_p_rel_enc_str[n], neuron_cats[n]["rev_θh_encoding_act"]) for n in 1:max_n], BenjaminiHochberg())
        rev_θh_ventral = adjust([compute_AND(θh_p_rel_enc_str[n], neuron_cats[n]["rev_θh_encoding_inh"]) for n in 1:max_n], BenjaminiHochberg())
        θh_dorsal = adjust([compute_AND(θh_p_rel_enc_str[n], neuron_cats[n]["θh_pos"]) for n in 1:max_n], BenjaminiHochberg())
        θh_ventral = adjust([compute_AND(θh_p_rel_enc_str[n], neuron_cats[n]["θh_neg"]) for n in 1:max_n], BenjaminiHochberg())
        θh_p_vals_rect_dorsal = adjust(θh_p_vals_rect_pos, BenjaminiHochberg())
        θh_p_vals_rect_ventral = adjust(θh_p_vals_rect_neg, BenjaminiHochberg())
    else
        fwd_θh_dorsal = adjust([compute_AND(θh_p_rel_enc_str[n], neuron_cats[n]["fwd_θh_encoding_inh"]) for n in 1:max_n], BenjaminiHochberg())
        fwd_θh_ventral = adjust([compute_AND(θh_p_rel_enc_str[n], neuron_cats[n]["fwd_θh_encoding_act"]) for n in 1:max_n], BenjaminiHochberg())
        rev_θh_dorsal = adjust([compute_AND(θh_p_rel_enc_str[n], neuron_cats[n]["rev_θh_encoding_inh"]) for n in 1:max_n], BenjaminiHochberg())
        rev_θh_ventral = adjust([compute_AND(θh_p_rel_enc_str[n], neuron_cats[n]["rev_θh_encoding_act"]) for n in 1:max_n], BenjaminiHochberg())
        θh_dorsal = adjust([compute_AND(θh_p_rel_enc_str[n], neuron_cats[n]["θh_neg"]) for n in 1:max_n], BenjaminiHochberg())
        θh_ventral = adjust([compute_AND(θh_p_rel_enc_str[n], neuron_cats[n]["θh_pos"]) for n in 1:max_n], BenjaminiHochberg())
        θh_p_vals_rect_dorsal = adjust(θh_p_vals_rect_neg, BenjaminiHochberg())
        θh_p_vals_rect_ventral = adjust(θh_p_vals_rect_pos, BenjaminiHochberg())
    end

    categories["θh"]["fwd_ventral"] = [n for n in 1:max_n if fwd_θh_ventral[n] < p]
    categories["θh"]["fwd_dorsal"] = [n for n in 1:max_n if fw
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/AtanasKim-Cell2023/src/CePNEM/CePNEMAnalysis.jl/src; sed -n 50,471p encoding-change.jl | head -c 29000
```

```
θh_rng = [max(θh_range_1[1], θh_range_2[1]), min(θh_range_1[2], θh_range_2[2])]
                P_rng = [max(P_range_1[1], P_range_2[1]), min(P_range_1[2], P_range_2[2])]

                # regions don't intersect 
                if sort(v_rng) != v_rng
                    @warn("velocity intervals don't overlap. Skipping...")
                    continue
                end
                if  sort(θh_rng) != θh_rng
                    @warn("head curvature intervals don't overlap. Using mean...")
                    θh_rng = [mean(θh_rng), mean(θh_rng)]
                end
                if sort(P_rng) != P_rng
                    P_rng = [mean(P_rng), mean(P_rng)]
                end
                
                deconvolved_activities_1 = Dict()
                deconvolved_activities_2 = Dict()
                
                for neuron = 1:n_neurons
[... 403 more lines not kept]
```

**Agent**

The categorisation and encoding-change code settles many of the open details. Next are the plotting, auxiliary, connectome and decoding notebooks.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; grep -n '^### \[.*markdown' -A2 AtanasKim-Cell2023_notebook_CePNEM-plots.ipynb.txt | grep '#' | grep -v '^\S*### \[' | cut -c1-120; echo; grep -n '^### \[.*markdown' -A2 AtanasKim-Cell2023_notebook_CePNEM-auxiliary.ipynb.txt | grep '#' | grep -v '### \[' | cut -c1-140; grep -n '^-->' AtanasKim-Cell2023_notebook_CePNEM-plots.ipynb.txt | grep -v 'Progress\|Figure\|Plot{' | cut -c1-400 | head -80
```

```
3-# *CePNEM Plotting Notebook v1.0.0*
10-# Initialization
20-## Load data
95-## Load larger `fit_results` dictionary
108-## Load `relative_encoding_strength` dictionary
121-## Plotting parameters
147-## Manually specify state changes
168-# Explore neural encoding properties
173-## Global statistics
176-### Compute fraction of neurons that encode any behavior
192-### Figure 2A: Fraction of neurons encoding each behavior
237-### Figure 2B: Distribution of number of behaviors encoded
287-### Figure 2C and S2I-J: Distribution of EWMA tau values
400-### Statistical test comparing EWMA distribution of forward vs reverse neurons
448-### Figure S2D: Fraction of encoding neurons in GCaMP vs GFP and wrong-behavior control datasets
491-### Explore neuron subcategorization tuning (Figure 2E)
515-### Statistical comparison of encoding change fraction between baseline and heat-stim datasets in NeuroPAL animals
567-## Individual neuron exploration
570-### Find all instances of a given neuron in NeuroPAL animals
601-### Get encoding statistics about a single neuron
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; grep -n '^-->' -A8 AtanasKim-Cell2023_notebook_CePNEM-auxiliary.ipynb.txt | grep -v 'Progress\|Figure\|Plot{' | cut -c1-300 | head -c 27000
```

```
119:--> "/data1/prj_kfc/figure/manuscript/cell_draft2"
120-
121-### [13] code
122-fnt = Plots.font("Arial", 7)
123-default(titlefont=fnt, guidefont=fnt, tickfont=fnt, legendfont=fnt)
124-
125-default(grid=false)
126-default(color=:auto)
127-
--
175:--> 0.0741750486124782
176-0.3916031634122067
177-0.3299444405198465
178-27.872550026381997
179-
180-
181-### [19] markdown
183-
--
346:--> 2021-05-26-07
[... 554 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -n 173,565p AtanasKim-Cell2023_notebook_CePNEM-plots.ipynb.txt | cut -c1-260 | head -c 20000
```

```
## Global statistics

### [22] markdown
### Compute fraction of neurons that encode any behavior

### [23] markdown
You can change the `key` to change which datasets to consider. For example:
 - `n_neurons_npred` will find the fraction of neurons in SWF415 baseline datasets that show any behavioral encoding
 - `n_neurons_npred_gfp` will find the fraction of neurons in GFP datasets that show any behavioral encoding
 - `n_neurons_npred_neuropal_baseline` will find the fraction of neurons in NeuroPAL baseline datasets that show any behavioral encoding

### [24] code
let
    key = "n_neurons_npred"
    sum(analysis_dict[key][2:4]) / sum(analysis_dict[key])
end
--> 0.5834165834165834

### [25] markdown
### Figure 2A: Fraction of neurons encoding each behavior
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_CePNEM-auxiliary.ipynb.txt; sed -n '150,443p' $F | cut -c1-240 | head -c 18000; echo; echo =======; sed -n '1273,1348p;1445,1522p' $F| cut -c1-240
```

```
### SNR calculation (Figure 1F legend)

### [18] code
let
    σ_GFP = []
    σ_GCaMP = []
    σ_NeuroPAL = []
    dataset = "2021-05-26-07"
    for dataset = datasets_gfp
        data_dict = import_data("/data1/prj_kfc/data/processed_h5/$(dataset)-data.h5")
        append!(σ_GFP, std(data_dict["trace_array_F20"]))
    end
    for dataset = datasets_baseline
        data_dict = import_data("/data1/prj_kfc/data/processed_h5/$(dataset)-data.h5")
        append!(σ_GCaMP, std(data_dict["trace_array_F20"]))
    end
    for dataset = datasets_neuropal
        data_dict = import_data("/data1/prj_kfc/data/processed_h5/$(dataset)-data.h5")
        append!(σ_NeuroPAL, std(data_dict["trace_array_F20"]))
    end
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_CePNEM-auxiliary.ipynb.txt; sed -n '1763,1965p;2039,2230p' $F | cut -c1-240 | head -c 22000; echo ======; sed -n '3057,3111p;3541,3612p' $F | cut -c1-240
```

```
## Variability comparison analysis

### [72] markdown
Compare different definitions of variability against each other, depending on `plot_type`:

- `plot_type = 'baseline_vs_stim'`: plot baseline variability vs variability in the heat-stim datasets. Figure 6A.
- `plot_type = 'var_comparison'`: plot inter-dataset variability vs intra-dataset variability. Figure S7H
- `plot_type = 'var_vs_ec_ratio'`: plot variability vs fraction of encodings that change for a given neuron. Figure S6C.

### [73] code
let
    plot_type = "var_vs_ec_ratio"

    intra = Float64[]
    intra_sig = Float64[]
    inter = Float64[]
    tot = Float64[]
    ec = Float64[]
    ec_ratio = Float64[]

[... 505 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -n 1363,1868p AtanasKim-Cell2023_notebook_CePNEM-plots.ipynb.txt | cut -c1-240 | head -c 25000
```

```
## Plot event-triggered averages of neurons in response to the stim (Figures 7D-F)

This plot comes with three preset categories, depending on `plot_type`. You can also easily modify it to plot other sets of neurons.

- `sensory`: plot four neurons that have a sensory activation at the time of the stimulation, producing Figure 7D
- `sensory_inh`: plot four neurons that have a sensory inhibition at the time of the stimulation, producing Figure 7E
- `sensory_inh_inset`: plot the same four neurons as in `sensory_inh`, but with a different y-axis scale, producing the inset
- `state`: plot four neurons that have a state change at the time of the stimulation, producing Figure 7F

### [61] code
let
    save_fig = false
    plot_type = "sensory"
    spiking_neurons = []

    if plot_type in ["sensory_inh", "sensory_inh_inset"]
        neurons = reverse(["AIY", "OLL", "OLQD", "AIM"])
    elseif plot_type == "sensory"
        neurons = reverse(["AWC", "AWB", "AVD", "ADA"])
    elseif plot_type == "state"
[... 487 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_CePNEM-auxiliary.ipynb.txt; sed -n '2324,3030p' $F | cut -c1-200 | head -c 29000
```

```
## Plot sensory-responding, state, and encoding changing neurons

### [83] markdown
Change the `plot_type` argument to change what to plot. Options are:

- `plot_type = 'response_mtx_sensory'`: plot sensory-responding neurons. Part of Figure 7G.
- `plot_type = 'response_mtx_state'`: plot state neurons. Part of Figure 7G.
- `plot_type = 'response_mtx_ec'`: plot encoding changing neurons. Part of Figure 7G.
- `plot_type = 'neuron_consistency_ec_rand'`: plot consistency of encoding change in heat-stim animals. Figure S7G.
- `plot_type = 'connectome_sensory'`: plot where stim-responsive neurons are in the connectome. Figure S7C-D.

### [84] code
let
    plot_type = "neuron_consistency_ec_rand"
    save_fig = false

    neuron_list = sort([neuron for neuron in keys(analysis_dict["matches"]) if any([x[1] in datasets_neuropal_stim for x in analysis_dict["matches"][neuron]])])
    responses = Dict()
    delta_vals = [4,15,30]
    pre_delta = 750
[... 585 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_connectome_analysis.ipynb.txt; grep -n '^### \[.*markdown' -A3 $F | grep -v '### \[\|^--' | cut -c1-200; grep -n '^-->' -A3 $F | grep -v 'Figure\|Progress' | cut -c1-260 | head -c 14000
```

```
3-## Connectome KDE plot - all behavior
4-
43-## Data
44-
46-### Load data
47-
81-### Load NeuroPAL
82-
189-## Connectome
190-
192-### Connectome - White et al L/R
193-
221-### HB model fit
222-
283-## Plot - all behavior
284-
418-### without KDE
419-
421-#### empty
422-
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_decoding_velocity.ipynb.txt; cut -c1-200 $F | head -c 26000
```

```
### [0] markdown
# Future velocity decoding - avg - time bin

### [1] markdown
## Set up

### [2] code
using PyCall, Statistics, StatsBase, HDF5, FlavellBase, PyPlot, ProgressMeter, AnalysisBase,
    LinearAlgebra, Distributions, MLJLinearModels, ANTSUNData, Interpolations, Lasso
--> WebIO._IJuliaInit()

### [3] markdown
### Functions

### [4] markdown
#### fit

### [5] code
zstd = FlavellBase.standardize
function cost_mse(y, y_pred)
[... 727 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat $TMPDIR/code/AtanasKim-Cell2023/src/CePNEM/CePNEMAnalysis.jl/src/state.jl | sed -n 60,172p; cut -c1-200 AtanasKim-Cell2023_notebook_PCA_reconstruction_and_clustering.ipynb.txt | sed -n 60,408p | head -c 11000
```

```
- "increase": Start from 0 neurons and add state changing neurons until performance no longer improves
- "decrease": Start from all neurons and remove non-state changing neurons until performance starts to degrade
- "findall": Find all neurons with positive performance

The `stim_try` argument is a range of timepoints to try for the controls.

# Arguments
- `analysis_dict::Dict`: A dictionary containing the CePNEM analysis results.
- `fit_results::Dict`: A dictionary containing the CePNEM fit results.
- `datasets::Vector{String}`: A vector of datasets to use. They must all be heat-stimulation datasets.
- `strategy::String`: The strategy for selecting the neurons.
- `stim_times::Dict`: A dictionary containing the heat stimulus times for each dataset.
- `stim_try`: A range of timepoints to try for the state change controls.
- `delta_t::Int`: The minimum distance between the state change and control timepoints. (Control points closer than this to the real stim are excluded.)

# Returns
- `state_neuron_candidates::Dict`: A dictionary containing the state neuron candidates for each dataset.
"""
function compute_state_neuron_candidates(analysis_dict::Dict, fit_results::Dict, datasets::Vector{String}, strategy::String,
        stim_times::Dict; stim_try=200:50:1400, delta_t::Int=190)::Dict
[... 438 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cut -c1-200 AtanasKim-Cell2023_notebook_EWMA_alternative_comparison.ipynb.txt | sed -n 40,349p | head -c 10000; sed -n 520,700p AtanasKim-Cell2023_notebook_CePNEM-analysis.ipynb.txt | cut -c1-300 | head -c 12000; grep -il 'fig.*7b\|F20\|wilcoxon\|SignedRank' *; ls "$TMPDIR/code/AtanasKim-Cell2023/notebook/joint encoding test"
```

```
rng = 1
    dict_fit = list_dict_fit[idx_uid]
    timestep = dict_fit["timestep"]
    list_idx_neuron = unique(vcat([dict_fit["categorization"]["$rg_t"]["all"] for rg_t = 1:2]...))

    list_ = Int[]
    for idx_neuron = list_idx_neuron
        s0 = median(dict_fit["ps"][rng, idx_neuron, :, 7])
        s = compute_s(s0)
        τ = log.(s ./ (s .+ 1), 0.5) .* timestep

        if τ >= 15
            push!(list_, idx_neuron)
        end
    end

    push!(list_idx_neuron_use, list_)
end

### [6] code
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_connectome_analysis.ipynb.txt; sed -n '1228,1300p;1378,1436p;1591,1660p' $F | cut -c1-180 | head -c 9000; echo; echo =====; sed -n '2168,2310p;2462,2600p' $F| cut -c1-180 | head -c 13000
```

```
#### rand control - shuffle recorded only

### [65] code
let
    g = g_wv
    dict_var = hb_model_result["variability"]

    list_neuron_high_var = []
    high_var_threshold = 1.7331252875845649
    n_trial = 10000
    
    list_neuron_lr = ["SAADL","SAADR","IL1L","IL1R","IL2L","IL2R","ASEL","ASER"]

    for (k,v) = dict_var
        if v > high_var_threshold
            if k in list_neuron_lr
                push!(list_neuron_high_var, k[1:end-1])
            else
                push!(list_neuron_high_var, k)
            end
[... 467 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_connectome_analysis.ipynb.txt; sed -n '2927,3124p' $F | cut -c1-200; F=AtanasKim-Cell2023_notebook_decoding_velocity.ipynb.txt; sed -n '820,1057p' $F | cut -c1-180 | head -c 9000
```

```
## Plot - connectivity vs similarity

### [101] code
function get_class_dv(neuron, list_class_dv)
    class, dv, lr = get_neuron_class(neuron)
    
    class_dv = class
    if dv ∈ ["D", "V"]
        class_dv *= dv        
    end

    if class_dv * lr ∈ list_class_dv
        class_dv *= lr
    end

    return class_dv
end
--> get_class_dv (generic function with 1 method)

### [102] code
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/AtanasKim-Cell2023"; head -c 14000 "notebook/joint encoding test"; sed -n 1,58p src/CePNEM/CePNEMAnalysis.jl/src/state.jl; cat src/CePNEM/CePNEMAnalysis.jl/src/encoding-subcategorization.jl | head -212 | cut -c1-200
```

```
{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "c868a102-7458-4bf4-801b-866f3bc0cb7b",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.webio.node+json": {
       "children": [],
       "instanceArgs": {
        "namespace": "html",
        "tag": "div"
       },
       "nodeType": "DOM",
       "props": {},
       "type": "node"
      },
[... 664 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/AtanasKim-Cell2023/src/CePNEM"; sed -n 1,228p HierarchicalPosteriorModel.jl/src/variability.jl | cut -c1-200; sed -n 1,175p CePNEMAnalysis.jl/src/strength.jl | cut -c1-200; ls EncoderModel.jl/src HierarchicalPosteriorModel.jl/src; diff CePNEMAnalysis.jl/src/encoding-categorization.jl ../../../CePNEMAnalysis.jl/src/encoding-categorization.jl | head -30
```

```
"""
    kappa_to_circular_sd(kappa::Float64)

Converts the concentration parameter `kappa` of a von Mises distribution to the circular standard deviation.

# Arguments
- `kappa::Float64`: The concentration parameter of the von Mises distribution.

# Returns
- `circular_sd::Float64`: The circular standard deviation.

"""
function kappa_to_circular_sd(kappa::Float64)
    R_bar = besseli(1, kappa) / besseli(0, kappa)
    circular_sd = sqrt(2 * (1 - R_bar))
    return circular_sd
end


"""
[... 378 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_connectome_analysis.ipynb.txt; sed -n '2309,2400p' $F | cut -c1-180; F=AtanasKim-Cell2023_notebook_CePNEM-auxiliary.ipynb.txt; sed -n '1524,1690p;2001,2027p' $F | cut -c1-220; sed -n '3383,3466p' $F | cut -c1-200
```

```
### Pre-compute

### [88] code
list_cor_array = Matrix{Float64}[]
let
    @showprogress for (idx_uid, (uid, rg_t_use)) = enumerate(list_uid_use_all)
        match_dict = list_match_dict[idx_uid][2]
        data_dict = list_data_dict[idx_uid]
        trace_array = data_dict["trace_array"]
        
        rg_t = if rg_t_use == [1,2]
            1:1600
        elseif rg_t_use == [1]
            1:770
        else
            error("unknown rg_t_use")
        end

        n_neuron = size(trace_array,1)
        cor_array = zeros(n_neuron,n_neuron)
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cp "$TMPDIR/code/AtanasKim-Cell2023/notebook/joint encoding test" /$TMPDIR/je.ipynb; python3 -I $TMPDIR/nb.py $TMPDIR/je.ipynb > je.txt; wc je.txt; grep -n 'shuffle\|p_val\|println\|^-->' je.txt | cut -c1-240 | tail -70; F=AtanasKim-Cell2023_notebook_CePNEM-auxiliary.ipynb.txt; sed -n '522,660p;900,1006p' $F | cut -c1-200 | head -c 9000; grep -n "Event\|wilcoxon\|stim" AtanasKim-Cell2023_notebook_ANTSUN_NeuroPAL.ipynb.txt | head; ls $TMPDIR/code/AtanasKim-Cell2023/src/CePNEM/EncoderModel.jl/src/model; grep -rn "0.2" $TMPDIR/nb/AtanasKim-Cell2023_notebook_NeuroPAL_table.ipynb.txt | head -5
```

```
688  1739 21156 je.txt
19:--> WebIO._IJuliaInit()
24:--> "/data1/prj_kfc/figure/manuscript/cell_draft2/figure6"
59:--> 40
69:--> [32mProgress: 100%|█████████████████████████████████████████| Time: 0:00:04[39m
79:#     # println(data_uid)
101:--> [32mProgress: 100%|█████████████████████████████████████████| Time: 0:01:04[39m
112:--> [33m[1m┌ [22m[39m[33m[1mWarning: [22m[39mclass ASE is not in the orderling file
121:--> 2-element Vector{String}:
139:    println("missing (in the ordering file but not in the matches): ", setdiff(setdiff(map(x->x[2], list_class_ordered), list_all_class)))
140:    println("n(class): $(length(list_intersect))")
143:--> missing (in the ordering file but not in the matches): Any["AVG", "RIG", "DB02", "DD01", "VB01", "ADF"]
229:--> get_match_neuron (generic function with 1 method)
241:println.(joint_ec_mat_list);
242:--> IL1D
276:--> Figure(PyObject <Figure size 640x480 with 1 Axes>)
277:--> PyObject <matplotlib.image.AxesImage object at 0x7fe10ab58c40>
281:--> 3-element Vector{UnitRange{Int64}}:
341:--> 1000
358:        # rand_joint_ec_mat_list = shuffle(joint_ec_mat_list)
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/AtanasKim-Cell2023/src/; sed -n 1,352p CePNEM/CePNEM.jl/src/fit.jl | grep -v '^#' | cut -c1-160 | head -c 12000; grep -n "neuropal\|swf\|zscore\|F20" -ri CePNEM/ANTSUNData.jl/src | cut -c1-200 | head -30; grep -n "function get_list_match_dict" -A75 ANTSUN/NeuroPALData.jl/src/*.jl | cut -c1-170 | head -120
```

```
const BURNIN = 1000

"""
In case of c_v near 0, propose massive jump in c_vT and shift all other variables accordingly
"""
@gen function jump_c_vT(current_trace, neg)
    vT_coeff = -2 * current_trace[:c_vT] * current_trace[:c] / sqrt(current_trace[:c_vT]^2 + 1)
    c_coeff = (1+current_trace[:c_vT]) * current_trace[:c] / sqrt(current_trace[:c_vT]^2+1) + current_trace[:b]
    c_vT ~ normal(current_trace[:c_vT] * neg,1)
    c ~ normal(vT_coeff/(-2*c_vT/sqrt(c_vT^2+1)), 1e-4)
    b ~ normal(c_coeff - (1+c_vT)*c/sqrt(c_vT^2+1), 1e-4)
end

@gen function jump_c_vT_10d(current_trace, neg)
    c_vT ~ normal(current_trace[:c_vT] * neg, 1)
end

"""
In case of c_vT near 0, propose massive jump in c to the prior and shift all other variables accordingly
"""
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p claims/arsenault-2019.yaml; ls -t claims | head -5; grep -h -A3 'data: elsewhere' claims/*.yaml | head -20; grep -l 'checks:' claims/*.yaml | head -3
```

```
# Claims for Arsenault & Vanduffel (2019), Nature Communications 10:3591, "Ventral midbrain
# stimulation induces perceptual learning and cortical plasticity in primates",
# doi:10.1038/s41467-019-11527-9, on EBRAINS dataset 12x0-nby (doi:10.25493/12X0-NBY).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as served by Europe PMC (PMC6689065, open access JATS XML
# flattened to text), in paper/10.1038-s41467-019-11527-9.txt, with its Results, figure legends
# and Methods, and the Supplementary Information (41467_2019_11527_MOESM1_ESM.pdf, from the
# publisher's site, as extracted text appended to the same file): Supplementary Figures 1 to 5
# and Supplementary Tables 1 to 4. The supplement's figure panels and the layout of
# Supplementary Table 2 are garbled in the extracted text, and no PDF renderer was available
# in this run, so no page image was read. In Supplementary Table 2 the first test (accuracy,
# pre-association, chi-squared 4.570, p = 0.206) is placed; the other five Friedman results
# (p from 0.448 to 0.950) cannot be assigned to their phase and measure from the text. The
# paper links no code. Its Data availability says the data "will be available upon reasonable
# request", and that a Source Data file published with the paper holds the data behind Figs.
# 1a, b, 4f, g, Supplementary Fig. 4a, b and Supplementary Tables 1, 2a, b and 3a, b. Software
# named: Plexon Offline Sorter (spike sorting), SPM5 (GLM), JIP (registration), CoSMoMVPA
# (searchlight naive Bayes), lme4 in R (mixed models).
[... 148 more lines not kept]
```

**Agent**

I have what I need from the main analysis code. A few remaining details to check: the relative model performance metric, the atlas table, and the connectivity test for co-changing pairs.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_CePNEM-auxiliary.ipynb.txt; sed -n '1029,1130p;1350,1432p' $F | cut -c1-210 | head -c 13000; python3 -I - <<'E'
import json,os
d=json.load(open(os.environ['TMPDIR']+'/code/AtanasKim-Cell2023/notebook/CePNEM-auxiliary.ipynb'))
for i in (84,27+0):
  for o in d['cells'][i].get('outputs',[]):
    print(i,''.join(o.get('text',[]))[:6000])
E
```

```
## Relative model performance plot (Figures 5A, 5C, 5H, and S17)

### [54] code
let
    plot_static = true
    save_fig = false
    t_range = -8:0.01:8
    first_idx = 1
    last_idx = length(t_range)
    for dsets = [datasets_baseline_1600] #[["2022-06-14-01"]]#[[dataset] for dataset in datasets_stim_all]
        Δ = (length(dsets) == 1) ? 200 : 100

        if dsets == datasets_stim_all || dsets == datasets_stim_1600
            ec_prev = 290 - Δ÷2
            ec_post = 974 - Δ÷2
        elseif length(dsets) == 1
            ec_prev = fit_results[dsets[1]]["ranges"][1][end] - Δ÷2 - 101
            ec_post = fit_results[dsets[1]]["ranges"][end][end] - fit_results[dsets[1]]["ranges"][1][end] - Δ÷2
        else
            ec_prev = 699 - Δ÷2
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_NeuroPAL_table.ipynb.txt; sed -n '130,520p' $F | cut -c1-190 | head -c 16000; sed -n '285,345p;455,512p' je.txt | cut -c1-180
```

```
rg_t = q_heat ? Int[1] : 1:length(lattice_range_p)
        
        list_rg_t_all = Int[]
        list_rg_t_pumping = Int[]
        
        for i_rg_t = rg_t
            # check pumping variance
            lattice_p = lattice_range_p["$i_rg_t"]
            if abs(lattice_p[2] - lattice_p[1]) .> θ_pumping
                push!(list_rg_t_pumping, i_rg_t)
            end
            
            push!(list_rg_t_all, i_rg_t)
        end
        
        push!(list_all, (uid, list_rg_t_all))
        push!(list_pumping, (uid, list_rg_t_pumping))
    end
    
    list_all, list_pumping
[... 490 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
User (an automated workflow run, "Reader" role) asked me to write **`claims/atanas-2023.yaml`** for paper `atanas-2023`, doi:10.1016/j.cell.2023.07.035, "Brain-wide representations of behavior spanning multiple timescales and states in C. elegans"; data in DANDI:000776. Follow steps 1 to 4 of the Reader section of `docs/protocol.md` (read; rules condensed below), format as `claims/fouke-2025.yaml` (read). Check every quote with the checker, fix the quote and never the checker. No commit or push. Final message is a concise report. **The file has NOT been written yet**; all reading (protocol, paper, code) is done.

## 2. Key Technical Concepts / rules
**Protocol Reader rules (docs/protocol.md, version `pilot-20`)**: one claim per finding at figure-panel/number level, covering main findings including those the dataset cannot test. `statement`; `source` (precise panel or section+paragraph); `quote` (word for word, cut with "...") or else `inferred` note (never both); `statistics` (only tests whose result is the finding, not selection thresholds; `p` numeric, `p_relation` "<" etc., `corrected`, `n` in words, `about`, `ci`; each entry needs `p` or `ci`); `expected` (quantity/value/tolerance/unit; tolerance = paper's own spread, otherwise 10%; reason for any other); `criterion` written from paper/code alone, saying which source fixes each part (selection, measure, test, windows, thresholds); open details named as open with the readings the paper allows (reproduced if any reading of an ambiguous reported number matches; for open methods the notebook runs each reading); absence claims judged on the paper's own test alone, size of effect given either way; `data`: dataset (default: data the paper describes recording) / with_labels / with_inputs / elsewhere (`elsewhere` requires `where`); `depends_on`; `datasets` omitted (one dataset). New files omit the `dataset:` block (paper-first; arsenault-2019 has only `schema_version: 2`, `paper: doi:...`, `claims:`). Methods first, then paper's code; where they disagree follow Methods and name the code's choice as a variant. Opening comment: text read, version, supplement, data the paper used (subjects, sessions, conditions, variables), repository and commit read, inconsistencies found. Ids match `^[a-z0-9]+(-[a-z0-9]+)*$`. Don't add `checks` (second reader does that). `kind: link` exists for registry-added checks.

**Style**: plain prose, no em dashes, never the word "rather" (also avoid it in file prose; "genuinely", "delve", "actually", "worth noting" also banned), no bold. YAML plain scalars must not contain ": " (colon space). Use they/them for people. (Quoted paper text must stay verbatim; pick fragments without ": " or quote the scalar; avoid the "rather than" fragments.)

**Checker behaviour**: `python tools/claims_check.py claims/atanas-2023.yaml paper/10.1016-j.cell.2023.07.035.txt`; validates schema, finds quote fragments split on "..." in order (NFKC, lower case, whitespace-insensitive fallback), checks each p-value appears in some printed form in the text.

## 3. Files and Code Sections
- `docs/protocol.md` (lines 43-197 Reader), `claims/fouke-2025.yaml`, `claims/arsenault-2019.yaml` (good opening-comment style), `schemas/claims.schema.json`, `tools/claims_check.py`, `papers/datasets/atanas-2023.yaml` (000776, relation primary): read, unchanged.
- `paper/10.1016-j.cell.2023.07.035.txt` (1194 lines; version of record, PMC10836760 JATS XML flattened, stored 2026-12-20; main text, STAR Methods, supplementary figure legends S1-S7, Movie S1 legend, key resources). No PDF. **Missing/garbled**: figures themselves (no PDF, so values only in figures unreadable), Equation 1 rendering, prior distribution table, Table S1 contents (per-class CePNEM results; paper refers to it for Fig. 4A), Fig 4A values. Eq. 1 and priors are recovered from the code; Table S1 numbers are not needed as expected values because claims use what the text states. So writing claims is allowed.
- DANDI:000776 description (title/description only read): "Dataset of 38 worms from '...'. Each NWB file contains the NIR bright-field images, GCaMP images, and NeuroPAL structural images, ROI locations and IDs, labeled activity traces, and behavioral information." v0.241009.1509, 38 assets. I did not look at the data or files. (Paper has 40 NeuroPAL animals: 21 baseline + 19 heat; so the dandiset points to the NeuroPAL animals; whether SWF415 is held is the author's to find.) Note title/API also exposed asset count only.
- Code cloned to `$TMPDIR/code` (outside repo; notebook text dumps in `$TMPDIR/nb`): `https://github.com/flavell-lab/AtanasKim-Cell2023` commit `f08dbd2eb85fbb97b759aa900f2bfdb05e9f14d3` (notebooks CePNEM-analysis, CePNEM-plots, CePNEM-auxiliary, CePNEM-UMAP, connectome analysis, decoding velocity, decoding head curvature, EWMA alternative comparison, PCA reconstruction and clustering, NeuroPAL table/circuit, ANTSUN_NeuroPAL, "joint encoding test"; `src/` packages); also CePNEM.jl `e98e8a6df20eca6035aa1710504c9e5427adbda7` (src identical to the bundled copy) and CePNEMAnalysis.jl `69c54cdfbfb5c44793c2038e8b9288f4bb5fb8cc` (small differences from bundled). Code Zenodo 10.5281/zenodo.8151918; data Zenodo 10.5281/zenodo.8150515 and www.wormwideweb.org. I read printed notebook outputs too: **disclose this in the opening comment**.

### Data the paper used
- SWF415 (pan-neuronal NLS-GCaMP7f + mNeptune2.5): 14 baseline animals, 16 min (1600 timepoints, two 800 blocks; 10 with a gap in the middle "merged", 4 continuous: 2022-01-17-01, 2022-04-05-01, 2022-04-12-04, 2022-04-14-04), sparse food; 143 ± 12 neurons per animal; plus 11 heat-stim (5 + 6).
- SWF702 (NeuroPAL/GCaMP7f): 40 animals: 21 baseline (2022-06-14-01,-07,-13, 2022-06-28-01,-07, 2022-07-15-06,-12, 2022-07-20-01, 2022-07-26-01, 2022-08-02-01, 2023-01-09-28, 2023-01-17-01, 2023-01-19-01,-08,-15,-22, 2023-01-23-01,-08,-15,-21, 2023-03-07-01) and 19 heat (2022-12-21-06, 2023-01-05-01,-18, 2023-01-06-01,-08,-15, 2023-01-09-08,-15,-22, 2023-01-10-07,-14, 2023-01-13-07, 2023-01-16-01,-08,-15,-22, 2023-01-17-07,-14, 2023-01-18-01).
- GFP controls SWF467 (3 animals: 2022-01-07-03, 2022-03-16-01, -02), eat-4::GFP SWF360. Volume rate 1.7 Hz (1.4 Hz for Newport piezo). One-day-old adult hermaphrodites. Behaviors: velocity, head curvature (points 1,5,8), pumping (manual, 80-point/4 s moving average at 20 Hz), angular velocity, body curvature. Heat stim: 1436 nm laser, 10 °C for 1 s once mid-recording.
- Trace: activity channel / marker channel, bleach-corrected F (`trace_original`); z-scored (`trace_array`) for CePNEM.

### Method details settled from Methods/code
- **Model (CePNEM.jl nl10d/model_nl8)**: n[t] = ((c_vT+1)/sqrt(c_vT²+1) − 2c_vT/sqrt(c_vT²+1)·[v<0])·(c_v v + c_θh θh + c_P P)/(s+1) + (n[t−1] − b)·s/(s+1) + b, behaviors divided by fixed SDs v 0.0603, θh 0.494, P 1.277 (FlavellConstants). Priors: c's, n0, b ~ N(0,1); s = 10·exp(N(0,1)); ℓ = 20·exp(N(0,1)); σ_SE = 0.5·exp(N(0,1)); σ_noise = 0.125·exp(0.5·N(0,1)). Fit 100,000 prior draws init, 11,000 iterations, 10,001 samples kept (Methods and run_mcmc_10). Half-decay = ln0.5/ln(s/(s+1)) × mean timestep. Fits on halves (1:800, 801:1600); NeuroPAL heat: 1:stim−1 (799 or 800) and stim+10:stim+809; SWF415 heat: pre, stim+10:stim+409 (or to 800 with gap).
- **Encoding test**: deconvolved matrix at velocities [med rev, /100, med fwd/100, med fwd], 25th/75th pct θh and P; particle passes if value ≥ max(ξ1, ξ2), ξ1 = 0.125/signal (signal = std(F)/mean(F); code threshold_artifact/signal), ξ2 = 0.25·σD/σM; p = fraction failing; opposing categories Bonferroni ×2, BH within neuron, BH across neurons, FDR 0.05; extra BH across two time ranges; Fig. 2A excludes ranges with P75−P25 ≤ 0.5 and animals with no valid range (code excludes 2021-10-26-01 among SWF415); Fig 2B extra BH over three behaviors per range, max across ranges; overall percentage (58.6%) pooled over all neurons and datasets, feeding threshold not applied (code prints 0.583 for that pooled count, against 58.6 in text).
- **Velocity tuning (Fig 2E)**: subcategories per range (Methods "Neuron Subcategorization"); code counts neurons with median relative encoding strength ≥ 1/3 ("sufficient" mode) and normalizes over the 8 classified categories; printed: analog_pos .092, analog_neg .045, slow .033, speed .003, the four rectified .352+.234+.195+.045 = .827 (matches 83%). The 1/3 filter is not in Methods (variant/open: with or without).
- **Fig 2C**: per animal ECDF of median half-decay over encoding neurons, both ranges pooled; code: 80% reached at 12.5 s.
- **Fig S2I**: long = median half-decay ≥20 s; per-animal fraction of fwd vs rev neurons (both ranges), Mann-Whitney, 14 vs 14, p 0.0286.
- **Encoding change**: detect_encoding_changes: behavior ranges intersected across the two fits (max of lows, min of highs), posterior differences all pairs, ξ1 kept, ξ2=0, feeding excluded, p 0.05; EWMA s change BH corrected counts only if encoding in both ranges; neuron must encode in at least one range. Fraction = changed / encoding neurons (n_tot − non-encoding, feeding threshold not applied), pooled: SWF415 0.307 printed; NeuroPAL baseline 0.2437; heat 0.347; per-animal fractions Mann-Whitney two-sided p 0.0213 (n=21 vs 19).
- **Fig 6C** (code, SWF415, 359 neurons): lose all 24.2, lose some 9.2, gain all 18.9, gain some 5.3, swap 8.6, modify 33.7%.
- **PCA (S3F)**: PCA on z-scored traces per animal, cumulative variance averaged over 14 animals; 18 PCs = 0.753. S4D same for NeuroPAL.
- **Fig 3H**: PCA on trace_original; neurons above SNR cutoff; PCs sorted by |loading| until 75%.
- **S3E**: k-means k 2-10 (text)/2-30 (code), Calinski-Harabasz on encoding neurons.
- **Inactive neurons**: per-neuron bleach fit, corrected std/mean ≤ 99th percentile of GFP signal; code 0.0534 (GFP threshold 0.0678). Needs GFP data.
- **Decoding S2G**: L1 linear, 11 test animals, 3 for regularization, 5 folds of 320 points, z-scored, accuracy 1−MSE. **Fig 2D**: elastic net α 0.5, lambda by MinAIC, neurons encoding velocity in both ranges (code), 16-point window mean, 5 folds with 100-point gaps, 50 circular shifts 125-600 points with |corr| <0.2 against true velocity, performance = sqrt(shift cost) − sqrt(cost), past and future to 60 s; velocity z-scored per Methods, raw velocity in code (variant). No statistical test for "up to at least 20 sec".
- **CV score (S2E)**: 5 folds, training 8 min each, testing 20%, code training ranges [1:800, 201:1000, 401:1200, 600:1400, 801:1600], tests [801:1120; 1:200+1121:1240; 201:360+1241:1400; 1401:1600+361:480; 481:800]; only continuous SWF415 (4 animals); neurons encoding in both 8-min fits; 96% positive (code .957; second value .937 for NeuroPAL).
- **Model degradation (S1F)**: MSE fits (EncoderModel, L2, ignoring first 50 points), 5-fold, 6 datasets (3 for lambda, 5 excluded), neurons encoding the removed feature, Wilcoxon signed rank.
- **EWMA comparison (S1E)**: legend says Wilcoxon signed rank; notebook runs Mann-Whitney (variant); all neurons, points 51:800 scoring; shift range ±200.
- **NeuroPAL classes**: L/R pooled except ASE, SAAD, IL1, IL2; label confidence ≥2.5 and ROI match confidence ≥2, "alt" labels excluded; SIA and SMB classed D/V by their tuning (code). Hierarchical model fit uses both ranges of baseline and only the pre-stim range of heat animals. Class-level fractions: per-CePNEM-fit fraction (Fig 4A legend, halves counted separately). Variability index = σ_cvT + circSD(κ), circSD = sqrt(2(1−I1(κ)/I0(κ))). L/R asymmetry: ≥5 animals with both, mean corr <0.2, mean signal ≥0.25. Printed variability: IL2D 0.0, MC 0.0, SMBD .278, RIB .346, RID .349, ASG .570, SMDV .639, AUA 1.116, CEPD 1.140, URYV 1.216, URX 2.004, IL1D 2.070, OLQD 2.595.
- **Behavior SWF415 vs NeuroPAL (S4B)**: legend n=14 and 21, Mann-Whitney; code uses all animals with pre-stim part of heat animals (25 vs 40), reversal fraction = fraction of time v<0 per animal, p 0.0071; printed pooled baseline reversal fraction 0.335 vs 0.403; ventral θh fraction 0.531 vs 0.631. Which four metrics: velocity mean, reversal fraction, mean head curvature, mean pumping (code). Asterisk per metric not readable.
- **Fig 5A**: connectome Witvliet et al. 2021 two adult datasets averaged, self-loops and single-synapse edges excluded, external (`with_inputs`); class-by-class correlations mean over neuron pairs in animal then mean over animals, absolute value in code (code: points 1:1600 baseline, 1:770 heat), no connection / unidirectional chemical / bidirectional chemical / electrical; Mann-Whitney. The Results/legend say "correlation coefficients" without absolute (readings: absolute per code and 5B; signed). **5B**: mean |corr| (legend says median; code "mean") of each neuron with inputs/outputs vs shuffled classes 1000×; code Mann-Whitney p<1e-21 for inputs.
- **Fig 5E-G**: top 15th percentile (code selects ~14-18%), one-proportion z-test per trisected segment vs recorded neurons; embedding from Varshney (sensorimotor layer, 2nd Laplacian eigenvector) on White et al. **5H**: variability cutoff 1.733 (top 15th pct), intra-group synapses, 100,000 shuffles in Methods (10,000 in code), percentile 99.22 (count) / 99.49 (fraction); legend: number of synapses; Methods: intra-group synapse fraction (two readings).
- **Fig 6A/S6C**: baseline NeuroPAL; classes with ≥5 detections (and ≥5 encoding detections for S6C, code); intra vs inter variability; S6C change fraction = changed/encoding detections vs variability index; text "conditional independence test"; code Pearson CorrelationTest r = 0.294, p = 0.0167, n = 66. **6B**: classes change fraction ≥0.25 with variability >1, ≥5 encoding detections, White graph, 10,000 random groups, 33.5% synapses, p 0.0021 (code); Methods don't define "frequently change encoding".
- **Fig 6F/G, S6E**: relative model error of two median fits smoothed 200 points; change neurons average. Example datasets not named in text.
- **Fig 6H**: code: ≥11 detections, change fraction ≥0.1, variability >1, co-change = 2Σab/(Σa²+Σb²), Ward clustering, k=3, silhouette vs 1000 shuffles, 99.6 percentile. **6I**: Methods 1000 shuffles; code percentiles printed .998, .866, .998 (unidirectional/bidirectional chem/electrical order not certain).
- **S6I**: behavioral change sum formula in legend (SDs across datasets); no test stated (Open: legend/“positively correlated”; Pearson or Spearman readings).
- **Heat, Fig 7B**: "32 animals" in legend vs 30 datasets in text (inconsistency); legend "**p<0.05" (usually **), Wilcoxon signed rank pre vs post; windows not stated and not in code read (open: whole pre-stim vs post-stim; reversal fraction/pumping mean; 10 min etc).
- **Fig 7D-G responses (code)**: response = (mean F in window − mean F over whole trace)/mean F; immediate window from first frame after stim to 4 s, threshold ±0.05; sustained 15-30 s, threshold ±0.1; class mean over detections in 19 heat NeuroPAL animals. D neurons plotted: AWC, AWB, AVD, ADA; E: AIY, OLL, OLQD, AIM; F: M1, MI, IL1V, I2. Persistent (state) neurons: per neuron weighted logistic decoder of time indicator, balanced accuracy at stim > max over control times 200:50:1400 at least 190 points from stim; change = (post mean − pre mean)/overall mean, 0 when it fails; |class mean| >0.075.
- **Fig 7J top**: mean F/Fmean − 1 pre (1:stim−1) vs post (stim+1:end) per detection, Wilcoxon signed rank two-sided; I2 n=33 p<1e-4 (pre higher). Bottom: mean pumping per activity bin (F/F10, bins 0.6:0.4:3.0), baseline + pre-stim vs post-stim, animals with pumping 12.5th pct = 0, bins with ≥200 points.
- **Feeding decoder (S7F)**: P ~ a + b·F/F10 trained on 21 baseline NeuroPAL (animals with 12.5th pct of P = 0), classes with training MSE gain ≥0.0075 and ≥3 detections in both sets (AIN, AQR, I2, I3, I6, IL2L, M1, M3, M4, M5, MC, MI, RIH, RIR, RMG, SIBV); test: Methods say "Wilcoxon rank-sum test on this paired data", legend S7F and code use signed rank (code one-sided left); BH across classes; code: AIN .00723, M3 2e-5, MC .00171, M4 .01172; fraction pre better: M3 .962, MC .933, M4 .900, AIN .700.
- **S7G**: amount of change vs 1,000,000 random draws, BH.
- S6A SBC change fractions ~0-0.27% (code). S6B bleaching no correlation (no test named).
- BGI: 91% positive, 48% >0.9 for SWF415 (code .888/.457 and .920/.490 and .907/.477 printed for groups).

### Candidate claims and quotes (verbatim from text; spaces around refs as in text)
Fig 1: "We obtained data from 143 ± 12 head neurons per animal"; "94.7% of the recorded neurons exhibited clear dynamics and could be classified as active"; "5.3% of the neurons were inactive across our recordings"; "neural traces were correctly sampled from individual neurons in 99.7% of the frames" (error 0.3%, SWF360); "Fluorescent signals were far more narrowly distributed for GFP compared to GCaMP7f"; "varied widely across neurons (range of half-decay: 0.9 – 31.7 sec" (has colon-space: use a quoted scalar); "EWMA performed the best" / S1E legend p 0.0005; "deletion of any parameter significantly increased model error" (S1F, p<0.0005 Wilcoxon signed rank); "found significant encoding of at least one behavioral feature in 83 ± 10 out of 143 neurons per animal"; "only 2.1% of GFP neurons significantly encoded behavior (versus 58.6% in GCaMP datasets"; "only 2.7% of neurons encoded this incorrect behavior"; "96% of neurons had a positive cross-validation score"; "91% of neurons had positive BGI values, and 48% of neurons had BGI values above 0.9"; "Decoding from the full neural traces was successful, but decoding from the residuals was close to chance"; "Decoding of specific behavior features was also most successful from neurons that CePNEM suggested encode those features" (S2H *p<0.05, **p<0.005); SBC "9 of the 10 model parameters passed the test at p=0.05".
Fig 2: "encoding of velocity was most prevalent, followed by head curvature and feeding"; "58.6% of recorded neurons encoded at least one behavior ( Fig. 2B ), with approximately one third of these conjunctively encoding multiple behaviors"; "Most neurons primarily encoded current behavior, but a sizeable subset weighed past behavior"; "The median fraction (across animals) of forward neurons with long timescales ... was 0.12, compared with only 0.03 for reversal neurons; this difference was statistically significant ( p = 0.029) under a Mann-Whitney U-Test"; "we were able to train a linear decoder to predict past velocity up to at least 20 sec prior based on current neural activity"; "we were not able to predict future velocity or head bending from current neural activity"; "A similar decoder could predict past head bending behavior, albeit less robustly"; "Most neurons (83%) exhibited rectified tunings"; "Most neurons only displayed head curvature-associated activity changes during forward or reverse movement, with more neurons in the forward-rectified group"; "Many neurons displayed analog tuning to feeding rates; others encoded feeding in conjunction with movement direction"; S2L "the distributions are similar".
Fig 3: "the neurons were diffusely distributed, with no evident clustering"; "encoding of velocity was graded along one axis, and encoding of feeding was graded along the other"; "the optimal number of clusters in this analysis is 2"; "the first three PCs explained 42% of the variance in neural activity, and 18 PCs were required to explain 75% of the variance"; "Single neurons were almost exclusively described as complex mixtures of PCs".
Fig 4: "Compared to the above datasets, a similar number of neurons encoded behavior (52.0%, compared to 58.6%)"; "though NeuroPAL animals reversed more frequently and had a slight ventral bias"; "Across recordings, we obtained data from 78 of the 80 neuron classes in the head"; "This analysis resulted in the neurons ASE, IL1, IL2, and SAAD showing left/right asymmetry"; "AVB, RIB, AIY, and RID encoded forward movement; AVA, RIM, and AIB encoded reverse movement; and SMDD and SMDV encoded dorsal and ventral head curvature, respectively"; "RIC, ADA, AVK, AIM, and AIY integrated the animal’s recent velocity over tens of seconds"; "Some neurons that encode head curvature are more active during forward (RMED/V) or reverse (SAAV) movement. Others have more robust tuning to head curvature during forward movement (SMDD/V, SMBD/V)"; "RMDD was more active during dorsal head bending during forwards motion, but preferred ventral head bending during reverse movement"; "Most neurons that encoded feeding were in the pharyngeal nervous system, but several extrapharyngeal neurons also encoded feeding, including AIN, ASI, and AVK"; "both positive (I6, M3, M4, etc) and negative (M1, MI) relationships"; "many neurons (OLL, OLQ, IL1, RIH, URB, others) had tunings to different motor programs that were variable across animals"; "While many neuron classes had invariant representations of behavior across animals (AVA, AIM, many others), others had high variability"; S5E "The ability of models trained on one set of animals to generalize to other animals inversely scaled with the neuron class’s variability index"; S4I perturbations (own behavior assays, not in brain recordings; several): "We silenced some neurons that encoded velocity (AIM, RIC, AUA, AVL, RIF) and found that this specifically altered animals’ velocity"; "we optogenetically stimulated ASG sensory neurons, which encoded reverse movement, and found that this triggered reversals"; "We ablated some neurons that jointly encoded movement direction and head curvature (SAA, SMB) and found that this altered animal’s head bending and velocity"; "Optogenetically silencing neurons that encoded feeding (M4, MC) specifically inhibited feeding behavior" (Bonferroni-corrected Mann-Whitney, *p<0.05).
Fig 5: "connected neurons – especially those connected through electrical synapses – were more highly correlated than neurons that were not synaptically connected"; "neurons were more strongly correlated (either positively or negatively) to their synaptic input and output neurons, compared to random controls"; "Velocity information was widespread, whereas head curvature and feeding were located in more restricted connectomic regions"; "behavioral information was most prominent at lower sensorimotor layers, closer to motor output"; "Neurons with long timescale information were located at middle sensorimotor layers"; "The neurons with variable encoding across animals were largely localized in one synaptic community".
Fig 6: "~31% of neurons that encoded behavior changed that encoding over the course of our continuous recordings. A similar fraction (24%) of neurons changed encoding in the NeuroPAL strain"; "These identified neurons substantially overlapped with those that variably encode behavior between animals" + S6C "Note the positive trend (p<0.05, conditional independence test)"; "were densely interconnected"; "some changed which behaviors they encoded; others showed gains or losses of encoding; and others showed subtle changes in tuning"; "We observed sharp changes (yellow lines) where many neurons simultaneously changed encoding in many datasets"; "Certain neuron classes were more likely to change encoding at the same time as one another such that they could be grouped into clusters" (**p<0.005); "The neurons that remapped their encoding at the same time were more likely to be synaptically connected, especially via gap junctions" (*p<0.05, **p<0.005); "the number of neurons that changed encoding was positively correlated with the degree of behavioral change across the hypothesized moment of the change"; S6B "extent of photobleaching is not correlated with detection of encoding changes"; S6D "No major difference was observed between these three groups".
Fig 7: "This elicited an immediate avoidance (reversal) behavior and reduction in feeding"; "Animals continued to exhibit reduced feeding and increased reversals for minutes after the stimulus"; "behavior reverted to normal within an hour and animal viability was not adversely impacted by the stimulus" (S7A p = 0.62 Mann-Whitney over 10 animals; S7B; own assays); "Several neurons displayed transient responses to the sensory stimulus, including thermosensory neurons AFD, AWC, FLP, and others"; "Other neurons displayed minutes-long responses to the stimulus" / "We also identified some neurons with persistent changes in activity that lasted for the rest of the recordings"; "35% of the neurons that encoded behavior changed encoding time-locked to the heat stimulus (compared to 24% in animals without any stimulus; p<0.05, Mann-Whitney U-Test"; "The neurons that changed encoding were stereotyped across animals, especially the neurons related to feeding"; "I2 activity persistently decreased and MI and M1 activity increased" (**p<0.005, ***p<0.0005); "four feeding neurons showed a change in encoding after the heat stimulus. These neurons, MC, M3, M4, and AIN"; "After the stimulus, activity bouts still occurred in these neurons, but this was not accompanied by feeding"; "at baseline, MI and M1 activity were highest during pauses in feeding"; S7E "the baseline animals do not have a sharp change in relative model performance at the train/test split"; S7C; S1A chemotaxis n.s.

Suggest `data: with_inputs` for connectome claims (Witvliet 2021, White 1986, Varshney embedding); GFP controls and SWF415 are the paper's own recordings (default `dataset`; Zenodo 8150515/wormwideweb hold processed data: mention in comment). Class-level encoding claims need NeuroPAL labels (part of the paper's data). A shared base claim for `depends_on`, e.g. the encoding-fraction claim and the encoding-change claim. Dorsal/ventral sign per animal: code dict θh_pos_is_ventral (needed for D/V claims; all NeuroPAL heat animals true; baseline all true except 2023-01-19-01 and 2023-01-19-15 false).

## 4. Errors and fixes
- First Bash call failed once with bwrap `.git/config.worktree.lock` missing (transient sandbox race); re-ran fine. Large outputs truncated; re-read in chunks. `grep ./.mcp.json: Permission denied` is a sandbox placeholder; ignore. Reminders about task tools are ignorable.

## 5. Problem Solving
Open details identified (for criteria and report): Fig 2E 1/3 relative-strength filter (code only); Fig 5A signed vs absolute correlation, 5B mean vs median; 5H count vs fraction and shuffle number; 6B definition of "frequently change"; S6I correlation type; 7B windows and animal number (30/32) and "**p<0.05"; S7F rank-sum vs signed-rank; S1E Wilcoxon vs Mann-Whitney; 2D velocity z-scoring and neuron selection; S4B animal set (14/21 vs 25/40); no test for past-velocity decoding horizon; how 35%/24%/31% pooled (pooled vs mean of animal fractions); criteria for class "encodes X" (sign of class forwardness/most fits vs fraction of significant fits); D/V assignment for SMB/SIA; "tens of seconds" timescale cutoff; "83 ± 10" vs 58.6% consistent.

Checks run so far: none of the claims checker (file not yet written). Nothing in the repo has been changed; only `$TMPDIR/code`, `$TMPDIR/nb`, `$TMPDIR/nb.py`, `$TMPDIR/je.ipynb` were created outside it.

## 6. All user messages
One user message (the task), verbatim key parts:
- "You are the reader for paper `atanas-2023` in the reproduction registry; its data are in DANDI:000776. ... Read docs/protocol.md, the "Reader" section, first: it is the whole method for this run. Look at claims/fouke-2025.yaml for the file format."
- "Read the text; open a PDF page only to read a figure or a table that the text garbles. If the full text, the Methods, or a supplement the results rest on is missing, stop and say what is missing: write no claims. Never write claims from the abstract. You may read the code the paper links to. Do not look at the dataset's data or its files; its title and description on the archive are enough to know which experiments it is meant to hold."
- "Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py claims/atanas-2023.yaml paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `claims/atanas-2023.yaml` is kept."
- "Provenance for the opening comment: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25, protocol as stated in docs/protocol.md."
- "Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": " (colon space)."
- "Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise."
- "Run every command in the foreground and wait for it to finish."
Constraints also in force: organization instructions (no em dashes, no "rather", don't invent data, no sending/posting), keep user/project details out of external requests, stay in the sandbox, use `$TMPDIR` for temp files, never touch sandbox placeholder files.

## 7. Pending Tasks
1. Write `claims/atanas-2023.yaml` (opening comment + claims).
2. Run the checker, fix quotes/p-values; also scan for em dashes and the word "rather" outside quotes, and count claims/quotes/statistics/criteria.
3. Final concise report.

## 8. Current Work
Had just finished reading the last code cells (fit.jl, NeuroPALData match.jl, joint encoding test, connectome precompute) and an example claims file; about to write the YAML.

## 9. Optional Next Step
Write `claims/atanas-2023.yaml` using the material in section 3, then run `python tools/claims_check.py claims/atanas-2023.yaml paper/10.1016-j.cell.2023.07.035.txt` in the foreground, per the user's: "Write the claims file as steps 1 to 4 of the Reader section say." Follow with the report.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c0ffe3d-4d8d-43f5-b677-7d750613235f.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

I'll recheck the file format and the exact passages before writing.

**Agent calls Bash**

```bash
head -150 claims/fouke-2025.yaml; echo ------; head -90 claims/arsenault-2019.yaml; echo -----; cat schemas/claims.schema.json | head -c 9000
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
[... 514 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '43,197p' docs/protocol.md
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
P=paper/10.1016-j.cell.2023.07.035.txt; grep -n -E '^#|^[A-Z][A-Za-z ,/&-]{5,90}$' $P | head -150; grep -n -iE 'p ?[<=] ?0?\.[0-9]+' $P | cut -c1-60 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '27,47p;111,158p' paper/10.1016-j.cell.2023.07.035.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '697,1008p' paper/10.1016-j.cell.2023.07.035.txt | grep -v '^$' | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '697,1008p' paper/10.1016-j.cell.2023.07.035.txt | grep -v '^$' | tail -c +29001; sed -n '60,110p;193,197p;343,346p;421,480p' paper/10.1016-j.cell.2023.07.035.txt | grep -v '^$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '363,366p;481,691p' paper/10.1016-j.cell.2023.07.035.txt | grep -v '^$' | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '363,366p;481,691p' paper/10.1016-j.cell.2023.07.035.txt | grep -v '^$' | tail -c +29501
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c0ffe3d-4d8d-43f5-b677-7d750613235f/tool-results/b4ixncu95.txt; sed -n '785,843p' paper/10.1016-j.cell.2023.07.035.txt | grep -v '^$' | awk 'length<9000' | grep -vE '^Supplemental Figure . ?, ?[A-Z].*\(A\)' | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '845,1008p' paper/10.1016-j.cell.2023.07.035.txt | grep -v '^$' | grep -E '^\(' | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '60,110p;193,197p;339,346p;417,480p' paper/10.1016-j.cell.2023.07.035.txt | grep -v '^$' | head -c 20000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '911,942p;983,1008p' paper/10.1016-j.cell.2023.07.035.txt | grep -v '^$' | awk 'length<1500' | cut -c1-1200; ls claims | head -40; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -rn "function model_nl8" --include=*.jl . | head; f=$(grep -rln "function model_nl8" --include=*.jl . | head -1); grep -n -A25 "function model_nl8" $f; cd $TMPDIR/nb; grep -nE "yellow|calinski|Calinski" *.txt | cut -c1-200 | head; grep -nE "SignedRank|MannWhitney|OneProp|CorrelationTest|corspearman" *.txt | cut -c1-230 | head -60
```

```
./CePNEM.jl/src/model.jl:45:function model_nl8(max_t::Int, c_vT::T, c_v::T, c_θh::T, c_P::T, c::Union{Float64,T}, y0::T, s0::T, b::T, v::Vector{Float64}, θh::Vector{Float64}, P::Vector{Float64}) where T
./AtanasKim-Cell2023/src/CePNEM/CePNEM.jl/src/model.jl:45:function model_nl8(max_t::Int, c_vT::T, c_v::T, c_θh::T, c_P::T, c::Union{Float64,T}, y0::T, s0::T, b::T, v::Vector{Float64}, θh::Vector{Float64}, P::Vector{Float64}) where T
45:function model_nl8(max_t::Int, c_vT::T, c_v::T, c_θh::T, c_P::T, c::Union{Float64,T}, y0::T, s0::T, b::T, v::Vector{Float64}, θh::Vector{Float64}, P::Vector{Float64}) where T
46-    std_v = v ./ v_STD
47-    std_θh = θh ./ θh_STD
48-    std_P = P ./ P_STD
49-    
50-    activity = zeros(T, max_t)
51-    s = compute_s(s0)
52-    activity_prev = y0
53-
54-    for t=1:max_t
55-        activity[t] = ((c_vT+1)/sqrt(c_vT^2+1) - 2*c_vT/sqrt(c_vT^2+1) * (std_v[t] < 0)) * 
56-                (c_v * std_v[t] + c_θh * std_θh[t] + c_P * std_P[t] + c) / (s+1) + (activity_prev - b) * s / (s+1) + b
57-        activity_prev = activity[t]
58-    end
59-    return activity
60-end
61-
62-@gen (grad, static) function kernel_nl8((grad)(z::Float64), (grad)(σ::Float64))
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '349,362p;217,228p;185,192p;1043,1050p' paper/10.1016-j.cell.2023.07.035.txt | grep -v '^$' | cut -c1-2500; sed -n '1,200p' tools/claims_check.py | grep -n "def \|inferred" | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/AtanasKim-Cell2023; grep -rnoE "manual_hypothesized_state_changes.{0,400}" --include=*.jl --include=*.ipynb . | cut -c1-600 | head; cd $TMPDIR/nb; sed -n '1120,1165p' AtanasKim-Cell2023_notebook_CePNEM-plots.ipynb.txt | cut -c1-200; sed -n '300,335p' AtanasKim-Cell2023_notebook_EWMA_alternative_comparison.ipynb.txt | cut -c1-160
```

```
./notebook/CePNEM-auxiliary.ipynb:279:manual_hypothesized_state_changes = Dict()\n",
./notebook/CePNEM-auxiliary.ipynb:280:manual_hypothesized_state_changes[\"2022-04-05-01\"] = 9.25\n",
./notebook/CePNEM-auxiliary.ipynb:281:manual_hypothesized_state_changes[\"2022-08-02-01\"] = 3.89;\n",
./notebook/CePNEM-auxiliary.ipynb:282:manual_hypothesized_state_changes[\"2022-06-14-07\"] = 11;\n",
./notebook/CePNEM-auxiliary.ipynb:283:manual_hypothesized_state_changes[\"2022-06-14-13\"] = 8.3;\n",
./notebook/CePNEM-auxiliary.ipynb:284:manual_hypothesized_state_changes[\"2022-06-28-01\"] = 8.0;\n",
./notebook/CePNEM-auxiliary.ipynb:285:manual_hypothesized_state_changes[\"2022-06-28-07\"] = 5.3;\n",
./notebook/CePNEM-auxiliary.ipynb:286:manual_hypothesized_state_changes[\"2022-07-15-12\"] = 7.2;\n",
./notebook/CePNEM-auxiliary.ipynb:287:manual_hypothesized_state_changes[\"2022-07-20-01\"] = 5.2;\n"
./notebook/CePNEM-auxiliary.ipynb:11281:manual_hypothesized_state_changes)\n",
            end
            if length(tau_vals) > 1
                println("Neuron $neuron overall τ mean: $(mean(tau_vals)), std: $(std(tau_vals))")
            end
        end
    end

    plt_rng=1:fit_results[dataset]["ranges"][end][end]

    timestep = fit_results[dataset]["avg_timestep"] / 60
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_CePNEM-auxiliary.ipynb.txt; grep -nE "^## |^### \[.*markdown|^# " $F | head -120; grep -n "S6I\|behavior.*change\|Spearman\|cor(" $F AtanasKim-Cell2023_notebook_CePNEM-plots.ipynb.txt | cut -c1-200 | head -40
```

```
2:### [0] markdown
3:# *CePNEM Auxiliary Notebook v1.0.0*
9:### [1] markdown
10:## Initialization
19:### [3] markdown
102:### [11] markdown
128:### [14] markdown
131:### [15] markdown
149:### [17] markdown
181:### [19] markdown
182:## Encoding change statistics between SBC and baseline (Figure S6A), photobleaching control (Figure S6B), and behavior variance comparison (Figure S6L)
184:### [20] markdown
363:### [23] markdown
364:## Baseline PCA analysis (Figure 2E and S13)
441:#     PyPlot.plot(trace_pca)
521:### [26] markdown
522:## Decoding analysis (Figure S2E)
524:### [27] markdown
977:### [49] markdown
1008:### [51] markdown
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_CePNEM-auxiliary.ipynb.txt; sed -n '181,362p' $F | cut -c1-230 | grep -vE 'savefig|tight_layout|^$'| head -c 12000
```

```
### [19] markdown
## Encoding change statistics between SBC and baseline (Figure S6A), photobleaching control (Figure S6B), and behavior variance comparison (Figure S6L)
### [20] markdown
To add a new dataset, copy the value from that dataset's `ANTSUN` notebook.
### [21] code
bleach_str = Dict(
"2022-05-17-01"=> 0.9152490365285075,
"2023-01-17-07"=> 1.051272645243887,
"2022-04-05-01"=> 1.0602189210903121,
"2023-01-16-22"=> 1.0668966763780512,
"2022-07-20-01"=> 1.067419942920339,
"2022-01-09-01"=> 1.0677282993646264,
"2022-06-28-07"=> 1.117074159479684,
"2023-01-23-08"=> 1.1266547471462554,
"2023-01-05-18"=> 1.1324972327573808,
"2023-01-19-15"=> 1.1399555803308576,
"2023-01-17-14"=> 1.1407108067723735,
"2022-07-15-12"=> 1.144345413793659,
"2021-08-04-06"=> 1.1572951076360882,
"2023-01-17-01"=> 1.161108465523721,
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_CePNEM-auxiliary.ipynb.txt; sed -n '1525,1660p;2232,2322p;3477,3540p;3612,3660p' $F | cut -c1-200 | grep -vE 'savefig|tight_layout|^$'| head -c 17000
```

```
## Encoding change correlation analysis (Figure S6)
### [63] code
k_order, ec_together, clusts, clusts_k, clust_scores, k_scores, shuffled_matches_ec = let
    min_detections = 11
    min_ec = 0
    min_ec_frac = 0.1
    key_ec = "matches_ec_nomse"
    neurons_check = [x for x in keys(analysis_dict[key_ec]) if length(analysis_dict[key_ec][x]) >= min_ec && length(analysis_dict["matches"][x]) >= min_detections && 
            length(unique([y[1] for y in analysis_dict[key_ec][x]])) / length(analysis_dict["matches"][x]) >= min_ec_frac && analysis_dict["variability"][x] > 1]
    k_max = length(neurons_check)
    n_ec_neuropal = length(neurons_check)
    ec_together = zeros(n_ec_neuropal, n_ec_neuropal)
    k_order = enumerate(neurons_check)
    # Randomly shuffle encoding change datasets
    n_random_sample = 1000
    shuffled_matches_ec = [Dict() for i=1:n_random_sample+1]
    for i=1:n_random_sample+1
        for neuron in neurons_check
            datasets_detected = deepcopy(analysis_dict["matches"][neuron])
            encoding_changes = analysis_dict[key_ec][neuron]
[... 254 more lines not kept]
```

**Agent**

The neighbouring cells settle the remaining details, so I'm writing the file now.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/gen; cat > $TMPDIR/gen/head.txt <<'E'
# Claims for Atanas, Kim et al. (2023), Cell 186(19), "Brain-wide representations of behavior
# spanning multiple timescales and states in C. elegans", doi:10.1016/j.cell.2023.07.035, with
# data in DANDI:000776.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as deposited in PubMed Central (PMC10836760, JATS XML
# flattened to text), in paper/10.1016-j.cell.2023.07.035.txt: main text, STAR Methods, main
# figure legends, and the legends of Supplemental Figures 1 to 7 and Movie S1. There was no PDF, so
# no figure image was read: values and asterisks shown only in a figure are not recorded, and
# where a legend gives only a key of asterisks the key's weakest level is recorded. Table S1
# (encoding of every neuron class) is cited by the paper and is not in the text. Equation 1 and
# the table of priors are lost in the text; both were read from the code.
#
# Code read: https://github.com/flavell-lab/AtanasKim-Cell2023 at commit
# f08dbd2eb85fbb97b759aa900f2bfdb05e9f14d3 (notebooks and bundled Julia packages; deposited as
# doi:10.5281/zenodo.8151918), with https://github.com/flavell-lab/CePNEM.jl at e98e8a6df20eca6035aa1710504c9e5427adbda7
# and https://github.com/flavell-lab/CePNEMAnalysis.jl at 69c54cdfbfb5c44793c2038e8b9288f4bb5fb8cc. It holds the model and its
# inference, the encoding and encoding-change tests, decoding, PCA, UMAP, connectome and heat
# analyses. The notebooks keep printed outputs, and the reader read them; no criterion takes a
# target from them, and where one is mentioned it is said to be the code's. The dataset's files
# and data were not looked at, only its title and description on the archive.
#
# The archive describes DANDI:000776 as 38 worms from this paper, each with NIR images, GCaMP
# images, NeuroPAL images, ROI locations and identities, labeled activity traces and behavior.
# That points to the NeuroPAL strain below. Which recordings it holds is the author's to find.
# The paper's processed recordings are also at doi:10.5281/zenodo.8150515 and www.wormwideweb.org.
#
# Data the paper used, as it reports them (recording names are from the code). One-day-old adult
# hermaphrodites, freely moving on sparse food, about 1.7 volumes per second, 1600 time points
# in 16 minutes. Some recordings have a gap after time point 800.
# - SWF415 (pan-neuronal NLS-GCaMP7f and NLS-mNeptune2.5), baseline, 14 animals: 2021-05-26-07,
#   2021-06-11-01, 2021-08-04-06, 2021-08-17-01, 2021-08-18-01, 2021-09-22-05, 2021-10-26-01,
#   2021-11-12-01, 2021-11-12-05, 2022-01-09-01, 2022-01-17-01, 2022-04-05-01, 2022-04-12-04,
#   2022-04-14-04 (the last four without a gap). Another 11 animals had the heat stimulus.
# - SWF702 (the same GCaMP with NeuroPAL), 40 animals. Baseline, 21: 2022-06-14-01, -07, -13,
#   2022-06-28-01, -07, 2022-07-15-06, -12, 2022-07-20-01, 2022-07-26-01, 2022-08-02-01,
#   2023-01-09-28, 2023-01-17-01, 2023-01-19-01, -08, -15, -22, 2023-01-23-01, -08, -15, -21,
#   2023-03-07-01. Heat, 19: 2022-12-21-06, 2023-01-05-01, -18, 2023-01-06-01, -08, -15,
#   2023-01-09-08, -15, -22, 2023-01-10-07, -14, 2023-01-13-07, 2023-01-16-01, -08, -15, -22,
#   2023-01-17-07, -14, 2023-01-18-01.
# - GFP controls: SWF467 (pan-neuronal GFP, 3 animals) and SWF360 (eat-4::NLS-GFP).
# - Heat stimulus: 1436 nm laser, 10 degrees C above ambient at the head for 1 s, once, about
#   halfway through the recording.
# - Variables: velocity v, head curvature (dorsal positive after a flip by the side the animal
#   lies on), pumping rate P, angular velocity, body curvature; the ratiometric trace F (GCaMP
#   over the red marker, divided by one bleaching curve per animal) and its z-score.
# - Separate assays on other animals: chemotaxis (Fig. S1A), silencing, ablation and stimulation
#   of single classes (Fig. S4I), and exploration and survival after heat (Fig. S7A, B).
#
# Shared methods, cited in the criteria by name.
# - CePNEM fit (Methods, CePNEM; Fitting procedure; code CePNEM.jl, model nl10d): each neuron's
#   z-scored trace is modeled as an exponentially weighted average of recent behavior plus a
#   Gaussian process residual, n[t] = ((c_vT+1)/sqrt(c_vT^2+1) - 2 c_vT/sqrt(c_vT^2+1) [v<0])
#   (c_v v + c_h h + c_P P)/(s+1) + (n[t-1]-b) s/(s+1) + b. The code divides v, h and P by fixed
#   SDs (0.0603, 0.494, 1.277). Priors from the code: c_vT, c_v, c_h, c_P, n[0], b normal (0, 1);
#   s = 10 exp(N(0,1)); residual length 20 exp(N(0,1)), SD 0.5 exp(N(0,1)); white noise
#   0.125 exp(0.5 N(0,1)). The posterior has 10,001 samples. Baseline animals are fitted twice,
#   on time points 1 to 800 and 801 to 1600; heat animals before the stimulus and from 10 points
#   after it. Half-decay is ln(0.5)/ln(s/(s+1)) time steps.
# - Encoding test (Methods, Deconvolved activity matrix; Statistical encoding tests): a sample
#   counts for a feature when its deconvolved value is at least max(0.125/signal, 0.25 sD/sM),
#   signal being std(F)/mean(F); p is the fraction of samples that fail; Bonferroni within
#   opposed pairs, Benjamini-Hochberg over features and then over neurons, FDR 0.05. For whole
#   recordings a further Benjamini-Hochberg step covers the two fits (Methods, Time ranges).
# - Change test (Methods, Statistical tests to examine dynamic changes in neural encoding): the
#   same test on differences between all pairs of samples of two fits, with the second threshold
#   0 and feeding left out, for neurons encoding in at least one fit; or a change in s, for
#   neurons encoding in both. The behavior values at which both fits are evaluated are not
#   stated; the code uses the overlap of the two ranges.
# - Class labels (Methods, Annotation of neural identities; Handling of left/right bilateral
#   pairs): left and right pooled except ASE, SAAD, IL1 and IL2. The code keeps labels with
#   confidence of at least 2.5 and an ROI match of at least 2, and uses, for class encodings,
#   both fits of baseline animals and the pre-stimulus fit of heat animals.
# - Class rule: the text names classes that encode a feature without a cutoff. Fig. 4A shows two
#   measures, the class mean slope (Forwardness, Dorsalness, Feedingness, from the hierarchical
#   model) and the fraction of fits significant for each tuning. The readings are (a) the class
#   mean slope has the named sign; (b) more fits are significant for the named tuning than for
#   its opposite. Both are run and shown for each class.
#
# Inconsistencies in the text, left as found: heat recordings number 30 in the Results (11
# SWF415, 19 NeuroPAL) and 32 in the legend of Fig. 7B; that legend prints two asterisks for
# p<0.05, elsewhere the mark for p<0.005; the test of the feeding decoder is a Wilcoxon rank-sum
# test "on this paired data" in the Methods and a signed rank test in the legend of Fig. S7F;
# Fig. 5H counts synapses in its legend and uses their fraction in the Methods; simulation-based
# calibration used 1997 neurons in the legend of Fig. S2A and 4,000 traces in the Methods; the
# Methods cite the trace clustering as Fig. S4A, and it is Fig. S3E.
#
# Not made into claims: single examples (Fig. 1E, H to M, 2F to H, 6D and E, 7C and H, S2B, S5D,
# S6H), circuit drawings (Fig. 4B to D beyond the tunings named in the text), and the comparison
# of SNR with other groups' recordings, for which no numbers are given.
E
cat > $TMPDIR/gen/a.py <<'E'
C=[]
def c(id,st,src,q=None,crit=None,exp=None,stats=None,dep=None,data=None,inf=None):
    f=lambda s:' '.join(s.split())
    d={'id':id,'statement':f(st),'source':f(src)}
    if q:d['quote']=f(q)
    if inf:d['inferred']=f(inf)
    if stats:d['statistics']=stats
    if exp:d['expected']=[dict(zip(('quantity','value','tolerance','unit'),e)) for e in exp]
    if crit:d['criterion']=f(crit)
    if data:d['data']=data
    if dep:d['depends_on']=dep
    C.append(d)
def T(test,p,rel=None,**k):
    d={}
    if 'about' in k:d['about']=k.pop('about')
    d['test']=test
    if 'statistic' in k:d['statistic']=k.pop('statistic')
    d['p']=p
    if rel:d['p_relation']=rel
    d.update(k);return d
ENC='fig2b-encoding-fraction';CHG='fig6-encoding-change-swf415';VAR='fig4a-variability-index';ATL='fig4a-velocity-classes';HEAT='fig7-heat-encoding-change'
R1='Results, Technologies to record brain-wide activity and behavior'
R2='Results, A probabilistic neural encoding model reveals how C. elegans neurons encode behavior'
R3='Results, Diverse representations of behavior across the C. elegans brain'
R4='Results, An atlas of how the defined neuron classes in the C. elegans connectome encode behavior'
R5='Results, Different encoding features are localized to distinct regions of the connectome'
R6='Results, The encoding of behavior is dynamic in many neurons'
R7='Results, The encoding of behavior is influenced by the behavioral state of the animal'

c('figs1a-chemotaxis-normal','The pan-neuronal GCaMP7f strain does not differ from wild type (N2) in salt chemotaxis, either naive or after conditioning.',R1+', paragraph 1; Figure S1A',
 'Transgenic animals’ behavior was normal, based on assays for chemotaxis and learning',
 """A claim of absence, judged on the paper's test (legend of Fig. S1A), a Mann-Whitney U test of chemotaxis
 indices per plate between N2 and the GCaMP7f strain, for naive (12 to 13 plates per group) and conditioned
 animals (4 to 6). The legend says only "n.s."; the threshold is taken as 0.05, the level of its other keys.
 Reproduced when neither test is significant. The group means are reported either way.""")
c('figs1b-tracking-error','Neurons are followed correctly over time; the estimated error rate is 0.3% of frames, so 99.7% are correct.',R1+', paragraph 2; Figure S1B; Methods, Controls to test whether neurons are correctly linked over time',
 'neural traces were correctly sampled from individual neurons in 99.7% of the frames',
 """From the Methods, on the SWF360 (eat-4::NLS-GFP) recording. A neuron is GFP-positive when median(F) > 1.5; a
 time point is a mismatch when F differs from the neuron's median by more than 1.5 and exactly one of the two
 exceeds 1.5; the error rate is mismatches / (time points x 2 x f x (1 - f)), f being the GFP-positive fraction
 (0.27 in the paper). The tolerance is the rounding of the printed value.""",
 [('mis-registration rate',0.3,0.05,'%')])
c('fig1f-gfp-narrower','Fluorescence varies far less in pan-neuronal GFP animals than in GCaMP7f animals.',R1+', paragraph 2; Figure 1F',
 'Fluorescent signals were far more narrowly distributed for GFP compared to GCaMP7f',
 """Fig. 1F compares "signal variation in all neurons"; the measure is std(F)/mean(F) per neuron (Methods, GFP
 Control). The paper gives no test and no size for "far more narrowly". Reproduced when the median signal of GFP
 neurons (SWF467) is below that of GCaMP neurons (SWF415) and more than half of the GCaMP neurons exceed the 99th percentile
 of GFP neurons, the paper's own bound for activity. Both distributions are shown.""")
c('fig1-neurons-per-animal','About 143 head neurons were recorded per SWF415 baseline animal.',R2+', paragraph 1',
 'We obtained data from 143 ± 12 head neurons per animal',
 """The number of extracted traces per animal, averaged over the 14 SWF415 baseline animals. The tolerance is the
 paper's stated spread, which the text does not name (SD or SEM). The mean for the NeuroPAL animals is a variant.""",
 [('mean number of neurons per animal',143,12,'neurons')])
c('fig1-active-neurons','Nearly all recorded neurons were active; 94.7% had clear dynamics and 5.3% did not.',R2+', paragraph 1; Methods, GFP Control',
 '94.7% of the recorded neurons exhibited clear dynamics and could be classified as active',
 """From the Methods, a neuron is inactive when std(F)/mean(F) is below the 99th percentile of the GFP neurons'
 values, with F corrected by a bleaching model fitted to each neuron. The threshold needs the SWF467 recordings.
 Pooled over neurons of the 14 SWF415 animals. The percentage active alone could hardly fail at 10%, so the
 inactive percentage decides.""",
 [('inactive neurons',5.3,0.53,'%'),('active neurons',94.7,9.47,'%')])
c('fig1h-timescale-range','Neurons weigh past behavior over a wide range of timescales, with half-decays from 0.9 to 31.7 s.',R2+', paragraph 2; Figure 1H',
 'varied widely across neurons (range of half-decay: 0.9 – 31.7 sec',
 """Half-decay from the median s of the CePNEM fit. The text does not say which neurons or which limits the range
 covers. The readings are (a) the smallest and largest median half-decay among velocity-encoding neurons of the 14
 SWF415 animals; (b) the same over all encoding neurons; (c) the three example neurons of Fig. 1H, whose half-decays the inset
 gives. Reproduced when both ends match under one reading. Partially reproduced when no reading matches both ends and
 the range still spans from about 1 s to more than 20 s (the paper's bound for long timescales).""",
 [('shortest half-decay',0.9,0.09,'s'),('longest half-decay',31.7,3.17,'s')],dep=[ENC])
c('figs1e-ewma-best','An exponentially weighted average of recent velocity matches neural activity better than a time shift, a Gaussian kernel or a low-pass filter.','Figure S1E; Methods, Comparing exponentially-weighted moving average (EWMA) to other filtering methods',
 'EWMA performed the best',
 """From the Methods, for every recorded neuron the filter parameter of each of the four methods is fitted by
 gradient descent on the MSE between the trace and the filtered velocity (the shift maximizes the absolute
 correlation), and the MSE is averaged over neurons. Reproduced when the EWMA has the lowest mean error and the
 legend's Wilcoxon signed rank test, paired by neuron, gives p < 0.0005 against each alternative. The notebook runs a
 Mann-Whitney U test, which is shown as a variant.""",
 stats=[T('Wilcoxon signed rank test',0.0005,'<',about='EWMA against each other filter',n='all recorded neurons')])
c('figs1f-model-degradation','Removing any component of the model (velocity, head curvature, feeding, the velocity nonlinearity, the EWMA, or all nonlinearities) significantly increases its error.',R2+', paragraph 5; Figure S1F',
 'deletion of any parameter significantly increased model error',
 """From the Methods (MSE model fits; Model degradation analysis), least-squares fits without the residual term,
 n(0) = 0, the first 50 points after each recording start ignored, L2 regularization, five equal segments for
 cross-validation. Of the 14 SWF415 animals 5 are left out for low pumping variance, 3 set the regularization and 6
 are scored, each reduced model on the neurons that encode the removed feature. The animals chosen are not named in the
 text. Reproduced when the mean test error rises for every removed component with p < 0.0005 (Wilcoxon signed rank,
 full against reduced model, over neurons).""",
 stats=[T('Wilcoxon signed rank test',0.0005,'<',about='full model against each reduced model')],dep=[ENC])
c('figs2a-calibration','The inference is calibrated for 9 of the 10 model parameters; the timescale s has a small bias, affecting at most 3.5% of encoding neurons.','Methods, Simulation-based calibration; Figure S2A',
 'found that 9 of the 10 model parameters passed the test at p=0.05',
 """A simulation that uses recorded behavior only. From the Methods, 500 traces are drawn from the model's prior for each
 of eight 800-point behavior segments (two each from two SWF415 and two SWF702 animals), each is fitted, and the rank of the true
 parameter in the posterior (128 bins) is tested against uniform with a chi-squared test at p = 0.05. The legend of
 Fig. S2A gives 1997 neurons in place of 4,000 traces. Reproduced when only s fails, and the largest deviation of its rank
 distribution from uniform is 3.5% within tolerance.""",
 [('parameters passing',9,0.9,'parameters'),('largest CDF deviation for s',3.5,0.35,'%')])
c('fig1-encoding-count','About 83 of 143 neurons per animal encode at least one of velocity, head curvature and feeding.',R2+', paragraph 7',
 'found significant encoding of at least one behavioral feature in 83 ± 10 out of 143 neurons per animal',
 """The number of neurons per SWF415 baseline animal that pass the encoding test for any behavior in either half,
 averaged over the 14 animals. The tolerance is the paper's stated spread. The NeuroPAL count is a variant.""",
 [('encoding neurons per animal',83,10,'neurons')],dep=[ENC])
c('figs2d-gfp-control','Almost no neurons of GFP control animals pass the encoding test (2.1%).',R2+', paragraph 7; Figure S2D; Methods, GFP Control',
 'only 2.1% of GFP neurons significantly encoded behavior (versus 58.6% in GCaMP datasets',
 """The encoding test applied to CePNEM fits of the three SWF467 animals, as a percentage of all their neurons. The
 paper chose the 0.125 threshold on these animals (Methods, Statistical encoding tests), so this is a check on the
 test and not an independent result.""",
 [('GFP neurons encoding behavior',2.1,0.21,'%')])
c('figs2d-wrong-behavior',"Few neurons encode another animal's behavior (2.7%), so the model does not overfit.",R2+', paragraph 7; Figure S2D; Methods, Scrambled Control',
 'only 2.7% of neurons encoded this incorrect behavior',
 """From the Methods, 11 SWF415 animals are refitted with the behavior of another animal, paired so that the largest
 absolute cross-correlation (raised to the fourth power) is smallest, and the encoding test is applied. The 11 animals and
 the pairs are not named in the text. The 0.25 threshold was chosen on this control. The same procedure on the
 NeuroPAL animals is a variant.""",
 [("neurons encoding another animal's behavior",2.7,0.27,'%')])
c('figs2e-cross-validation','96% of encoding neurons have a positive cross-validation score.','Figure S2E; Methods, Cross-validation (cv) score',
 '96% of neurons had a positive cross-validation score',
 """From the Methods, cv is the mean over five splits of 1 - MSE(median fit)/MSE(training mean), each split trained on 8
 continuous minutes and tested on a separate 20% of the recording next to it. Only neurons encoding in both
 8-minute fits are scored, and splits with feeding in the test part alone are dropped. The legend limits the figure to
 continuous SWF415 recordings (four in the code). The code trains on points 1-800, 201-1000, 401-1200, 600-1400 and 801-1600.""",
 [('neurons with cv > 0',96,9.6,'%')],dep=[ENC])
c('bgi-generalization','CePNEM fits generalize to the other half of the recording; 91% of neurons have a positive Bayesian Generalization Index and 48% have one above 0.9.','Methods, Bayesian Generalization Index (BGI)',
 '91% of neurons had positive BGI values, and 48% of neurons had BGI values above 0.9',
 """From the Methods, the model fitted on one half scores the other half with 500 posterior samples, against 500 control
 parameter sets drawn one parameter at a time from all neurons' posteriors; BGI = 2 P(train > control) - 1. All neurons of
 the 14 SWF415 animals. Whether the two halves count separately is not stated; both ways are readings.""",
 [('BGI > 0',91,9.1,'%'),('BGI > 0.9',48,4.8,'%')])
c('figs2f-nonencoding-active','Neurons that encode none of the behaviors are still active, for the most part more variable than GFP neurons.','Figure S2F',
 'non-encoding neurons still exhibited robust dynamics, for the most part exceeding the negative control GFP neurons',
 """Signal is std(F)/mean(F) (legend). "For the most part" is judged as more than half of the non-encoding SWF415
 neurons above a bound from the GFP neurons, either their 99th percentile (Methods, GFP Control) or their 95th (code for this
 figure). Reproduced when both bounds give more than half.""",dep=[ENC])
c('figs2g-residual-decoding',"Behavior can be decoded from the full neural traces but hardly from the residuals of the CePNEM fits.",R2+', paragraph 8; Figure S2G',
 'Decoding from the full neural traces was successful, but decoding from the residuals was close to chance',
 """From the Methods, linear L1 decoders of the current velocity, head curvature, feeding, angular velocity and body
 curvature from z-scored traces or z-scored residuals (trace minus median fit), five 80/20 splits, accuracy 1 - MSE on
 z-scored behavior (chance is 0). Three animals with feeding SD of at least 0.5 set the penalty and the other
 eleven are scored; the three are not named. No bound for "close to chance" is given. Reproduced when for every
 behavior the mean accuracy from traces is above 0 and the accuracy from residuals is nearer to 0 than to the accuracy
 from traces. Partially reproduced when this holds for most behaviors.""")
c('figs2h-decoding-from-encoders','Each behavioral feature is decoded better from the neurons that CePNEM says encode it than from equal numbers of neurons that do not.',R2+', paragraph 8; Figure S2H',
 'Decoding of specific behavior features was also most successful from neurons that CePNEM suggested encode those features',
 """From the legend, L1 linear decoders trained on the neurons encoding the feature, against random subsets of equal
 size from neurons that do not; p is the rank of the real accuracy among the subsets. The decoder settings are those of
 figs2g-residual-decoding. The number of subsets is not in the text. Reproduced when the encoding neurons rank above the
 subsets at p < 0.05 for every feature tested; partially when for most.""",
 stats=[T('empirical, rank among random subsets',0.05,'<',about="weakest level in the legend's key; the asterisks per feature are only in the figure")],dep=[ENC])

c('fig2a-velocity-most-prevalent','Velocity is encoded by more neurons than head curvature, and head curvature by more than feeding.',R3+', paragraph 1; Figure 2A',
 'encoding of velocity was most prevalent, followed by head curvature and feeding',
 """From the Methods (Time ranges), the fraction of neurons per animal passing the encoding test for each behavior, with a
 correction over the two halves. Halves whose 25th to 75th percentile range of pumping is at most 0.5 are left out for
 feeding, and animals with no usable half are left out. Reproduced when the means over animals fall in the
 order velocity, head curvature, feeding.""",dep=[ENC])
c(ENC,'58.6% of recorded neurons encode at least one behavior.',R3+', paragraph 1; Figure 2B',
 '58.6% of recorded neurons encoded at least one behavior',
 """The percentage of neurons of the 14 SWF415 animals passing the encoding test for any behavior, corrected over the
 three behaviors and the two halves (Methods, Time ranges). The readings are (a) pooled over all neurons, as the code
 does; (b) the mean of the animals' fractions, as in Fig. 2B.""",
 [('neurons encoding at least one behavior',58.6,5.86,'%')])
c('fig2b-conjunctive','About one third of the encoding neurons encode more than one behavior.',R3+', paragraph 1; Figure 2B',
 'with approximately one third of these conjunctively encoding multiple behaviors',
 """Among encoding neurons, the percentage encoding two or three of velocity, head curvature and feeding, for the analysis
 of Fig. 2B (corrections as in fig2b-encoding-fraction). The value is "one third" as printed in words.""",
 [('encoding neurons with two or more behaviors',33.3,3.3,'%')],dep=[ENC])
c('fig2c-current-behavior','Most neurons encode mainly current behavior, and a sizeable minority weigh past behavior.',R3+', paragraph 1; Figure 2C',
 'Most neurons primarily encoded current behavior, but a sizeable subset weighed past behavior',
 """From the legend and Methods, the cumulative distribution of the median half-decay over encoding neurons, both halves
 entered separately, averaged over animals. No bound separates current from past behavior here. The one the paper uses
 elsewhere is 20 s (Fig. 3B-E, S2I); GCaMP7f's own decay is under 1 s and the decoding window is 10 s. Reproduced when more than half of
 the neurons fall below 10 s and some lie above 20 s; the fractions at 1, 10 and 20 s are reported. The choice of 10 s is
 an open detail, since "sizeable" has no number.""",dep=[ENC])
c('figs2i-forward-long-timescales','Long timescales (half-decay over 20 s) are more common among forward than reversal neurons (median fraction 0.12 against 0.03).',R3+', paragraph 1; Figure S2I',
 'The median fraction (across animals) of forward neurons with long timescales ... was 0.12, compared with only 0.03 for reversal neurons; this difference was statistically significant ( p = 0.029) under a Mann-Whitney U-Test',
 """For each animal the fraction of forward-encoding and of reversal-encoding neurons (encoding test) with a median
 half-decay above 20 s, both halves entered separately (Methods, Time ranges), then a two-sided Mann-Whitney U test of 14
 against 14 values. The tolerance on 0.03 is its rounding. Reproduced when both medians match and p < 0.05 with
 forward higher; partially when only the test holds.""",
 [('median fraction, forward neurons',0.12,0.012),('median fraction, reversal neurons',0.03,0.005)],
 [T('Mann-Whitney U test',0.029,n='14 animals')],[ENC])
c('fig2d-past-velocity','A linear decoder recovers past velocity from current neural activity up to at least 20 s back, beyond what current velocity predicts.',R3+', paragraph 1; Figure 2D',
 'we were able to train a linear decoder to predict past velocity up to at least 20 sec prior based on current neural activity',
 """From the Methods, elastic-net decoders of velocity averaged over a 16-point window centered on each lag, from z-scored
 traces of velocity-encoding neurons, five segments with 100-point gaps, for each of 14 SWF415 animals. Performance is the
 mean root MSE of 50 decoders of circularly shifted velocity (shift 125 to 600 points, correlation with the true velocity at most
 0.2) minus the decoder's root MSE. The control decodes from current velocity. The text gives no test or bound for "able to". The
 readings are (a) mean performance minus one SD across animals (the shading) above zero; (b) mean performance above
 zero and above the current-velocity control. Reproduced when both hold at every lag from 0 to -20 s. Open in the text and set by the
 code are the elastic-net mixing (0.5), the penalty (lowest AIC) and the use of neurons encoding velocity in both halves. The
 Methods z-score velocity over the recording; the code does not, a variant.""",dep=[ENC])
c('fig2d-no-future','Future velocity and head bending cannot be predicted from current neural activity.',R3+', paragraph 1; Figure 2D; Figure S2K',
 'we were not able to predict future velocity or head bending from current neural activity',
 """A claim of absence without a stated test. The decoders and controls are those of fig2d-past-velocity, at positive lags.
 The average window reaches 8 points past its center, so lags below about 5 s overlap the present. The readings
 of "not able" are (a) mean performance within one SD across animals of zero; (b) performance no better than decoding from
 current velocity (or head curvature). Both are shown for lags beyond 5 s. Performance per lag is
 reported either way.""",dep=[ENC])
c('figs2k-past-head-curvature','Past head bending can also be decoded from current activity, less well than past velocity.',R3+', paragraph 1; Figure S2K',
 'A similar decoder could predict past head bending behavior, albeit less robustly',
 """The method of fig2d-past-velocity with head curvature and the neurons encoding it (Methods, Decoding past and future behavior).
 Reproduced when mean performance for some past lag beyond the averaging window is above zero under the readings of that
 claim, and is lower than that for velocity at the same lags. The past lag meant is not stated.""",dep=[ENC])
c('fig2e-velocity-rectified','Most velocity-tuned neurons (83%) are rectified, with different slopes in forward and reverse movement.',R3+', paragraph 2; Figure 2E',
 'Most neurons (83%) exhibited rectified tunings, in which the encoding of forward and reverse speed differed',
 """From the Methods (Neuron Subcategorization), each half of each SWF415 recording is sorted into eight bins, with
 opposite signs first, then rectified, then analog, and neurons in none are left out; the percentage is the four rectified
 bins over all eight. The Methods name no further selection. The code counts only neurons whose relative encoding
 strength for velocity is at least 1/3. The readings are with and without that filter, and pooled or averaged over animals.""",
 [('rectified neurons',83,8.3,'%')],dep=[ENC])
c('fig2e-analog-slow-minority','Smaller groups of neurons encode analog velocity or slow locomotion.',R3+', paragraph 2; Figure 2E',
 'A smaller set of neurons represented analog velocity and others encoded slow locomotion',
 """In the sorting of fig2e-velocity-rectified, reproduced when the analog bins (+,+) and (-,-) and the slow bin (+ slope in
 reverse, - slope forward) are each occupied and each group is smaller than the rectified group, under both readings of the filter.""",dep=['fig2e-velocity-rectified'])
c('fig2e-head-curvature-direction','Most head-curvature neurons are tuned only during forward or only during reverse movement, more of them during forward.',R3+', paragraph 3; Figure 2E',
 'Most neurons only displayed head curvature-associated activity changes during forward or reverse movement, with more neurons in the forward-rectified group',
 """The sorting of fig2e-velocity-rectified for head curvature (Methods, Neuron Subcategorization), with and without the
 code's 1/3 filter on encoding strength. Reproduced when the bins with tuning in one direction only hold more than half of the sorted
 neurons and those with forward tuning outnumber those with reverse tuning.""",dep=[ENC])
c('fig2e-feeding-tunings','Feeding is encoded both with analog tuning and in conjunction with movement direction, with positive and negative signs.',R3+', paragraph 4; Figure 2E',
 'Many neurons displayed analog tuning to feeding rates; others encoded feeding in conjunction with movement direction. Neurons could be positively or negatively correlated with feeding',
 """The sorting of fig2e-velocity-rectified for feeding, on halves with enough pumping variance (Methods, Time ranges).
 "Many" has no number. Reproduced when the analog bins, the rectified bins, and both signs are all occupied. The
 fraction in each bin is reported.""",dep=[ENC])
c('figs2l-head-angle-range','Head curvature is distributed similarly during forward and reverse movement.','Figure S2L',
 'Note that the distributions are similar',
 """The text gives no test or bound for "similar". Head curvature pooled over the 14 SWF415 animals, split by the sign of velocity, dorsal
 positive (code). The medians, quartiles and SDs of the two distributions are reported. Reproduced when the
 difference of medians is under 10% of the pooled SD and the SDs agree within 10%, the registry's default tolerance; this bound is
 not the paper's and the outcome rests on it.""")
c('figs2m-angular-velocity','A smaller group of neurons encodes angular velocity, meaning head curvature over at least 5 s.',R3+', paragraph 3; Figure S2M',
 "a smaller group of neurons encoded angular velocity",
 """The legend of Fig. S2M defines angular velocity encoding as head curvature encoding with a half-decay of at least 5 s. Reproduced when
 such neurons exist and are fewer than the head-curvature neurons with a shorter half-decay (encoding test,
 median half-decay, both halves).""",dep=[ENC])
c('fig3a-no-clusters','In a UMAP space of encoding similarity, neurons form a continuum with no evident clusters.',R3+', paragraph 5; Figure 3A',
 'the neurons were diffusely distributed, with no evident clustering',
 """A visual claim without a test. From the Methods, median fits of 4,004 neurons of the 14 SWF415 animals are extrapolated over the
 joined behavior of 12 of them, UMAP is fitted to the resulting 4004 x 19200 matrix, and all posterior samples are projected. The 12
 animals are not named in the text. The paper's only numerical test of clusters is
 figs3e-two-clusters. The embedding is shown and judged by whether separate groups of points with empty space between them appear; a
 result that rests on eye alone is recorded as such.""")
c('fig3b-graded-axes','In that space the encoding of velocity is graded along one axis and the encoding of feeding along the other.',R3+', paragraph 5; Figure 3B-E',
 'encoding of velocity was graded along one axis, and encoding of feeding was graded along the other',
 """UMAP axes are arbitrary up to rotation, and no measure of the gradient is given in the text. In the embedding of fig3a-no-clusters, the direction
 along which deconvolved forwardness changes most and that for feedingness (linear fits of each on the two coordinates) are
 compared. Reproduced when both gradients exist and their directions are nearer to a right angle than to parallel. The measure is
 the registry's reading of a visual statement.""",dep=['fig3a-no-clusters'])
c('figs3e-two-clusters','The best number of clusters of encoding neurons is 2, the smallest that can be tested, so there is no larger set of discrete groups.',R3+', paragraph 5; Figure S3E',
 'the optimal number of clusters in this analysis is 2, which is the minimum number that can be assessed with this metric',
 """From the Methods (Neural trace clustering analysis) and legend, k-means on mean-centered traces of the encoding neurons of each SWF415 animal, k
 from 2 to 10 (2 to 30 in the code), scored with the Calinski-Harabasz index and averaged over animals. Reproduced when
 the mean index is highest at k = 2.""",dep=[ENC])
c('figs3f-pca-variance','The first three principal components explain 42% of the variance of neural activity and 18 are needed for 75%.',R3+', paragraph 6; Figure S3F',
 'the first three PCs explained 42% of the variance in neural activity, and 18 PCs were required to explain 75% of the variance',
 """PCA of all neurons' traces per animal, cumulative variance averaged over the 14 SWF415 animals (legend of Fig. S3F). The text does
 not say how traces are scaled; the code z-scores them. The number for 75% can be read off the averaged curve or as the mean of
 the animals' numbers; both are readings. The same for NeuroPAL animals (Fig. S4D) is a variant.""",
 [('variance explained by the first 3 PCs',42,4.2,'%'),('PCs needed for 75% of variance',18,1.8,'PCs')])
c('fig3h-pc-mixtures','Single neurons are mixtures of many principal components, almost never of one.',R3+', paragraph 6; Figure 3G-H',
 'Single neurons were almost exclusively described as complex mixtures of PCs',
 """From the Methods (Neural trace reconstruction), per neuron the PCs are sorted by absolute loading and added until 75% of its
 variance is explained, for neurons with a signal SD above that of GFP divided by (1 - 0.75). The text's form of that formula is
 garbled, and the GFP value needs SWF467. PCA is on F in the code. Reproduced when fewer than 5% of neurons need one PC. The text
 gives no number for "almost exclusively", so the full histogram and the mean per animal are reported and the 5% is an assumption.""")

c('fig4-neuropal-encoding-fraction','A similar fraction of neurons encodes behavior in NeuroPAL animals (52.0%) as in SWF415 animals (58.6%).',R4+', paragraph 2',
 'Compared to the above datasets, a similar number of neurons encoded behavior (52.0%, compared to 58.6%)',
 """The analysis of fig2b-encoding-fraction on the NeuroPAL animals. The readings are (a) the 21 baseline animals, both halves; (b)
 all 40 animals, with the pre-stimulus fit of the 19 heat animals; each pooled over neurons or averaged over animals.""",
 [('neurons encoding at least one behavior, NeuroPAL',52.0,5.2,'%')])
c('figs4b-neuropal-behavior','NeuroPAL animals reverse more often than SWF415 animals and bend slightly more to the ventral side; their behavior is otherwise mostly similar.',R4+', paragraph 2; Figure S4B',
 'though NeuroPAL animals reversed more frequently and had a slight ventral bias',
 """Fig. S4B compares four metrics per animal with a Mann-Whitney U test, 14 SWF415 against 21 SWF702 animals. The text does not name the
 metrics; the code uses mean velocity, the fraction of time in reverse (v < 0), mean head curvature and mean pumping, and takes 25 against 40 animals,
 with heat animals cut at the stimulus. The readings are the legend's 14 and 21 and the code's 25 and 40. Reproduced when the reversal
 fraction is higher and head curvature more ventral in NeuroPAL animals, both with p < 0.05. All four tests are reported.""",
 stats=[T('Mann-Whitney U test',0.05,'<',about="weakest level in the legend's key; the asterisks per metric are only in the figure",n='14 SWF415 and 21 SWF702 animals')])
c('figs4c-e-neuropal-activity','Overall signal, principal component structure and cross-validation scores are mostly similar in NeuroPAL and SWF415 animals.',R4+', paragraph 2; Figure S4C-E',
 'behavioral parameters and other metrics of neural activity were also mostly similar',
 """No test or bound is given. The measures are std(F)/mean(F) per neuron, the variance explained by the first 20 PCs, and the cv score
 (legend). Reproduced when for each measure the NeuroPAL value (median signal; variance explained by 3 and by 18 PCs; percentage of cv > 0) is
 within 10% of the SWF415 value, the registry's default tolerance; the bound is not the paper's.""",dep=['figs2e-cross-validation','figs3f-pca-variance'])
c('fig4-classes-recorded','78 of the 80 neuron classes in the head were recorded and identified.',R4+', paragraph 2',
 'Across recordings, we obtained data from 78 of the 80 neuron classes in the head',
 """The number of distinct classes with at least one identified and recorded neuron over the 40 NeuroPAL animals. Classes are the anatomical
 classes, so left and right, and the 2 to 3 pairs of the 13 symmetric classes, count once. Whether labels below the code's confidence bounds
 (2.5 for the label, 2 for the match) count is not stated; both ways are readings.""",
 [('neuron classes recorded',78,7.8,'classes')])
c('fig4-left-right-asymmetry','Only four neuron classes, ASE, IL1, IL2 and SAAD, have asymmetric left and right activity.',R4+', paragraph 2; Methods, Determination of left/right asymmetry',
 'This analysis resulted in the neurons ASE, IL1, IL2, and SAAD showing left/right asymmetry',
 """From the Methods, a class is asymmetric when at least five animals have both neurons, their correlation averaged over animals is below 0.2, and the
 mean signal, std(F)/mean(F), is at least 0.25. Baseline animals use the whole recording and heat animals the part before the stimulus. Reproduced when exactly
 these four classes (IL1 and IL2 in any of their dorsal, lateral and ventral pairs) meet the rule; partially when at least three do and
 no more than one other does. The correlation of every class is reported.""")
c(ATL,'AVB, RIB, AIY and RID encode forward movement, and AVA, RIM and AIB encode reverse movement.',R4+', paragraph 2; Figure 4A',
 'AVB, RIB, AIY, and RID encoded forward movement; AVA, RIM, and AIB encoded reverse movement',
 """The class rule (opening comment) on Forwardness and on the fractions Fwd and Rev. Reproduced when all seven classes have the
 stated direction under both readings; partially when at least four do.""")
c('fig4a-smd-head-curvature','SMDD encodes dorsal and SMDV ventral head curvature.',R4+', paragraph 2; Figure 4A',
 'SMDD and SMDV encoded dorsal and ventral head curvature, respectively',
 """The class rule on Dorsalness and on the fractions Dorsal and Ventral. The sign of head curvature is set by the side each animal lies on (Methods,
 Deconvolved activity matrix), which the test needs per animal. Reproduced when both classes have the stated sign under both readings.""")
c('fig4a-new-forward-classes','Forward-encoding neurons include classes not implicated before, among them AIM and AUA.',R4+', paragraph 3; Figure 4A',
 'those that encode forward movement displayed a wide range of tunings to velocity and included many neurons not previously implicated (AIM, AUA, and others)',
 """The class rule on Forwardness and on Fwd against Rev, for AIM and AUA. That the classes were not implicated before is a statement about the literature
 and is not tested. Reproduced when both have forward tuning under both readings.""",dep=[ATL])
c('fig4a-reverse-uniform-head','Reverse neurons are more uniform than forward neurons in their velocity tuning, and several also encode head curvature.',R4+', paragraph 3; Figure 4A',
 'The reverse neurons were more uniform in their tunings to velocity, but several also represented head curvature',
 """No measure of uniformity is given. For forward and for reverse classes (class rule), the spread over classes of the four slope fractions of Fig. 4A (Fwd slope
 and Rev slope, plus and minus) is compared, as mean pairwise distance. Reproduced when reverse classes are closer to each other and
 at least three of them have head curvature encoding in some fits. The measure is the registry's reading of the figure.""",dep=[ATL])
c('fig4a-long-timescale-classes','RIC, ADA, AVK, AIM and AIY integrate velocity over tens of seconds.',R4+', paragraph 3; Figure 4A',
 'RIC, ADA, AVK, AIM, and AIY integrated the animal’s recent velocity over tens of seconds',
 """Enc. timescale in Fig. 4A is the median half-decay of the class over its fits. "Tens of seconds" has no number; the readings are a median half-decay
 of at least 10 s, and one above 20 s, the paper's bound for long timescales (Fig. S2I). Whether non-encoding fits are left out is not stated; the code
 leaves them out by default. Reproduced when all five classes pass under one reading; partially when at least three do.""",dep=[ATL])
c('fig4bc-head-steering-antagonism','Dorsal and ventral neurons of the head-steering circuit have opposite tunings to head curvature.',R4+', paragraph 4; Figure 4A-C',
 'These opposing dorsal and ventral neurons were functionally antagonistic in our analysis',
 """The text does not list the pairs. They are taken as the classes it names in this paragraph, RMED/RMEV, SAAD/SAAV, SMDD/SMDV, SMBD/SMBV and
 RMDD/RMDV. Reproduced when Dorsalness during forward movement has opposite signs within at least four of the five pairs. The code assigns SMB (and SIA) cells to dorsal
 or ventral by their own tuning, so SMB cannot test the claim when labels come from there, and is shown apart.""")
c('fig4bc-gain-by-direction','RMED and RMEV are more active during forward movement and SAAV during reverse movement.',R4+', paragraph 4; Figure 4A-C',
 'Some neurons that encode head curvature are more active during forward (RMED/V) or reverse (SAAV) movement',
 """The class rule on Forwardness and on Fwd against Rev for RMED, RMEV and SAAV. Reproduced when all three have the stated direction under both readings.""",dep=[ATL])
c('fig4bc-smd-smb-forward-tuning','SMDD, SMDV, SMBD and SMBV are more strongly tuned to head curvature during forward than during reverse movement.',R4+', paragraph 4; Figure 4A-C',
 'Others have more robust tuning to head curvature during forward movement (SMDD/V, SMBD/V)',
 """For each class the slope to head curvature during forward and during reverse movement (Methods, Deconvolved activity matrix), and the fraction of fits
 significant for its tuning during forward and during reverse (Fig. 4A columns Dorsal during F to Ventral during R). Reproduced when the
 forward slope is larger in absolute value and the forward fraction higher in all four classes.""",dep=['fig4a-smd-head-curvature'])
c('fig4bc-rmdd-switch','RMDD prefers dorsal head bends during forward movement and ventral bends during reverse movement.',R4+', paragraph 4; Figure 4A-C',
 'RMDD was more active during dorsal head bending during forwards motion, but preferred ventral head bending during reverse movement',
 """The class rule on the head-curvature slope of RMDD in each direction, with the fractions Dorsal during F against Ventral during F, and Dorsal during R against Ventral
 during R. Reproduced when the slope is dorsal forward and ventral in reverse under both readings.""")
c('fig4a-feeding-pharyngeal','Most neurons that encode feeding are pharyngeal, and some others, including AIN, ASI and AVK, encode it too.',R4+', paragraph 5; Figure 4A',
 'Most neurons that encoded feeding were in the pharyngeal nervous system, but several extrapharyngeal neurons also encoded feeding, including AIN, ASI, and AVK',
 """On fits with enough pumping variance (Methods, Time ranges). No cutoff is given for a class to encode feeding. The readings are (a) at least half of the class's fits significant for feeding;
 (b) more fits significant than the class average. Reproduced when under one reading more than half of the feeding classes are
 pharyngeal (I1 to I6, M1 to M5, MC, MI, NSM) and AIN, ASI and AVK are among the others.""")
c('fig4a-feeding-signs','Pharyngeal neurons encode feeding with both signs; I6, M3 and M4 are positive, M1 and MI negative.',R4+', paragraph 5; Figure 4A',
 'Neurons within the pharyngeal system encoded feeding with both positive (I6, M3, M4, etc) and negative (M1, MI) relationships',
 """The class rule on Feedingness and on Activated against Inhibited, on fits with enough pumping variance. Reproduced when all five classes
 have the stated sign under both readings; partially when at least one of each sign does and none is reversed.""",dep=['fig4a-feeding-pharyngeal'])
c('figs4g-event-averages',"A class's encoding predicts how its activity changes at transitions in behavior.",R4+', paragraph 2; Figure S4G',
 'The encoding properties of the neuron classes determined via CePNEM predicted their activity changes in event-triggered averages aligned to key behaviors',
 """Fig. S4G shows chosen classes, not named in the text, at forward and reverse, dorsal and ventral, and feeding start and stop transitions, pooled over recordings. Event
 definitions and windows are not in the text. The test is made on the classes the Results name for each behavior (the claims this depends on): the mean activity
 after the transition minus before it should have the sign of the class's tuning. Reproduced when it does for at least 80% of the classes; windows of 5 and 10 s on each side
 are both run. These choices are assumptions.""",dep=[ATL,'fig4a-smd-head-curvature','fig4a-feeding-signs'])
PT=lambda:[T('Mann-Whitney test',0.05,'<',corrected='Bonferroni',about="weakest level in the legend's key; the asterisks per measure are only in the figure")]
c('figs4i-silencing-velocity','Silencing velocity-encoding neurons (AIM, RIC, AUA, AVL, RIF) changes the speed of animals.',R4+', paragraph 3; Figure S4I',
 'We silenced some neurons that encoded velocity (AIM, RIC, AUA, AVL, RIF) and found that this specifically altered animals’ velocity',
 """Separate behavioral assays (Methods, Behavioral analyses during cellular perturbations), not brain-wide recordings. From the legend, forward and reverse speed, head curvature, head-bend
 intervals and feeding of each line against its control, with Bonferroni-corrected Mann-Whitney tests. Reproduced when each line differs
 from control in forward or reverse speed at corrected p < 0.05. "Specifically" is read as no significant change in the other measures; it is
 reported and decides between reproduced and partially reproduced.""",stats=PT())
c('figs4i-asg-reversals','Optogenetic stimulation of ASG, which encodes reverse movement, triggers reversals.',R4+', paragraph 3; Figure S4I',
 'we optogenetically stimulated ASG sensory neurons, which encoded reverse movement, and found that this triggered reversals',
 """Separate assay with Chrimson in ASG (legend of Fig. S4I). Reproduced when reversal behavior rises during light against control with corrected p < 0.05 (Bonferroni,
 Mann-Whitney). The measure of reversals (speed or frequency) is not stated for this line.""",stats=PT())
c('figs4i-saa-smb-ablation','Ablating SAA or SMB, which encode movement direction and head curvature together, changes head bending and velocity.',R4+', paragraph 4; Figure S4I',
 'We ablated some neurons that jointly encoded movement direction and head curvature (SAA, SMB) and found that this altered animal’s head bending and velocity',
 """Separate assay with split caspase ablation (legend of Fig. S4I). Reproduced when each line differs from control in a head bending measure (amplitude or interval)
 and in speed, at corrected p < 0.05 (Bonferroni, Mann-Whitney).""",stats=PT())
c('figs4i-m4-mc-feeding','Optogenetic silencing of M4 or MC, which encode feeding, reduces feeding and not other behavior.',R4+', paragraph 5; Figure S4I',
 'Optogenetically silencing neurons that encoded feeding (M4, MC) specifically inhibited feeding behavior',
 """Separate assay with GtACR2 (legend of Fig. S4I). Reproduced when pumping falls in both lines at corrected p < 0.05 (Bonferroni, Mann-Whitney) and the
 speed and head-bend measures do not change at that level.""",stats=PT())
c(VAR,'Some neuron classes encode behavior the same way in every animal (AVA, AIM and many others), and others are highly variable (OLL, OLQ, IL1, RIH, URB and others).',R4+', paragraph 6; Figure 4A; Figure 4D; Figure S5A',
 'many neurons (OLL, OLQ, IL1, RIH, URB, others) had tunings to different motor programs that were variable across animals ... While many neuron classes had invariant representations of behavior across animals (AVA, AIM, many others), others had high variability',
 """From the Methods (Hierarchical model; Variability index), the index is the SD of c_vT plus the circular SD from the concentration kappa of the hierarchical
 model fitted to all CePNEM fits of the class. No cutoff is given. Reproduced when AVA and AIM both rank below the median of all classes and OLL, OLQ, IL1, RIH and URB all rank
 above it (OLQ and IL1 by the mean of their pairs); partially when one class is misplaced. OLQD and URX (high) and RIM, RIB, MC and IL2D (low), named in the
 legend of Fig. S5A, are reported as well.""")
c('figs5bc-labeling-confidence','Encoding variability is not related to how confidently a class was labeled or matched to its GCaMP ROI.',R4+', paragraph 6; Figure S5B-C',
 'There is no evident relationship between these values, suggesting that labeling error does not introduce encoding variability',
 """A claim of absence without a stated test. Per class, the variability index against mean label confidence, and against mean ROI match score. The readings are Pearson and Spearman
 correlation at p < 0.05. The size of each correlation is reported either way.""",dep=[VAR])
c('figs5e-generalization',"Models fitted to one set of animals predict other animals' activity better for classes with a low variability index.",R4+', paragraph 6; Figure S5E',
 'The ability of models trained on one set of animals to generalize to other animals inversely scaled with the neuron class’s variability index',
 """From the legend, the Cartesian average of a hierarchical fit to 21 (baseline) animals predicts each class in three other animals, for RIB, ASG, SMDV (low), AUA, CEPD, URYV (moderate), URX, IL1D and
 OLQD (high). The three animals are not named; the code shows the pre-stimulus part of 2023-01-16-15, leaves out the first 150 points and z-scores both traces. The figure gives no score.
 The correlation of prediction and trace is used here. Reproduced when its mean falls from the low to the moderate to the high group; partially when low
 exceeds high only. All heat animals with the class are used, and the three-animal choice cannot be repeated.""",dep=[VAR])

WI='with_inputs'
c('fig5a-connected-more-correlated','Neuron classes joined by synapses, above all by electrical synapses, have more correlated activity than unconnected classes.',R5+', paragraph 1; Figure 5A',
 'connected neurons – especially those connected through electrical synapses – were more highly correlated than neurons that were not synaptically connected',
 """From the Methods (Connectomes used; Handling of left/right bilateral pairs), the two adult connectomes of Witvliet et al. 2021 averaged, without self-loops and single-synapse edges, left and right merged. Pairs are
 grouped as unconnected, unidirectional chemical, bidirectional chemical and electrical (Methods, Connectivity vs joint encoding change analysis; code). The correlation of a pair of classes is the mean over animals. The text says correlation
 coefficients; the code takes absolute values. Both are readings, on NeuroPAL animals, with heat animals cut at the stimulus as in the code. Reproduced when each connected group exceeds the unconnected one in median with
 p < 0.05 (Mann-Whitney U) and electrical pairs have the highest median.""",
 stats=[T('Mann-Whitney U-test',0.05,'<',about="weakest level in the legend's key; the asterisks per pair of groups are only in the figure")],data=WI)
c('fig5b-inputs-outputs','Neurons are more strongly correlated, positively or negatively, with their synaptic inputs and outputs than with random neurons.',R5+', paragraph 1; Figure 5B',
 'neurons were more strongly correlated (either positively or negatively) to their synaptic input and output neurons, compared to random controls',
 """Connectome and correlations as in fig5a-connected-more-correlated, with absolute values. For each class the median (legend; the code takes the mean, a variant) absolute correlation with its inputs, and with its
 outputs, against random groups of equal size (1000 in the code). The legend names no test; the code uses a Mann-Whitney U test. Reproduced when both inputs and outputs exceed the random groups with p < 0.05.""",data=WI,dep=['fig5a-connected-more-correlated'])
c('fig5cd-localization','Velocity information is widespread in the connectome, while head curvature and feeding are confined to smaller regions.',R5+', paragraph 2; Figure 5C-D',
 'Velocity information was widespread, whereas head curvature and feeding were located in more restricted connectomic regions',
 """From the Methods, the connectome of White et al. 1986 is laid out by sensorimotor layer and the second Laplacian eigenvector (Varshney et al. 2011), and each class has an encoding strength per behavior. No measure of spread is
 given. The spread of each behavior is taken as the encoding-strength-weighted SD of position along each axis. Reproduced when velocity has a larger spread than head curvature and than feeding on at least one axis and a smaller one on
 none. The measure is the registry's reading of a map.""",data=WI)
Z=lambda a:[T('one sample Z-test for proportion',0.05,'<',about=a+"; weakest level in the legend's key, the asterisks per segment are only in the figure")]
LOC=""" From the Methods (Connectome localization analysis; 2D embedding of the connectome), the classes in the top 15th percentile of the feature are placed on the sensorimotor layer axis, cut into three segments,
 and the proportion in each is compared with that of all recorded neurons in a one-proportion z-test. The cut points of the segments are not stated in the text; the readings are equal width and equal counts."""
c('fig5e-lower-layers','Neurons with strong behavioral encoding are most common in the lower sensorimotor layers, close to motor output.',R5+', paragraph 2; Figure 5E',
 'behavioral information was most prominent at lower sensorimotor layers, closer to motor output',
 'The feature is encoding strength summed over behaviors.'+LOC+' Reproduced when the lowest segment is enriched with p < 0.05.',stats=Z('strong encoders against recorded neurons'),data=WI)
c('fig5f-long-timescale-middle','Neurons with long timescales sit in the middle sensorimotor layers.',R5+', paragraph 2; Figure 5F',
 'Neurons with long timescale information were located at middle sensorimotor layers',
 'The feature is the median half-decay of the class.'+LOC+' Reproduced when the middle segment is enriched with p < 0.05.',stats=Z('long-decay neurons against recorded neurons'),data=WI)
c('fig5g-variable-community','Neurons whose encoding varies across animals are concentrated in one synaptic community.',R5+', paragraph 2; Figure 5G',
 'The neurons with variable encoding across animals were largely localized in one synaptic community',
 """The feature is the variability index, on the connectome region axis (second Laplacian eigenvector) in place of the layer axis."""+LOC.replace('placed on the sensorimotor layer axis','placed on that axis')+' Reproduced when one segment is enriched with p < 0.05 and holds more than half of the variable neurons.',
 stats=Z('variable neurons against recorded neurons'),data=WI,dep=[VAR])
c('fig5h-variable-interconnected','Neurons with high variability are connected to each other by more synapses than random groups of neurons.',R5+', paragraph 2; Figure 5H',
 'The number of synapses connecting the neurons with high variability (see Methods) is shown as a red line. Gray shows the number of synapses connecting random neuron groups',
 """From the Methods, the variability values are shuffled over recorded neurons 100,000 times (10,000 in the code) and the group's own synapses are compared with the shuffles, the group being the top 15th percentile. The legend counts synapses; the Methods use the
 fraction of intra-group synapses. Both are readings. The rank is printed only in the figure, so the level is not known; "above chance" is taken as the 95th percentile. Reproduced when the group lies above it under both readings.""",data=WI,dep=['fig5g-variable-community'])

c(CHG,'About 31% of encoding neurons change how they encode behavior between the first and second half of a recording.',R6+', paragraph 1',
 '~31% of neurons that encoded behavior changed that encoding over the course of our continuous recordings',
 """The change test between the two halves of each of the 14 SWF415 animals, as a percentage of the neurons that encode behavior in at least one half. The text does not say how animals are combined; the code pools neurons. The mean of the
 animals' fractions is the other reading.""",
 [('encoding neurons that change, SWF415',31,3.1,'%')],dep=[ENC])
c('fig6-encoding-change-neuropal','A similar fraction, 24%, changes encoding in the NeuroPAL strain.',R6+', paragraph 1',
 'A similar fraction (24%) of neurons changed encoding in the NeuroPAL strain',
 """As fig6-encoding-change-swf415, on the 21 baseline NeuroPAL animals, pooled over neurons or averaged over animals.""",
 [('encoding neurons that change, NeuroPAL',24,2.4,'%')],dep=['fig4-neuropal-encoding-fraction'])
c('figs6a-simulated-control','Neurons simulated without any change of encoding are almost never detected as changing, unlike recorded neurons.','Figure S6A',
 'Simulated datasets are labeled ‘SBC’ for simulation-based calibrations. These are neurons simulated from the CePNEM model, where ground-truth parameters were set to not have any encoding changes',
 """The change test on simulated neurons (figs2a-calibration) with the same parameters in both halves. The text gives no numbers. Reproduced when every simulated set has a lower fraction of changing neurons than every recorded animal, or, as a weaker reading, than the mean
 of the recorded animals, and the simulated fraction is below the test's level of 5%.""",dep=[CHG])
c('figs6b-bleaching','The fraction of neurons that change encoding is not related to photobleaching.','Figure S6B',
 'extent of photobleaching is not correlated with detection of encoding changes',
 """A claim of absence without a stated test, over the 14 SWF415 animals. Bleaching is the strength of the bleaching curve fitted to the mean trace (Methods, Bleach correction; the code's value is above 1 and grows with bleaching). The readings are
 Pearson and Spearman correlation at p < 0.05. The correlation is reported either way.""",dep=[CHG])
c('fig6a-within-across-overlap','Classes that change encoding within a recording are largely those that vary between animals.',R6+', paragraph 1; Figure 6A; Figure S6C',
 'These identified neurons substantially overlapped with those that variably encode behavior between animals',
 """From the legend of Fig. S6C, over neuron classes, the fraction of recordings in which the class changes encoding against its variability index, with a "conditional independence test" that the text does not define; the code runs a Pearson correlation test on classes with at least
 five encoding detections. Fig. 6A plots intra- against inter-dataset variability (Methods, Variability index). Baseline NeuroPAL animals. Reproduced when the correlation of Fig. S6C is positive with p < 0.05 and that of Fig. 6A is positive. A partial correlation
 given the number of detections is shown as another reading of the test's name.""",
 stats=[T('conditional independence test',0.05,'<',about="change fraction against variability index over classes (Fig. S6C)")],dep=[VAR,'fig6-encoding-change-neuropal'])
c('fig6b-changing-interconnected','Neurons that often change encoding are densely connected with each other.',R6+', paragraph 1; Figure 6B',
 'and were densely interconnected',
 """From the legend, the percentage of synapses onto the group that come from within it, against random groups of similar size. The text does not define "frequently change encoding"; the code takes classes with at least five encoding detections, a change fraction of at
 least 0.25 and a variability index above 1, uses the White et al. 1986 connectome and 10,000 random groups. The Methods say Witvliet et al. 2021 for all quantitative analysis, so both connectomes are readings. The rank is printed only in the figure. Reproduced when the group
 lies above the 95th percentile of random groups under both.""",data=WI,dep=['fig6a-within-across-overlap'])
c('figs6d-cell-types','Sensory neurons, interneurons and motor neurons change encoding about equally often.','Figure S6D',
 'No major difference was observed between these three groups',
 """A claim of absence without a test in the text. Fraction of changing over encoding detections per group, baseline NeuroPAL animals. The code compares each group with 1000 random sets of non-pharyngeal classes. Reproduced when no group falls outside the central 95% of its random sets.
 The three fractions, and the same with the variability index, are reported.""",data='with_labels',dep=['fig6-encoding-change-neuropal'])
c('fig6c-change-types','Neurons change encoding in several ways, by gaining or losing encodings, swapping behaviors, or changing tuning to the same behavior.',R6+', paragraph 1; Figure 6C',
 'some changed which behaviors they encoded; others showed gains or losses of encoding; and others showed subtle changes in tuning',
 """Changing neurons of the 14 SWF415 animals are sorted into the legend's six types (lose all, lose some, gain all, gain some, swap, modify) by the behaviors they encode in each half. The percentages are only in the figure. Reproduced when gains, losses, swaps and modifications each
 occur in at least 5% of changing neurons; the 5% is an assumption and all percentages are reported.""",dep=[CHG])
c('fig6fg-synchronous-changes','In many recordings many neurons change encoding at the same moment.',R6+', paragraph 2; Figure 6F-G',
 'We observed sharp changes (yellow lines) where many neurons simultaneously changed encoding in many datasets',
 """From the legend of Fig. 6F, the error of the median fit of the first half minus that of the second, smoothed over 200 points and averaged over changing neurons. The code sets pumping to zero in both models and uses one initial condition. The text gives no rule for a sharp change, and the
 code lists the yellow lines by hand (minutes from the start) for one SWF415 animal, 2022-04-05-01 (9.25), and seven NeuroPAL animals, 2022-06-14-07 (11), 2022-06-14-13 (8.3), 2022-06-28-01 (8.0), 2022-06-28-07 (5.3), 2022-07-15-12 (7.2), 2022-07-20-01 (5.2) and 2022-08-02-01 (3.89).
 Reproduced when in most of these animals the largest 200-point rise of the curve falls within 200 points of the listed time. Animals not listed, some of which change gradually (Fig. S6G), are shown too.""",dep=[CHG,'fig6-encoding-change-neuropal'])
c('figs6e-static-control','Neurons that do not change encoding show no such sudden change in relative model error.','Figure S6E-F',
 'Note that the black line does not show the sudden changes in value seen for the purple line',
 """The curve of fig6fg-synchronous-changes for encoding neurons without a change, in the animals of Fig. 6F and 6G, which the text does not name. In each listed animal, reproduced when the largest 200-point rise for static neurons is smaller than for changing neurons. Selection by a
 change between halves favors this result, which the notes should say.""",dep=['fig6fg-synchronous-changes'])
c('fig6h-co-change-clusters','Neuron classes fall into groups that tend to change encoding in the same recordings.',R6+', paragraph 2; Figure 6H',
 'Certain neuron classes were more likely to change encoding at the same time as one another such that they could be grouped into clusters',
 """The legend gives an empirical p that shuffled data cluster as well; the measures are only in the code. Classes with at least 11 detections, a change fraction of at least 0.1 and variability above 1; joint change of two classes 2 sum(ab)/(sum(a^2) + sum(b^2)) over shared recordings, a and b
 being the fraction of the class's neurons that change; Ward clustering cut at three clusters; mean silhouette against 1000 shuffles of which detections change. The measure counts a change in the same recording, not at the same moment. Reproduced when p < 0.005.""",
 stats=[T('empirical, clustering of random shuffles',0.005,'<',about='clustering of joint encoding changes')],dep=['fig6-encoding-change-neuropal',VAR])
c('fig6i-co-change-connected','Classes that change encoding together are more likely to be connected, above all by gap junctions.',R6+', paragraph 2; Figure 6I',
 'The neurons that remapped their encoding at the same time were more likely to be synaptically connected, especially via gap junctions',
 """From the Methods (Connectivity vs joint encoding change analysis), all pairs of the classes of Fig. 6H are grouped by connection (none, unidirectional chemical, bidirectional chemical, electrical; Witvliet et al. 2021), and the mean joint change of each group is compared with 1000 shuffles
 of the class assignment. Reproduced when pairs with unidirectional and with electrical synapses, the two the legend names, exceed the shuffles at p < 0.05.""",
 stats=[T('empirical, 1000 random shuffles',0.05,'<',about="joint change of pairs with unidirectional or electrical synapses; weakest level in the legend's key")],data=WI,dep=['fig6h-co-change-clusters'])
c('figs6i-behavior-change','Recordings with a larger change in behavior have more neurons that change encoding.',R6+', paragraph 2; Figure S6I',
 'the number of neurons that changed encoding was positively correlated with the degree of behavioral change across the hypothesized moment of the change',
 """From the legend, over the 14 SWF415 animals, the fraction of encoding neurons that change against the sum of absolute differences between the halves in median reverse and median forward velocity and in the 25th and 75th percentiles of head curvature and of pumping, each divided by the behavior's SD across all
 datasets. The Results speak of the hypothesized moment of the change; the legend and code split at the middle. No correlation type or p is given. The readings are Pearson and Spearman. Reproduced when both are positive with p < 0.05; partially when positive only.""",dep=[CHG])

W=lambda a,p=0.05:[T('Wilcoxon signed rank test',p,'<',about=a)]
c('fig7b-immediate-avoidance','A brief heat stimulus causes immediate reversal and a drop in feeding.',R7+', paragraph 1; Figure 7B',
 'This elicited an immediate avoidance (reversal) behavior and reduction in feeding',
 """Velocity and pumping aligned to the stimulus, tested before against after with a Wilcoxon signed rank test over animals (legend). The windows are not stated. The readings for "immediate" are the first 4 s and the first 30 s after the stimulus, the two spans used for neural responses (Fig. 7G), against the
 whole pre-stimulus period and against an equal time just before. Reproduced when under every reading velocity and pumping fall with p < 0.05. The legend has 32 animals and the Results 30; the 19 NeuroPAL animals alone are a variant.""",
 stats=[T('Wilcoxon signed rank test',0.05,'<',about='behavior before against after the stimulus',n='32 animals (legend)')])
c('fig7b-persistent-state','Feeding stays low and reversals stay frequent for minutes after the stimulus.',R7+', paragraph 1; Figure 7B',
 'Animals continued to exhibit reduced feeding and increased reversals for minutes after the stimulus',
 """As fig7b-immediate-avoidance, with later windows. "For minutes" is not defined. The readings are minutes 1 to 3, minutes 1 to 5, and the whole time from 1 minute after the stimulus, each against the whole pre-stimulus period. The reversal measure is the fraction of time with v < 0 (code for Fig. S4B). Reproduced when
 pumping is lower and the reversal fraction higher with p < 0.05 (Wilcoxon signed rank) under every reading; partially when under some.""",
 stats=[T('Wilcoxon signed rank test',0.05,'<',about='behavior before against after the stimulus',n='32 animals (legend)')])
c('figs7a-recovery','One hour after the heat stimulus animals explore as much as mock-stimulated animals.',R7+', paragraph 1; Figure S7A',
 'behavior reverted to normal within an hour and animal viability was not adversely impacted by the stimulus',
 """A separate assay. A claim of absence, judged on the paper's test, a Mann-Whitney U test of the number of squares entered, heat against mock, 10 animals, at 0.05. Reproduced when it is not significant. The group means are reported either way.""",
 stats=[T('Mann-Whitney U-Test',0.62,n='10 animals')])
c('figs7b-survival','No animal died within two days of the heat stimulus.','Figure S7B',
 'The heat stimulation did not kill any animals (all animals were alive 2 days after the stimulation)',
 'A separate assay. Reproduced when every stimulated animal is recorded as alive two days later. The number of animals is not in the text.')
RESP=""" The response measure is only in the code, the mean F in the window minus the mean over the recording, over that mean, averaged over the class's detections in the 19 heat NeuroPAL animals"""
c('fig7de-transient-responses','Several neurons, among them the thermosensory AFD, AWC and FLP, respond transiently to the heat stimulus.',R7+', paragraph 2; Figure 7D-E; Figure 7G',
 'Several neurons displayed transient responses to the sensory stimulus, including thermosensory neurons AFD, AWC, FLP, and others',
 """The window is the first 4 s after the stimulus (legend of Fig. 7G)."""+RESP+""", with a response called at an absolute value above 0.05. The sign per class is not in the text. Reproduced when AFD, AWC and FLP all respond by that rule and more than three classes in all do. The change from the 4 s before the stimulus is
 shown as a variant, and the number of detections per class is reported.""")
c('fig7g-sustained-responses','Other neurons respond to the stimulus for much longer.',R7+', paragraph 2; Figure 7G; Figure S7D',
 'Other neurons displayed minutes-long responses to the stimulus',
 """The text says minutes; the figure's sustained window is 15 to 30 s."""+RESP+""", with a response called at an absolute value above 0.1. No classes are named. Reproduced when at least one class responds by that rule and still differs from its pre-stimulus mean in the same direction during minutes 1 to 2; partially when only the 15 to 30 s
 response is found. The classes are listed.""")
c('figs7c-response-location','Neurons excited transiently by the stimulus are unevenly placed in the connectome; inhibited neurons are not.','Figure S7C',
 'Neurons in red generated transient (<4sec) excitatory responses to the heat stimulus and neurons in blue generated transient inhibitory responses ... one sample Z-test for proportion on the excitatory responses; the inhibitory responses were not significant',
 """Classes from fig7de-transient-responses, split by sign, placed as in fig5e-lower-layers and tested the same way on both axes. The enriched segment is shown only in the figure. Reproduced when some segment is enriched for excited classes with p < 0.05 and none is for inhibited classes.""",
 stats=[T('one sample Z-test for proportion',0.05,'<',about="excitatory responses; weakest level in the legend's key")],data=WI,dep=['fig7de-transient-responses'])
c('figs7d-sustained-location','Neurons with long-lasting responses are not concentrated in any sensorimotor layer.','Figure S7D',
 'there was not a significant enrichment of these neurons in any sensorimotor layer',
 """A claim of absence, judged on the test of Fig. S7C (one-sample z-test for proportion per segment, p < 0.05) for the classes of fig7g-sustained-responses, by sign, on the sensorimotor layer axis. Reproduced when no segment is significant. The proportions are reported either way.""",data=WI,dep=['fig7g-sustained-responses'])
c('fig7f-persistent-activity','Some neurons change their activity at the stimulus and keep the change to the end of the recording.',R7+', paragraph 2; Figure 7F-G',
 'We also identified some neurons with persistent changes in activity that lasted for the rest of the recordings',
 """From the Methods (State neuron detection analysis), for each neuron a decoder of "before or after t" from its activity is trained with t at the stimulus and at control times; the neuron counts when the stimulus is decoded better than every control. Its change is the difference of post and pre means of F/Fmean, 0 when it fails,
 averaged over the class. From the code: weighted logistic decoder, balanced accuracy, control times 200 to 1400 in steps of 50 and at least 190 points from the stimulus, classes shown above an absolute change of 0.075. Reproduced when at least one class passes; the classes, and I2, MI and M1, are listed. The same
 decoder with a pretended stimulus time in baseline animals is reported to show the rate by chance.""")
c(HEAT,'35% of encoding neurons change encoding at the heat stimulus, against 24% in unstimulated animals.',R7+', paragraph 2',
 '35% of the neurons that encoded behavior changed encoding time-locked to the heat stimulus (compared to 24% in animals without any stimulus; p<0.05, Mann-Whitney U-Test',
 """The change test between the pre-stimulus fit and the fit from 10 to 809 points after the stimulus in the 19 heat NeuroPAL animals, against the two halves of the 21 baseline NeuroPAL animals (Methods; the text does not name the animals, the code does). The percentages can be pooled over neurons (code) or averaged over animals; both are
 readings. The test is a two-sided Mann-Whitney U on the animals' fractions. Reproduced when both percentages match and p < 0.05; partially when only the test holds.""",
 [('encoding neurons that change, heat',35,3.5,'%'),('encoding neurons that change, no stimulus',24,2.4,'%')],
 [T('Mann-Whitney U-Test',0.05,'<',n='19 heat and 21 baseline animals (from the code)')],['fig6-encoding-change-neuropal'])
c('figs7e-sharp-at-stimulus','Relative model error changes sharply at the heat stimulus and not at the corresponding time in unstimulated animals.','Figure S7E',
 'the baseline animals do not have a sharp change in relative model performance at the train/test split',
 """The curve of fig6fg-synchronous-changes averaged over the 11 heat SWF415 animals and over 4 unstimulated ones (the four recordings without a gap, from the code). No measure of sharpness is given. Reproduced when the rise over the 200 points around the split is larger in heat animals than in every baseline animal. The
 NeuroPAL animals are a variant.""",dep=[HEAT])
c('figs7f-feeding-decoders','For feeding neurons, decoders of feeding trained on baseline animals do worse after the stimulus than before; this is reliable for MC, M3, M4 and AIN.',R7+', paragraphs 2 and 3; Figure S7F',
 'four feeding neurons showed a change in encoding after the heat stimulus. These neurons, MC, M3, M4, and AIN',
 """From the Methods (Feeding decoder analysis), per class a linear decoder of pumping from F/F10 is trained on the 21 baseline NeuroPAL animals; classes are kept when it beats a constant by at least 0.0075 in MSE and has at least 3 detections in both sets. Performance is the gain over the constant, before and after the stimulus, in the 19 heat animals.
 The Methods name a Wilcoxon rank-sum test "on this paired data"; the legend and code use the signed rank test, which fits paired data. Both are run, the signed rank deciding as the legend's test, with Benjamini-Hochberg correction over kept classes. The code trains only on animals whose 12.5th percentile of pumping is 0. The Results name four
 classes. Reproduced when exactly these have corrected p < 0.05; partially when at least three do or others join.""",
 stats=[T('Wilcoxon signed rank test',0.05,'<',corrected='Benjamini-Hochberg',about="decoder performance before against after the stimulus; weakest level in the legend's key")])
c('fig7-stereotyped-changes','The same neurons change encoding in different heat-stimulated animals, above all those related to feeding.',R7+', paragraph 2; Figure S7F-G',
 'The neurons that changed encoding were stereotyped across animals, especially the neurons related to feeding',
 """Two parts. For feeding classes, the fraction of detections whose decoder does better before than after the stimulus (figs7f-feeding-decoders), chance being 50% (legend). For classes encoding velocity or head curvature, the mean amount of change (Methods, Amount of encoding change) against random assignment of
 changes over neurons, Benjamini-Hochberg corrected (legend of Fig. S7G; 1,000,000 draws in the code). The significant classes of Fig. S7G are only in the figure. Reproduced when at least one class of the second kind has corrected p < 0.05 and more than half of the feeding classes kept in figs7f-feeding-decoders exceed 50%.""",
 stats=[T('empirical, rank among random draws',0.05,'<',corrected='Benjamini-Hochberg',about="amount of change per class (Fig. S7G); the legend's key also marks p<0.1")],dep=[HEAT,'figs7f-feeding-decoders'])
c('figs7h-heat-baseline-variability','Classes that change encoding most within heat recordings are also those that change most within baseline recordings.','Figure S7H',
 'A plot that relates each neuron class’s variability in encoding of behavior within heat stimulation datasets (y-axis) to its variability within baseline spontaneous behavior datasets (x-axis) ... Note the positive trend',
 """Intra-dataset variability per class (Methods, Intra-dataset variability) in the 19 heat against the 21 baseline NeuroPAL animals. No test is named. The readings are Pearson and Spearman correlation. Reproduced when both are positive with p < 0.05; partially when positive only.""",dep=[VAR])
c('fig7j-i2-mi-m1','After the heat stimulus the activity of I2 falls and that of MI and M1 rises.',R7+', paragraph 3; Figure 7J',
 'I2 activity persistently decreased and MI and M1 activity increased',
 """From the legend, mean (F - Fmean)/Fmean before and after the stimulus, tested with a Wilcoxon signed rank test, here over detections of the class in the 19 heat NeuroPAL animals (code; left and right count apart). Averages per animal, which the error bars suggest, are the other reading. Reproduced when all three have the stated
 direction with p < 0.005 under one reading; partially when all have the direction and at least two have p < 0.05.""",
 stats=[T('Wilcoxon signed rank test',0.005,'<',about="activity before against after, I2, MI and M1; weakest level in the legend's key",n='19 animals')])
c('fig7j-uncoupled-from-feeding','After the stimulus MC, M3, M4 and AIN still have bouts of activity, without feeding.',R7+', paragraph 3; Figure 7I-J',
 'After the stimulus, activity bouts still occurred in these neurons, but this was not accompanied by feeding',
 """Fig. 7J plots pumping against activity before and after the stimulus, pooled over 19 animals. The binning is only in the code: mean pumping per bin of F/F10 (0.6 to 3.0 in steps of 0.4), bins with at least 200 points, animals whose 12.5th percentile of pumping is 0. The text does not define a bout; it is taken as activity in the
 bins where pre-stimulus pumping is highest. Reproduced when for each class such bins are still occupied after the stimulus and mean pumping in every shared bin above the lowest is lower than before; partially for three classes. The code adds baseline animals to the pre-stimulus curve, a variant.""",dep=['figs7f-feeding-decoders'])
c('fig7j-mi-m1-pauses','Before the stimulus MI and M1 are most active when the animal is not feeding.',R7+', paragraph 3; Figure 7I-J',
 'at baseline, MI and M1 activity were highest during pauses in feeding',
 """No measure is given. A pause is taken as time points with pumping 0, against points with pumping above 0, before the stimulus. "Baseline" can mean the pre-stimulus part of the 19 heat animals or also the 21 baseline NeuroPAL animals; both are readings. Reproduced when mean F/Fmean is higher during pauses for both classes under both readings.""",dep=['fig4a-feeding-signs'])

if __name__=='__main__':
    import yaml,sys,os
    out=yaml.dump({'schema_version':2,'paper':'doi:10.1016/j.cell.2023.07.035','claims':C},sort_keys=False,allow_unicode=True,width=95)
    h=open(os.path.dirname(os.path.abspath(__file__))+'/head.txt').read()
    open(sys.argv[1],'w').write(h+out)
    ids={x['id'] for x in C}
    for x in C:
        for d in x.get('depends_on',[]): assert d in ids and d!=x['id'],(x['id'],d)
    print(len(C),sum('quote'in x for x in C),sum('statistics'in x for x in C),sum('criterion'in x for x in C),sum('expected'in x for x in C))
    from collections import Counter;print(Counter(x.get('data','dataset') for x in C))
E
python3 $TMPDIR/gen/a.py claims/atanas-2023.yaml && python tools/claims_check.py claims/atanas-2023.yaml paper/10.1016-j.cell.2023.07.035.txt; grep -nE "—|\brather\b|genuinely|\bactually\b|delve" claims/atanas-2023.yaml; awk 'length>110' claims/atanas-2023.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. A few statements about the code and citations still need checking against the source.

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -rn -A12 "function neuropal_aggregate_data" --include=*.jl . | head -30; cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_connectome_analysis.ipynb.txt; grep -niE "trisect|segment|third|ztest|z_test|proportion|1/3|range\(.*length=4|n_bin" $F | cut -c1-200 | head -40; cd - >/dev/null; cd  grep -noE ".{60}(Varshney|186 ?\(|186:).{60}" paper/10.1016-j.cell.2023.07.035.txt | head; head -12 paper/10.1016-j.cell.2023.07.035.txt | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; F=AtanasKim-Cell2023_notebook_connectome_analysis.ipynb.txt; sed -n '1575,1700p' $F | cut -c1-170; grep -rn "neuropal_aggregate_data(" $TMPDIR/code/AtanasKim-Cell2023/src | head -3; grep -n "neuropal_aggregate_data(list_dict_fit\|function neuropal_aggregate" *.txt | cut -c1-200 | head -5; grep -n "enc_only" *.txt | cut -c1-200 | head; grep -n "enc_only" -r $TMPDIR/code --include=*.jl | cut -c1-240| head
```

```
#     ylabel("Density")
# #     ylim(0,0.08)
#     yticks(0:0.05:0.1)
#     xlim(0,30)
#     fix_plot()
#     tight_layout()
#     # savefig(joinpath(path_fig_root, "connectome_high_var_synapse_frac.pdf"))

#     sort!(list_rand_frac_intra)
#     searchsortedfirst(list_rand_frac_intra, intra_frac) / n_trial * 100    
end
--> [32mProgress: 100%|█████████████████████████████████████████| Time: 0:00:00[39m

--> (NaN, [0.1263995500211311, 0.18358503358546863, 0.16088927592933608, 0.12810847980074955, 0.1569086296636252, 0.22863984802569007, 0.11487668766872895, 0.139034632947

### [72] markdown
## Stats test marginal KDE

### [73] markdown
### EWMA
[... 115 more lines not kept]
```

**Agent**

The code does fix the segment cut points, so that's not an open detail after all. I'm correcting it, and four other statements to match the text.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen/fix.py <<'E'
import os,re
d=os.path.dirname(os.path.abspath(__file__))
p=d+'/a.py';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
r("The cut points of the segments are not stated in the text; the readings are equal width and equal counts.",
  "The cut points are only in the code, three segments of equal width from -1 to 1.9 on the layer axis and from -0.017 to 0.025 on the region axis. The Methods add a Mann-Whitney U test of the whole distribution against random controls, which is reported.")
r("""n Z-test for proportion',0.05,'<',about=a+"; weakest level in the legend's key, the asterisks per segment are only in the figure")]""" if False else """Z=lambda a:[T('one sample Z-test for proportion',0.05,'<',about=a+"; weakest level in the legend's key, the asterisks per segment are only in the figure")]""",
  """Z=lambda a:[T('one sample Z-test for proportion',0.05,'<',about=a+"; weakest level in the legend's key, the asterisks per segment are only in the figure"),T('Mann-Whitney U test',0.05,'<',about='whole distribution of the selected neurons against random controls, without segments (Methods)')]""")
r("Whether non-encoding fits are left out is not stated; the code\n leaves them out by default. Reproduced","Whether non-encoding fits are left out is not stated; both\n ways are run. Reproduced")
r("R5+', paragraph 2; Figure 5H',\n 'The number of synapses connecting the neurons with high variability (see Methods) is shown as a red line. Gray shows the number of synapses connecting random neuron groups'",
  "'Methods, Connectome localization analysis; Figure 5H',\n 'further testing was done to show that the high variability group of neurons were interconnected above chance'")
r("(Varshney et al. 2011)","(Varshney et al., reference 61)")
open(p,'w').write(s)
p=d+'/head.txt';s=open(p).read()
r('(2023), Cell 186(19), "Brain-wide representations of behavior\n# spanning','(2023), Cell, "Brain-wide representations of behavior\n# spanning')
r("""# doi:10.5281/zenodo.8151918), with https://github.com/flavell-lab/CePNEM.jl at e98e8a6df20eca6035aa1710504c9e5427adbda7
# and https://github.com/flavell-lab/CePNEMAnalysis.jl at 69c54cdfbfb5c44793c2038e8b9288f4bb5fb8cc. It holds the model and its
# inference, the encoding""","""# doi:10.5281/zenodo.8151918), with https://github.com/flavell-lab/CePNEM.jl at commit
# e98e8a6df20eca6035aa1710504c9e5427adbda7 and
# https://github.com/flavell-lab/CePNEMAnalysis.jl at commit
# 69c54cdfbfb5c44793c2038e8b9288f4bb5fb8cc. It holds the model and its inference, the encoding""")
open(p,'w').write(s)
E
python3 $TMPDIR/gen/fix.py && python3 $TMPDIR/gen/a.py claims/atanas-2023.yaml && python tools/claims_check.py claims/atanas-2023.yaml paper/10.1016-j.cell.2023.07.035.txt; grep -nE "—|\brather\b" claims/atanas-2023.yaml; sed -n 105,175p claims/atanas-2023.yaml; git status --short | grep claims; ls tests 2>/dev/null | head; python - <<'E'
import json,yaml
try:
    import jsonschema
    jsonschema.validate(yaml.safe_load(open('claims/atanas-2023.yaml')),json.load(open('schemas/claims.schema.json')));print('schema ok')
except ImportError: print('no jsonschema')
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/atanas-2023.yaml` with 97 claims. `tools/claims_check.py` reports 0 problems and the file validates against the schema. Nothing was committed.

**Text read**
- I read the version of record (PMC10836760, flattened XML): main text, STAR Methods, all figure legends, and the Supplemental Figure 1 to 7 and Movie S1 legends.
- There was no PDF, so I read no figure images.
- I read the code at `flavell-lab/AtanasKim-Cell2023` commit `f08dbd2e`, plus CePNEM.jl and CePNEMAnalysis.jl. Its notebooks contain printed results, which I saw. The opening comment says so, and no expected value comes from them.
- I read only the dataset's title and description, not its data or files.

**Counts**

| | Claims |
|---|---|
| Total | 97 |
| With quote | 97 |
| With criterion | 97 |
| With statistics | 24 (27 entries) |
| With expected values | 20 |
| `dataset` / `with_inputs` / `with_labels` | 85 / 11 / 1 |

- **Outside data:** the `with_inputs` claims need published connectomes (Witvliet et al., White et al., Varshney et al.).
- **Coverage:** the archive describes 38 worms with NeuroPAL labels. Claims on the SWF415 strain, the GFP controls and the separate behavioral assays may not be testable there.

**Open details and the readings named**
- **Percentages (58.6, 52, 31, 24, 35%):** pooled over neurons, or averaged over animals.
- **"Class X encodes Y":** sign of the class mean slope, or the fraction of significant fits. The text gives no cutoff.
- **Velocity tuning (2E):** with or without the code's 1/3 encoding-strength filter.
- **Decoding past and future velocity (2D):** no test is given for "able to"; two readings are named for each direction.
- **NeuroPAL behavior (S4B):** 14 against 21 animals (legend), or 25 against 40 (code).
- **Connectome (5A, 5B, 5H, 6B):**
  - 5A: signed or absolute correlation.
  - 5B: median, with the code's mean as a variant.
  - 5H: synapse count or fraction.
  - 6B: either connectome. "Frequently change encoding" is defined only in the code.
- **Correlations with no usable test (S5B-C, S6B, S6I, S7H):** Pearson or Spearman. The "conditional independence test" of S6C is undefined; the code uses Pearson.
- **Sharp encoding changes (6F-G):** no rule is given. The code lists the times by hand for eight animals, and the criterion uses them.
- **Heat behavior (7B):** time windows are not stated; several are named. The legend says 32 animals, the Results 30.
- **Feeding decoder (S7F):** the Methods say rank-sum, the legend and code say signed rank. Both are run and signed rank decides.

**Bounds I had to supply:** some descriptive claims have no measure or bound in the paper. My choices are mostly marked in the criteria as assumptions or registry readings:
- "Similar" as within 10% (S2L, S4C-E).
- A 5% bound (3H, 6C).
- The gradient, spread and uniformity measures (3B-E, 5C-D, 4A).
- The event windows (S4G).

The second reader should look at these first.

**Missing from the paper's text**
- **Table S1:** its class-level numbers are absent, so the atlas claims use only what the text states.
- **Figure-only values:** these include the Fig. 6C percentages, the percentile ranks in 5H and 6B, and which asterisk applies to each comparison. Where only the asterisk key was available, I recorded its weakest level.
- **Equation 1 and the priors:** garbled in the text, so I took them from the code.

## End of run

69 turns, 9 minutes, $6.30 at API prices, result: success.
