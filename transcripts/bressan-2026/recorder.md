# bressan-2026 · recorder · run 48549541518

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py bressan-2026; ls transcripts/bressan-2026/; wc -c attempts/bressan-2026-01.yaml claims/bressan-2026.yaml transcripts/bressan-2026/*; grep -n -A15 '"001790"' targets/dandisets.json
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [001790](https://dandiarchive.org/dandiset/001790) | [Bressan et al. 2026](https://doi.org/10.1177/0271678x261492627) | 8 | 3 | 4 | 4 (+3) | [`bressan-2026`](entries/bressan-2026) |
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 9082,9100p targets/dandisets.json; for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; head -5 docs/pilot-notes/knierim-2000-02.md; ls summaries | head -3; cat summaries/$(ls summaries | head -1)
```

```
<persisted-output>
Output too large (35.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/57238fc7-c1e5-475c-a695-b03bedfeead6/tool-results/bm33vxakt.txt

Preview (first 2KB):
     "title": "Visual gamma stimulation causes prolonged enhancement of low-frequency blood flow oscillations across superficial cortical regions in mice",
     "relation": "IsDescribedBy",
     "resource_type": null,
     "preprint": false,
     "source": "description"
    }
   ],
   "catalystneuro": []
  },
  {
   "dandiset": "001791",
   "name": "Voltage dynamics of cortical dendrites in vivo",
   "published_version": "0.260424.0313",
   "asset_count": 44,
   "size_gb": 38.36,
   "data_standards": [
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/bressan-2026/author-report.md transcripts/bressan-2026/author-revise-1-report.md transcripts/bressan-2026/author-revise-2-report.md transcripts/bressan-2026/verifier-1-report.md transcripts/bressan-2026/verifier-2-report.md transcripts/bressan-2026/claims-report.md transcripts/bressan-2026/claims-check-report.md transcripts/bressan-2026/answer-report.md transcripts/bressan-2026/author-answers-report.md
```

```
<persisted-output>
Output too large (38.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/57238fc7-c1e5-475c-a695-b03bedfeead6/tool-results/bntl9e0mi.txt

Preview (first 2KB):
I did steps 1 to 6 of the Author protocol on DANDI:001790, pinned at 0.260921.2038, the only published version. The entry passes `check` with 0 errors, and `run` executes the notebook in 97 s from a clean environment. The verifier's package is in `executed/bressan-2026/handover/`. Nothing was committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1e-peak-frequency | not reproduced: the Control Baseline spectrum peaks at 2.57 Hz under both of the criterion's frequency ranges; below 1 Hz all eight spectra peak at 0.26 to 0.32 Hz |
| fig2d-control-stim-005hz-peak | not reproduced, assumed (peak at 0.065 Hz with the Stim hour; it reproduces with three 200 s segments) |
| figs5-fft-peak | not reproduced |
| fig2b-bfi-no-change | reproduced |
| fig2b-bfi-trends | reproduced |
| fig3b-sex-bfi | partially reproduced (-0.0455 against -0.04 ± 0.005, p = 0.009) |
| fig3c-genus-stim-vs-baseline | partially reproduced, assumed (0.118, p = 0.048, against 0.26) |
| fig3c-genus-vs-control-stim | reproduced, assumed (0.29, p < 1e-4 under every reading) |
| fig3c-drop-stim-to-0min | not reproduced, assumed (-0.06, p = 0.39) |
| fig3c-genus-30min-vs-baseline | reproduced, assumed (0.172, p = 0.004) |
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/bressan-2026-01.yaml
```

```
<persisted-output>
Output too large (55.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/57238fc7-c1e5-475c-a695-b03bedfeead6/tool-results/b3gmb2jp4.txt

Preview (first 2KB):
schema_version: 3
id: bressan-2026-01
datasets:
- archive: dandi
  id: "001790"
  version: 0.260921.2038
  doi: 10.48324/dandi.001790/0.260921.2038
  relation: primary
paper: doi:10.1177/0271678x261492627
date: 2026-12-10
entry: bressan-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE '^\s*(- )?(id|text|figure|location|source|central|statement|section):' claims/bressan-2026.yaml | head -80; head -30 claims/bressan-2026.yaml
```

```
90:- id: fig1e-peak-frequency
91:  statement: The wavelet spectrum of cortical blood flow shows a peak near 0.25 to 0.3 Hz,
93:  source: Results, paragraph 1 (Figure 1E); Results, paragraph 3 (Figure 2D); Discussion,
114:- id: fig2d-control-stim-005hz-peak
115:  statement: During Control stimulation the spectrum has an additional peak around 0.05 Hz,
117:  source: Results, paragraph 3 (Figure 2D); Discussion, paragraph 5
130:- id: figs5-fft-peak
131:  statement: The peak frequency of blood flow oscillations found with a fast Fourier transform
133:  source: Results, paragraph 3 (Supplementary Figure S5, not in the text read); Discussion,
153:- id: fig2b-bfi-no-change
154:  statement: Mean blood flow (BFI) did not differ significantly between GENUS and Control, or at
156:  source: Results, paragraph 2 (Figure 2A and 2B); Results, paragraph 6 (Figure 3A)
171:- id: fig2b-bfi-trends
172:  statement: Averaged per period, BFI shows a slight decrease during Stim and a slight increase
174:  source: Results, paragraph 2 (Figure 2B)
183:- id: fig3b-sex-bfi
184:  statement: Male sex has a significant negative effect of -0.04 on dBFI in Model 1, about 4%
186:  source: Results, paragraph 6 (Figure 3B and 3E)
198:- id: fig3c-genus-stim-vs-baseline
199:  statement: During GENUS stimulation dVOP rises by 0.26 (95% CI 0.14 to 0.38) relative to
[... 76 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/57238fc7-c1e5-475c-a695-b03bedfeead6/tool-results/bm33vxakt.txt"
}
```

```
1	     "title": "Visual gamma stimulation causes prolonged enhancement of low-frequency blood flow oscillations across superficial cortical regions in mice",
2	     "relation": "IsDescribedBy",
3	     "resource_type": null,
4	     "preprint": false,
5	     "source": "description"
6	    }
7	   ],
8	   "catalystneuro": []
9	  },
10	  {
11	   "dandiset": "001791",
12	   "name": "Voltage dynamics of cortical dendrites in vivo",
13	   "published_version": "0.260424.0313",
14	   "asset_count": 44,
15	   "size_gb": 38.36,
16	   "data_standards": [
17	    "Neurodata Without Borders (NWB)"
18	   ],
19	   "species": [
20	=== adams-2017-01
[... 500 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/57238fc7-c1e5-475c-a695-b03bedfeead6/tool-results/bntl9e0mi.txt"
}
```

```
1	I did steps 1 to 6 of the Author protocol on DANDI:001790, pinned at 0.260921.2038, the only published version. The entry passes `check` with 0 errors, and `run` executes the notebook in 97 s from a clean environment. The verifier's package is in `executed/bressan-2026/handover/`. Nothing was committed.
2	
3	### 1. Outcomes
4	
5	| Claim | Outcome |
6	|---|---|
7	| fig1e-peak-frequency | not reproduced: the Control Baseline spectrum peaks at 2.57 Hz under both of the criterion's frequency ranges; below 1 Hz all eight spectra peak at 0.26 to 0.32 Hz |
8	| fig2d-control-stim-005hz-peak | not reproduced, assumed (peak at 0.065 Hz with the Stim hour; it reproduces with three 200 s segments) |
9	| figs5-fft-peak | not reproduced |
10	| fig2b-bfi-no-change | reproduced |
11	| fig2b-bfi-trends | reproduced |
12	| fig3b-sex-bfi | partially reproduced (-0.0455 against -0.04 ± 0.005, p = 0.009) |
13	| fig3c-genus-stim-vs-baseline | partially reproduced, assumed (0.118, p = 0.048, against 0.26) |
14	| fig3c-genus-vs-control-stim | reproduced, assumed (0.29, p < 1e-4 under every reading) |
15	| fig3c-drop-stim-to-0min | not reproduced, assumed (-0.06, p = 0.39) |
16	| fig3c-genus-30min-vs-baseline | reproduced, assumed (0.172, p = 0.004) |
17	| fig3c-genus-vs-control-30min | reproduced, assumed (0.21, p = 0.001) |
18	| fig2e-control-stim-vop-trend | reproduced |
19	| fig3d-sex-vop-ns | reproduced, assumed (p = 0.064; significant under the Baseline-mean normalization) |
20	| figs6-vop-stable-during-stim | reproduced, assumed |
[... 303 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/57238fc7-c1e5-475c-a695-b03bedfeead6/tool-results/b3gmb2jp4.txt"
}
```

```
1	schema_version: 3
2	id: bressan-2026-01
3	datasets:
4	- archive: dandi
5	  id: "001790"
6	  version: 0.260921.2038
7	  doi: 10.48324/dandi.001790/0.260921.2038
8	  relation: primary
9	paper: doi:10.1177/0271678x261492627
10	date: 2026-12-10
11	entry: bressan-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 855 more lines not kept]
```

**Agent**

I've read the attempt record and every report. Next I'll pull the paper details from the claims file header, then write both files.

**Agent calls Read**

```json
{
 "file_path": "claims/bressan-2026.yaml",
 "offset": 30,
 "limit": 62
}
```

```
30	# had several sessions, at least 48 h apart. Treatments are 1 h of 40 Hz flickering white light
31	# (GENUS, 0 to 3000 lux, 50% duty) or constant light (Control, 1500 lux). n = 18 GENUS and n = 32
32	# Control datasets. Laser speckle contrast imaging (785 nm, 10 Hz, 5 ms exposure) for 10 min at
33	# Baseline, during the 1 h of stimulation (Stim), and for 10 min at 0 min and 30 min after the
34	# end of stimulation; 7 GENUS and 7 Control datasets were recorded at 2 Hz during Stim and
35	# interpolated to 10 Hz. A subset had a 24 h recording (Methods, 11 GENUS and 24 Control
36	# datasets; Results and Figure 5B, 11 GENUS and 23 Control). In 6 mice (2 male, 4 female),
37	# further recordings at 48, 72, 96 and 120 h after Control stimulation (the Results list 24, 72,
38	# 96 and 120 h). A separate isoflurane experiment recorded 1 h at 10 Hz. Simultaneous infrared
39	# behaviour video of the right whisker pad at 30 frames per second. Covariates used in the
40	# models are treatment, timepoint, sex, age, number of previous sessions and days after
41	# craniotomy. The dandiset's title matches the paper; its 50 assets are not inspected here.
42	#
43	# Methods common to the claims, from Materials and Methods (Data processing, Spatial maps,
44	# Linear mixed-effects modeling) unless said otherwise.
45	# - BFI. Speckle contrast K as standard deviation over mean in a 7 x 7 pixel window; BFI
46	#   computed from K with a formula garbled in the text, read as BFI = 1/K^2.
47	# - ROI. Manually selected over distal MCA branches with adjacent parenchyma; the same ROI for
48	#   every timepoint of a dataset. If the dataset holds ROI time series these are used.
49	# - Segment. From each 10 min recording, 200 s of resting data with minimal motion. How the
[... 42 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/bressan-2026-01.md",
 "content": "# bressan-2026, Bressan et al. 2026\n\nEight claims reproduced on the dataset, three partially, four not reproduced\nand four blocked, all four for missing data; the three parcel claims, which\nalso need the Allen atlas (`with_inputs`), are counted apart and are all\nblocked as `metadata_insufficient`. Eight outcomes rest on an assumption,\nmost on the mouse's age in days standing in for the days after craniotomy of\nModel 2, on Stim measured over the whole deposited hour and on the\ninterpolated Stim series used as deposited. The first verification round\nagreed with 21 of the 22 outcomes and gave `fig2d-control-stim-005hz-peak` as\nreproduced where the record had not reproduced, as the claim holds with Stim\ntaken as three 200 s segments; the author kept the whole-hour reading for\nevery Stim claim and gave the paper's support for it. The second round agreed\nwith all 22, and nothing was proposed after it, so there was no third round.\nIt pins version 0.260921.2038, the only published version. The paper,\nBressan, Long, Jiang et al., \"Visual gamma stimulation causes prolonged\nenhancement of low-frequency blood flow oscillations across superficial\ncortical regions in mice\" (J Cereb Blood Flow Metab), images cortical blood\nflow with laser speckle contrast through a chronic cranial window in 18 awake\nmice during and after 1 h of 40 Hz flicker (GENUS) or constant light\n(Control), and reports that mean blood flow does not change while the power\nof 0.2 to 0.4 Hz oscillations (VOP) rises during GENUS and stays above\nBaseline and Control 30 min and 24 h later, across cortical regions. The\nclaims were written from the bioRxiv preprint's full text, without its\nsupplement; its equations are garbled in the text and the paper links no\ncode. The dataset holds region-of-interest blood flow series and maps, so the\nspectral and mixed-model claims could be tested, with Python implementations\nof MATLAB's CWT and of the R mixed-model tests, as R was not installed; the\nparcel, whisking, isoflurane, longitudinal and craniotomy claims could not.\nMean blood flow is unchanged, and GENUS VOP is above Control at Stim (0.289)\nand at 30 min (0.209) and above Baseline at 30 min (0.171). The GENUS rise\nat Stim is 0.118 with p = 0.0500 (0.05003), about half the paper's 0.26 and\nnot below 0.05, so it is not reproduced; the first run, with 7 times the age\nin weeks as covariate, gave p = 0.048 and partially reproduced, and round 1's\nrequest for the age in days moved it. The drop from Stim to 0 min (-0.062, p\n= 0.39) is not reproduced under any reading. The male coefficient of Model 1\nis -0.0455 against -0.04 +/- 0.005, and the 24 h effect is partial, the value\nmatching under one normalization and both tests under the other. The 0.05 Hz\nControl Stim peak lies at 0.0653 Hz with Stim as the hour, and no FFT or\nWelch peak is within 0.025 Hz of the CWT peak. A question to a reader asked\nwhether the peak search of `fig1e-peak-frequency` should be bounded above,\nsince the Control Baseline spectrum peaked at 2.57 Hz, in the respiratory\nrange; the reader bounded it below 1 Hz, and the claim moved from not\nreproduced to partially reproduced, every peak lying in 0.2 to 0.4 Hz but only\n2 or 3 of 8 within 0.25 +/- 0.025 Hz. Round 1 found the coarse age covariate,\nthat the Stim reading was the author's own choice, and that the 26\ninterpolated Stim series had no sensitivity analysis; in reply the age in days\nwas used and three ways of handling those series were added, and a test on the\nseries recorded at 10 Hz showed that interpolation raises VOP by 7.2% on\naverage, which led the verifier to withdraw its synthetic estimate of a 6%\nfall. Round 2 found that the interpolated series split cleanly by cohort and\nthat no variant followed the split; the variant was run, under which the GENUS\nStim rise would reproduce and the Stim contrast fall below tolerance (0.128),\nand it was not adopted, as the paper's own Control results match that cohort's\nseries as deposited. Round 2 also found sentences the outputs did not support,\namong them \"most\" Stim series with dark frames where 22 of 49 have them, which\nwere corrected. The author's work took about 35 minutes, and the notebook ran\nin 97 s at first and 135 s at the end; the first notebook run got a 403 from\nS3 on a HEAD request, and one `entry.py` call failed because the development\nvirtualenv shadowed the system Python, both fixed.\n\nThe Stim series of 26 sessions (7 GENUS, 19 Control) are linear\ninterpolations from 2 Hz to 10 Hz, where the paper says 7 GENUS and 7 Control\nStim recordings were made at 2 Hz, and nothing in the files marks them\n(major). The 14 in sub-001 to sub-004 are the paper's 7 + 7; the other 12 are\nevery Stim series of the Control-only mice sub-013 to sub-018, whose Stim VOP\nfalls more as a group than that of the other Control sessions (-26% against\n-2%), and the 0.05 Hz Control peak, the Control fall during Stim and the GENUS\nagainst Control difference at Stim all rest on them. Days after craniotomy,\nthe covariate of Model 2, are not in the dandiset, nor is a craniotomy date\n(major). The 73 x 73 BFI and \"Vascular Oscillation Amplitude\" maps, described\nas registered, have no window mask, pixel size, landmark, transform, atlas or\nwidefield image, so the parcellation of Figure 4 cannot be repeated, and they\nname the paper's VOP \"VOA\" (major). The whisker video, the 1 h isoflurane\nrecording, the 48 to 120 h recordings of six mice and the raw speckle images\nare not in the dandiset (major). One GENUS session (sub-008, 2025-09-06) has\nno Stim or 0 Min series. 22 of 49 Stim series hold unmarked runs of 4 to 13\nnear-zero dark frames, in 21 within the first 2 to 10 s, which dominate the\nwavelet magnitude unless removed. Nine Stim series are shorter than the hour\n(50.0 to 59.8 min), with no note of why. The map timestamps (0, 10, 70, 100,\n1500) are labelled seconds but are minutes, and they are the only record of\nwhen each period was taken. In the paper, the Methods give 24 Control\ndatasets at 24 h and the Results 23 (the dandiset has 24), the two list\ndifferent longitudinal timepoints, and the 95% CI printed for the 0.32\ndifference at Stim repeats the previous sentence's and does not contain 0.32.\nSeven questions are put to the paper's authors: which part of the Stim hour\nwas used, which normalization, whether the tests against zero were adjusted,\nhow the dark frames were handled, how the FFT spectra of Supplementary Figure\nS5 were formed, whether the days after craniotomy, map registrations and\nwhisker video can be added, and which Stim recordings were made at 2 Hz.\n\nThe author's points on the protocol: the claims file's reading \"as\ndeposited\" assumes the dataset marks the 200 s it used, where it deposits the\nwhole Stim hour, which was taken as that reading; it does not say what to do\nwhen a model covariate is missing but the claim is still testable, and a proxy\nwas used as a stated assumption with variants; the clock check asks for\nconditions or trial tables, which this dataset lacks; the rule for claims of\nabsence does not say what to do when a measurement reading flips the result,\nand the adopted reading was marked assumed with both shown; and for\n`fig5b-24h-vop` neither normalization meets the criterion's partial rule, and\npartially reproduced was recorded as the effect is present under both.\n"
}
```

```
File created successfully at: docs/pilot-notes/bressan-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/bressan-2026-01.md",
 "content": "In this data, the paper's main result held: low-frequency blood flow oscillations were stronger with gamma-frequency light flicker (GENUS) than with constant light, both during stimulation and half an hour after it, while mean blood flow did not change. The rise during stimulation over baseline fell just short of significance (p = 0.0500) and depends on how 26 unmarked interpolated recordings are handled, and the drop just after stimulation was not found. The effect a day later held only in part. The spread across cortical regions could not be tested, as the deposited maps carry no atlas registration. Minor claims on spectral peak frequencies matched partly or not at all, and those needing whisker video or later recordings lack data.\n"
}
```

```
File created successfully at: summaries/bressan-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/bressan-2026-01.md docs/pilot-notes/*-2026-01.md docs/pilot-notes/adams-2017-01.md | tail -n 8; grep -nE '—|rather|\*\*' summaries/bressan-2026-01.md docs/pilot-notes/bressan-2026-01.md; git status --short
```

```
1781 docs/pilot-notes/thompson-2026-01.md
  1302 docs/pilot-notes/wakhloo-2026-01.md
  1664 docs/pilot-notes/watters-2026-01.md
  1648 docs/pilot-notes/xiao-2026-01.md
  1053 docs/pilot-notes/yang-2026-01.md
  1219 docs/pilot-notes/zhong-2026-01.md
  1134 docs/pilot-notes/adams-2017-01.md
 67325 total
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? docs/pilot-notes/bressan-2026-01.md
?? scripts
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
wc -w summaries/bressan-2026-01.md docs/pilot-notes/bressan-2026-01.md
```

```
120 summaries/bressan-2026-01.md
1286 docs/pilot-notes/bressan-2026-01.md
1406 total
```

**Agent calls Write**

```json
{
 "file_path": "summaries/bressan-2026-01.md",
 "content": "In this data, the paper's main result held: low-frequency blood flow oscillations were stronger with gamma-frequency light flicker (GENUS) than with constant light, during stimulation and half an hour after, while mean blood flow did not change. The rise during stimulation over baseline fell just short of significance (p = 0.0500) and depends on how 26 unmarked interpolated recordings are handled, and the drop just after stimulation was not found. The effect a day later held only in part. The spread across cortical regions could not be tested, as the maps carry no atlas registration. Minor claims on spectral peak frequencies matched partly or not at all, and those needing whisker video or later recordings lack data.\n"
}
```

```
The file summaries/bressan-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

# bressan-2026, Bressan et al. 2026

Eight claims reproduced on the dataset, three partially, four not reproduced
and four blocked, all four for missing data; the three parcel claims, which
also need the Allen atlas (`with_inputs`), are counted apart and are all
blocked as `metadata_insufficient`. Eight outcomes rest on an assumption,
most on the mouse's age in days standing in for the days after craniotomy of
Model 2, on Stim measured over the whole deposited hour and on the
interpolated Stim series used as deposited. The first verification round
agreed with 21 of the 22 outcomes and gave `fig2d-control-stim-005hz-peak` as
reproduced where the record had not reproduced, as the claim holds with Stim
taken as three 200 s segments; the author kept the whole-hour reading for
every Stim claim and gave the paper's support for it. The second round agreed
with all 22, and nothing was proposed after it, so there was no third round.
It pins version 0.260921.2038, the only published version. The paper,
Bressan, Long, Jiang et al., "Visual gamma stimulation causes prolonged
enhancement of low-frequency blood flow oscillations across superficial
cortical regions in mice" (J Cereb Blood Flow Metab), images cortical blood
flow with laser speckle contrast through a chronic cranial window in 18 awake
mice during and after 1 h of 40 Hz flicker (GENUS) or constant light
(Control), and reports that mean blood flow does not change while the power
of 0.2 to 0.4 Hz oscillations (VOP) rises during GENUS and stays above
Baseline and Control 30 min and 24 h later, across cortical regions. The
claims were written from the bioRxiv preprint's full text, without its
supplement; its equations are garbled in the text and the paper links no
code. The dataset holds region-of-interest blood flow series and maps, so the
spectral and mixed-model claims could be tested, with Python implementations
of MATLAB's CWT and of the R mixed-model tests, as R was not installed; the
parcel, whisking, isoflurane, longitudinal and craniotomy claims could not.
Mean blood flow is unchanged, and GENUS VOP is above Control at Stim (0.289)
and at 30 min (0.209) and above Baseline at 30 min (0.171). The GENUS rise
at Stim is 0.118 with p = 0.0500 (0.05003), about half the paper's 0.26 and
not below 0.05, so it is not reproduced; the first run, with 7 times the age
in weeks as covariate, gave p = 0.048 and partially reproduced, and round 1's
request for the age in days moved it. The drop from Stim to 0 min (-0.062, p
= 0.39) is not reproduced under any reading. The male coefficient of Model 1
is -0.0455 against -0.04 +/- 0.005, and the 24 h effect is partial, the value
matching under one normalization and both tests under the other. The 0.05 Hz
Control Stim peak lies at 0.0653 Hz with Stim as the hour, and no FFT or
Welch peak is within 0.025 Hz of the CWT peak. A question to a reader asked
whether the peak search of `fig1e-peak-frequency` should be bounded above,
since the Control Baseline spectrum peaked at 2.57 Hz, in the respiratory
range; the reader bounded it below 1 Hz, and the claim moved from not
reproduced to partially reproduced, every peak lying in 0.2 to 0.4 Hz but only
2 or 3 of 8 within 0.25 +/- 0.025 Hz. Round 1 found the coarse age covariate,
that the Stim reading was the author's own choice, and that the 26
interpolated Stim series had no sensitivity analysis; in reply the age in days
was used and three ways of handling those series were added, and a test on the
series recorded at 10 Hz showed that interpolation raises VOP by 7.2% on
average, which led the verifier to withdraw its synthetic estimate of a 6%
fall. Round 2 found that the interpolated series split cleanly by cohort and
that no variant followed the split; the variant was run, under which the GENUS
Stim rise would reproduce and the Stim contrast fall below tolerance (0.128),
and it was not adopted, as the paper's own Control results match that cohort's
series as deposited. Round 2 also found sentences the outputs did not support,
among them "most" Stim series with dark frames where 22 of 49 have them, which
were corrected. The author's work took about 35 minutes, and the notebook ran
in 97 s at first and 135 s at the end; the first notebook run got a 403 from
S3 on a HEAD request, and one `entry.py` call failed because the development
virtualenv shadowed the system Python, both fixed.

The Stim series of 26 sessions (7 GENUS, 19 Control) are linear
interpolations from 2 Hz to 10 Hz, where the paper says 7 GENUS and 7 Control
Stim recordings were made at 2 Hz, and nothing in the files marks them
(major). The 14 in sub-001 to sub-004 are the paper's 7 + 7; the other 12 are
every Stim series of the Control-only mice sub-013 to sub-018, whose Stim VOP
falls more as a group than that of the other Control sessions (-26% against
-2%), and the 0.05 Hz Control peak, the Control fall during Stim and the GENUS
against Control difference at Stim all rest on them. Days after craniotomy,
the covariate of Model 2, are not in the dandiset, nor is a craniotomy date
(major). The 73 x 73 BFI and "Vascular Oscillation Amplitude" maps, described
as registered, have no window mask, pixel size, landmark, transform, atlas or
widefield image, so the parcellation of Figure 4 cannot be repeated, and they
name the paper's VOP "VOA" (major). The whisker video, the 1 h isoflurane
recording, the 48 to 120 h recordings of six mice and the raw speckle images
are not in the dandiset (major). One GENUS session (sub-008, 2025-09-06) has
no Stim or 0 Min series. 22 of 49 Stim series hold unmarked runs of 4 to 13
near-zero dark frames, in 21 within the first 2 to 10 s, which dominate the
wavelet magnitude unless removed. Nine Stim series are shorter than the hour
(50.0 to 59.8 min), with no note of why. The map timestamps (0, 10, 70, 100,
1500) are labelled seconds but are minutes, and they are the only record of
when each period was taken. In the paper, the Methods give 24 Control
datasets at 24 h and the Results 23 (the dandiset has 24), the two list
different longitudinal timepoints, and the 95% CI printed for the 0.32
difference at Stim repeats the previous sentence's and does not contain 0.32.
Seven questions are put to the paper's authors: which part of the Stim hour
was used, which normalization, whether the tests against zero were adjusted,
how the dark frames were handled, how the FFT spectra of Supplementary Figure
S5 were formed, whether the days after craniotomy, map registrations and
whisker video can be added, and which Stim recordings were made at 2 Hz.

The author's points on the protocol: the claims file's reading "as
deposited" assumes the dataset marks the 200 s it used, where it deposits the
whole Stim hour, which was taken as that reading; it does not say what to do
when a model covariate is missing but the claim is still testable, and a proxy
was used as a stated assumption with variants; the clock check asks for
conditions or trial tables, which this dataset lacks; the rule for claims of
absence does not say what to do when a measurement reading flips the result,
and the adopted reading was marked assumed with both shown; and for
`fig5b-24h-vop` neither normalization meets the criterion's partial rule, and
partially reproduced was recorded as the effect is present under both.

---

In this data, the paper's main result held: low-frequency blood flow oscillations were stronger with gamma-frequency light flicker (GENUS) than with constant light, during stimulation and half an hour after, while mean blood flow did not change. The rise during stimulation over baseline fell just short of significance (p = 0.0500) and depends on how 26 unmarked interpolated recordings are handled, and the drop just after stimulation was not found. The effect a day later held only in part. The spread across cortical regions could not be tested, as the maps carry no atlas registration. Minor claims on spectral peak frequencies matched partly or not at all, and those needing whisker video or later recordings lack data.

## End of run

15 turns, 2 minutes, $1.02 at API prices, result: success.
