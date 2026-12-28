# gong-2026 · claims-check · run 52311943897

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims/gong-2026.yaml; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/gong-2026.yaml "$f"; done; grep -n -A60 'Reader' docs/protocol.md | head -220
```

**Agent calls Read**

```json
{
 "file_path": "claims/gong-2026.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Gong et al. (2026), bioRxiv preprint doi:10.64898/2026.02.18.705310, "Multi-dimensional
2	# diffusion MRI at ultra-high gradient strength for mapping axonal architecture and microstructure
3	# in the primate brain", on dandiset 001372.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. Preprint version 1, full text from the bioRxiv JATS XML (main text, figure legends,
8	# Methods), and the supplement PDF (Extended Data Figures 1 to 6, Extended Data Tables 1 and 2),
9	# whose pages were all read as images. The PDF of the main text is not under paper/, so main
10	# Figures 1 to 6 were read from their legends and the Results only. The values plotted in Fig. 4
11	# and Fig. 6 (boxplots, axon diameter index by region) are therefore not in this file. Extended
12	# Data items are only in the supplement PDF, which the quote checker does not read; claims that
13	# rest on them alone carry an `inferred` note in place of a quote.
14	#
15	# Code read. The paper says its own analysis code "will be available at" github.com/lincbrain, an
16	# organisation page. No repository there is named by the paper, and none listed on 2026-12-28 is
17	# described as this paper's analysis code. The linked package Microstructure.jl was read
18	# (github.com/Tinggong/Microstructure.jl, commit 1e53cfb48600ea2233259594c97ee999fba36039). It
19	# holds the models (SANDI, SANDIdot, MTE_SANDI, ExCaliber), the neural network and MCMC
20	# estimators, the direction average and the SNR estimate, with demonstrations on other data. It
[... 856 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.02.18.705310.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 100,330p docs/protocol.md; which pdftotext pdftoppm; python -c "import fitz" ; python -c "import pypdf"; python -c "import pypdfium2"; grep -ln "^checks:" claims/*.yaml | head -3
```

```
numbers the attempt must match, with tolerances, stay in `expected`.
     Record only tests whose result is the finding. A significance threshold
     used to select or count units, cells or pairs ("238 of 288 neurons were
     better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
     interval, or the stated spread); otherwise 10% of the reported value.
     For a reported range ("2 to 13%"), the claim holds inside the range
     widened by 10% of each bound. Give the reason for any other tolerance.
   - `criterion`: how the claim will be judged, for any claim that is not
     settled by its expected values alone ("similar", "many", "tended to").
     It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
     form the denominator, which subset is meant), list in the criterion the
     readings the paper's text plausibly allows, before the analysis. The
     claim is reproduced if the result matches under any of them. The
     notebook shows every reading, the notes say which ones match, and the
     ambiguity is recorded as a deviation.
[... 226 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.02.18.705310.supp-media-1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  for f in alasfour-2024 allen-2026 alonso-2020; do sed -n '/^checks:/,$p' claims/$f.yaml | cut -c1-600 | head -45; echo ----; done; grep -n "inferred\|quote\|expected\|elsewhere\|checks" tools/claims_check.py | head -60
grep -hE "under any|under one reading|under all|all readings|every reading" claims/*.yaml | grep -v gong | head -20
mkdir -p $TMPDIR/ms && cd $TMPDIR/ms && timeout 120 git clone -q https://github.com/Tinggong/Microstructure.jl.git . && git checkout -q 1e53cfb48600ea2233259594c97ee999fba36039 && git log -1 --format='%H %cd' && ls -R src docs | head -60
```

```
checks:
- date: 2026-11-10
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig2-rois-three-bands, fig2-inferior-temporal-all-bands, fig2-beta-temporal-only, fig2-single-band-rois. Removed the statistics entries (t-test against finite chance, BH FDR at 0.01); the threshold marks which features count as above chance (Figure 2 legend), a method and not a result. The criteria keep it through M6.
  - fig5-gamma-higher-talking, fig5-theta-alpha-lower-talking, fig5-pre-postcentral. Removed the statistics entries (t-test of the mean difference against zero, BH FDR at 0.01); the threshold selects the consistent features whose signs are counted (Figure 5 legend), a method and not a result. The criteria keep it through M8.
  - table1-participants. Removed the rule that 13 of the 15 minute values suffice; the paper gives no such threshold, so every value must now be within tolerance.
  - fig6-sign-consistency. The tolerance of 0.9 allowed only 9 while the criterion accepted 8 to 10. Set the tolerance to 1 (10% of 9 rounded to a whole combination) and gave the reason.
  - Header O4. The SD of the channel was fixed as the whole recording, called a standard choice; it can change which blocks are dropped, so the readings (whole recording, the day's recording) are now named.
  - Header O10, anova-roi-band-effects, anova-no-interaction. The ANOVA's observations are not given (Methods 2.2); named fold accuracies and participant means as readings. The absence claim is judged on fold accuracies with type II sums of squares, marked as resting on an assumption, with the others as variants. Said that p < 0.001 for a printed 0 is this file's reading.
  - fig5-pre-postcentral. The criterion cited Discussion paragraph 2 for the alpha sign; that paragraph gives theta and gamma only. The alpha sign is cited to Results 3.1 paragraph 6.
  - fig7-exceeds-group. The comparison of Figure 7 with Figure 2 was fixed one way; the paper does not say which values are compared. Added a 
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ms; grep -n "std\|mean(\|corrected\|function" src/dMRI.jl | head -40; grep -n "normalize_smt" -A25 src/dMRI.jl | head -70; ls src; grep -rn "SANDIdot\|MTE_SANDI\|ExCaliber" src --include=*.jl | head -30; grep -n "Base.@kwdef" -A14 src/models.jl | head -230
```

```
1:# I/O functions for images and protocols
2:# Including functions to fit measurements to spherical harmonic bases
41:function dMRI(mri::MRI)
56:function dmri_read(imagefile::String, infiles::String...)
66:function dmri_read_times(mri::MRI, infiles::Tuple{Vararg{String}})
84:function dmri_read_times!(dmri::dMRI, infiles::Tuple{Vararg{String}})
113:function dmri_read_time(infile::String)
149:Return a Protocol Type object from a b-table file generated from spherical_mean function.
177:#function Protocol(bval::SVector{<:Any,Float64}, techo::SVector{<:Any,Float64}, tdelta::SVector{<:Any,Float64}, tsmalldel::SVector{<:Any,Float64})
182:function Protocol(
195:function Protocol(
211:function Protocol(dmri::dMRI)
225:function Protocol(infile::String)
266:This function estimates the Spherical Harmonic (SH) coefficents of the input DW images using linear least squares 
299:function spherical_fit(
329:function spherical_fit(
344:function spherical_fit(
384:function spherical_fit(dmri::dMRI, brainmask::MRI, Lmax::Int, tissuetype::String)
482:The real SH basis functions are used to be compatible with the SMI matlab toolbox and MRtrix3;
485:function real_spherical_harmonic(l::Int, m::Int, θ::AbstractFloat, ϕ::AbstractFloat)
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ms; cat src/estimators_nn.jl src/*nn*.jl 2>/dev/null | head -330; cat docs/src/guide/5_sandi.md | head -170; sed -n 1,140p docs/src/guide/2_two_stage_MCMC.md; grep -n "Sphere\|diff" -B1 -A6 src/compartments.jl | sed -n 1,90p
```

```
using ProgressMeter
using Flux, Distributions, Random, Statistics

export NetworkArg,
    TrainingArg,
    prepare_training,
    create_mlp,
    sigma_level,
    generate_samples,
    train_loop!,
    training,
    test,
    save_mlp,
    load_mlp,
    nn_estimate,
    save_nn_maps,
    losses_rmse,
    losses_corr,
    losses_rmse_kl,
    losses_rmse_corr,
[... 710 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/gong-2026.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''#    (b) the same without the first echo; summary by mean, median or mode over voxels.
''','''#    (b) the same without the first echo; summary by mean or median over voxels. The mode is not a
#    reading. In the histograms of Extended Data Fig. 1C the peaks lie near 32 ms (macaque white
#    matter), 55 and 64 ms (human white and gray matter), read by eye, below the 37, 58 and 72 ms of
#    the table.
''')
r('''#    Training defaults of TrainingArg (batch 128, Adam 0.001, 100 epochs, 20% validation).
''','''#    Training defaults of TrainingArg (batch 128, Adam 0.001, 100 epochs, 20% validation). Whether the
#    training noise has one level or a spread is not said; the package's sigma_level draws it from a
#    normal distribution centered on 1 / mean SNR, with limits from the 5th and 95th percentiles.
''')
r('''# measurements averaged. Open details O3 and O4 apply.
''','''# measurements averaged, for MTE-SANDI those at the shortest TE (Methods, Multi-TE SANDI, paragraph 3).
# Open details O3 and O4 apply.
''')
r('''  statement: The intra-soma fraction from multi-TE SANDI is highest in the cerebellum, as expected from its
    densely packed small cells.
''','''  statement: The intra-soma fraction map from multi-TE SANDI highlights the cerebellum, which the paper reads
    as its densely packed cells and smaller cell bodies.
''')
r('''    Reproduced when motor cortex is larger in every macaque under one reading; partially reproduced
    when in most.
''','''    Reading (b) is part of (a) and is the weaker. Reproduced when motor cortex is larger in every
    macaque under (a) or (c); partially reproduced when in most macaques under (a) or (c), or in every
    macaque under (b) alone.
''')
r('''    at least three; not reproduced otherwise. The interquartile ranges per ROI and macaque, and the
    single-TE parameters, are reported.
''','''    at least three; not reproduced otherwise. "Consistent variabilities" could also mean the spread
    within each ROI. The paper gives no measure for that either, so the interquartile ranges per ROI
    and macaque are reported and do not decide the outcome. The single-TE parameters are reported.
''')
r('''    Hb1, whose mean''','''    Hb1, whose mean''') if '    Hb1, whose mean' in s else None
r('''  - human-highres-protocol
  criterion: Temporal SNR as in macaque-highres-snr (open detail O1)''','''  - human-highres-protocol
  expected:
  - quantity: mean temporal SNR, average of the two hemispheres, reading (a), the text
    value: 25
    tolerance: 2.5
  - quantity: mean temporal SNR, Ha1 (H1), reading (b), the table
    value: 35.2
    tolerance: 3.52
  - quantity: mean temporal SNR, Hb1 (H2), reading (b), the table
    value: 23.4
    tolerance: 2.34
  criterion: Temporal SNR as in macaque-highres-snr (open detail O1)''')
ex='  expected:\n'
for h,vs in (('Ha1 (H1)',[39.4,30.8,61.6,65.8,54.4,46.6]),('Hb1 (H2)',[60.9,45.4,68.5,46.1,43.6,32.8])):
    for i,v in enumerate(vs,1):
        ex+=f'  - quantity: mean temporal SNR, {h}, S{i}\n    value: {v}\n    tolerance: {round(v*.1,2)}\n'
r('''  - human-multidim-protocols
  criterion: Temporal SNR as in macaque-highres-snr, for''','''  - human-multidim-protocols
'''+ex+'''  criterion: Temporal SNR as in macaque-highres-snr, for''')
r('''  criterion: As for macaque-hippocampal-tracts, with ROIs from the manual hippocampal annotation of the human
    data (Methods, Hippocampal subfield annotation).
''','''  criterion: As for macaque-hippocampal-tracts, with ROIs from the manual hippocampal annotation of the human
    data (Methods, Hippocampal subfield annotation). That annotation has no entorhinal cortex, which the
    cingulate bundle needs; it is taken from the FreeSurfer segmentation (Methods, Brain segmentation), as
    an assumption, since the paper does not say which segmentation gave it.
''')
r('''  criterion: The mean b=0 image, corrected for intensity bias and up-sampled to 0.12 mm, segmented with the
    published network of ref. 28 (Methods, Cortical layer segmentation).''','''  criterion: The mean b=0 image, corrected for intensity bias and up-sampled to 0.12 mm, segmented with the
    published network of ref. 28 (Methods, Cortical layer segmentation). The Results print the
    supragranular layers as "layer I-VI", read as I to IV since the infragranular ones are V and VI.''')
r('''    spelled out. Readings (a) lower than primary visual cortex; (b) lower than both primary visual and primary motor
    cortex. Reproduced when one holds in each hemisphere tested; partially reproduced when in one of two. The spread
    ("heterogeneous") is reported.
''','''    spelled out, but the sentence follows ones on both primary motor and primary visual cortex and begins "In
    comparison". Readings (a) lower than primary visual cortex; (b) lower than both. Reading (b) contains (a) and is
    the one the paragraph supports. Reproduced when (b) holds in each hemisphere tested; partially reproduced when
    only (a) does, or (b) in one of two. The spread ("heterogeneous") is reported.
''')
r('''  quote: we constrained the training distributions to improve estimation accuracy for intra-soma and intra-neurite
    fractions
''','''  inferred: Stated in the legend of Extended Data Fig. 5 in the supplement ("For both SANDI and SANDIdot, incorporating
    prior information of low extra-cellular and dot signal fractions improved the estimation of the
    intra-soma/intra-neurite signal fraction and soma radius"), with the numbers printed above its panels. The main
    text gives only the aim, to improve the two fractions, and cites the figure.
''')
def q(n,v,t): return f'  - quantity: R, {n}\n    value: {v}\n    tolerance: {t}\n'
L='lower extra-cellular concentration'
r('''  - quantity: R, intra-soma fraction, SANDIdot, lower concentrations
    value: 0.83
    tolerance: 0.083
''',q('intra-soma fraction, SANDIdot, lower concentrations',0.83,0.083)
 +q('soma radius, SANDIdot, uniform concentration',0.7,0.07)+q('soma radius, SANDIdot, lower concentrations',0.86,0.086)
 +q('intra-neurite fraction, SANDI, uniform concentration',0.97,0.097)+q('intra-neurite fraction, SANDI, '+L,0.98,0.098)
 +q('intra-neurite fraction, SANDIdot, uniform concentration',0.84,0.084)+q('intra-neurite fraction, SANDIdot, lower concentrations',0.94,0.094))
r('''Printed for the neurite fraction, R 0.97 to 0.98 (SANDI) and
    0.84 to 0.94 (SANDIdot).
''','''The mean absolute errors are
    reported against the printed ones, uniform then lower. SANDI, soma fraction 0.14 and 0.1, neurite fraction 0.03
    and 0.03, radius 1.13 and 0.74 um. SANDIdot, 0.11 and 0.1, 0.08 and 0.06, 1.39 and 0.86 um.
''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-28
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header O2 (macaque-t2-wm-gm, human-t2-wm-gm). Removed the mode as a summary of T2; the histogram peaks of Extended Data Fig. 1C lie below the table's values for macaque white matter and both human tissues, so the table does not give modes.
  - Header O3. Added that the spread of the training noise is not given, with the package's default (sigma_level in estimators_nn.jl), since it can change the simulated R and errors.
  - Header, SANDI recipe. Added that the noise for MTE-SANDI is set at the shortest TE, as Methods, Multi-TE SANDI, paragraph 3 says.
  - fig6-cerebellum-soma-fraction. The statement said "highest"; the paper says the map "highlighted the cerebellum". Restated; the criterion already names higher than elsewhere as a reading.
  - fig6-motor-soma-radius. Reading (b), larger than frontal cortex, is contained in (a), so accepting any reading made (a) void. (b) alone now gives partially reproduced.
  - fig6-consistent-across-macaques. Named the other meaning of "consistent variabilities", the spread within each ROI, as reported and not deciding.
  - human-highres-snr, human-multidim-snr. Added the values of the text and of Extended Data Table 1 to expected (10%); they stood only in the criteria.
  - human-hippocampal-tracts. The manual annotation cited for the ROIs has no entorhinal cortex (Methods, Hippocampal subfield annotation); its source is now named as an assumption.
  - fig5-supra-infragranular-boundary. Noted that the Results print the supragranular layers as I-VI, read as I to IV.
  - fig5-prefrontal-supragranular-lower. Reading (a) is contained in (b), so accepting either made (b) void. The paragraph compares with both motor and visual cortex, so (b) now decides and (a) alone is partial.
  - edfig5-prior-concentration-simulation. The quote gave the aim for two fractions and not the finding, which is in the supplement legend; replaced by an inferred note. Added the printed R of the soma radius (SANDIdot) and of the neurite fraction (both models) to expected, as the criterion judges them, and the printed errors to the criterion.
  - Open. The main-text PDF is not under paper/, so Figures 1 to 6 could not be seen. The boxplots of Fig. 6b, the regions and direction of Fig. 6e and the distributions of Fig. 4 were not checked, and claims on them rest on text and legends.
  - Open. The paper's text (about 25) and Extended Data Table 1 (35.2 and 23.4, mean 29.3) disagree on the human high-resolution SNR; both are kept as readings.
  - Open. The symbol of the diffusivity fixed to 0.6 um2/ms is lost in the text; the reading in O4 agrees with the package default and with Extended Data Fig. 5 and 6 and is not proved by the paper.
  - Open. The topographic rules of macaque-internal-capsule-topography are in ref. 24 and not in the paper, so that half of the statement is reported and not judged.
  - Open. Several criteria use this file's own rules where the paper judges by eye or gives no measure (every macaque in the Fig. 6 claims, three of five parameters in fig6-consistent-across-macaques, the posterior standard deviation in the axon diameter claims, the gray matter regions in fig4-alveus-fimbria-neurite). An outcome that turns on one rests on an assumption.
  - Open. The Methods sentence that the dot compartment "did not affect estimation accuracy" for datasets with more b-values has no claim; the paper shows no data or measure for it.
  - Checked, unchanged. Every quote, protocol value and SNR value against the text and Extended Data Fig. 1 and Tables 1 and 2; the printed R and errors of Extended Data Fig. 5 and 6; the statements on Microstructure.jl against the cited commit (SNR, normalization, model defaults, network and training defaults, SANDI and MCMC guides). The repositories under github.com/lincbrain were not read again.
'''
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/gong-2026.yaml paper/10.64898-2026.02.18.705310.txt; grep -n "—\|[Rr]ather" claims/gong-2026.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/gong-2026.yaml'))
print(all(isinstance(x,str) for x in d['checks'][0]['changes']),len(d['claims']))
for c in d['claims']:
  for e in c.get('expected',[]):
    if abs(e['tolerance']-.1*e['value'])>.006*max(1,e['value']/10): print(c['id'],e)
E
git status --short claims paper; rm -rf $TMPDIR/ms $TMPDIR/e.py
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/gong-2026.yaml: 39 claims, 33 quotes, 0 statistical values, 0 problems`. It was also clean before my edits, with 34 quotes.

**Ready:** yes. The entry is under `checks` with `ready: true`. No ids changed, and nothing was committed.

## Changes
- **T2 claims (header O2):** I removed "mode" as a way to summarise T2. The histogram peaks in Extended Data Fig. 1C sit below the table's values for macaque white matter and both human tissues.
- **Header O3 and SANDI recipe:** I named the spread of the training noise as an open detail. I also added that MTE-SANDI noise is set at the shortest TE, as the Methods say.
- **`fig6-cerebellum-soma-fraction`:** the statement said "highest", but the paper says the map "highlighted" the cerebellum. I restated it.
- **`fig6-motor-soma-radius` and `fig5-prefrontal-supragranular-lower`:** one reading contained the other, so the weaker one alone was enough to pass. The weaker reading alone now gives only a partial result.
- **`fig6-consistent-across-macaques`:** I named the second meaning of "consistent variabilities" (spread within each ROI). It is reported and does not decide the outcome.
- **`human-highres-snr` and `human-multidim-snr`:** the paper's values are now under `expected`.
- **`human-hippocampal-tracts`:** the manual annotation has no entorhinal cortex, so taking it from the FreeSurfer segmentation is now marked as an assumption.
- **`fig5-supra-infragranular-boundary`:** I noted that the paper's "layer I-VI" is read as I to IV.
- **`edfig5-prior-concentration-simulation`:** the quote gave only the aim, so an `inferred` note citing the supplement legend replaces it. I added the missing R values to `expected` and the printed errors to the criterion.

## Still open
- **Main figures:** the main-text PDF is not under `paper/`, so Figures 1 to 6 could not be checked.
- **Human high-resolution SNR:** the text says about 25, but the table gives 35.2 and 23.4. Both are kept as readings.
- **Fixed diffusivity:** the symbol for the value fixed at 0.6 µm²/ms is lost in the text. The file's reading is supported but not proven.
- **Internal capsule topography:** the rules are only in ref. 24, so agreement with them is reported and not judged.
- **Criteria without a paper measure:** several use the file's own rules, so outcomes that turn on them rest on assumptions.
- **Dot compartment:** the remark that it "did not affect estimation accuracy" with more b-values has no claim, because the paper shows no data for it.
- **Code:** I checked the Microstructure.jl statements against the cited commit. I did not re-read the lincbrain repositories.

## End of run

10 turns, 2 minutes, $1.22 at API prices, result: success.
