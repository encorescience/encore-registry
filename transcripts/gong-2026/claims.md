# gong-2026 · claims · run 52306385006

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*; grep -n '^#' docs/protocol.md; ls claims/gong-2026.yaml registry 2>/dev/null | head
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

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000 | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '151,300p' paper/*.txt; cat tools/claims_check.py | head -60; ls papers/datasets/gong-2026.yaml && cat papers/datasets/gong-2026.yaml; ls data/ catalog* 2>/dev/null | head; which pdftotext pdftoppm
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.02.18.705310.txt",
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.02.18.705310.txt",
 "offset": 176
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; pdfinfo paper/*.pdf; pdftotext -layout paper/*.pdf - | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 30 'https://api.github.com/orgs/lincbrain/repos?per_page=100' | python3 -c "import json,sys
for r in json.load(sys.stdin): print(r['name'],r['updated_at'],r['description'])"; curl -sS -m 30 'https://api.github.com/repos/Tinggong/Microstructure.jl/commits?per_page=3' | grep -m3 '"sha"\|"date"'; curl -sS -m 30 https://api.dandiarchive.org/api/dandisets/001372/versions/draft/ | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['name']); print(d.get('description')); print({k:d[k] for k in d if k in('relatedResource','version','assetsSummary')})"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.02.18.705310.supp-media-1.pdf",
 "pages": "1-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q --depth 1 https://github.com/Tinggong/Microstructure.jl m && git clone -q --depth 1 https://github.com/lincbrain/fiber_template f && for d in m f; do git -C $d log -1 --format='%H %cd'; git -C $d ls-files | head -80; done; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install pymupdf 2>&1 | tail -2; $TMPDIR/v/bin/python -I -c "
import fitz,sys
d=fitz.open(sys.argv[1]);print(len(d))
for p in d: print('=====',p.number+1);print(p.get_text())" "$OLDPWD"/paper/*.pdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=$PWD; cd $TMPDIR; mkdir -p img; v/bin/python -I -W ignore -c "
import pymupdf,sys
d=pymupdf.open(sys.argv[1])
for i,z in ((0,110),(5,110),(6,110)): d[i].get_pixmap(dpi=z).save(f'img/p{i+1}.png')
" $P/paper/*.pdf; echo $TMPDIR; cat code/m/docs/src/guide/5_sandi.md; grep -n -i 'sandi' code/m/src/models.jl | head -40; cat code/m/src/estimators_nn.jl | head -330
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/f; git grep -n -i 'sandi\|gong\|001372' | cut -c1-260 | head -70
```

```
CITATION.cff:17:    family-names: Gong
CITATION.cff:43:  - SANDI
CITATION.cff:57:      family-names: Gong
README.md:60:> Gonzales RA, Habte E, Gong T, Huszar IN, Dey N, Hoffmann M, Wu J, Maffei C, Celestine MR, Lehman JF,
code/figures/paper_numbers/r057_mri_facts_b.py:11:  sandi     the delivered fractions before normalization (products mri_inputs: sub-<ID>/micro/frac{1,2}_brain.nii.gz) inside the micro
code/figures/paper_numbers/r057_mri_facts_b.py:15:source paper, Gong et al. 2026, instead of by a folder name; same values); its description is kept verbatim as METHOD (part of the
code/figures/paper_numbers/r057_mri_facts_b.py:36:    '  micro     the 0.5 mm multi-shell series SANDIdot was fitted to (preprocess_mri MICRO_RAW: Gong et al. 2026, multi-shell dMRI, <S>/dmri.dt2):',
code/figures/paper_numbers/r057_mri_facts_b.py:38:    '  msme      Gong et al. 2026, multi-slice multi-echo spin-echo images, <S>/log.txt, the msme_process lines (TR, number of echoes, first TE = echo spacing).',
code/figures/paper_numbers/r057_mri_facts_b.py:40:    '  sandi     the delivered SANDIdot fractions before normalisation (mri/data/sub-<S>/micro/frac{1,2}_brain.nii.gz; frac1 = soma, frac2 =',
code/figures/paper_numbers/r057_mri_facts_b.py:75:        r["sandi_raw"] = dict(n_voxels=int(m.sum()), sum_mean=round(float(s.mean()), 4), sum_p5=round(float(np.percentile(s, 5)), 4),
code/figures/paper_numbers/table1_rebuild.py:26:ARMS = [("rb_t2", "T2"), ("rb_micro", "SANDI"), ("rb_dti", "tensor"), ("rb_t2micro", "T2 + SANDI"),
code/figures/paper_numbers/table1_rebuild.py:27:        ("rb_t2dti", "T2 + tensor"), ("rb_dtimicro", "tensor + SANDI"), ("rb_final", "four-channel template")]
code/figures/paper_numbers/variants_leave_self_out_rebuild_fa025.py:42:ARMS = [("rb_t2", "T2"), ("rb_micro", "SANDI"), ("rb_dti", "tensor"), ("rb_t2micro", "T2 + SANDI"),
code/figures/paper_numbers/variants_leave_self_out_rebuild_fa025.py:43:        ("rb_t2dti", "T2 + tensor"), ("rb_dtimicro", "tensor + SANDI"), (
[... 57 more lines not kept]
```

**Agent**

The main text, Methods and supplement are all here. The supplement tables extracted cleanly, so I'm now reading the figure pages, since the protocol and simulation results appear only as images.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p7.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -150; cd $TMPDIR; grep -n -A45 'struct MTE_SANDI\|MTE_SANDI(' code/m/src/models.jl | sed -n 1,50p; sed -n 330,760p code/m/src/estimators_nn.jl; grep -rn -i 'snr\|normali' code/m/src/dMRI.jl code/m/src/threading.jl | head -40; ls $OLDPWD/claims | grep -c yaml; cd $OLDPWD; grep -il 'diffusion MRI\|tsnr' claims/*.yaml
```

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
[... 616 more lines not kept]
```

**Agent**

The full protocol tables, SNR values and simulation numbers are readable. The last thing to read is how the linked package computes SNR and the direction average, plus its axon-model guide.

**Agent calls Bash**

```bash
cd $TMPDIR/code/m; sed -n 560,760p src/dMRI.jl; sed -n 1,75p docs/src/guide/2_two_stage_MCMC.md; sed -n 103,160p src/models.jl; grep -n -i 'ex vivo\|ex_vivo' -r docs/src src | cut -c1-300 | head -20; cat src/values.jl | head -60
```

```
"""
function build_sh_basis(dirs::AbstractArray{<:AbstractFloat,2}, Lmax::Int)
    N = size(dirs, 1)
    n_coeffs = sum(2l + 1 for l in 0:2:Lmax)
    Y = zeros(N, n_coeffs)

    col = 1
    for l in 0:2:Lmax
        for m in (-l):l
            for i in 1:N
                θ, ϕ = cart2sph(dirs[i, 1], dirs[i, 2], dirs[i, 3])
                Y[i, col] = real_spherical_harmonic(l, m, θ, ϕ)
            end
            col += 1
        end
    end
    return Y
end

"""
[... 389 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,230p schemas/claims.schema.json; grep -n 'Nothing\|open\b' claims/keles-2024.yaml | head -10; head -40 claims/allen-2026.yaml; grep -n -A25 '^checks' claims/allen-2026.yaml | head -40
```

```
"minLength": 1
          },
          "datasets": {
            "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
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
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
P=$PWD; cd $TMPDIR; v/bin/python -I -W ignore -c "
import pymupdf,sys
d=pymupdf.open(sys.argv[1])
for i,z in ((1,90),(2,80),(3,80),(4,100)): d[i].get_pixmap(dpi=z).save(f'img/p{i+1}.png')
" $P/paper/*.pdf; ls img
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/gong-2026.yaml <<'EOF'
# Claims for Gong et al. (2026), bioRxiv preprint doi:10.64898/2026.02.18.705310, "Multi-dimensional
# diffusion MRI at ultra-high gradient strength for mapping axonal architecture and microstructure
# in the primate brain", on dandiset 001372.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read. Preprint version 1, full text from the bioRxiv JATS XML (main text, figure legends,
# Methods), and the supplement PDF (Extended Data Figures 1 to 6, Extended Data Tables 1 and 2),
# whose pages were all read as images. The PDF of the main text is not under paper/, so main
# Figures 1 to 6 were read from their legends and the Results only. The values plotted in Fig. 4
# and Fig. 6 (boxplots, axon diameter index by region) are therefore not in this file. Extended
# Data items are only in the supplement PDF, which the quote checker does not read; claims that
# rest on them alone carry an `inferred` note in place of a quote.
#
# Code read. The paper says its own analysis code "will be available at" github.com/lincbrain, an
# organisation page. No repository there is named by the paper, and none listed on 2026-12-28 is
# described as this paper's analysis code. The linked package Microstructure.jl was read
# (github.com/Tinggong/Microstructure.jl, commit 1e53cfb48600ea2233259594c97ee999fba36039). It
# holds the models (SANDI, SANDIdot, MTE_SANDI, ExCaliber), the neural network and MCMC
# estimators, the direction average and the SNR estimate, with demonstrations on other data. It
# does not hold the settings used for this paper. github.com/lincbrain/fiber_template (commit
# a7147c538108f2ded1698953e96a80e39e616a06) is the code of a later paper on the same macaques; only
# a search of it for this paper was made, and no criterion uses it. MRtrix3, FSL and FreeSurfer are
# linked as public tools and were not read.
#
# The dataset. Dandiset 001372 is titled "NIH BRAIN CONNECTS - LINC UM1 - Macaque Data" and names
# this paper as the one that describes it. By the paper's Data Availability it holds the macaque
# data, and dandiset 001278 the human data; diffusion data and derived maps are promised for both.
# Claims on the human hemispheres are therefore `data: elsewhere`. The paper cites no version.
#
# Data the paper used.
# - Macaque. Four adult male Macaca fascicularis brains, M1 to M4, perfusion fixed, in Fomblin,
#   Bruker 4.7 T, Gmax 660 mT/m, segmented 3D EPI, TR 500 ms.
#   High-resolution multi-shell (M2 to M4 only), 0.25 mm, TE about 28 ms, delta/Delta 9/13 ms,
#   b = 4000, 8000, 12000, 20000 s/mm2 with 32, 32, 64, 64 directions, b=0 every 32 directions.
#   High-resolution under-sampled Cartesian grid (M1 to M4), 0.25 mm, 171 directions and one b=0,
#   maximum b 20000.
#   Multi-echo/multi-diffusion-time (M1 to M4), 0.5 mm, six sessions
#     S1 TE 28, 9.6/12.0 ms, 7 shells to 25000    S2 TE 33, 11.0/15.2 ms, 8 shells to 43000
#     S3 TE 38, 11.0/21.0 ms, 9 shells to 64000   S4 TE 45, S5 TE 60, S6 TE 78, each as S2
#     shells 1000, 2500, 5000, 7500 (12 directions each), 11100, 18100, 25000, 43000, 64000 (32 each)
#   MSME spin echo for T2, 0.5 mm, 32 echoes spaced 6 ms, TR 500 ms.
#   Segmentation by registering the CIVM macaque template (outside data, refs 54, 56 and 57) to
#   each brain with ANTs.
# - Human. Right hemisphere H1 (male, 70) and left hemisphere H2 (male, 63), Connectome 2.0 3 T,
#   Gmax 500 mT/m. High-resolution 0.4 mm; two-diffusion-time 0.8 mm; four-echo-time 1.0 mm; SEMC
#   spin echo for T2, 1.1 mm, 32 echoes spaced 7.6 ms. The supplement calls the samples Ha1 and
#   Hb1. The Results cite Extended Data Fig. 4 for H2 and its legend says Hb1, so Hb1 is H2.
#
# The paper reports no statistical test, p-value or confidence interval, so no claim has
# `statistics`.
#
# Open details. Neither the paper nor the linked code fixes these. Criteria cite them by number.
# O1 SNR. The paper says "mean temporal SNR of preprocessed dMRI data" and not over which voxels.
#    Microstructure.jl (src/dMRI.jl, spherical_mean!) computes, per voxel, the mean of the b=0
#    images over their standard deviation (n-1), which is followed here. Readings of the mask
#    (a) the whole brain mask; (b) white and gray matter voxels. The mean is over voxels.
# O2 T2 fit. The paper does not give the decay model, the fitting method, the echoes used, the
#    masks or the summary of the distribution. Readings (a) mono-exponential fit to all 32 echoes;
#    (b) the same without the first echo; summary by mean, median or mode over voxels.
# O3 Network. The number and width of hidden layers, dropout, loss and epochs are not given ("a
#    larger neural network" for MTE-SANDI). Readings (a) the package's automatic architecture
#    (NetworkArg, hidden layers of 4 nin, nin nout and 8 nout units, dropout 0.2); (b) the
#    package's SANDI guide (three layers of 48, dropout 0.1, RMSE loss, 100 posterior draws).
#    Training defaults of TrainingArg (batch 128, Adam 0.001, 100 epochs, 20% validation).
# O4 Fixed diffusivities. The symbol before "to 0.6 um2/ms" is lost in the text. It is read as the
#    intra-neurite parallel diffusivity, since SANDIdot's default is Stick(dpara=0.6e-9) and
#    Extended Data Fig. 5 and 6 show no estimate of it. The Methods also list it as a free
#    parameter. The diffusivity inside the sphere is not stated. Readings (a) 2.0 um2/ms, the
#    SANDIdot default; (b) 3.0 um2/ms, the SANDI and MTE_SANDI default.
# O5 ROI definitions. The CIVM labels merged into "frontal cortex", "motor cortex" and
#    "cerebellum gray matter" (Fig. 6b), and into the prefrontal regions of Fig. 3b, are not listed.
#    Labels are to be chosen by name and listed.
# O6 Boxplot unit in Fig. 6b. Readings (a) the voxels of each ROI in each macaque; (b) one ROI value
#    per macaque. Under both, a macaque's ROI value is taken as the median over voxels.
# O7 Qualitative figures. Fig. 2, 3 and 5 and Extended Data Fig. 2 and 3 are judged by eye, with no
#    measure. A criterion that rests on them says so; a measure would be the author's assumption.
# O8 Tractography. MRtrix3 parameters (step, angle, cutoff, length, algorithm variant), the ROIs and
#    their logic, and the manual edits in TrackVis are not given.
# O9 Fit of the axon diameter index. Priors, proposals and chain lengths are not given; the Methods
#    refer to refs 21 and 26, and the package's two-stage MCMC guide gives an example (diameter
#    0.1 to 10 um, parallel diffusivity 0.01 to 1.2 um2/ms, 70000 samples, 20000 burn-in).
#
# Common fitting recipe, called "the SANDI recipe" in the criteria. From Methods, Microstructure
# model fitting, unless noted. Signals averaged over directions per shell and divided by the b=0 of
# the shortest TE (Microstructure.jl, spherical_mean and normalize_smt!). Network trained on
# synthetic signals; 50,000 samples for SANDI and SANDIdot, 500,000 for MTE-SANDI. Macaque priors,
# uniform, soma radius 1 to 10 um, extra-cellular diffusivity 0.2 to 1.2 um2/ms, and for MTE-SANDI
# every compartment T2 20 to 70 ms. Human priors, soma radius 3 to 12 um, T2 20 to 100 ms. Signal
# fractions from a Dirichlet distribution with concentration 1.0 for soma and neurite and 0.3 for
# extra-cellular (and dot). Gaussian noise from the temporal SNR of the b=0 images and the number of
# measurements averaged. Open details O3 and O4 apply.
schema_version: 2
paper: doi:10.64898/2026.02.18.705310
claims:
- id: macaque-highres-multishell-protocol
  statement: Macaque brains M2 to M4 were imaged at 0.25 mm isotropic resolution with four b-shells
    (4,000, 8,000, 12,000 and 20,000 s/mm2) of 32, 32, 64 and 64 directions.
  source: Methods, Macaque dMRI data acquisition, High-resolution protocol, paragraphs 1, 2 and 4;
    Figure 1b; Extended Data Fig. 1B
  quote: We acquired four shells at b = 4,000, 8,000, 12,000, and 20,000 s/mm 2 using 32, 32, 64,
    and 64 directions, respectively ... We acquired data with the under-sampled grid scheme from all
    four macaque specimens, and the multi-shell scheme from three (M2-M4)
  expected:
  - quantity: isotropic voxel size
    value: 0.25
    tolerance: 0.025
    unit: mm
  - quantity: highest b-value
    value: 20000
    tolerance: 2000
    unit: s/mm2
  - quantity: directions at b = 4,000
    value: 32
    tolerance: 3.2
  - quantity: directions at b = 8,000
    value: 32
    tolerance: 3.2
  - quantity: directions at b = 12,000
    value: 64
    tolerance: 6.4
  - quantity: directions at b = 20,000
    value: 64
    tolerance: 6.4
  criterion: Read from the image headers and the gradient tables of each multi-shell scan. A shell is
    the volumes whose b-value lies within 10% of a nominal one. Reproduced when M2, M3 and M4 each
    have the four shells, with voxel size, highest b-value and directions per shell within tolerance;
    partially reproduced when that holds for one or two of them. Exact counts, the number of b=0
    images (one every 32 directions by the Methods) and any multi-shell scan of M1 are reported. TE
    (28.4 ms in the Results, about 28 ms in the Methods) and delta/Delta (9/13 ms) are reported where
    the files give them and do not decide the outcome.
- id: macaque-highres-grid-protocol
  statement: All four macaque brains were also imaged at 0.25 mm with 171 diffusion directions of an
    under-sampled Cartesian grid, with one b=0 image and a maximum b-value of 20,000 s/mm2.
  source: Methods, Macaque dMRI data acquisition, High-resolution protocol, paragraphs 1, 3 and 4;
    Figure 1b; Extended Data Fig. 1B
  quote: We acquired 171 diffusion directions, sampled randomly from a 11 3 Cartesian lattice
    enclosed in a sphere and one b=0 image ... We acquired data with the under-sampled grid scheme
    from all four macaque specimens
  expected:
  - quantity: diffusion-weighted volumes in the grid scan
    value: 171
    tolerance: 17.1
  - quantity: highest b-value
    value: 20000
    tolerance: 2000
    unit: s/mm2
  criterion: Read from the image headers and gradient tables. Reproduced when each of M1 to M4 has a
    0.25 mm scan with both values within tolerance; partially reproduced when one to three do. The
    exact count is reported. The lattice is reported as a check and does not decide the outcome. An
    11 x 11 x 11 lattice in a sphere has integer coordinates from -5 to 5, so each volume's direction
    times 5 sqrt(b / highest b) should be near three integers (b is proportional to the square of
    the q-vector's length at fixed delta/Delta). Whether b in the table is per volume or only nominal
    is stated.
- id: macaque-multidim-protocol
  statement: The macaque multi-dimensional protocol is one 0.5 mm scan of six sessions that sample three
    diffusion times and six echo times (28 to 78 ms), with maximum b-values of 25,000, 43,000 and
    64,000 s/mm2 from the shortest to the longest diffusion time.
  source: Results, Multi-dimensional protocols, paragraph 3; Methods, Multi-echo/multi-diffusion time
    protocol; Extended Data Fig. 1B
  quote: The protocol includes six consecutive acquisitions ... maximum b-value of 25000 s/mm 2 ...
    maximum b-value of 43000 s/mm 2 ... maximum b-value of 64000 s/mm 2 ; and three sessions at TE =
    45, 60, 78 ms
  expected:
  - quantity: isotropic voxel size
    value: 0.5
    tolerance: 0.05
    unit: mm
  - quantity: maximum b-value at TE 28 ms (S1)
    value: 25000
    tolerance: 2500
    unit: s/mm2
  - quantity: maximum b-value at TE 33, 45, 60 and 78 ms (S2, S4, S5, S6)
    value: 43000
    tolerance: 4300
    unit: s/mm2
  - quantity: maximum b-value at TE 38 ms (S3)
    value: 64000
    tolerance: 6400
    unit: s/mm2
  - quantity: non-zero b-shells over the six sessions (7 + 8 + 9 + 8 + 8 + 8, summed from the Methods)
    value: 48
    tolerance: 4.8
  criterion: Read from the image headers, gradient tables and timing files or metadata. A shell is one
    b-value within one session. Reproduced when each of M1 to M4 has the six sessions with all values
    within tolerance; partially reproduced when some macaques or sessions are missing and the rest
    agree. The shells of the Methods (1000, 2500, 5000, 7500, 11100, 18100, 25000, 43000, 64000), the
    directions of Extended Data Fig. 1B (12 for b up to 7500, 32 above) and delta/Delta are compared
    and reported. The paper gives the intermediate Delta as 15.2 ms (Results, Extended Data Fig. 1B)
    and 15 ms (Methods), and either agrees. If the files do not say which session a volume belongs to,
    the missing timing is stated.
- id: macaque-highres-snr
  statement: The preprocessed macaque high-resolution data have a mean temporal SNR of about 45 (41.7,
    50.7 and 42.9 in M2, M3 and M4).
  source: Results, High-resolution protocols; Extended Data Table 2
  quote: For macaque brains, we achieved 0.25 mm isotropic resolution with a maximum b-value of 20000
    s/mm 2 and a short TE of 28.4 ms, yielding an average SNR of ∼45
  expected:
  - quantity: mean temporal SNR, average of M2 to M4
    value: 45.1
    tolerance: 4.51
  - quantity: mean temporal SNR, M2
    value: 41.7
    tolerance: 4.17
  - quantity: mean temporal SNR, M3
    value: 50.7
    tolerance: 5.07
  - quantity: mean temporal SNR, M4
    value: 42.9
    tolerance: 4.29
  depends_on:
  - macaque-highres-multishell-protocol
  criterion: On the preprocessed multi-shell scans, "calculated from multi-shell scans containing
    multiple b0 images" (legend of Extended Data Table 2). Temporal SNR per voxel is the mean over the
    b=0 images divided by their standard deviation, then averaged over the mask, under each reading of
    open detail O1. Reproduced when, under one reading, the average and all three brains are within
    tolerance; partially reproduced when the average or at least one brain is. If only data before
    preprocessing (denoising, eddy-current and B1 correction) are available, that is a deviation, and
    a lower SNR is expected from it.
- id: macaque-multidim-snr
  statement: The preprocessed macaque multi-dimensional data have mean temporal SNR of 49.9, 78.3, 69.2,
    56.9, 41.4 and 31.3 in sessions S1 to S6 (average of four macaques), falling with echo time from
    33 to 78 ms.
  source: Extended Data Table 2; Results, Multi-dimensional protocols, paragraph 4
  inferred: The numbers are in Extended Data Table 2 only. The Results say "Summary of SNR estimates in
    each dataset is included in Extended Data Table 1-2" and no sentence states the values or the fall
    with echo time, which is read from the row of means.
  expected:
  - quantity: mean temporal SNR, S1 (TE 28 ms), average of M1 to M4
    value: 49.9
    tolerance: 4.99
  - quantity: mean temporal SNR, S2 (TE 33 ms), average of M1 to M4
    value: 78.3
    tolerance: 7.83
  - quantity: mean temporal SNR, S3 (TE 38 ms), average of M1 to M4
    value: 69.2
    tolerance: 6.92
  - quantity: mean temporal SNR, S4 (TE 45 ms), average of M1 to M4
    value: 56.9
    tolerance: 5.69
  - quantity: mean temporal SNR, S5 (TE 60 ms), average of M1 to M4
    value: 41.4
    tolerance: 4.14
  - quantity: mean temporal SNR, S6 (TE 78 ms), average of M1 to M4
    value: 31.3
    tolerance: 3.13
  depends_on:
  - macaque-multidim-protocol
  criterion: Temporal SNR as in macaque-highres-snr, on the preprocessed b=0 images of each session
    separately, under each reading of open detail O1. Reproduced when, under one reading, the six
    averages are within tolerance and fall in order from S2 to S6; partially reproduced when the order
    holds and fewer are within tolerance. Values per brain are compared with the table (S1 to S6; M1
    51.3, 74.6, 62.0, 46.7, 34.0, 29.5; M2 33.7, 75.3, 68.4, 59.0, 39.6, 29.9; M3 73.4, 78.7, 76.6,
    65.4, 47.9, 33.6; M4 41.2, 84.6, 69.7, 56.3, 44.2, 32.0) and reported.
- id: macaque-t2-wm-gm
  statement: In a typical macaque brain T2 is about 37 ms in white matter and 42 ms in gray matter, so
    shorter in white matter.
  source: Extended Data Fig. 1C
  inferred: Values from the table and histograms of Extended Data Fig. 1C, whose legend reads "T2
    distributions in the white-matter (WM) and gray-matter (GM) of a typical macaque and human brain
    sample". No sentence states them.
  data: with_inputs
  expected:
  - quantity: white matter T2, macaque
    value: 37
    tolerance: 3.7
    unit: ms
  - quantity: gray matter T2, macaque
    value: 42
    tolerance: 4.2
    unit: ms
  criterion: T2 per voxel from the MSME spin-echo images (32 echoes spaced 6 ms, 0.5 mm; Methods, T2
    mapping data acquisition), within white and gray matter from the CIVM template segmentation mapped
    to the brain (Methods, Macaque image segmentation; that the T2 masks came from it is not said).
    Fitting and summary under each reading of open detail O2. The macaque shown is not named. Readings
    (a) any one of M1 to M4; (b) the average of the four. Reproduced when, under one reading, both
    values are within tolerance and white matter is lower; partially reproduced when white matter is
    lower and a value is outside. Every brain and reading is shown.
- id: macaque-fodf-architecture
  statement: The macaque high-resolution data show fiber organization in detail in complex regions
    (thalamus, hippocampus, cerebellum, brainstem) and across the white matter, in direction-encoded
    color maps from fiber orientation distributions and in tract density images.
  source: Results, High-resolution tractography resolves detailed axonal architecture, paragraphs 1 and
    2 (paragraph 2 follows the Fig. 2 legend); Figure 2b and 2d
  quote: The high-resolution datasets captured fiber organization in great detail, even in complex
    regions such as the thalamus, hippocampus, cerebellum, and brainstem in both species, as visualized
    by the direction-encoded color maps
  depends_on:
  - macaque-highres-multishell-protocol
  criterion: The maps are made as in Methods, Tractography. Fiber orientation distributions by multi-shell
    multi-tissue constrained spherical deconvolution (MRtrix3) from the high-resolution data, with
    response functions from a mask of white and gray matter only; direction-encoded color from the
    white-matter distributions (red left-right, green anterior-posterior, blue superior-inferior);
    tract density from probabilistic tractography with five random seeds per white-matter voxel. The
    paper judges "great detail" by eye (open detail O7) and does not say which macaque is shown.
    Reproduced when the maps of a brain show, in all four named regions, bundles of distinct
    orientation set apart from their neighbors; partially reproduced when they do in some. The regions
    and slices are shown so that a reader can judge. Tract density rests on open detail O8, and if it
    is not computed the outcome rests on Fig. 2b alone, as a deviation. Any derived map in the dataset
    is shown beside the computed one.
- id: macaque-gray-white-orientation
  statement: The macaque high-resolution data show clear transitions of the principal fiber orientation
    at the interface of gray and white matter.
  source: Results, High-resolution tractography resolves detailed axonal architecture, paragraph 1;
    Extended Data Fig. 2, panels c and d
  quote: The data also revealed clear transitions of major fiber orientations at the gray-white matter
    interface (Extended Data Fig.2), which are critical for reconstructing superficial white-matter
    tracts
  depends_on:
  - macaque-highres-multishell-protocol
  criterion: Principal orientation from a diffusion tensor fit (legend of Extended Data Fig. 2) to the
    high-resolution macaque data. The shells used for the tensor are not stated. Readings (a) the b=0
    and b = 4,000 images; (b) all shells. The paper judges by eye in two sagittal insets (open detail
    O7). Reproduced when, under both readings, the principal orientation changes abruptly across the
    border in gyral insets like those shown; not reproduced when no change is seen at the border. A
    measure of the change, if one is used, is an assumption of the author.
- id: macaque-internal-capsule-topography
  statement: In the macaque, tracts from distinct prefrontal regions (area 10ml, 10v, vmPFC, vlPFC, dPFC,
    FEF) stay clearly separated within the internal capsule, in positions that agree with the
    topographic rules known from tracer studies.
  source: Results, Cortico-subcortical projections through the internal capsule; Figure 3b
  quote: Tracts originating from distinct prefrontal regions were clearly separated as they travel within
    the capsule, which is not possible at conventional dMRI resolutions. Furthermore, the relative
    position of the fibers within the capsule aligned with known topographic rules from anatomic tracer
    studies in macaques
  data: with_inputs
  depends_on:
  - macaque-highres-multishell-protocol
  criterion: Whole-brain probabilistic tractography as in macaque-fodf-architecture, with streamlines
    through the internal capsule grouped by the prefrontal region they end in, from the CIVM template
    labels mapped to the brain (Methods, Macaque image segmentation; open details O5 and O8). The
    paper judges separation by eye at three levels (open detail O7). Readings (a) at the middle level
    of Fig. 3b (entry to the capsule), each group occupies its own part of the cross-section; (b) the
    same at all three levels. Reproduced when both hold. The topographic rules are those of ref. 24
    and are not written in the paper, so agreement with them is reported against that reference and
    does not decide the outcome. That separation is "not possible at conventional dMRI resolutions" is
    not tested in the paper and is not judged.
- id: macaque-hippocampal-tracts
  statement: Tractography of the macaque high-resolution data resolves hippocampal pathways at several
    scales, from forniceal and cingulate bundles, through the perforant pathway, angular bundle and
    fimbria, to mossy fibers and Schaffer collaterals.
  source: Results, Hippocampal tracts; Figure 3d; Extended Data Fig. 3
  quote: In both human and macaque brains, the high-resolution data enabled visualization of long-range
    and intra-hippocampal pathways spanning multiple spatial scales
  data: with_inputs
  depends_on:
  - macaque-highres-multishell-protocol
  criterion: Probabilistic tractography with ten seeds per voxel restricted to the hippocampus (Methods,
    Tractography), bundles selected by ROIs guided by the CIVM hippocampal annotations (Methods,
    Macaque image segmentation). The ROIs of each bundle are given only in part (Results, Hippocampal
    tracts; CA1 and subiculum to fornix, entorhinal cortex to cingulum), and the rest is open detail
    O8. Reproduced when streamlines are found for the bundles of all three scales, large (forniceal,
    cingulate), intermediate (perforant pathway, angular bundle, fimbria) and small (mossy fibers,
    Schaffer collaterals), along the courses drawn in Extended Data Fig. 3; partially reproduced when
    only for the large or intermediate ones. Agreement with microscopy is not judged.
- id: dot-fraction-gray-white
  statement: With a dot compartment added to SANDI, the estimated dot signal fraction is negligible in gray
    matter (below 0.05) and about 0.1 in white matter.
  source: Methods, Soma and neurite density imaging (SANDI), paragraph 2
  quote: In our samples, the estimated signal fraction of the dot compartment was negligible (<0.05) in
    gray matter and approximately 0.1 in white matter
  data: with_inputs
  expected:
  - quantity: dot signal fraction, white matter
    value: 0.1
    tolerance: 0.05
  criterion: SANDIdot fitted by the SANDI recipe (opening comment) and the dot fraction summarized as the
    mean and the median over gray and over white matter voxels (CIVM segmentation). The paper does not
    say which data the values come from. Readings (a) the macaque multi-dimensional data, session S2
    (TE 33 ms, the shortest TE of the set used for Fig. 6); (b) the macaque high-resolution multi-shell
    data; (c) the human data, which are in dandiset 001278 and not tested here. Reproduced when, under
    (a) or (b), the gray matter value is below 0.05 and the white matter value is within tolerance in
    the average over brains; partially reproduced when only one of the two holds. The tolerance for
    white matter is 0.05 because the paper gives one digit ("approximately 0.1") and it keeps the value
    above the gray matter bound. A dot fraction map in the dataset, if there is one, is summarized
    beside the fit.
- id: fig6-t2-soma-below-neurite
  statement: In macaque gray matter the soma compartment has a lower T2 than the neurite compartment,
    estimated with multi-TE SANDI.
  source: Results, Disentangling tissue microstructure and composition, paragraph 2 (after the Fig. 6
    legend); Figure 6b
  quote: The soma compartment exhibited lower T2 values in gray-matter compared to the neurite
    compartment, consistent with previous observations from an in vivo human study
  data: with_inputs
  depends_on:
  - macaque-multidim-protocol
  criterion: MTE-SANDI (soma, neurite and extra-cellular compartments, each with its T2, no dot) fitted by
    the SANDI recipe to the macaque sessions with TE 33, 45, 60 and 78 ms and equal diffusion times (S2,
    S4, S5, S6). Per macaque, the median over voxels of the soma T2 and of the neurite T2. Readings of
    "in gray-matter" (a) all gray matter voxels of the CIVM segmentation; (b) each ROI of Fig. 6b,
    frontal cortex, motor cortex and cerebellum gray matter (open detail O5). The paper gives no test.
    Reproduced when, in every macaque, soma T2 is below neurite T2 under (a) or in all three ROIs of
    (b); partially reproduced when in most but not all macaques; not reproduced otherwise. T2 maps in
    the dataset, if any, are compared in the same way.
- id: fig6-single-te-fraction-bias
  statement: Compared with multi-TE SANDI, conventional single-TE SANDI underestimates the intra-soma
    fraction and overestimates the intra-neurite fraction in macaque gray matter.
  source: Results, Disentangling tissue microstructure and composition, paragraphs 1 and 2; Figure 6a and 6b
  quote: This resulted in under-estimated intra-soma volume fraction and overestimated intra-neurite volume
    fraction, the level of which depends on the T2 differences between compartments
  data: with_inputs
  depends_on:
  - macaque-multidim-protocol
  - fig6-t2-soma-below-neurite
  criterion: MTE-SANDI as in fig6-t2-soma-below-neurite. Single-TE SANDI (three compartments, no dot)
    fitted by the SANDI recipe to the session with TE 33 ms, the shortest of the four, which is the
    comparison Extended Data Fig. 6 names ("only data from the shortest TE"). Per macaque and region
    (readings (a) and (b) of fig6-t2-soma-below-neurite), the medians of the two fractions. Reproduced
    when, under (a) or in all three ROIs of (b), the single-TE soma fraction is lower and the single-TE
    neurite fraction higher than the multi-TE ones in every macaque; partially reproduced when only one
    of the two fractions differs so, or not in every macaque. The dependence on the T2 difference is
    reported as the bias against the difference of the compartment T2s and does not decide the outcome.
- id: fig6-cerebellum-soma-fraction
  statement: The intra-soma fraction from multi-TE SANDI is highest in the cerebellum, as expected from its
    densely packed small cells.
  source: Results, Disentangling tissue microstructure and composition, paragraph 2; Figure 6a and 6b
  quote: Notably, the non-T2 weighted (and therefore less biased) soma volume fraction map obtained with
    MTE-SANDI highlighted the cerebellum, reflecting its densely packed cells and smaller cell bodies
  data: with_inputs
  depends_on:
  - macaque-multidim-protocol
  criterion: '"Highlighted" is read as higher than elsewhere. Soma fraction from the MTE-SANDI fit of
    fig6-t2-soma-below-neurite, median over voxels per macaque. Readings of what the cerebellum gray
    matter is compared with (a) the other ROIs of Fig. 6b, frontal and motor cortex; (b) all cortical
    gray matter. Reproduced when the cerebellum is higher in every macaque under (a) or (b); partially
    reproduced when in most. The same comparison for single-TE SANDI, and the soma radius in the
    cerebellum ("smaller cell bodies"), are reported.'
- id: fig6-motor-soma-radius
  statement: The soma radius from multi-TE SANDI is larger in the motor cortex, which the paper reads as
    larger cell bodies.
  source: Results, Disentangling tissue microstructure and composition, paragraph 2; Figure 6a and 6b
  quote: The soma radius map from MTE-SANDI also detected larger cell bodies in the motor cortex
  data: with_inputs
  depends_on:
  - macaque-multidim-protocol
  criterion: Soma radius from the MTE-SANDI fit of fig6-t2-soma-below-neurite, median over voxels per
    macaque. The paper does not say larger than what. Readings (a) than frontal cortex and cerebellum
    gray matter, the other ROIs of Fig. 6b; (b) than frontal cortex; (c) than the rest of the cortex.
    Reproduced when motor cortex is larger in every macaque under one reading; partially reproduced
    when in most.
- id: fig6-consistent-across-macaques
  statement: The variation of the SANDI parameters among frontal cortex, motor cortex and cerebellum gray
    matter is consistent across the four macaques.
  source: Figure 6 legend, panel b
  quote: Boxplots from four macaques (b) show consistent variabilities in ROIs of the frontal cortex, motor
    cortex and cerebellum gray matter
  data: with_inputs
  depends_on:
  - macaque-multidim-protocol
  criterion: For each MTE-SANDI parameter the legend names (soma fraction, neurite fraction, soma radius,
    soma T2, neurite T2), from the fit of fig6-t2-soma-below-neurite, with the boxplot unit of open
    detail O6. The paper gives no measure of consistency. Readings (a) the three ROIs have the same
    order of medians in all four macaques; (b) the ROI with the highest median is the same in all four.
    Reproduced when one reading holds for all five parameters; partially reproduced when it holds for
    at least three; not reproduced otherwise. The interquartile ranges per ROI and macaque, and the
    single-TE parameters, are reported.
- id: edfig6-mte-sandi-simulation
  statement: On synthetic data for the macaque protocol, multi-TE SANDI estimates the intra-soma fraction and
    the soma radius more accurately than single-TE SANDI (soma fraction R 0.90 against 0.89 and mean
    absolute error 0.07 against 0.08; soma radius R 0.95 against 0.93 and error 0.43 against 0.52 um).
  source: Extended Data Fig. 6; Methods, Multi-TE SANDI (MTE-SANDI), paragraph 2
  inferred: Stated in the legend of Extended Data Fig. 6 in the supplement ("Compared to single-TE SANDI,
    MTE-SANDI improved parameter accuracy and precision for the intra-soma signal fraction and soma
    radius"), with the numbers printed above its panels. The main text only cites the figure.
  expected:
  - quantity: R, intra-soma fraction, MTE-SANDI
    value: 0.9
    tolerance: 0.09
  - quantity: mean absolute error, intra-soma fraction, MTE-SANDI
    value: 0.07
    tolerance: 0.007
  - quantity: R, soma radius, MTE-SANDI
    value: 0.95
    tolerance: 0.095
  - quantity: mean absolute error, soma radius, MTE-SANDI
    value: 0.43
    tolerance: 0.043
    unit: um
  - quantity: R, intra-soma fraction, single-TE SANDI
    value: 0.89
    tolerance: 0.089
  - quantity: mean absolute error, intra-soma fraction, single-TE SANDI
    value: 0.08
    tolerance: 0.008
  - quantity: R, soma radius, single-TE SANDI
    value: 0.93
    tolerance: 0.093
  - quantity: mean absolute error, soma radius, single-TE SANDI
    value: 0.52
    tolerance: 0.052
    unit: um
  criterion: A simulation, which uses no recorded signal, only the macaque b-values, times and numbers of
    directions and the temporal SNR (Extended Data Table 2, or measured). Networks trained by the SANDI
    recipe on the protocol of S2, S4, S5 and S6 for MTE-SANDI and of S2 alone for SANDI, then the
    correlation R and mean absolute error between ground truth and estimate. The evaluation samples
    are not described. Readings (a) the training samples, as in the package's SANDI guide; (b) new
    samples from the same priors. Reproduced when, under one reading of these and of O3 and O4, R is
    higher and the error lower for MTE-SANDI for both parameters and all values are within tolerance;
    partially reproduced when the four comparisons hold and some values are outside. The legend's
    "precision" has no number in the figure and is not judged. R and error of the neurite fraction
    (0.99 and 0.03 in both models) are reported.
- id: human-highres-protocol
  statement: Human hemispheres were imaged at 0.4 mm isotropic resolution with 64 directions at b = 4,000,
    8,000 and 12,000 s/mm2 and 128 directions at b = 25,000 s/mm2.
  source: Methods, Human dMRI data acquisition, High-resolution protocol; Figure 1a; Extended Data Fig. 1A
  quote: We acquired high-resolution dMRI data at 0.4 mm isotropic resolution using 16 segments (TE = 43 ms;
    TR = 500 ms). We collected diffusion-weighted images with 64 gradient directions at b = 4,000, 8,000,
    and 12,000 s/mm 2 , and 128 directions at b = 25,000 s/mm 2
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  expected:
  - quantity: isotropic voxel size
    value: 0.4
    tolerance: 0.04
    unit: mm
  - quantity: highest b-value
    value: 25000
    tolerance: 2500
    unit: s/mm2
  - quantity: directions per shell at b = 4,000, 8,000 and 12,000
    value: 64
    tolerance: 6.4
  - quantity: directions at b = 25,000
    value: 128
    tolerance: 12.8
  criterion: As for macaque-highres-multishell-protocol. Reproduced when both hemispheres agree within
    tolerance; partially reproduced when one does. The number of b=0 images (14 interleaved by the
    Methods) is reported.
- id: human-multidim-protocols
  statement: Human hemispheres were also imaged with two diffusion times at 0.8 mm (six shells to 25,000
    s/mm2 and eight shells to 41,000 s/mm2) and with four echo times at 1.0 mm (six shells to 25,000 s/mm2
    each).
  source: Results, Multi-dimensional protocols, paragraph 2; Methods, Multi-diffusion-time protocol and
    Multi-echo-time protocol; Extended Data Fig. 1A
  quote: a multi-diffusion-time protocol at 0.8 mm isotropic resolution (6 b-shells ... maximum b-value of
    25000 s/mm 2 ; 8 b-shells ... maximum b-value of 41000 s/mm 2 ... and a multi-TE protocol at 1.0 mm
    isotropic resolution (four TEs at 42, 55, 70 and 88 ms, each with 6 b-shells
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  expected:
  - quantity: voxel size, two-diffusion-time scan
    value: 0.8
    tolerance: 0.08
    unit: mm
  - quantity: highest b-value at the shorter diffusion time
    value: 25000
    tolerance: 2500
    unit: s/mm2
  - quantity: highest b-value at the longer diffusion time
    value: 41000
    tolerance: 4100
    unit: s/mm2
  - quantity: voxel size, four-echo-time scan
    value: 1.0
    tolerance: 0.1
    unit: mm
  criterion: As for macaque-multidim-protocol. Reproduced when both hemispheres have both scans with 6 and 8
    shells, and 6 shells at each of four TEs, and the values within tolerance; partially reproduced when
    part is missing and the rest agrees.
- id: human-highres-snr
  statement: The human high-resolution data have an average temporal SNR of about 25.
  source: Results, High-resolution protocols; Extended Data Table 1
  quote: For human hemispheres, we achieved 0.4 mm isotropic resolution with a maximum b-value of 25000 s/mm
    2 and a short TE of 43.0 ms, at an average temporal SNR of ∼ 25
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-highres-protocol
  criterion: Temporal SNR as in macaque-highres-snr (open detail O1), on the preprocessed interleaved b=0
    images. The paper disagrees with itself. The text says about 25, and Extended Data Table 1 gives 35.2
    (Ha1) and 23.4 (Hb1), whose mean is 29.3. Readings (a) the text, an average over the two hemispheres of
    25 within 2.5; (b) the table, 35.2 within 3.52 and 23.4 within 2.34. Reproduced when one reading holds
    under one mask of O1; partially reproduced when one hemisphere of (b) agrees.
- id: human-multidim-snr
  statement: The human multi-dimensional data have mean temporal SNR of 30.8 to 68.5, by session and
    hemisphere.
  source: Extended Data Table 1
  inferred: Numbers in Extended Data Table 1 only. The Results cite the table and state no value.
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-multidim-protocols
  criterion: Temporal SNR as in macaque-highres-snr, for each diffusion-time session (S1, S2) and echo-time
    session (S3 to S6). Table values, Ha1 39.4, 30.8, 61.6, 65.8, 54.4, 46.6 and Hb1 60.9, 45.4, 68.5, 46.1,
    43.6, 32.8. Reproduced when all twelve are within 10% under one mask of O1; partially reproduced when
    at least six are.
- id: human-t2-wm-gm
  statement: In a typical human brain sample T2 is about 58 ms in white matter and 72 ms in gray matter, both
    longer than in the macaque.
  source: Extended Data Fig. 1C
  inferred: Values from the table of Extended Data Fig. 1C. The Methods mention "the T2 differences between
    species that we observed in our T2 mapping data" and give no value.
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - macaque-t2-wm-gm
  expected:
  - quantity: white matter T2, human
    value: 58
    tolerance: 5.8
    unit: ms
  - quantity: gray matter T2, human
    value: 72
    tolerance: 7.2
    unit: ms
  criterion: As for macaque-t2-wm-gm, on the SEMC images (32 echoes spaced 7.6 ms, 1.1 mm) with the FreeSurfer
    segmentation of the Methods. The sample shown is not named. Readings (a) either hemisphere; (b) their
    average. Reproduced when, under one reading, both values are within tolerance and exceed the macaque
    ones; partially reproduced when only the order holds.
- id: human-fiber-architecture
  statement: The human high-resolution data show fiber organization in detail in the thalamus, hippocampus,
    cerebellum and brainstem and across the white matter, with clear orientation transitions at the
    gray-white matter interface.
  source: Results, High-resolution tractography resolves detailed axonal architecture, paragraphs 1 and 2;
    Figure 2a and 2c; Extended Data Fig. 2, panels a and b
  quote: The high-resolution datasets captured fiber organization in great detail, even in complex regions
    such as the thalamus, hippocampus, cerebellum, and brainstem in both species ... The data also revealed
    clear transitions of major fiber orientations at the gray-white matter interface
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-highres-protocol
  criterion: As for macaque-fodf-architecture and macaque-gray-white-orientation, on the human data.
    Reproduced when both criteria hold; partially reproduced when one does.
- id: human-internal-capsule-topography
  statement: In the human, tracts from distinct prefrontal regions stay clearly separated within the internal
    capsule.
  source: Results, Cortico-subcortical projections through the internal capsule; Figure 3a
  quote: High-resolution tractography delineated prefrontal cortex projections to the thalamus and brainstem
    via the internal capsule ... Tracts originating from distinct prefrontal regions were clearly separated
    as they travel within the capsule
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-highres-protocol
  criterion: As for macaque-internal-capsule-topography, with the prefrontal regions from the cytoarchitectonic
    parcellation (refs 50 and 51) mapped from fsaverage to the individual surface (Methods, Brain
    segmentation).
- id: human-hippocampal-tracts
  statement: Tractography of the human high-resolution data resolves hippocampal pathways from forniceal and
    cingulate bundles down to mossy fibers and Schaffer collaterals.
  source: Results, Hippocampal tracts; Figure 3c; Extended Data Fig. 3
  quote: These ranged from large forniceal bundles ... and cingulate bundles (entorhinal cortex to cingulum),
    to intermediate hippocampal pathways, including the perforant pathway, angular bundle, and fimbria, and to
    fine intra-hippocampal connections, including mossy fibers and Schaffer collaterals
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-highres-protocol
  criterion: As for macaque-hippocampal-tracts, with ROIs from the manual hippocampal annotation of the human
    data (Methods, Hippocampal subfield annotation).
- id: fig4-dgg-srlm-contrast
  statement: In the human hippocampus the granular layer of the dentate gyrus has a high intra-soma signal
    fraction, while the surrounding SRLM has a low intra-soma and a high intra-neurite signal fraction.
  source: Results, Hippocampal subfields and substructures; Figure 4 (H1)
  quote: In the dentate gyrus, the granular layer exhibited high intra-soma signal fraction, while the
    surrounding stratum radiatum/stratum lacunosum-moleculare (SRLM) showed low intra-soma but high
    intra-neurite signal fraction
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-highres-protocol
  criterion: Fractions from the SANDI model fitted by the SANDI recipe (human priors) to the four-shell 0.4 mm
    data of H1, all voxels within each manually annotated region (Methods, Hippocampal subfield annotation).
    The model is either with a dot compartment (Results, High-resolution microstructure mapping, "with the
    addition of a dot compartment") or without (Methods, SANDI, paragraph 2, the dot increased noise in these
    data); both are readings. Reproduced when, under one, the median soma fraction is higher and the median
    neurite fraction lower in the granular layer than in SRLM; partially reproduced when one of the two holds.
- id: fig4-alveus-fimbria-neurite
  statement: The alveus and the fimbria stand out in the intra-neurite signal fraction map of the human
    hippocampus.
  source: Results, Hippocampal subfields and substructures; Figure 4 (H1)
  quote: The alveus, a thin sheet of white matter covering the ventricular surface of the hippocampus, and the
    fiber-rich fimbria, were also visible in the intra-neurite signal fraction map
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-highres-protocol
  criterion: Fit and regions as in fig4-dgg-srlm-contrast. "Visible" is read as a higher neurite fraction than
    the gray matter beside them. Reproduced when the median neurite fraction of both exceeds that of each of
    CA1 to CA4 and the subiculum in H1; partially reproduced when that of one does.
- id: fig4-ca4-narrower
  statement: CA4 has a narrower distribution (interquartile range) of intra-soma signal fraction than CA1, CA2
    and CA3.
  source: Results, Hippocampal subfields and substructures; Figure 4 (H1)
  quote: CA4 showed a more centered distribution of intra-soma signal fraction with narrower interquartile range
    compared to CA1-CA3
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-highres-protocol
  criterion: Fit and regions as in fig4-dgg-srlm-contrast. Interquartile range of the soma fraction over all
    voxels of each region in H1. Reproduced when CA4's is below that of each of CA1, CA2 and CA3; partially
    reproduced when below two of them.
- id: edfig4-h2-wider-same-order
  statement: H2 has wider distributions of both fractions in each hippocampal region than H1, with the same
    relations among regions.
  source: Results, Hippocampal subfields and substructures; Extended Data Fig. 4
  quote: While H2 exhibited a wider distribution of both measures in each region (Extended Data Fig.4), likely
    due to lower SNR compared to H1, the relative relationship among regions was the same
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - fig4-dgg-srlm-contrast
  - fig4-ca4-narrower
  criterion: Fit and regions as in fig4-dgg-srlm-contrast, in both hemispheres. Width is the interquartile range
    (the measure the paper uses for CA4). Readings of "the relative relationship" (a) the relations stated for
    H1, those of fig4-dgg-srlm-contrast and fig4-ca4-narrower, hold in H2; (b) the ten regions have the same
    order of medians. Reproduced when the range is wider in H2 in every region for both fractions and one
    reading holds; partially reproduced when only the width or only the relation holds.
- id: fig5-supra-infragranular-boundary
  statement: The boundary between supragranular and infragranular cortical layers is visible in the 0.4 mm mean
    b=0 image of the human data and can be segmented from it.
  source: Results, Cerebral cortex, paragraph 1; Figure 5a
  quote: This boundary is also visible in our 0.4 mm isotropic T2-weighted mean b=0 image. We applied a
    semi-supervised deep-learning approach
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-highres-protocol
  criterion: The mean b=0 image, corrected for intensity bias and up-sampled to 0.12 mm, segmented with the
    published network of ref. 28 (Methods, Cortical layer segmentation). The paper gives no accuracy and judges
    by eye (open detail O7). Reproduced when the network returns two continuous layers over the cortex whose
    border follows a change in the b=0 intensity. If the network is not public, a segmentation in the dataset
    is inspected and the deviation recorded.
- id: fig5-layer-ii-band
  statement: Layer II appears as a prominent band of high intra-soma signal fraction just below the outer boundary
    of the supragranular layer, with Layer I in some regions as a slightly lower band at that boundary.
  source: Results, Cerebral cortex, paragraph 2; Figure 5b to 5d
  quote: Layer II was well represented in the intra-soma signal fraction, appearing as a prominent high-signal band
    located immediately below the outer boundary of the segmented supragranular layer ... its influence can still
    be detected in some cortical regions as a subtle, slightly lower-signal band at the outer boundary
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - fig5-supra-infragranular-boundary
  criterion: Soma fraction as in fig4-dgg-srlm-contrast within the layer segmentation. The paper judges by eye in
    prefrontal, motor and visual cortex (open detail O7). Reproduced when a band of higher soma fraction lies just
    under the outer boundary in all three regions; partially reproduced when in one or two. The lower band at the
    boundary is claimed for "some" regions, and one region that shows it is enough; it is reported apart.
- id: fig5-motor-visual-supragranular
  statement: Primary motor cortex has a band of lower intra-soma signal fraction below the high-signal strip, while
    primary visual cortex has a more uniformly high supragranular intra-soma signal fraction.
  source: Results, Cerebral cortex, paragraph 3; Figure 5c and 5d
  quote: we observed a relatively lower intra-soma signal fraction band below the high-signal strip in the primary
    motor cortex, whereas primary visual cortex showed a more uniformly high supragranular intra-soma signal
    fraction
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - fig5-layer-ii-band
  criterion: Soma fraction and layers as in fig5-layer-ii-band, judged by eye in the paper (open detail O7).
    Reproduced when a lower band is seen below the strip in primary motor cortex and none in primary visual cortex;
    partially reproduced when one of the two holds. The supragranular mean and spread of both areas are reported.
- id: fig5-prefrontal-supragranular-lower
  statement: Prefrontal cortex has a heterogeneous but overall lower intra-soma signal fraction in the supragranular
    layers.
  source: Results, Cerebral cortex, paragraph 3; Figure 5b
  quote: prefrontal cortex showed a heterogeneous but overall lower intra-soma fraction in the supragranular layers in
    our data
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - fig5-supra-infragranular-boundary
  criterion: Median supragranular soma fraction per region, fit as in fig4-dgg-srlm-contrast. The comparison is not
    spelled out. Readings (a) lower than primary visual cortex; (b) lower than both primary visual and primary motor
    cortex. Reproduced when one holds in each hemisphere tested; partially reproduced when in one of two. The spread
    ("heterogeneous") is reported.
- id: fig5-infragranular-lower
  statement: Infragranular layers tend to have a lower intra-soma signal fraction than supragranular layers in visual and
    especially motor cortex.
  source: Results, Cerebral cortex, paragraph 4; Figure 5c and 5d
  quote: infragranular layers (V–VI) tended to exhibit lower intra-soma fraction than supragranular layers in visual
    and especially motor cortex in our measurements
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - fig5-supra-infragranular-boundary
  criterion: Median soma fraction of each layer, fit as in fig4-dgg-srlm-contrast. Reproduced when the infragranular
    value is lower in both visual and motor cortex and the difference is larger in motor cortex; partially reproduced
    when it is lower in both without the larger difference, or in one area only.
- id: fig5-prefrontal-layer-difference-small
  statement: In prefrontal cortex the difference between infragranular and supragranular layers is smaller and more
    variable across areas.
  source: Results, Cerebral cortex, paragraph 4; Figure 5b
  quote: In prefrontal cortex, microstructural differences between the infragranular and supragranular layers were
    smaller and more variable across areas
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - fig5-infragranular-lower
  criterion: Difference of layer medians of the soma fraction, as in fig5-infragranular-lower, over all of prefrontal
    cortex and per prefrontal area of the parcellation of refs 50 and 51. Reproduced when the absolute difference in
    prefrontal cortex is smaller than in both visual and motor cortex; partially reproduced when smaller than in one.
    The spread over prefrontal areas is reported; the paper gives nothing to compare it with.
- id: fig6-axon-diameter-regional
  statement: The axon diameter index estimated from the human two-diffusion-time data differs across white-matter
    regions from frontal to occipital.
  source: Results, Mapping axon diameter index; Figure 6d and 6e
  quote: the axon diameter index maps showed the sensitivity of the multi-diffusion-time protocol to differences in
    the axon diameter index across different brain regions
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-multidim-protocols
  criterion: Three-compartment model (cylinder, extra-cellular tensor, dot; ExCaliber in Microstructure.jl) fitted by
    MCMC to the direction-averaged two-diffusion-time data in white matter (open detail O9). The text names H2 as the
    sample with enough SNR for voxel-wise fits. The regions of Fig. 6e and the direction of the variation are not
    stated in the text, and the figure is not available here. Readings of the regions (a) the lobar white matter
    labels of the segmentation, frontal to occipital; (b) equal divisions of the white matter along the
    anterior-posterior axis. The paper gives no test. Reproduced when, under both readings, region medians differ by
    more than the posterior standard deviation of the voxel-wise index (Microstructure.jl returns both); the direction
    is reported. That yardstick is not the paper's and is to be recorded as an assumption.
- id: fig6-axon-diameter-two-times
  statement: The axon diameter index map from two diffusion times is compared with the map from the longer diffusion time
    alone; the paper's earlier simulations found accuracy and precision to improve with several diffusion times.
  source: Methods, Axon diameter index; Figure 6c and 6d
  quote: Synthetic evaluations show that both accuracy and precision improve with high SNR and multiple diffusion-time
    measurements. We demonstrated the estimation of axon diameter index using the human two-diffusion time data in
    comparison to using only the longer diffusion time data
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-multidim-protocols
  criterion: Fits as in fig6-axon-diameter-regional, once with both diffusion times and once with the longer one alone
    (delta/Delta 11.5/25.5 ms). The paper states no result of this comparison in words, and the simulations belong to
    its refs 21 and 26. Reproduced when the median posterior standard deviation of the index over white matter is lower
    with two diffusion times, the reading of "precision" that measured data allow. Accuracy cannot be judged without
    ground truth.
- id: edfig5-prior-concentration-simulation
  statement: On synthetic data for the human high-resolution protocol, training with fewer samples of high extra-cellular
    and dot fractions improves the estimates of soma and neurite fractions and soma radius, for both SANDI and SANDIdot.
  source: Extended Data Fig. 5; Methods, Soma and neurite density imaging (SANDI), paragraph 3
  quote: we constrained the training distributions to improve estimation accuracy for intra-soma and intra-neurite
    fractions
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version); a simulation that needs only its protocol and SNR
  expected:
  - quantity: R, intra-soma fraction, SANDI, uniform concentration
    value: 0.66
    tolerance: 0.066
  - quantity: R, intra-soma fraction, SANDI, lower extra-cellular concentration
    value: 0.83
    tolerance: 0.083
  - quantity: R, soma radius, SANDI, uniform concentration
    value: 0.79
    tolerance: 0.079
  - quantity: R, soma radius, SANDI, lower extra-cellular concentration
    value: 0.89
    tolerance: 0.089
  - quantity: R, intra-soma fraction, SANDIdot, uniform concentration
    value: 0.65
    tolerance: 0.065
  - quantity: R, intra-soma fraction, SANDIdot, lower concentrations
    value: 0.83
    tolerance: 0.083
  criterion: As for edfig6-mte-sandi-simulation, with the human priors and the four-shell protocol (TE 43 ms,
    delta/Delta 10.4/19.5 ms), for SANDI and SANDIdot, each trained with concentration 1.0 for every compartment and
    with 0.3 for the extra-cellular (and dot) one. Reproduced when R is higher under the lower concentration for soma
    fraction, neurite fraction and soma radius in both models and the values are within tolerance; partially reproduced
    when the direction holds and some values are outside. Printed for the neurite fraction, R 0.97 to 0.98 (SANDI) and
    0.84 to 0.94 (SANDIdot).
- id: human-dot-increases-noise
  statement: Including the dot compartment makes the microstructure maps of the human high-resolution data noisier.
  source: Methods, Soma and neurite density imaging (SANDI), paragraph 2
  quote: Including the dot compartment, however, increased noise in the microstructure map of the high-resolution human
    data due to the limited number of b-values
  data: elsewhere
  where: DANDI dandiset 001278 (the paper gives no version)
  depends_on:
  - human-highres-protocol
  criterion: SANDI and SANDIdot fitted by the SANDI recipe to the same 0.4 mm data. The paper gives no measure of noise.
    Readings (a) the median posterior standard deviation of the soma and neurite fractions over gray matter; (b) the
    standard deviation of the fractions within a homogeneous gray matter region. Reproduced when both fractions are
    noisier with the dot compartment under both readings; partially reproduced when under one.
EOF
python tools/claims_check.py claims/gong-2026.yaml paper/*.txt; grep -nP '—|–|\brather\b' claims/gong-2026.yaml; python -c "
import yaml
c=yaml.safe_load(open('claims/gong-2026.yaml'))['claims'];print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')])
from collections import Counter;print(Counter(x.get('data','dataset') for x in c))
ids={x['id'] for x in c};print([d for x in c for d in x.get('depends_on',[]) if d not in ids])"; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/gong-2026.yaml';s=open(p).read()
a='''(Results, High-resolution microstructure mapping, "with the
    addition of a dot compartment")'''
assert a in s
s=s.replace(a,'''(Results, High-resolution microstructure mapping, which says
    it was added)''');open(p,'w').write(s)
E
python tools/claims_check.py claims/gong-2026.yaml paper/*.txt; git status --short | grep -v '^ M tools\|?? tools'
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/gong-2026.yaml` with 39 claims. The quote checker reports 0 problems, and a second reader has not yet checked the file.

**Text read**
- I read bioRxiv preprint version 1 in full (main text, legends, Methods), plus the supplement PDF: Extended Data Figs. 1 to 6 and Tables 1 and 2, read as page images.
- I read the linked package Microstructure.jl at commit 1e53cfb. It has the models and estimators, but not this paper's settings.
- I also searched the later `fiber_template` code (same macaques) for mentions of this paper; no criterion uses it.

**Claims**

| | Count |
|---|---|
| With a quote | 34 |
| With an `inferred` note (values only in the supplement) | 5 |
| With statistics (the paper reports no test, p-value or interval) | 0 |
| With a criterion | 39 |
| With expected values | 12 |

- **Macaque data (17 claims):** 8 use the dataset alone, one of which is a simulation of the macaque protocol. The other 9 are `with_inputs`, because they also need the CIVM template.
- **Human data (22 claims):** these are `elsewhere`, since the paper places the human data in DANDI:001278. That dandiset is not in `papers/datasets/gong-2026.yaml`, so consider listing the paper on it.

**Details the paper leaves open** (O1 to O9 in the opening comment)
- **SNR mask:** whole brain, or white and gray matter only.
- **T2 fit:** all 32 echoes, or without the first; summarised by mean, median or mode. The "typical" macaque is not named, so the readings are any one brain or the average of four.
- **Network design:** the package's automatic architecture, or the one in its SANDI guide.
- **Fixed diffusivities:** soma diffusivity is 2.0 or 3.0 µm²/ms. The symbol fixed to 0.6 is lost in the text, and I read it as neurite parallel diffusivity.
- **Region labels:** the merged CIVM labels are not listed, so the author must choose and list them.
- **Boxplot unit in Fig. 6b:** voxels, or one value per macaque.
- **Comparisons in Fig. 6:** the paper does not say what "larger" motor-cortex cell bodies or a "highlighted" cerebellum are compared with; readings are named in each claim.
- **Dot fraction:** the source data are not stated. The readings are the macaque multi-dimensional, macaque high-resolution or human data.
- **Figures judged by eye:** Figs. 2, 3 and 5 and Extended Data Figs. 2 and 3 have no measure, so any measure would be the author's assumption.
- **Tractography and axon-diameter MCMC settings:** not given. The package's guide has an MCMC example, but nothing covers the tractography settings.

**Inconsistencies in the paper**
- Human high-resolution SNR is about 25 in the text, but 35.2 and 23.4 in the table. Both are named as readings.
- The intermediate macaque Δ is 15.2 ms in the Results and 15 ms in the Methods. Either is accepted.

**Missing**
- **Main-text PDF:** I read Figs. 1 to 6 from their legends and the Results only. The values plotted in Figs. 4 and 6 are not in the file, nor are the regions and direction of the axon-diameter trend in Fig. 6e.
- **Analysis code:** the paper says it "will be available", and I found no repository described as this paper's code.

For three claims the paper gives no usable measure, so I chose one: the white-matter dot-fraction tolerance (0.05), and the posterior-spread comparisons in the two axon-diameter claims. The second reader should look at these first.

## End of run

27 turns, 5 minutes, $2.11 at API prices, result: success.
