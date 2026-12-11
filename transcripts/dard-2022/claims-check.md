# dard-2022 · claims-check · run 48187024673

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i dard; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/dard-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i dard; awk '/^## Reader/{f=1} /^## /&&!/Reader/{if(f)exit} f' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; wc -l claims/dard-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/dard-2022.yaml paper/10.7554-elife.78116.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/dard-2022.yaml"
}
```

```
1	# Claims for Dard, Leprince, Denis, Rao Balappa, Suchkov, Boyce, Lopez, Giorgi-Kurz, Szwagier, Dumont,
2	# Rouault, Minlebaev, Baude, Cossart and Picardo (2022), eLife 11:e78116, on DANDI:000219.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
4	# protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access JATS from Europe PMC (PMC9363116), main text,
7	# figure legends, Materials and methods and Appendix 1, with Supplementary files 1 and 2 (the
8	# session tables, read from the .docx files flattened into the text). The figure source data
9	# (CICADA configuration files and numerical data) and Figure 5-source data 1 (model parameter
10	# table) are not in the text; the model parameters were read from the code instead.
11	#
12	# Code read: CICADA, gitlab.com/cossartlab/cicada at commit 2ef0c25d7da5b69849c663ed56a0033cfe8488ca
13	# (the Software Heritage revision the paper cites), the analyses the Methods name (Population level
14	# PSTH, Activity ratio around epochs, Epochs associated cells, SCE description, Transient frequency);
15	# and the model code, gitlab.com/rouault-team-public/somatic-inhibition at commit
16	# 98b243e4bd38be6bc9addbe86bc750942cb89e21, which holds the rate and LIF models and the experimental
17	# cross-correlogram and movement-duration analysis of Figure 5 (run on DANDI:000219). Neither repo
18	# holds the fits of Figures 1B, 1C, 2C and 2D or the ANOVA and Bonferroni tests (GraphPad Prism,
19	# Methods, Statistics). The values used in CICADA runs are in the configuration files of the source
20	# data, not in the code; where the code default differs from the Methods (SCE surrogates 100 against
[... 708 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -c paper/10.7554-elife.78116.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes (27 claims, 0 problems). Now reading the paper text to check each claim.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.78116.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.78116.txt",
 "offset": 100,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n '^## ' paper/10.7554-elife.78116.txt | sed -n '1,200p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.78116.txt",
 "offset": 219,
 "limit": 155
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.78116.txt",
 "offset": 440,
 "limit": 25
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  for f in paper/*supp2.docx paper/*supp1.docx; do echo "== $f"; python - "$f" <<'EOF'
import sys,zipfile,re
x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
rows=re.findall(r'<w:tr[ >].*?</w:tr>',x,re.S)
for r in rows:
    cells=re.findall(r'<w:tc>.*?</w:tc>',r,re.S)
    print('|'.join(''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>',c)) for c in cells))
EOF
done 2>&1 | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  for f in paper/*supp1.docx paper/*supp2.docx; do echo "== $f"; python - "$f" <<'EOF'
import sys,zipfile,re,collections
x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
rows=[[''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>',c)) for c in re.findall(r'<w:tc>.*?</w:tc>',r,re.S)] for r in re.findall(r'<w:tr[ >].*?</w:tr>',x,re.S)]
s1 = 'supp1' in sys.argv[1]
hdr = rows[1] if s1 else rows[1]
data=rows[2:]
age=None;sub=None;recs=[]
for r in data:
    if s1:
        if r[0]: age=int(r[0])
        if r[1]: sub=r[1]
        recs.append((age,sub,r[2],r[3:]))
    else:
        if r[0]: sub=r[0]
        recs.append((None,sub,r[1],r[2:]))
ages={}
cols=hdr[4:] if s1 else hdr[2:]
vals_off = 1 if s1 else 0
for i,c in enumerate(cols):
    sel=[(a,s) for a,s,ses,v in recs if v[i+vals_off].startswith('Y')]
    byage=collections.Counter(a for a,s in sel)
    print(c, 'n=',len(sel),'N=',len(set(s for a,s in sel)), dict(sorted(byage.items())) if s1 else '')
if s1:
    print('total sessions',len(recs),'mice',len(set(s for a,s,_,_ in recs)),'cells',sum(int(v[0]) for a,s,ses,v in recs))
EOF
done
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker is clean, and the supplementary tables match the counts in the claims file (62 sessions, 35 mice, 33,412 cells; panel columns as described). Now applying corrections.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "    line 635). The code''s default of 100 surrogates (line 115) is shown as a variant; the Methods come\n    first. Per cell, transients",
 "new_string": "    line 635). The code''s default of 100 surrogates (line 115) is shown as a variant; the Methods come\n    first. Cells classified as noise are removed (Methods, Cell-type prediction). Per cell, transients"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "    say the recording duration, the code subtracts invalid times; both readings are run. Sessions are",
 "new_string": "    say the recording duration, the code subtracts invalid times; both readings are run. Cells classified\n    as noise are removed (Methods, Cell-type prediction). Sessions are"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "    difference averaged over cells and sessions of each mouse; median over mice. The sign is open: readings\n    (a) last minus first quarter, (b) first minus last; also (c) the absolute difference. Which 31 mice\n    is not fixed (Supplementary file 2 has no column for this panel; its column 1S 1E marks the 6 sessions\n    of the limb panel F): all mice with movement-free imaging are used and the count reported. Reproduced",
 "new_string": "    difference averaged over cells and sessions of each mouse; median over mice. The sign is open: readings\n    (a) last minus first quarter, (b) first minus last; also (c) the absolute difference. Which 31 mice\n    is not fixed (Supplementary file 2 has no column for this panel; its column 1S 1E marks the 6 sessions\n    of the limb panel F): the 59 sessions of 32 mice marked Y under 1B and 1C in Supplementary file 1\n    (the same set as 1S 1A and 3S 1D in Supplementary file 2) are used, and the count is reported. Reproduced"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "  criterion: Multitaper power spectrum (time-bandwidth product 3, 5 tapers; Methods, In vivo electrophysiology),\n    averaged over the P11 animals; the peak frequency in 4-7 Hz. Reproduced when both peaks are within\n    tolerance.",
 "new_string": "  criterion: LFP downsampled to 1 kHz, band-passed 2-100 Hz (Morlet wavelet filter) and common reference\n    subtracted; multitaper power spectrum (Chronux, time-bandwidth product 3, 5 tapers; Methods, In vivo\n    electrophysiology), averaged over the P11 animals (legend, panel C); the peak frequency in the theta\n    band of 4-7 Hz (legend). The channel (stratum pyramidale or another layer) and the window length of\n    the spectral estimate are open; the pyramidale channel and the whole recording as one window are used,\n    with 10 s windows averaged shown as a variant. Reproduced when both peaks are within tolerance."
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "    through the same procedure. All movement types are combined (Methods, Behavior). Movements of ipsilateral\n    and of contralateral limbs separately, P5-8 sessions (legend: 5 mice, 6 sessions; the sessions marked\n    Y under 1S 1E in Supplementary file 2, which are 6 sessions of 5 mice). Peak is the maximum of the\n    group median PMTH from 0 to 10 s after onset. Chance level is open",
 "new_string": "    through the same procedure. All movement types are combined (Methods, Behavior). Cells classified as\n    noise are removed (Methods, Cell-type prediction). Movements of ipsilateral\n    and of contralateral limbs separately, P5-8 sessions (legend: 5 mice, 6 sessions; the sessions marked\n    Y under 1S 1E in Supplementary file 2, which are 6 sessions of 5 mice). Peak is the maximum of the\n    group median PMTH from 0 to 10 s after onset (the paper does not define it; this is the post-onset\n    half of the window). Chance level is open"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "    through the same procedure. All movement types are combined (Methods, Behavior). Sessions are those\n    marked Y in the column for this panel in Supplementary file 1, with the age it gives (2A); groups",
 "new_string": "    through the same procedure. All movement types are combined (Methods, Behavior). Cells classified as\n    noise are removed (Methods, Cell-type prediction). Sessions are those\n    marked Y in the column for this panel in Supplementary file 1, with the age it gives (2A); groups"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "  criterion: PMTHs (as fig2a and fig2s1a) of movements whose onset falls in REM (active sleep) epochs\n    and in wake epochs of the hypnogram stored in the NWB file, the two sessions of the P5 pup marked\n    Y under 2S 1C in Supplementary file 2. Reproduced when both PMTHs exceed the 95th surrogate percentile\n    (active cells) and the surrogate median (DF/F) within 2 s after onset. The Discussion's smaller wake\n    response (peak of the median PMTH, wake below REM) is reported, not required.",
 "new_string": "  criterion: PMTHs (as fig2a and fig2s1a) of movements whose onset falls in REM (active sleep) epochs\n    and in wake epochs of the hypnogram stored in the NWB file, the two sessions of the P5 pup marked\n    Y under 2S 1C in Supplementary file 2. Reproduced when both PMTHs exceed the 95th surrogate percentile\n    (active cells) and the surrogate median (DF/F) within 2 s after onset, and the peak of the wake median\n    PMTH of active cells is below the REM one (the Discussion's smaller wake response); partially reproduced\n    when both are activated but the wake response is not the smaller."
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "  - quantity: mean change between consecutive groups P5 to P9",
 "new_string": "  - quantity: mean decrease between consecutive groups P5 to P9"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "    have no value and are left out (code lines 561-564). Sessions are those marked Y in the column for\n    this panel in Supplementary file 1, with the age it gives (2B). Movements pooled",
 "new_string": "    have no value and are left out (code lines 561-564). Cells classified as noise are removed (Methods,\n    Cell-type prediction). Sessions are those marked Y in the column for\n    this panel in Supplementary file 1, with the age it gives (2B); for P12 it marks 7 sessions of 5 mice\n    where the legend says three mice, so the mice and movements per group are reported. Movements pooled"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "  statement: The proportion of inhibiting movements (post-movement activity below 40%) is low before P9",
 "new_string": "  statement: The proportion of inhibiting movements (post-movement activity below 40%) is stable before P9"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "    is immobility-associated when its count is at or above the 99th percentile of its shifted counts (Methods,\n    Movement- and immobility-associated cells; cicada_activity_intervals_ratio_analysis.py lines 101-107,\n    416-419, 468).",
 "new_string": "    is immobility-associated when its count is above the 99th percentile of its shifted counts (Methods,\n    Movement- and immobility-associated cells; cicada_activity_intervals_ratio_analysis.py lines 101-107,\n    416-419, 468); the code's at-or-above comparison is shown as a variant."
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "  criterion: 'Shown in the paper by example images only, with no measure. Judged on the axon-GCaMP and\n    tdTomato imaging of GAD1-Cre pups: reproduced when the mean image of every stratum pyramidale field\n    of view before P9 shows no axonal arbor that pyAMNESIA skeletonisation (Methods, Axon segmentation)\n    segments, while P9-10 fields do.'",
 "new_string": "  criterion: 'Shown in the paper by example images only (Figure 4-figure supplement 1, Video 7), with no\n    measure. Judged as the paper shows it, on the mean images of the stratum pyramidale fields of view\n    of GAD1-Cre pups (axon-GCaMP6s and tdTomato): reproduced when no fluorescent axonal signal is visible\n    in the pyramidal layer before P9 while it is at P9-10. The paper did not run pyAMNESIA for this; its\n    skeletonisation (Methods, Axon segmentation) on the same images is shown as a variant, an assumption.'"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "    frame interval of lag zero and its |A| less than half that of P9-12.'",
 "new_string": "    frame interval of lag zero and its |A| less than half that of P9-12. The one-frame and one-half bounds\n    are choices of this file, as the paper gives no threshold for symmetric and centred.'"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "    416-419, 468); the code's at-or-above",
 "new_string": "    416-419, 468); the code''s at-or-above"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "- id: fig1s1f-limb-movements-both-sides",
 "new_string": "- id: fig1s1c-esw-bilateral-synchrony\n  statement: eSWs remain synchronised between the two hippocampi, with a short delay between hemispheres\n    (cross-correlogram peak at 0.087 ± 0.027 s, described in the text as a 12 ms delay).\n  source: Results, Progressive evolution of CA1 neuronal dynamics, paragraph 1; Figure 1-figure supplement\n    1C, top right\n  quote: eSW synchronization between hemispheres was preserved ( Valeeva et al., 2019b ) but with a 12\n    ms delay between the two hemispheres (peak at 0.087 ± 0.027 s\n  expected:\n  - quantity: lag of the ipsilateral-contralateral eSW cross-correlogram peak\n    value: 0.087\n    tolerance: 0.027\n    unit: s\n  criterion: 'eSWs detected as in fig1s1c-esw-not-changed-by-window; cross-correlogram of the ipsilateral\n    and contralateral eSW timestamps with 10 ms bins (Methods, In vivo electrophysiology). The paper gives\n    two values for the delay, 12 ms and a peak at 0.087 s; readings (a) the peak lag is 0.087 s within\n    the stated ± 0.027 s; (b) the peak lag is 12 ms within one 10 ms bin. The sign convention and whether\n    the lag is averaged over pups are open; the absolute lag of the cross-correlogram pooled over the 6\n    pups and the mean of per-pup peak lags are both reported. Reproduced when the cross-correlogram has\n    a clear peak near zero (synchrony) and its lag matches under one reading.'\n- id: fig1s1f-limb-movements-both-sides"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dard-2022.yaml",
 "old_string": "    pups and the mean of per-pup peak lags are both reported. Reproduced when the cross-correlogram has\n    a clear peak near zero (synchrony) and its lag matches under one reading.'",
 "new_string": "    pups and the mean of per-pup peak lags are both reported. Reproduced when the lag of the cross-correlogram\n    maximum matches under one reading.'"
}
```

```
The file claims/dard-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the checks entry.

**Agent calls Bash**

```bash
cd  grep -rn "checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); [ -n "$f" ] && sed -n '/^checks:/,$p' "$f" | head -20
```

```
claims/adams-2017.yaml:423:checks:
claims/aimon-2019.yaml:578:checks:
claims/aksenov-2026.yaml:578:checks:
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/dard-2022.yaml <<'EOF'
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1b-sce-fraction-decreases, fig1c-transient-frequency-minimum-p10, fig1s1f-limb-movements-both-sides, fig2a-pmth-switch-at-p9, fig2b-post-movement-activity. The criteria did not say which cells; Methods, Cell-type prediction, says noise cells were removed from further analysis. Added.
  - fig1s1e-activity-stable. The criterion selected "all mice with movement-free imaging", a selection the paper does not make (the stability analysis does not use movement). Now uses the 59 sessions of 32 mice of Supplementary file 1 columns 1B and 1C, the closest set to N = 31, and reports the count.
  - fig1s1c-theta-peak-p11. The criterion left out the LFP preprocessing of the Methods (1 kHz, 2-100 Hz wavelet band-pass, common reference) and did not name the channel and the spectral window length as open. Added, with a standard choice and a variant.
  - fig2s1c-rem-and-wake-movements. The statement includes the smaller wake response (Discussion, paragraph 1) but the criterion only reported it. Now required for full reproduction, partial without it.
  - fig2b-post-movement-activity. The 3.1 percentage point value is a decrease (Results); the quantity was named a change, beside a signed -13.5. Renamed. Added that Supplementary file 1 marks 5 P12 mice for 2B while the legend says three.
  - fig2c-inhibiting-movements-sigmoid. Statement said the proportion is low before P9; the paper says stable. Changed to stable.
  - fig2d-immobility-cells-sigmoid. The criterion used at-or-above the 99th percentile; the Methods say above. The Methods come first; the code's comparison is now a variant.
  - fig4s1-no-axonal-signal-before-p9. The criterion judged absence by pyAMNESIA segmentation, which the paper did not apply to these images. Now judged on the mean images as the paper shows them, with pyAMNESIA as a variant.
  - fig5c-crosscorrelogram-asymmetry. The one-frame and one-half bounds for symmetric and centred are not from the paper; the criterion now says they are this file's choices.
  - fig1s1f-limb-movements-both-sides. The 0 to 10 s window for the peak is not defined in the paper; now said so.
  - fig1s1c-esw-bilateral-synchrony. Added. The bilateral eSW synchrony and delay (Results, paragraph 1, and Figure 1-figure supplement 1C) had no claim.
  - Open. fig1s1c-esw-bilateral-synchrony. The text gives a 12 ms delay and a peak at 0.087 s; both are kept as readings.
  - Open. fig2s1b-twitches-complex-no-difference. The paper names no test for this absence; the Mann-Whitney test is an assumption, declared as one.
  - Open. fig1s1e-activity-stable. Which 31 mice the paper used cannot be found from the supplementary tables.
  - Open. The CICADA and somatic-inhibition code line references and model parameters were not checked against the repositories in this check.
  - Open. The paper's statement of a slight increase in LFP power below 20 Hz (Results, paragraph 1) has no claim; the paper gives no number or test for it.
EOF
python tools/claims_check.py claims/dard-2022.yaml paper/10.7554-elife.78116.txt; grep -nP '—|\brather\b' claims/dard-2022.yaml; python -c "
import yaml,re;d=yaml.safe_load(open('claims/dard-2022.yaml'))
print(len(d['claims']))"
```

Result: not kept, because it reads the paper's text.

**Agent**

I checked `claims/dard-2022.yaml` against the paper and corrected it. The file is ready for an attempt.

**Checker:** before my edits it reported `27 claims, 27 quotes, 7 statistical values, 0 problems`. After them it reports `claims/dard-2022.yaml: 28 claims, 28 quotes, 7 statistical values, 0 problems`.

I also read Supplementary files 1 and 2. They give exactly 62 sessions, 35 mice and 33,412 cells, and their counts per panel agree with the figure legends, with two exceptions noted below.

**Changes, by claim:**
- **Cell selection** (fig1b-sce-fraction-decreases, fig1c-transient-frequency-minimum-p10, fig1s1f-limb-movements-both-sides, fig2a-pmth-switch-at-p9, fig2b-post-movement-activity): the criteria now say cells classified as noise are removed, which the Methods (Cell-type prediction) state.
- **fig1s1e-activity-stable:** the criterion restricted the analysis to "mice with movement-free imaging", which the paper never says. It now uses the 59 sessions from 32 mice in the 1B/1C columns of Supplementary file 1 and reports the count.
- **fig1s1c-theta-peak-p11:** added the Methods' LFP preprocessing (downsampling, band-pass, common reference). The recording channel and the spectral window length are now named as open, with a default and a variant.
- **fig2s1c-rem-and-wake-movements:** the statement includes the smaller response after wake movements, from the Discussion. The criterion only reported it; it is now required for a full result.
- **fig2b-post-movement-activity:**
  - The 3.1 value is renamed a mean decrease, as the paper describes it.
  - The criterion notes that Supplementary file 1 marks 5 P12 mice where the legend says three.
- **fig2c-inhibiting-movements-sigmoid:** the statement said the proportion is "low" before P9; the paper says "stable". Changed to "stable".
- **fig2d-immobility-cells-sigmoid:** the threshold is now "above" the 99th percentile, as the Methods say. The code's "at or above" is a variant.
- **fig4s1-no-axonal-signal-before-p9:** the criterion judged absence with pyAMNESIA segmentation, which the paper did not use for this. It is now judged on the mean images, as the paper shows them, with pyAMNESIA as a variant.
- **fig5c-crosscorrelogram-asymmetry:** the bounds for "symmetric and centred" are now labelled as this file's own choices, since the paper gives none.
- **fig1s1f-limb-movements-both-sides:** the criterion now says the paper does not define the 0 to 10 s window used for the peak.
- **Added fig1s1c-esw-bilateral-synchrony:** the paper reports that early sharp waves (eSWs) stay synchronised between the two hippocampi, with a delay, and no claim covered it.

**Open:**
- The text gives the eSW delay two ways, "12 ms" and "peak at 0.087 s". Both are kept as readings.
- fig2s1b-twitches-complex-no-difference: the paper names no test for this "no difference" claim. The Mann-Whitney test in the criterion is an assumption, and the file says so.
- fig1s1e-activity-stable: the supplementary tables do not show which 31 mice the paper used.
- I did not check the code line references (CICADA and the somatic-inhibition model code) or the model parameters against the repositories.
- The paper's slight increase in LFP power below 20 Hz has no claim, because the paper gives no number or test for it.

I added the checks entry with `ready: true`. Nothing was committed or pushed.

## End of run

32 turns, 3 minutes, $1.63 at API prices, result: success.
