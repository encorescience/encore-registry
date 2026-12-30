# anjum-2024 · verifier-1 · run 52577538534

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -size +0 | grep -v '^./.claude' | head -100 | xargs ls -la; for f in $(find . -name '*.y*ml' -o -name 'claims*' | head); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (68.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7dac0565-3497-4b00-b91f-980bf6971097/tool-results/b81tdueba.txt

Preview (first 2KB):
-rw-r--r-- 1 runner runner   69690 Dec 29 18:41 ./anjum-2024.yaml
-rw-r--r-- 1 runner runner   24887 Dec 29 18:41 ./leapd.py
-rw-r--r-- 1 runner runner 8726397 Dec 29 18:59 ./paper/10.1038-s41531-023-00602-0.supp-41531_2023_602_MOESM1_ESM.pdf
-rw-r--r-- 1 runner runner  113275 Dec 29 18:59 ./paper/10.1038-s41531-023-00602-0.txt
-rw-r--r-- 1 runner runner  396859 Dec 29 18:41 ./reproduce_anjum_2024.ipynb
== ./.yarnrc.yml
== ./anjum-2024.yaml
# Claims for Anjum et al. (2024), "Resting-state EEG
# measures cognitive impairment in Parkinson's disease", npj Parkinson's Disease,
# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record as served by PubMed Central (PMC10764756, open access JATS), main
# text, Methods, legends and tables, in paper/10.1038-s41531-023-00602-0.txt; and the supplement
# (Supplementary Tables 1 and 2, Supplementary Figures 1 to 3, legend and one frame of Supplementary
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 36000 anjum-2024.yaml
```

**Agent calls Bash**

```bash
cd  tail -c +36001 anjum-2024.yaml
```

```
<persisted-output>
Output too large (32.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7dac0565-3497-4b00-b91f-980bf6971097/tool-results/bam58b74n.txt

Preview (first 2KB):
relations
    obtained by LEAPD were very low and not statistically significant (rho = 0.02, p value = 0.77;
    Supplementary Table 2 ).
  statistics:
  - test: age-adjusted Spearman partial correlation, shuffled scores, LOOCV
    statistic: rho = 0.02
    p: 0.77
    n: 149 participants
  depends_on:
  - table2-leapd-moca
  criterion: >-
    A claim of absence. X and R (header), threshold p < 0.05 as in Supplementary Table 2. Reproduced when
    the median p over 100 shuffles is 0.05 or more; not reproduced when it is below. The distribution of
    rho, the share of significant shuffles and the unshuffled rho are shown. 0.02 is one random shuffle and
    not a target.
- id: table2-out-of-sample-moca
[... 29 more lines not kept]
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7dac0565-3497-4b00-b91f-980bf6971097/tool-results/bnpx3f1qd.txt

Preview (first 2KB):
# Claims for Anjum et al. (2024), "Resting-state EEG
# measures cognitive impairment in Parkinson's disease", npj Parkinson's Disease,
# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record as served by PubMed Central (PMC10764756, open access JATS), main
# text, Methods, legends and tables, in paper/10.1038-s41531-023-00602-0.txt; and the supplement
# (Supplementary Tables 1 and 2, Supplementary Figures 1 to 3, legend and one frame of Supplementary
# Video 1) in the PDF beside it. No PDF of the main text was supplied, so the images of Figures 2 and
# 3 were read from PMC's open access bucket (pmc-oa-opendata, PMC10764756.1). The Reporting Summary was
# read there by the checker; it repeats the Methods and adds that no data were excluded. The video
# itself was not read; no claim rests on it. The reference list is empty in the text.
#
# Code. The paper's Code availability names https://github.com/MDFahimAnjum and
# http://narayanan.lab.uiowa.edu. On 2026-12-29 neither gave the code of this paper. None of the
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat leapd.py
```

```
"""Loading OpenNeuro ds004584 (snapshot 1.0.0) and the measures of Anjum et al. (2024).

Where each choice comes from. The letters are those of the header of claims/anjum-2024.yaml. "The
2020 code" is the MATLAB code of the group's 2020 LEAPD paper (bit.ly/2QD3N7j, folder "sharable
code"), used where this paper is silent, as the claims file says.

- 60 electrodes, energy normalization, FFT line-noise removal: E. The replacement of the bins of 57 to
  63, 177 to 183 and 197 to 203 Hz by their neighbours follows lpf_smooth_x4.m.
- Welch spectrum (600-sample Hamming window, 300 overlap, 600-point FFT, no detrending, as MATLAB's
  pwelch) and trapezoidal band power: S.
- Butterworth bandpass, butter(6, band) as second-order sections run forward and backward
  (create_filter.m, FilterDataNewGeneralized.m), and Burg's LPC: L.
- Class subspaces, distances and index: L, equations 2 to 6 of the paper, read as the text has them.
- Folds are stratified by class: V. How participants are dealt to folds is a standard choice.
- Spearman partial correlation given age, two-sided p from t with N - 3 degrees of freedom: R.
"""
import concurrent.futures as cf
import io
import json
import os
[... 640 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_anjum_2024.ipynb'))
o=open('$TMPDIR/nb.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f'\n##### [{i}] {c[\"cell_type\"]}\n'+''.join(c['source'])+'\n')
    for x in c.get('outputs',[]):
        if 'text' in x: o.write('--- OUT\n'+''.join(x['text']))
        elif 'data' in x:
            o.write('--- OUT '+str(list(x['data']))+'\n'+''.join(x['data'].get('text/plain','')))
        else: o.write(str(x)[:3000])
"; wc $TMPDIR/nb.txt; head -c 45000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7dac0565-3497-4b00-b91f-980bf6971097/tool-results/bzsl1rjaw.txt

Preview (first 2KB):
  1513  14976 123949 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Anjum et al. (2024) from OpenNeuro ds004584

**Paper.** Anjum MF and colleagues (2024). Resting-state EEG measures cognitive impairment in Parkinson's disease. *npj Parkinson's Disease*. [doi:10.1038/s41531-023-00602-0](https://doi.org/10.1038/s41531-023-00602-0). The claims file was written from the version of record (PubMed Central, PMC10764756) with its supplement.

**Dataset.** [OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0), "Rest eyes open", snapshot 1.0.0, doi:10.18112/openneuro.ds004584.v1.0.0. The paper names the dataset without a version. Snapshot 1.0.0 is the only published one, so it is pinned. Files are read into memory at the addresses the archive gives for that snapshot; the cell after the loading cell prints their identifiers.

**What the dataset holds.** Resting EEG with eyes open of 149 participants (100 with Parkinson's disease, PD, and 49 controls), with age, sex, MoCA and UPDRS. It lacks the NIH-Toolbox scores, disease duration, levodopa dose and depression scores, and the 32 out-of-sample participants.

**Method.** The letters (E, S, R, L, H, G, V, D, Q, X) are those of the header of the claims file, which gives the source of each choice. Where the paper is silent, the claims file follows the code of the group's 2020 LEAPD paper; its code files were read for the details named in `leapd.py`, and none of its data. Where a detail has several readings, all are shown and the one the claims file marks as best supported decides (S-a, H-a, V-a).

**Random numbers.** Every generator is seeded from its claim, and each result that draws random numbers is shown for the claim's seed and four more. For claims on the combined index the five seeds
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "anjum-2024.yaml",
 "limit": 420
}
```

```
1	# Claims for Anjum et al. (2024), "Resting-state EEG
2	# measures cognitive impairment in Parkinson's disease", npj Parkinson's Disease,
3	# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record as served by PubMed Central (PMC10764756, open access JATS), main
8	# text, Methods, legends and tables, in paper/10.1038-s41531-023-00602-0.txt; and the supplement
9	# (Supplementary Tables 1 and 2, Supplementary Figures 1 to 3, legend and one frame of Supplementary
10	# Video 1) in the PDF beside it. No PDF of the main text was supplied, so the images of Figures 2 and
11	# 3 were read from PMC's open access bucket (pmc-oa-opendata, PMC10764756.1). The Reporting Summary was
12	# read there by the checker; it repeats the Methods and adds that no data were excluded. The video
13	# itself was not read; no claim rests on it. The reference list is empty in the text.
14	#
15	# Code. The paper's Code availability names https://github.com/MDFahimAnjum and
16	# http://narayanan.lab.uiowa.edu. On 2026-12-29 neither gave the code of this paper. None of the
17	# GitHub account's repositories holds LEAPD code, and the lab site's link for this paper
18	# (bit.ly/CogPDEEG, a Dropbox zip) says the file was deleted. The same lab page links the code of the
19	# group's 2020 LEAPD paper ("Linear predictive coding distinguishes spectral EEG features of
20	# Parkinson's disease"; bit.ly/2QD3N7j, "Data and Code.zip", folder "sharable code", MATLAB files dated
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "anjum-2024.yaml",
 "offset": 421,
 "limit": 420
}
```

```
421	    statistic: β = 0.9
422	    p: 0.000009
423	    n: 149 participants
424	  expected:
425	    quantity: slope of MoCA on theta-alpha oscillation frequency
426	    value: 0.9
427	    tolerance: 0.09
428	    unit: MoCA points per Hz
429	  criterion: >-
430	    P8, E, then filter and LPC as in L with 2 to 29 Hz and order 7 (Figure 2e legend, which Figure 2f
431	    refers to). MoCA is the response (Figure 2f, right). How the frequency of a mode is read from the LPC model is
432	    not said. Open, with two readings. (a) the frequency of the peak of the LPC spectrum in 7 to 13 Hz, as
433	    Figure 2e shows peaks, the best supported; (b) the angle of the complex pole of the LPC model in that
434	    range. A participant with no mode in range is left out and counted. Reproduced when the slope is
435	    within tolerance with p < 0.05; partially reproduced when it is positive with p < 0.05 but outside
436	    tolerance.
437	- id: fig2f-beta-amplitude
438	  statement: >-
439	    The amplitude of the beta (13 to 25 Hz) oscillation captured by LPC at P8 rises with MoCA score (slope
440	    10.64).
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "anjum-2024.yaml",
 "offset": 841
}
```

```
841	    p_relation: "<"
842	    n: 93 PD and 46 controls
843	  expected:
844	  - quantity: rho, PVT with beta power at CP3
845	    value: 0.24
846	    tolerance: 0.024
847	  - quantity: rho, PCPST with theta power at C6
848	    value: -0.29
849	    tolerance: 0.029
850	  - quantity: rho, PSMT with theta power at T8
851	    value: -0.30
852	    tolerance: 0.03
853	  - quantity: rho, DCCST with beta power at PO8
854	    value: 0.23
855	    tolerance: 0.023
856	  - quantity: rho, FICAT with beta power at P4
857	    value: 0.36
858	    tolerance: 0.036
859	  criterion: >-
860	    E, S and R (header), under readings S-a and S-b, over the participants with each score. Reproduced when
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
cp $TMPDIR/nb.txt nb_dump.txt; wc -l *.yaml
```

```
1289 anjum-2024.yaml
    0 pnpm-lock.yaml
 1289 total
```

**Agent calls Read**

```json
{
 "file_path": "nb_dump.txt",
 "limit": 480
}
```

```
1	
2	##### [0] markdown
3	# Reproducing Anjum et al. (2024) from OpenNeuro ds004584
4	
5	**Paper.** Anjum MF and colleagues (2024). Resting-state EEG measures cognitive impairment in Parkinson's disease. *npj Parkinson's Disease*. [doi:10.1038/s41531-023-00602-0](https://doi.org/10.1038/s41531-023-00602-0). The claims file was written from the version of record (PubMed Central, PMC10764756) with its supplement.
6	
7	**Dataset.** [OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0), "Rest eyes open", snapshot 1.0.0, doi:10.18112/openneuro.ds004584.v1.0.0. The paper names the dataset without a version. Snapshot 1.0.0 is the only published one, so it is pinned. Files are read into memory at the addresses the archive gives for that snapshot; the cell after the loading cell prints their identifiers.
8	
9	**What the dataset holds.** Resting EEG with eyes open of 149 participants (100 with Parkinson's disease, PD, and 49 controls), with age, sex, MoCA and UPDRS. It lacks the NIH-Toolbox scores, disease duration, levodopa dose and depression scores, and the 32 out-of-sample participants.
10	
11	**Method.** The letters (E, S, R, L, H, G, V, D, Q, X) are those of the header of the claims file, which gives the source of each choice. Where the paper is silent, the claims file follows the code of the group's 2020 LEAPD paper; its code files were read for the details named in `leapd.py`, and none of its data. Where a detail has several readings, all are shown and the one the claims file marks as best supported decides (S-a, H-a, V-a).
12	
13	**Random numbers.** Every generator is seeded from its claim, and each result that draws random numbers is shown for the claim's seed and four more. For claims on the combined index the five seeds also change the split of the parameter search.
14	
15	| Claim | Status |
16	|---|---|
17	| methods-impairment-counts | tested |
18	| table1-moca-lower-in-pd | tested |
19	| table1-nih-lower-in-pd | blocked, data missing |
20	
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb_dump.txt",
 "offset": 481,
 "limit": 500
}
```

```
481	  P4     2 0.431  17  27  7  4
482	  P8     3 0.406   2  23 10  4
483	  O2     7 0.392   4  18 10  1
484	  P6     8 0.392   2  17 10  1
485	 PO7    11 0.387   4  20  9  1
486	 CP2    16 0.380   2  27  6  2
487	  F4    57 0.326   8  15  7  5
488	best eight:
489	name   rho  lo  hi  K  n
490	 CP1 0.480   7  28 10  3
491	  P4 0.431  17  27  7  4
492	  P8 0.406   2  23 10  4
493	 PO8 0.394   5  21  9  1
494	 FCz 0.394   3  10  7  2
495	  C2 0.394   4   9  4  1
496	  O2 0.392   4  18 10  1
497	  P6 0.392   2  17 10  1
498	rho over the 60 electrodes: 0.323 to 0.48 median 0.356
499	Yule-Walker variant: named above 0.369: 6 | best eight: ['FCz', 'C2', 'CP6', 'P8', 'TP8', 'O2', 'FC1', 'P1']
500	the paper's bands, only K and n searched:
[... 480 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb_dump.txt",
 "offset": 981
}
```

```
981	
982	> Linear and quadratic regressions between the combined LEAPD index and MoCA are both significant in the 149 participants, with R2 of 0.39 and 0.46 on average over the cross-validation schemes, and R2 is higher in PD than in controls.
983	
984	##### [53] code
985	for g in GROUPS: print(g); print(RES[MAIN, g][["R2lin", "Flin", "plin", "R2quad", "Fquad", "pquad"]].to_string(float_format=lambda x: f"{x:.3g}"))
986	def rg(s, v):
987	    t_ = RES[s, "all"]; a, b = t_.R2lin[f"mean {v}"], t_.R2quad[f"mean {v}"]; pl, cl = RES[s, "PD"].loc["LOOCV"], RES[s, "control"].loc["LOOCV"]
988	    sig = max(t_.plin["LOOCV"], t_.pquad["LOOCV"]) < .001; pdhi = pl.R2lin > cl.R2lin and pl.R2quad > cl.R2quad
989	    return dict(R2lin=a, R2quad=b, both_p001=sig, PD_lin=pl.R2lin, control_lin=cl.R2lin, PD_quad=pl.R2quad, control_quad=cl.R2quad, outcome="reproduced" if within(a, .39, .039) and within(b, .46, .046) and sig and pdhi else "partially_reproduced" if sig else "not_reproduced")
990	verdicts(v_rows(rg))
991	o = LOO[MAIN]; x = np.linspace(9, 30, 100); fig, ax = plt.subplots(figsize=(5, 3.6))
992	for m, c, n in ((PD_, "#b8860b", "PD"), (~PD_, "#2060b0", "control")): ax.scatter(MOCA[m], o[m], s=14, color=c, label=n, alpha=.8)
993	for d, st in ((1, "--"), (2, "-")): ax.plot(x, np.polyval(np.polyfit(MOCA, o, d), x), st, color="k", lw=1.2, label={1: "linear", 2: "quadratic"}[d])
994	ax.axhline(.5, color="0.7", lw=.8); ax.set(xlabel="MoCA", ylabel="combined LEAPD index, LOOCV"); ax.legend(frameon=False, fontsize=8); plt.tight_layout(); plt.show()
995	print("plotted index from", o.min().round(3), "to", o.max().round(3), "; MoCA from", MOCA.min(), "to", MOCA.max(), "; no point outside the axes")
996	--- OUT
997	all
998	             R2lin     Flin     plin  R2quad    Fquad    pquad
999	LOOCV        0.345     77.4 3.46e-15   0.405     49.7 3.44e-17
1000	5-fold V-a   0.343 7.76e+03        0   0.403 5.02e+03        0
[... 514 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; f=10.1038-s41531-023-00602-0.txt; grep -n -i -E "^(methods|results|discussion)|LEAPD: theor|Data avail|Code avail|EEG record" $f | head -40; grep -n -i -E "butterworth|total energy|sampling|500 ?Hz|cross-valid|shuffl|subsampl|truncat|hyperparam|cost func|Spearman|principal|zero-phase|age-adj|partialcorr|median|likelihood" $f | cut -c1-1500 | head -80
```

```
<persisted-output>
Output too large (50.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7dac0565-3497-4b00-b91f-980bf6971097/tool-results/b8kvamdlt.txt

Preview (first 2KB):
15:EEG provides a widely available, low-cost measure of cortical neurophysiology which can provide predictive electrophysiological markers for monitoring instantaneous and long-term cognitive functioning 18 , 19 . EEG-based indexing of PD-related cognitive functions can generate objective, rapid, and robust measures of cognition with continuous measurements in complex environments. More importantly, it can contribute to PD treatments such as closed-loop neurostimulation for avoiding cognitive side effects and improving cognitive symptoms 9 , 20 . In previous studies, EEG-based analysis has facilitated a more accurate characterization of granular fluctuations and it is sensitive to the abnormalities in cortical function that precede the occurrence of overt disease manifestations 21 , 22 . EEG recording procedures are generally well-tolerated by individuals with cognitive impairments 21 . Thus, EEG-based cognitive assessment that does not require expert administration and is compatible with repeated or continuous measurement would be of great benefit. Changes in EEG activities correlate with cognitive measures such as MoCA and cognitive tests from NIH-Toolbox in various medical conditions 18 , 19 , 23 . However, to date, few EEG-based biomarkers have been found in PD patients that correlate strongly with cognitive performances measured by these tests even though such EEG-based measures can achieve superior assessment of cognitive fluctuations 21 , 23 – 25 .
...
</persisted-output>
```

**Agent calls Bash**

```bash
cd paper; pdftotext -layout *.pdf $TMPDIR/s.txt && head -c 14000 $TMPDIR/s.txt
```

```
Exit code 127
/bin/bash: line 1: pdftotext: command not found
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/a; cat > $TMPDIR/a/q.py <<'E'
import json,urllib.request
def q(s):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":s}).encode(),headers={"content-type":"application/json","User-Agent":"research-client"})
    return json.load(urllib.request.urlopen(r,timeout=120))
print(json.dumps(q('{dataset(id:"ds004584"){snapshots{tag created}}}'))[:600])
d=q('{snapshot(datasetId:"ds004584",tag:"1.0.0"){description{Name DatasetDOI} files(recursive:true){filename size urls}}}')
fs=d["data"]["snapshot"]["files"]
print(d["data"]["snapshot"]["description"],len(fs))
print([ (f["filename"],f["size"]) for f in fs if not f["filename"].startswith("sub-")])
print(len({f["filename"].split("/")[0] for f in fs if f["filename"].startswith("sub-")}), {f["filename"].split("_")[-1] for f in fs if f["filename"].startswith("sub-")})
for n in ("participants.tsv","participants.json","README","dataset_description.json"):
    for f in fs:
        if f["filename"]==n: print("==",n); print(urllib.request.urlopen(f["urls"][0]).read().decode()[:1800])
E
python3 -I $TMPDIR/a/q.py
```

**Agent calls Bash**

```bash
python3 -c "import numba,scipy,numpy,pandas;print(numba.__version__,scipy.__version__,numpy.__version__)"; python3 --version; ls docs 2>&1
```

```
{"data": {"dataset": {"snapshots": [{"tag": "1.0.0", "created": "2023-05-31T13:49:17.000Z"}]}}, "extensions": {"openneuro": {"version": "5.14.0"}}}
{'Name': 'Rest eyes open', 'DatasetDOI': 'doi:10.18112/openneuro.ds004584.v1.0.0'} 1051
[('CHANGES', 35), ('README', 259), ('dataset_description.json', 504), ('.gitattributes', 385), ('participants.json', 615), ('participants.tsv', 5915), ('task-Rest_events.json', 2), ('.datalad/config', 63)]
149 {'electrodes.tsv', 'eeg.set', 'eeg.json', 'coordsystem.json', 'channels.tsv', 'eeg.fdt', 'events.tsv'}
== participants.tsv
participant_id	GROUP	ID	EEG	AGE	GENDER	MOCA	UPDRS	TYPE
sub-001	PD	1001	PD1001	80	M	19	28	1
sub-002	PD	1011	PD1011	81	M	17	25	1
sub-003	PD	1021	PD1021	68	F	26	10	1
sub-004	PD	1031	PD1031	80	M	22	10	1
sub-005	PD	1041	PD1041	56	M	21	13	1
sub-006	PD	1051	PD1051	69	M	29	10	1
sub-007	PD	1061	PD1061	66	F	28	11	1
sub-008	PD	1071	PD1071	65	M	20	15	1
sub-009	PD	1081	PD1081	53	F	18	16	1
sub-010	PD	1091	PD1091	74	M	25	9	1
sub-011	PD	1101	PD1101	70	M	25	15	1
sub-012	PD	1111	PD1111	69	M	19	28	1
sub-013	PD	1121	PD1121	78	M	16	20	1
sub-014	PD	1131	PD1131	70	F	25	9	1
[... 91 more lines not kept]
```

```
Exit code 2
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numba,scipy,numpy,pandas;print(numba.__version__,scipy.__version__,numpy.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numba'
Python 3.13.18
ls: cannot access 'docs': No such file or directory
```

**Agent**

The archive confirms the blocked claims: there are 149 participants and no NIH, LEDD, GDS or duration fields. Next I'm reading the Methods and testing the helper functions.

**Agent calls Bash**

```bash
cd paper; f=10.1038-s41531-023-00602-0.txt; grep -n -E "theoretical framework|Performance evaluation|EEG recordings|Statistical analysis|Data availability" $f | cut -c1-80; n=$(grep -n -m1 "EEG recordings" $f | cut -d: -f1); tail -n +$n $f | head -c 28000 | cut -c1-6000
```

```
581:To further explore the relationship between the combined LEAPD indices and M
583:Performance evaluation of LEAPD. a Scatter plot for linear regression models
585:## Performance evaluation of LEAPD.
597:To investigate the robustness of LEAPD, we examined how correlation and clas
619:The goal of this study was to investigate LEAPD as an index for PD-related c
621:## EEG recordings
631:## LEAPD: theoretical framework for indexing cognition
645:## Performance evaluation
651:To investigate how the total number of selected EEG electrodes for the combi
653:## Statistical analysis
689:1A. Conceptualization; 1B. Project administration; 1C. Funding acquisition; 
691:## Data availability
To investigate the robustness of LEAPD, we examined how correlation and classification performances vary with the number of electrodes (1–60, Supplementary Video 1 ; see Methods). The correlation of the combined LEAPD index with MoCA score and the AUC of cognitive classification both reached their respective maximums with 51 electrodes while the maximum classifier accuracy was achieved with 16 electrodes (Fig. 3e ). However, with more than 10 electrodes, improvements in correlation, AUC, and classifier accuracy were marginal. In addition, we investigated the robustness of the LEAPD approach by using truncation analysis to quantify the effect of EEG signal length (i.e., duration of EEG data) on performance. During data truncation with 10% of the data, LEAPD achieved an AUC of 0.65 (Avg. EEG length = 16 seconds; rho = 0.33, 65.77% classifier accuracy; Fig. 3e ). With 40% of the data, it achieved 0.75 AUC (Avg. EEG length = 1 minute; rho = 0.5, and 72.48% classifier accuracy). The results during data truncation show a gradual increase in performance indicating that the algorithm might benefit from longer EEG recordings. Performances of LEAPD in MoCA-shuffled data (randomization test) during data truncation were not statistically significant (45.57 ± 3.22% classifier accuracy, 0.44 ± 0.03 AUC,
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd  (python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q numba scipy pandas requests pypdf statsmodels) 2>&1 | tail -3; $TMPDIR/v/bin/python -c "
import pypdf
for i,p in enumerate(pypdf.PdfReader('paper/10.1038-s41531-023-00602-0.supp-41531_2023_602_MOESM1_ESM.pdf').pages): print('---',i); print(p.extract_text()[:5000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; f=10.1038-s41531-023-00602-0.txt; sed -n '633,690p' $f | sed -E 's/\\documentclass[^$]*\$\$([^$]*)\$\$\\end\{document\}/{\1}/g' | cut -c1-9000 | head -c 24000
```

```
The core aspect of LEAPD is encoding EEG data using LPC which rapidly encodes EEG time series by modeling each EEG data using preceding samples. The number of preceding samples used to model EEG data (the LPC order) dictates the level of detail captured for spectral profiles (total number of oscillations used for profiling spectral power). Fundamentally, LPC fits an autoregressive model to a time series. Suppose one has a time series with {N} N samples: {x\left(0\right),x\left(1\right),\ldots .x\left(N-1\right)} x 0 , x 1 , … . x N − 1 . Then, in {K} K -th order LPC model, {x(n)} x ( n ) is approximated by {n} n preceding data samples 1 {x\left(n\right)=\epsilon \left(n\right)-\mathop{\sum }\limits_{i=1}^{K}{a}_{i}x\left(n-i\right)} x n = ϵ n − ∑ i = 1 K a i x n − i where {{a}_{i}(i={1,2},\ldots K)} a i ( i = 1 , 2 , … K ) are the {K} K model parameters which are also known as LPC coefficients and {\,\epsilon (n)} ϵ ( n ) is the LPC model’s prediction error. Thus, given an EEG time series {x\left(0\right),x\left(1\right),\ldots .x\left(N-1\right)} x 0 , x 1 , … . x N − 1 with N samples, LPC of order K generates {K} K number of LPC coefficients, ( {{a}_{1},{a}_{2},..,{a}_{K})} a 1 , a 2 , . . , a K ) . These LPC coefficients (model parameters) represent a compressed encoding of the EEG time series. The LPC vectors were created using the LPC coefficients {({\boldsymbol{a}}={\left[{a}_{1},{a}_{2}\ldots {a}_{K}\right]}^{T})} ( a = a 1 , a 2 … a K T ) in the LEAPD approach. After representing EEG data in the multidimensional space of these model parameters (LPC coefficient space with {K} K dimensions), separate distinct affine subspaces (with {<\, K} < K dimensions) are formed by data from cognitively impaired and cognitively normal participants. In our study, LEAPD is defined by the ratio of the distances from these affine subspaces such that it highly correlates with cognitive function and can detect cognitive impairment.

Principal component analysis (PCA) was used to
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/a/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, leapd as L
from scipy import signal, stats
r=np.random.default_rng(0)
N,C,T=149,2,20000
x=np.cumsum(r.normal(size=(C,T)),1)*.05+r.normal(size=(C,T))+np.sin(np.arange(T)*2*np.pi*10/500)
bands=[(2,29),(4,18),(2,7)]
S=L.design(bands); R=np.empty((C,3,10)); AC=np.empty((C,3,11))
R,AC=L.encode(x,bands)
def burg(y,K):
    f=y.copy();b=y.copy();k=[]
    for m in range(K):
        ff=f[1:];bb=b[:-1];q=-2*ff@bb/(ff@ff+bb@bb);k.append(q);f,b=ff+q*bb,bb+q*ff
    return np.array(k)
for i,b in enumerate(bands):
    ba=signal.butter(6,b,'bandpass',fs=500,output='sos')
    y=signal.sosfiltfilt(ba,x[0],padtype='odd',padlen=36)
    print(b,'burg refl maxdiff',abs(burg(y,10)-R[0,i]).max(), 'ac', abs(np.array([y[:T-m]@y[m:] for m in range(11)])/AC[0,i]-1).max())
# index
A=r.normal(size=(N,6));A[:,0]*=3; low=r.random(N)<.43; fold=L.stratified_folds(low,10,r)
print('fold class sizes',[(int((low&(fold==v)).sum()),int((~low&(fold==v)).sum())) for v in range(10)])
def idx(A,low,fold,n):
    o=np.empty(len(A))
    for v in np.unique(fold):
        te=fold==v;d=[]
        for c in (low,~low):
            X=A[~te&c];m=X.mean(0);V=np.linalg.svd(X-m,full_matrices=False)[2][:n]
            e=A[te]-m;d.append(np.linalg.norm(e-e@V.T@V,axis=1))
        o[te]=d[0]/(d[0]+d[1])
    return o
I=L.cv_index(A,low,fold)
print('cv_index diff',[abs(I[:,n-1]-idx(A,low,fold,n)).max() for n in range(1,6)])
print('loo diff',max(abs(L.loo_index(A,low,n)-idx(A,low,np.arange(N),n)).max() for n in range(1,6)))
# lpc from refl
a=L.lpc_matrix(R[0][:1],3)[0];k=R[0,0,:3];p=np.array([1.]);
for q in k: p=np.append(p,0)+q*np.append(p,0)[::-1]
print('lpc',abs(p[1:]-a).max())
# partial spearman vs formula
s=r.integers(9,31,N).astype(float);age=r.normal(size=N)+.05*s;z=s+4*r.normal(size=N)
rs=stats.spearmanr(np.c_[z,s,age])[0];pr=(rs[0,1]-rs[0,2]*rs[1,2])/np.sqrt((1-rs[0,2]**2)*(1-rs[1,2]**2));print('partial',pr,L.partial_spearman(z,s,[age]))
from sklearn.metrics import roc_auc_score
E
sed -i '$d' $TMPDIR/a/t.py
cat >> $TMPDIR/a/t.py <<'E'
print('auc',L.auc(z,low), stats.mannwhitneyu(z[~low],z[low]).statistic/(low.sum()*(~low).sum()))
import statsmodels.api as sm
q=L.regression(z,s,2);m=sm.OLS(z,sm.add_constant(np.c_[s,s**2])).fit();print('reg',q['R2']-m.rsquared,q['F']-m.fvalue,q['ll']-m.llf)
# search
RR=np.tanh(r.normal(size=(N,1,2,10))*.3); A_,B_=L.search(RR,s,age,low,fold)
i=L.cv_index(L.lpc_matrix(RR[:,0,1],5),low,fold)[:,2];print('search',A_[0,1,3,2]-L.partial_spearman(i,s,[age])[0],B_[0,1,3,2]-stats.spearmanr(i,s)[0])
t=np.arange(60001)/500; y=np.sin(2*np.pi*10*t)+np.sin(2*np.pi*60*t); f,p=L.welch(L.prep(y[None]));print('notch 60/10',p[0,np.argmin(abs(f-60))]/p[0,np.argmin(abs(f-10))])
print('shapes',len(L.BANDS)); 
pk=L.lpc_poles(R[0,0,:7]);print('poles',pk[0])
g=low.astype(int);yy=z/10+g*.8;ri=L.random_intercept(yy,s,g,1);print('RI',ri)
import pandas as pd
mm=sm.MixedLM(yy,sm.add_constant(s-s.mean()),groups=g).fit(reml=False);print(' statsmodels LR',2*(mm.llf-sm.OLS(yy,sm.add_constant(s)).fit().llf))
E
cd $TMPDIR; NUMBA_CACHE_DIR=$TMPDIR/n timeout 600 $TMPDIR/v/bin/python $TMPDIR/a/t.py 2>&1 | grep -v -i warn | tail -40
```

```
(2, 29) burg refl maxdiff 1.4477308241112041e-13 ac 5.284661597215745e-14
(4, 18) burg refl maxdiff 1.3531431530822147e-10 ac 2.55351295663786e-14
(2, 7) burg refl maxdiff 3.5223620184599014e-05 ac 4.827249711070181e-13
fold class sizes [(7, 8), (7, 8), (6, 9), (6, 9), (6, 9), (6, 9), (6, 9), (6, 9), (6, 9), (6, 8)]
cv_index diff [np.float64(3.3306690738754696e-16), np.float64(3.4416913763379853e-15), np.float64(6.106226635438361e-15), np.float64(1.1268763699945339e-14), np.float64(8.415490526658687e-14)]
loo diff 9.009459844833145e-14
lpc 0.0
partial 0.8486395310526724 (0.8486395310526725, 3.238075904848824e-42)
auc 0.599925843529848 0.599925843529848
reg 0.0 0.0 0.0
search 6.938893903907228e-18 1.3877787807814457e-17
notch 60/10 9.919929806991834e-06
shapes 406
poles [30.53901966 22.87529259 10.25676057]
RI {'var': np.float64(0.11337722238200329), 'LR': np.float64(72.78464999580393), 'p': 1.4459712654554554e-17}
 statsmodels LR 72.78464999558284
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/a/quotes.py <<'E'
import re,yaml
W=''
n=lambda s:re.sub(r'[\s‐‑–—−-]+','',s).lower()
t=n(open(W+'paper/10.1038-s41531-023-00602-0.txt').read())
d=yaml.safe_load(open(W+'anjum-2024.yaml'))
print(len(d['claims']),'claims')
for c in d['claims']:
    for q in re.split(r'\.\.\.',c.get('quote','')):
        if q.strip() and n(q).strip('.') not in t: print(c['id'],'|',q[:150])
E
$TMPDIR/v/bin/pip install -q pyyaml 2>&1 | grep -v notice; $TMPDIR/v/bin/python -I $TMPDIR/a/quotes.py; grep -n -E "^\| *(MoCA|NIH|R|F-|Acc|AUC|Sens|Spec)|Pearson" paper/*.txt | cut -c1-400 | head -30; sed -n '560,583p' paper/*.txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/a/ba.py <<'E'
import numpy as np
from scipy import signal
r=np.random.default_rng(1);x=np.cumsum(r.normal(size=80000))*.05+r.normal(size=80000)
def burg(y,K):
    f=y.copy();b=y.copy();k=[]
    for m in range(K):
        ff=f[1:];bb=b[:-1];q=-2*ff@bb/(ff@ff+bb@bb);k.append(q);f,b=ff+q*bb,bb+q*ff
    return np.array(k)
for b in [(2,7),(4,9),(3,10),(2,17),(7,28),(17,27),(2,29)]:
    B,A=signal.butter(6,b,'bandpass',fs=500);y=signal.filtfilt(B,A,x)
    s=signal.sosfiltfilt(signal.butter(6,b,'bandpass',fs=500,output='sos'),x,padlen=36)
    print(b,'max pole ba',abs(np.roots(A)).max().round(5),'rel diff',np.abs(y-s).max()/s.std(),'refl diff',np.abs(burg(y,10)-burg(s,10)).max())
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/a/ba.py
```

```
(2, 7) max pole ba 1.04025 rel diff nan refl diff nan
(4, 9) max pole ba 1.04969 rel diff nan refl diff nan
(3, 10) max pole ba 1.04343 rel diff nan refl diff nan
(2, 17) max pole ba 1.02487 rel diff 27606397709468.69 refl diff 0.012877096893899265
(7, 28) max pole ba 0.98611 rel diff 0.32661635879083317 refl diff 1.7160854047792995e-06
(17, 27) max pole ba 0.98734 rel diff 0.15052412817860736 refl diff 1.0561185271873441e-06
(2, 29) max pole ba 0.99603 rel diff 0.1459126653836129 refl diff 8.745075086791232e-05
```

**Agent calls Bash**

```bash
cat > $TMPDIR/a/rel.py <<'E'
import json,urllib.request
def q(s):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":s}).encode(),headers={"content-type":"application/json","User-Agent":"research-client"})
    return json.load(urllib.request.urlopen(r,timeout=60))
for ds in ("ds004574","ds004579","ds004580","ds004584"):
    try:
        s=q('{dataset(id:"%s"){latestSnapshot{tag description{Name} files{filename urls}}}}'%ds)["data"]["dataset"]["latestSnapshot"]
        print(ds,s["tag"],s["description"]["Name"],[f["filename"] for f in s["files"] if not f["filename"].startswith("sub-")])
        for f in s["files"]:
            if f["filename"]=="participants.tsv":
                L=urllib.request.urlopen(f["urls"][0],timeout=60).read().decode().splitlines();print(len(L)-1,L[0],'|',L[1])
    except Exception as e: print(ds,repr(e)[:200])
E
python3 -I $TMPDIR/a/rel.py
```

```
ds004574 1.0.0 Cross-modal Oddball Task. ['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', 'task-Oddball_events.json', '.datalad', 'code']
146 participant_id	GROUP	ID	EEG	BEHAVIOR	AGE	GENDER	MOCA	UPDRS	TYPE | sub-001	PD	1004	PD1004	Subject_1001_10-Oct-2017_10.47h	80	M	19	28	1
ds004579 1.0.0 Interval Timing Task ['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', 'task-IntervalTiming_events.json', '.datalad']
139 participant_id	GROUP	ID	EEG	AGE	GENDER	MOCA	UPDRS	TYPE | sub-001	PD	1005	PD1005	80	M	19	28	1
ds004580 1.0.0 Simon-conflict Task. ['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', 'task-Simon_events.json', '.datalad']
147 participant_id	GROUP	ID	EEG	BEHAVIOR	AGE	GENDER	MOCA	UPDRS	TYPE | sub-001	PD	1003	PD1003	Subject_1001_10-Oct-2017_10.26h	80	M	19	28	1
ds004584 1.0.0 Rest eyes open ['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', 'task-Rest_events.json', '.datalad']
149 participant_id	GROUP	ID	EEG	AGE	GENDER	MOCA	UPDRS	TYPE | sub-001	PD	1001	PD1001	80	M	19	28	1
```

**Agent**

## A. Outcomes

I used the setting the notebook fixes in advance: seed 0, S-a, H-a, V-a. The claims file has 38 claims; 29 are tested and 9 are blocked.

| Claim | Outcome | Reason |
|---|---|---|
| methods-impairment-counts | reproduced | 53, 11 and median 26, all exact (cell 15). |
| table1-moca-lower-in-pd | reproduced | 24.31 against 26.67, p = 0.00023 (cell 17). |
| table1-nih-lower-in-pd | blocked (data_missing) | No NIH-Toolbox scores in the archive. |
| fig2a-beta-power | partially_reproduced | P4 is the top electrode. S-a gives 0.324, just below the 0.333 bound, with p = 6e-5. S-b gives 0.366, which would be reproduced (B2). |
| fig2a-alpha-power | reproduced | P2 is the top electrode: 0.290 (S-a) and 0.286 (S-b), both p < 0.001. |
| fig2a-gamma-power | reproduced | C4 is the top electrode: 0.258 and 0.250, p about 0.002. |
| fig2a-delta-power | reproduced | P2 is the top electrode: 0.244 and 0.249, p < 0.003. |
| fig2a-theta-power | not_reproduced | At F5, S-a gives -0.154, p = 0.062. S-b gives -0.170, p = 0.039, which would be reproduced (B2). |
| fig2b-alpha-theta-ratio | reproduced | P4 is the top electrode at 0.362, p = 6e-6; 51 of 60 electrodes are significant. |
| fig2c-single-electrode-leapd | partially_reproduced | 7 of the 8 named electrodes exceed 0.369 (F4 is 0.326, rank 57), and 5 are in the best eight. All ten settings give partial. |
| fig2d-frequency-ranges | partially_reproduced | 6 of 8 fall on their side. This is fragile: H-b gives 5, and the other H-a seeds give 5, 3, 7 and 6. |
| fig2e-spectral-differences | reproduced | The LPC peak is at 9.55 Hz (impaired) and 10.75 Hz (normal). The raw density is higher in the normal group at 19 of 19 bins. |
| fig2f-theta-alpha-frequency | partially_reproduced | Slope 1.035 (a) and 1.036 (b), above the 0.99 bound, p about 1.5e-6; 4 participants left out. |
| fig2f-beta-amplitude | reproduced | The slope is positive with p from 0.0008 to 0.016 under every reading and scale. |
| table2-leapd-moca | reproduced | Mean 0.656, LOOCV 0.656, p = 1e-19. All H-a seeds agree; three of five H-b seeds give partial. See B1. |
| results-leapd-stronger-than-beta | reproduced | 0.656 against 0.324, Steiger z = 4.37, p = 1.3e-5; Fisher p = 1.2e-4. See B1. |
| table2-moca-pd-and-controls | not_reproduced | Controls (0.645) are higher than PD (0.598), the reverse of the claim, and outside tolerance. H-b gives partial (B3, B4). |
| results-moca-relation-with-confounds | blocked (data_missing) | GDS, LEDD and disease duration are absent. The testable part holds in cell 49: with sex, age and UPDRS, every p < 1e-5. |
| supptable2-shuffled-moca | reproduced | Median p 0.52; every setting is at least 0.39. |
| table2-out-of-sample-moca | blocked (data_missing) | The 32 participants are not in the archive. |
| table2-regression-fit | partially_reproduced | Both models have p < 0.001. R2 of 0.345 and 0.406 are below the bounds of 0.351 and 0.414, and R2 is lower in PD than in controls. |
| results-quadratic-better | reproduced | LR 14.3, p = 1.5e-4. Two of ten settings give partial. |
| results-no-pd-effect | reproduced | p = 0.46 and 0.65; no setting is below 0.05. |
| supptable2-shuffled-regression | reproduced | Median p 0.44 and 0.41. |
| results-out-of-sample-regression | blocked (data_missing) | As above. |
| suppfig1-nih-spectral-power | blocked (data_missing) | No NIH scores. |
| table2-nih-leapd | blocked (data_missing) | No NIH scores. |
| table2-nih-pd-and-controls | blocked (data_missing) | No NIH scores. |
| supptable2-shuffled-nih | blocked (data_missing) | No NIH scores. |
| table2-detection-all | partially_reproduced | AUC 0.847, accuracy 76.95 and sensitivity 85.65 are within tolerance. Specificity 70.4 is below 73.03. |
| fig3c-spectral-auc | reproduced | 0.680 and 0.605 (0.634 under S-b), both below 0.845. |
| table2-detection-pd-and-controls | partially_reproduced | At seed 0, 5 of 8 values are within tolerance and the pattern holds. This is very fragile (B3). |
| supptable2-shuffled-detection | reproduced | Median p 0.46, accuracy 49.5% and AUC 0.506, against the paper's 50.34% and 0.49. |
| suppfig3-balanced-groups | partially_reproduced | Reading (a): AUC 0.829, accuracy 77.3 and sensitivity 84.8 pass; specificity 69.8 is below 71.82. |
| table2-out-of-sample-detection | blocked (data_missing) | As above. |
| fig3e-number-of-electrodes | not_reproduced | Rho gains 21% beyond 10 electrodes (limit 10%). Nine of ten settings agree. |
| fig3e-truncation | partially_reproduced | Every measure rises with length (p < 1e-9), but only 3 of 6 values are within tolerance. |
| results-truncation-shuffled | reproduced | The lowest median p at any length is 0.38 (rho) and 0.40 (classes). |

**Archive check of the blocked claims.**
- ds004584 has one snapshot, 1.0.0, with 149 participants. The `participants.tsv` columns are GROUP, ID, EEG, AGE, GENDER, MOCA, UPDRS and TYPE, and there is no phenotype file.
- I also looked at ds004574, ds004579 and ds004580, which appear to come from the same group. They have no NIH, GDS, LEDD or duration columns either.
- All nine blocks are justified. Only the confounds claim is partly testable, and cell 49 does that.

## B. Problems

1. **[affects a conclusion] The reproduced LEAPD-MoCA correlation is no better than chance once the search is counted (cells 33 and 43).**
   - Repeating the whole search on shuffled scores gives a combined LOOCV rho of 0.60 to 0.72 (mean 0.662) and an AUC of 0.81 to 0.88 (mean 0.836). The real data give 0.656 and 0.845.
   - Putting the search inside outer folds gives rho 0.22, AUC 0.62 and accuracy 53.7%, below the 57% from calling everyone normal.
   - This follows the paper's procedure, so the criterion outcomes stand. They must not be read as evidence that LEAPD indexes cognition. The same applies to every claim built on the combined index, including its advantage over beta power and the detection claims.
   - The paper's randomization test keeps the parameters fixed, so it cannot detect this. "Reproduced" on the shuffled claims does not rule out overfitting.
   - The null uses 10 shuffles and the nested estimate one split. That is enough for the direction, not for a precise p.

2. **[affects a conclusion] The reading labelled best supported for spectra (S-a) decides two outcomes against the evidence (cells 21 and 29).**
   - S-b gives 0.366, 0.286, 0.250, 0.249 and -0.170. The paper prints 0.37, 0.29, 0.25, 0.25 and -0.17.
   - S-a misses beta and theta. S-b would make both reproduced.
   - The claims file also takes its Welch settings from `display_psdB.m` but not the normalization that, by its own account, the function calls.
   - The preset rule should stand, since switching now would be choosing by outcome. The conclusion should say that the paper probably used S-b.

3. **[affects a conclusion] Several outcomes depend on the arbitrary fold seed (cells 35, 47 and 65).**
   - table2-detection-pd-and-controls: the claimed pattern holds in only one of five H-a seeds, the deciding one, and in 4 of 10 settings. At seed 0 the control AUC is lower by only 0.01.
   - table2-moca-pd-and-controls: H-a gives not_reproduced for seeds 0, 1 and 2, and partial for seeds 3 and 4.
   - fig2d-frequency-ranges: at P6, CP2 and F4, the best bands above and below 20 Hz differ by about 0.01 in rho, so the chosen band is mostly noise.

4. **[affects a conclusion] H-a as the best supported reading is debatable (claims file, header H).** The Methods word the cost function as "Spearman's rho correlation" with no age adjustment. At seed 0, H-b would change fig2d to not_reproduced and table2-moca-pd-and-controls to partial. Both are shown.

5. **[does not affect a conclusion] An unexplained data check (cell 4).** Two recordings correlate at 0.671 at Cz after differencing. The notebook neither names the pair nor explains it. Shared line noise is possible, but distinct checksums do not exclude overlapping data.

6. **[does not affect a conclusion] Filter form (`design`, `_filtfilt`).** The helper uses second-order sections.
   - On synthetic data, SciPy's transfer-function form of `butter(6, band)` was unstable for 2–7, 4–9, 3–10 and 2–17 Hz at 500 Hz. It was stable for 2–29, 7–28 and 17–27 Hz.
   - If the authors used that form, their search over low bands would differ. The helper's choice is the sound one, but the notebook does not mention the issue.
   - `butter(6, band)` is a 12th-order bandpass, applied twice. "6th order" could also mean `butter(3, band)`, which was not run.

7. **[does not affect a conclusion] Averaged and pooled p-values (cells 43, 47 and 53).** The p-values in the "mean" rows, and those pooled over 100 rounds, have no inferential meaning. The criteria correctly use the LOOCV p.

8. **[does not affect a conclusion] Extreme recording kept (cell 7).** sub-087 has a median electrode SD of 3366, against a typical 23. Keeping it follows the paper, but its influence is not shown.

**Checks that passed.**
- On synthetic inputs, these agreed with independent implementations: filter plus Burg LPC, k-fold and leave-one-out indices, partial Spearman, AUC, regression, the random-intercept LR and the search objective. The largest gap was 3.5e-5, in one reflection coefficient of a 2–7 Hz band.
- The notch works, and there are 406 bands.
- Subspaces are fitted on training participants only. The only leakage is the paper's own parameter selection.
- Every claims-file quote matches the paper text.
- I found no clear misreading of the paper, only the debatable labels in B2 and B4.

## C. What I could not check

- **The 2020 MATLAB code**, which is the source for Burg, the filter, the notch, the Welch settings, the band step and stratification. Quoting the relevant lines, especially whether `create_filter.m` returns [b,a] or sections, would settle B6.
- **`docs/protocol.md` and `docs/archives/`**, which are not in my directory. I worked from the task text.
- **The 0.671 correlation.** Printing the pair, and its correlation after low-pass filtering, would settle it.
- **A p-value for LEAPD against the search-matched null.** At least 100 shuffles of the full search (about 8 s each, judging from cell 12) and several nested splits would give one.
- **Sensitivity to filter order and minimum bandwidth.** This needs a rerun with `butter(3, band)` and with narrower bands.
- **Figures 2 and 3 of the paper.** I did not view the images, so the values read by eye in the fig2d, fig2e and fig3e criteria are unverified.
- **The notebook run itself.** I did not re-run it or download any EEG. The outputs are taken as executed.

## End of run

24 turns, 3 minutes, $1.73 at API prices, result: success.
