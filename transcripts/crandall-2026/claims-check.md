# crandall-2026 · claims-check · run 50688365611

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/ claims/ | head -50; sed -n '/Reader/,/^## /p' docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## Reader/,/^## Author/' docs/protocol.md; ls paper/ | grep -i crandall; cat claims/crandall-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## Reader/,/^## Author/' docs/protocol.md | head -400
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
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper/; cat claims/crandall-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/crandall-2026.yaml"
}
```

```
1	# Claims for Crandall, Schuessler, Belik et al. (2026), Nature Communications,
2	# doi:10.1038/s41467-026-72693-1, "Cuffless hemodynamic monitoring with physics-informed machine
3	# learning models", tested on PhysioNet pulsedb-ext-synthetic-model.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
5	# 2026-12-20, protocol pilot-20 as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, open access, as served by Europe PMC (PMC13376922, JATS
8	# flattened to paper/10.1038-s41467-026-72693-1.txt): main text, figure legends, Tables 1 to 3,
9	# Methods, Data and Code availability. The same file holds the supplements, from the publisher's
10	# site: the Supplementary Information (MOESM1, 169 pages, text only, extracted with PyMuPDF; its
11	# PDF is over the store's size limit and was not stored), the description of additional files
12	# (MOESM2) and Supplementary Data 1 (MOESM3, Table S14, statistics for Supplementary Figs 17, 18,
13	# 25 and 29). No PDF of the main article was supplied, so Figures 1 to 6 were not seen, only
14	# their legends and the sentences that cite them; the numbers tested here are all printed in the
15	# text, Table 3 or the Supplementary Information. The Supplementary Information numbers figures
16	# one higher than the published article in places (its "Fig. 5" for the synthetic results is the
17	# published Fig. 4, its "Fig. 4a" for the population architecture is the published Fig. 5a).
18	#
19	# Code read: none. Code availability says the code is protected under a pending patent (US
20	# 18/586,197) and is not public. Every method below is from the Methods and the Supplementary
[... 742 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/crandall-2026.yaml paper/10.1038-s41467-026-72693-1.txt; wc -l paper/10.1038-s41467-026-72693-1.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes (20 claims, 0 problems). Next I'm checking each claim against the paper text.

**Agent calls Bash**

```bash
cd paper; f=10.1038-s41467-026-72693-1.txt; grep -n "^#\|^[A-Z][A-Za-z ,]*$" $f | head -150
```

```
9:## Abstract
15:## Introduction
23:## Wearable smartwatch for continuous cuffless blood pressure and blood velocity monitoring on the basis of electrical bioimpedance.
27:## Results
29:## Wearable smartwatch
35:## Fluid parameters and blood conductivity
41:## Influence of brachial blood pressure, wall shear stress, and radial arterial radius on radial blood volume and conductivity.
51:## Sources of bioimpedance signals
57:## Influence of anatomical, physiological, and experimental factors on electrical resistance.
65:## Physics-informed machine learning
69:Demographic and anthropometric data for cohort of healthy individuals who participated in laboratory experiments
71:Demographic and anthropometric data for cohort of healthy individuals who participated in laboratory experiments
75:Mean
77:Standard deviation
79:Minimum
81:First quartile
83:Median
85:Third quartile
87:Maximum
553:## Hemodynamic monitoring with a signal-tagged physics-informed neural network (sPINN) model using synthetic data.
[... 130 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-72693-1.txt",
 "limit": 68,
 "offset": 1
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-72693-1.txt",
 "limit": 440,
 "offset": 548
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-72693-1.txt",
 "limit": 90,
 "offset": 1311
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 987,1310p 10.1038-s41467-026-72693-1.txt | grep -v '^$' | paste -sd'|' | sed 's/|All|/\nAll|/g; s/|HTN|/\nHTN|/g; s/|CVD|/\nCVD|/g; s/|Other|/\nOther|/g; s/|Biological/\nBiological/g'
```

```
Summary of signal-tagged physics-informed neural network results|Summary of signal-tagged physics-informed neural network results|Dataset|Test data included|Model type|Signal-tagged physics-informed neural network|SBP|DBP|BP waveform|r 2|MAE|SD|r 2|MAE|SD|AMAE|ARMSE|(mm Hg)|(mm Hg)|(mm Hg)|(mm Hg)|(mm Hg)|(mm Hg)|Group 1
All|PM|0.575|7.24|6.98|0.629|5.45|5.19|6.29|6.64
All|P|0.428|8.59|8.34|0.448|6.67|6.56|7.56|8.02
All|S|0.626|6.62|6.42|0.680|4.99|4.78|5.85|6.23|Group 2
All|P|0.774|7.26|8.46|0.807|3.89|4.63|5.54|6.14
HTN|P|0.752|8.25|10.23|0.854|4.30|5.45|6.32|7.02
CVD|P|0.859|6.67|6.96|0.811|3.30|3.24|4.87|5.42
Other|P|0.588|6.67|7.24|0.642|3.86|4.47|5.21|5.73|Group 2
All|S|0.860|6.25|5.75|0.895|3.30|2.97|4.94|5.48
HTN|S|0.861|7.16|6.45|0.922|3.77|3.38|5.74|6.39
CVD|S|0.944|5.92|4.91|0.913|3.07|2.46|4.51|5.00
Other|S|0.662|5.55|5.36|0.836|2.98|2.76|4.47|4.93|PulseDB 22 synthetic
All|P|0.998|0.57|0.76|0.974|0.85|1.02|0.76|0.95
Biological variability|PM|0.969|2.43|2.54|0.686|3.27|3.04|3.13|3.52|Prediction accuracies for each model trained and tested with various datasets.|All the results are shown without test-exclusive individuals.|MAE mean absolute error, AMAE average MAE, RMSE root mean square error, ARMSE average RMSE, SD standard deviation, HTN hypertension, CVD cardiovascular disease, BP blood pressure, SBP systolic blood pressure, DBP diastolic blood pressure, P population-wide, PM population-wide + metadata, S subject-specific.|To further evaluate the limits of our sPINN models’ prediction precision, we trained subject-specific sPINN models (Fig. 6a , Table 3 and Supplementary Tables 11, 12 ). At the cost of per-subject training, these models outperformed the population-wide approach and achieved higher precision across all cohorts. When all patients were grouped, these models yielded r 2 = 0.860 and r 2 = 0.895 for SBP and DBP predictions, respectively (Fig. 6b, c ). Model performance was further improved in the clinical subgroups, reaching r 2 = 0.861 and 
[... 1 more lines not kept]
```

**Agent**

Main text checked. Table 3's Group 1 results (healthy cohort, r2 0.575/0.629 etc.) have no claim; I'll add one. Now checking the supplement passages the claims cite.

**Agent calls Bash**

```bash
grep -n "8\.3\.2\|7\.1\.2\|7\.1\.3\|Supplementary Table 9\b\|Supplementary Table 12\|Table S9\|Table S12\|0\.998\|2\.21\|18\.64\|0\.965\|Wasserstein\|PulseDB100\|2,265\|2265\|Bland" 10.1038-s41467-026-72693-1.txt | head -80
```

```
549:We first validated the sPINN architecture with a hybrid dataset comprising experimental arterial line BP waveforms from the PulseDB database 22 and synthetic resistance signals generated by our multiscale model (Fig. 4a and Supplementary Fig. 20 ). The sPINN generated interpretable, spatiotemporal predictions of BP and V fields that were informed both by measured data and constrained by the governing fluid-dynamics equations in a compliant arterial domain (Fig. 4b , Supplementary Discussion 6, 7 and Supplementary Figs. 21, 22 ). The model achieved high prediction precision for systolic BP (SBP) and diastolic BP (DBP) (Fig. 4c ), with coefficients of determination of r 2 = 0.998 and r 2 = 0.974, respectively (Fig. 4d, e ). The axial V predictions were very accurate, with an error of < 1.8 cm/s (Fig. 4b ). Moreover, the predicted versus ground-truth Vs showed excellent agreement for both the systolic and diastolic average V ( r 2 = 0.994 and r 2 = 0.888, respectively) (Fig. 4d, e ), further validating the model’s ability to learn the mapping from BioZ to the underlying fluid dynamics.
551:Hemodynamic monitoring with a signal-tagged physics-informed neural network (sPINN) model using synthetic data. a Flowchart illustrating the generation of synthetic resistance signals. b i. Predicted and modeled arterial velocity fields plotted for radial and axial locations in the artery at five different indicated times. ii. Axial velocity profiles evaluated at inlet. c Example experimental and predicted BP waveforms. Analysis of BP and blood velocity predictions at d , systole and e , diastole. i. Correlation; ii. Bland-Altman plots; iii. Absolute prediction error histogram plots; and iv. Correlation plots for the artery cross-sectional mean velocity. f Framework to generate synthetic data with biological variability. g Systolic blood pressure (SBP) correlations. h Diastolic blood pressure (DBP) correlations. The x - and y - axes are consistent across columns. Scale bars in ( 
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 4880,5010p 10.1038-s41467-026-72693-1.txt
```

```
=== page 39 ===
Supplementary Discussion 7. Signal-tagged physics-informed neural network
Go to the top | 39 of 169
7
Supplementary Discussion 7. Signal-tagged physics-informed
neural network
7.1
Data sources and preprocessing
7.1.1
Data sources
We consider five different base datasets: three experimental and two hybrid experimental-synthetic,
summarized in Supplementary Table 9. We collected two experimental datasets; see Group 1 and
Group 2 in Supplementary Discussion 6. The other experimental dataset is the Graphene-HGCPT99
dataset. For Group 1 and Group 2 base datasets, we created different datasets for population-wide
and subject-specific models (Supplementary Table 9). For the hybrid experimental-synthetic datasets,
we use PulseDB,100 an online database of experimental radial BP signals, and our forward model to
generate a set of corresponding synthetic wrist surface resistance signals (Supplementary Fig.18).
We also created an additional dataset by varying biological parameters within the forward model.
Details on the generation of these two hybrid experimental-synthetic datasets are described below.
Each dataset consists of a set of paired BP, {pk}k∈[Nd], and resistance signals, {Rk}k∈[Nd]. pk is
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 6230,6265p 10.1038-s41467-026-72693-1.txt; echo ----; sed -n 6555,6760p 10.1038-s41467-026-72693-1.txt
```

```
signal encoding to learn compact, faithful representations is fairly standard in ML, as far as we know,
using a (pretrained) signal encoding as input to a PINN represents a novel aspect of our architecture.
8.3.2
Results and discussion
A summary of all model accuracies for our experimental (Group 1 and Group 2) and synthesized
(PulseDB100) datasets is given in Table 3 (accuracies for the Graphene-HGCPT99 dataset are tabu-
lated in Supplementary Table 12), a comparison of our results with baseline traditional ML methods
is given in Supplementary Table 12, and a comparison of our ML results with competing BP studies
is given in Supplementary Table 11. Overall, our population-wide model achieves state-of-the art re-
sults for predicting BP based on BioZ cuffless studies. This is a promising step forward for cuffless
BP prediction as we demonstrate the potential for population-wide and general BioZ based inference
models.
In what follows, we discuss results for models trained for each of the four datasets described in
Supplementary Discussion 7.1.1 (Supplementary Table 9 and Supplementary Table 10). For each
model, we report and discuss
1. The coefficient of determination, r2, along with the statistical significance, p, obtained from lin-
early regressing the predicted SBP/DBP values on the ground truth values. We chose to report
r2 values instead of concordance correlation coefficient values to facilitate their comparison with
previous studies.
2. MAE±SD for SBP/DBP predictions.
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Supplementary Table 1\.\|Supplementary Table 2\.\|Supplementary Table 3\.\|Supplementary Table 9\.\|Supplementary Table 10\.\|Supplementary Table 12\.\|Supplementary Fig.20\.\|Supplementary Fig.29\.\|Supplementary Fig.41\.\|Supplementary Fig.25\." 10.1038-s41467-026-72693-1.txt
```

```
1759:"Samples sizes and statistics analyses. Additional Supplementary Table files related to Supplementary Fig.17, Supplementary Fig.18, Supplementary Fig.25, and Supplementary Fig.29."
2356:30 Supplementary Fig.20. Comparison of synthetically generated resistance signals from
2372:35 Supplementary Fig.25. Vital data for the healthy cohort and blood velocity predictions
2384:39 Supplementary Fig.29. Signal-tagged physics-informed neural network physics regular-
2419:51 Supplementary Fig.41. Pilot longitudinal experimental design and data temporal depen-
2428:54 Supplementary Table 1. List of Navier-Stokes, Maxwell-Fricke, and Maxwell modeling
2431:55 Supplementary Table 2. List of Sobol indices for blood conductivity global sensitivity
2434:56 Supplementary Table 3. List of Sobol indices for resistance global sensitivity analysis 140
2447:62 Supplementary Table 9. Datasets analyzed using signal-tagged physics-informed neural
2450:63 Supplementary Table 10. Signal-tagged physics-informed neural network model speci-
2455:65 Supplementary Table 12. Benchmark comparison to traditional machine learning meth-
4688:resting everyday for one week Supplementary Fig.41.
4748:forms used for analysis are summarized in Supplementary Fig.15 and Supplementary Table 9.
4878:2. The datasets are summarized in Supplementary Table 9.
4891:summarized in Supplementary Table 9. We collected two experimental datasets; see Group 1 and
5468:choice; these are summarized in Supplementary Table 10. For example, for synthetic and subject-
5642:number of epochs trained, and starting learning rate can be found in Supplementary Table 10.
5685:can be found in Supplementary Table 12. For the Group 1 and Group 2 experimental data that we
5695:Supplementary Table 12. These ML results are discussed in Supplementary Discussion 8.3.
5863:of experimentally recorded data as illustrated in Supplementary Fig.20.
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 7874,8160p 10.1038-s41467-026-72693-1.txt | grep -v '^$' | paste -sd'|' | fold -w 4000
```

```
Supplementary Table 1. List of Navier-Stokes, Maxwell-Fricke,|and Maxwell modeling parameters|∗Tissue electrical conductivity ranges are reported from 1 kHz to 1 MHz, while the nominal value was|selected at 50 kHz. RBC, red blood cell; BP, blood pressure; ST, structured tree.|=== page 137 ===|Go to the top | 137 of 169|Parameters (units)|Nominal value|Minimum|Maximum|References|Scaling parameters|Radial length scaling Lrs|1|0.875|1.125|Axial length scaling Las|1|0.875|1.125|Fluid parameters|2π over period (1/s)|2π(81.8/60)|2π(132.1/60)|2π(52.5/60)|Avram et al.216|BP Fourier coefficients|-|-|-|Young’s Modulus of radial wall (MPa)|0.45|0.2|1.0|van de Vosse et al.217|Radial wall thickness ratio h/ˆa|0.197 / 1.22|0.05|0.25|Mourad et al.198|Blood density (kg/m3)|1,050|1,025|1,060|IT’IS218|Wall density (kg/m3)|1,102|1,056|1,147|IT’IS218|Blood viscosity (kg/m/s)|3.5·10-3|3·10-3|4·10-3|De Forest et al., Ch 3.1219|Average radial radius  ̄a (mm)|1.22·Lrs|0.62·Lrs|1.82·Lrs|Kotowycz et al.220|Average mean BP (mm Hg), ˆ|B0|85|-|-|Poisson’s ratio|0.5|-|-|Zamir79|Axial length measured L (cm)|4.35|-|-|Mean wall shear stress (Pa)|0.82|0.305|1.335|Girerd et al.221|Branching parameters|Radial length Lr (cm)|23.5·Las|-|-|Stergiopulos et al.200|Radial length to wrist/watch|Lr −L|-|-|Brachial radius (mm)|2.15·Lrs|1.33·Lrs|2.97·Lrs|Dibble et al.222|Brachial wall thickness ratio|(0.29 / 2.15)(h/ˆa)/(0.197/1.22)|-|-|Iwamoto et al.223|Brachial length of interest (cm)|25.09/4·Las|-|-|Brachial wall shear stress (MPa)|0.42|0.14|0.70|Dammers et al.224|Brachial Young’s modulus (MPa)|0.45|0.2|1.0|van de Vosse et al.217|Ulnar A. radius au (mm)|1.07·Lrs|0.54·Lrs|1.60·Lrs|Kotowycz et al.220|Ulnar A. wall thickness ratio|h/ˆa|-|-|Ulnar A. length (cm)|6.7·Las|-|-|Stergiopulos et al.200|Ulnar I. radius (mm)|0.91·ˆa/1.5|0.9|1.05|Reymond et al.118|Ulnar I. wall thickness ratio|h/ˆa|-|-|Ulnar I. length (cm)|7.9·Las|-|-|Stergiopulos et al.200|Ulnar B. radius (mm)|1.725·ˆa/1.5|-|-|Ulnar B. radius|au|-|-|Ulna
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 8160,8700p 10.1038-s41467-026-72693-1.txt | grep -v '^$' | paste -sd'|' | fold -w 5000
```

```
Parameters|Mean conductivity|First order sobol index|First order confidence|Total order sobol index|Total order confidence|Heart rate|1.424E-04|1.553E-04|3.103E-04|5.526E-06|Young’s modulus|9.734E-04|3.044E-04|1.222E-03|1.521E-05|Wall thickness ratio|1.046E-03|2.992E-04|1.214E-03|1.511E-05|Blood density|1.156E-06|3.810E-06|1.935E-07|4.836E-09|Artery wall density|6.063E-08|1.044E-07|1.490E-10|7.247E-12|Blood viscosity|1.570E-05|6.622E-05|5.795E-05|1.885E-06|Radial artery radius|2.129E-04|1.479E-04|2.776E-04|3.770E-06|Radial mean shear stress|3.662E-04|2.376E-04|7.334E-04|1.377E-05|Hematocrit|5.725E-01|5.848E-03|5.787E-01|4.817E-03|Plasma conductivity|4.156E-01|5.198E-03|4.214E-01|3.681E-03|Axis length ratio|1.565E-04|1.547E-04|2.973E-04|3.659E-06|Membrane shear modulus|-1.380E-05|4.752E-05|2.946E-05|1.070E-06|Radial blood pressure|3.014E-03|5.007E-04|3.357E-03|3.763E-05|Peak-to-peak conductivity|First order Sobol index|First order confidence|Total order Sobol index|Total order confidence|Heart rate|4.072E-02|3.605E-03|1.674E-01|2.998E-03|Young’s modulus|2.730E-02|4.092E-03|2.212E-01|4.038E-03|Wall thickness ratio|2.433E-02|3.927E-03|2.190E-01|3.966E-03|Blood density|-7.910E-05|1.846E-04|4.809E-04|2.496E-05|Artery wall density|3.113E-06|6.546E-06|5.468E-07|3.706E-08|Blood viscosity|9.166E-06|1.990E-03|4.947E-02|1.294E-03|Radial artery radius|5.464E-02|4.042E-03|2.086E-01|3.227E-03|Radial mean shear stress|4.967E-02|4.897E-03|3.119E-01|4.965E-03|Hematocrit|2.091E-03|4.208E-04|2.505E-03|3.739E-05|Plasma conductivity|9.031E-02|2.635E-03|1.005E-01|1.110E-03|Axis length ratio|1.836E-02|3.083E-03|1.050E-01|1.841E-03|Membrane shear modulus|-1.684E-04|9.369E-04|1.122E-02|6.621E-04|Radial blood pressure|2.460E-01|6.891E-03|6.518E-01|7.492E-03|Time of minimum resistance|First order Sobol index|First order confidence|Total order Sobol index|Total order confidence|Heart rate|-6.917E-04|4.637E-03|2.817E-01|5.351E-03|Young’s modulus|3.634E-03|4.748E-03|3.144E-01|5.779E-03|Wall thic
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 9815,10000p 10.1038-s41467-026-72693-1.txt | grep -v '^$' | paste -sd'|' | fold -w 5000; echo; echo =====; sed -n 10251,10420p 10.1038-s41467-026-72693-1.txt | grep -v '^$' | paste -sd'|' | fold -w 5000
```

```
Supplementary Table 9. Datasets analyzed using signal-tagged|physics-informed neural network models|Summary statistics for the four base and derived datasets described in Supplementary Discussion|7.1.1. The parameter m refers to the number of consecutive resistance periods (heartbeats). †: We|randomly sampled 100k BP waveforms from the PulseDB dataset subject to the criteria described in|Supplementary Discussion 7.1.2. P, population-wide; PM, population-wide + metadata; S, subject-|specific; reBAP, reconstructed brachial arterial pressure; BP, blood pressure.|Dataset|Model|Subjects|Test-|exclusive|subjects|m|Raw|segments|Training|segments|Test|segments|Target BP|waveform|Group 1|P & PM|73|4|5|223,156|72,358|11,686|reBAP|S|63|0|5|223,156|70,977|7,750|reBAP|Group 2|P|75|6|5|45,568|26,276|4,380|Central BP|S|48|0|5|45,568|23,207|1,732|Central BP|PulseDB100 synthetic|P|2,265|0|1|100,000|†|90,000|10,000|Radial BP|PulseDB100 synthetic|with biological variability|PM|2,265|0|1|500,000|500,000|350,000|Radial BP|Graphene-HGCPT99|P & S|7|0|5|24,233|8,267|661|reBAP|=== page 149 ===|Go to the top | 149 of 169|63|Supplementary Table 10. Signal-tagged physics-informed neu-|ral network model specifications and training details|Summary of model specifications and training details for the signal-tagged physics-informed neural|network models trained (Supplementary Discussion 7.6). Learning rate scheduler refers to the py-|torch learning rate scheduler. Total epochs is an upper bound for the number of epochs trained.|Training time is an estimate of the time the model was trained for. G-HGCPT, Graphene-HGCPT; P,|population-wide; PM, population-wide + metadata; S, subject-specific; NA, not applicable; RLROP,|ReduceLROnPlateau; CALR, CosineAnnealingLR.|Dataset|Model|Training|phases|Starting|learning|rate|Learning|rate|scheduler|Total|epochs|Phase 2|epochs|Phase 3|epochs|Training|time|(hr)|Total|model|parameters|Group 1|PM|1, 2, 3|3·10-4|RLROP|1,200|350|850|280|1,020,986|P|1, 2, 3|3·10-4|RL
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 10251,10540p 10.1038-s41467-026-72693-1.txt | grep -v '^$' | paste -sd'|' | grep -o "Group 2|P|16.*" | fold -w 3000; sed -n 9990,10010p 10.1038-s41467-026-72693-1.txt | paste -sd'|'
```

```
Group 2|P|16.32±13.62|0.128|9.02±7.34|0.241|14.02±12.28|0.334|7.93±6.61|0.409|9.22±8.50|0.697|5.79±4.71|0.687|7.26±8.46|0.774|3.89±4.63|0.807|PwTE|12.63±11.03|0.104|10.06±7.21|0.035|10.96±11.09|0.224|8.90±6.32|0.246|13.46±12.67|0.283|7.47±5.69|0.413|11.82±12.45|0.328|6.42±5.98|0.502|S|36.71±310.68|0.003|37.68±329.31|0.013|6.16±6.21|0.857|3.17±3.16|0.894|NA|NA|NA|NA|6.25±5.75|0.872|3.30±2.97|0.898|PulseDB100|synthetic|P|3.14±3.28|0.949|3.03±2.91|0.708|1.42±1.46|0.989|1.32±1.35|0.942|NA|NA|NA|NA|0.57±0.76|0.998|0.85±1.02|0.974|G-HGCPT99|P|12.13±10.75|0.228|10.47±8.02|0.208|7.81±7.03|0.682|5.69±4.98|0.734|9.20±8.17|0.555|6.52±5.50|0.660|6.87±7.42|0.699|5.19±5.58|0.734|S|8.78±8.83|0.576|7.19±6.26|0.610|7.61±6.56|0.715|5.26±4.77|0.770|NA|NA|NA|NA|6.52±6.05|0.770|4.51±4.15|0.828|=== page 154 ===|Go to the top | 154 of 169|66|Supplementary Table 13. Summary of advantages and limita-|tions of cuffless blood pressure measurement modalities|Summary of primary advantages and limitations of cuffless blood pressure measurement modalities.|BP, blood pressure; PTT, pulse transit time; PWA, pulse wave analysis. Further information can be|found in Supplementary Discussion 3.|Technology|Advantages|Limitations|Ambulatory BP monitoring|- Clinically validated|- Regulatory reference standard|- Bulky cuff and obtrusive pump|- Restrict mobility and sleep comfort|- Intermittent measurements|- Susceptible to cuff sizing and positioning errors|Photoplethysmography|- Widely integrated into wearables|- Sensitive to blood volume|- Large datasets|- PTT and PWA models lack theoretical underpinnings|- Limited tissue penetration depth|- Strongly affected by skin color,|tissue thickness, and ambient lighting|- Motion artifacts and vasoconstriction|degrade signal quality|Ultrasound|- Directly measures arterial wall motion|- Potential coupling with arterial|compliance modeling|- Arterial models lack theoretical underpinnings|- Power-consumption - Expensive|- Requires direct alignment with artery|- Impe
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "snapshot\|five different\|1\.75\|cross-section average\|cross-sectional mean velocity\|at inlet\|axial velocity profile" 10.1038-s41467-026-72693-1.txt | head -30
```

```
229:1.75:1.6 (1.65)
235:1.93:1.75 (1.93)
425:31.75:33.4 (32)
551:Hemodynamic monitoring with a signal-tagged physics-informed neural network (sPINN) model using synthetic data. a Flowchart illustrating the generation of synthetic resistance signals. b i. Predicted and modeled arterial velocity fields plotted for radial and axial locations in the artery at five different indicated times. ii. Axial velocity profiles evaluated at inlet. c Example experimental and predicted BP waveforms. Analysis of BP and blood velocity predictions at d , systole and e , diastole. i. Correlation; ii. Bland-Altman plots; iii. Absolute prediction error histogram plots; and iv. Correlation plots for the artery cross-sectional mean velocity. f Framework to generate synthetic data with biological variability. g Systolic blood pressure (SBP) correlations. h Diastolic blood pressure (DBP) correlations. The x - and y - axes are consistent across columns. Scale bars in ( b i) and ( c ), 1 cm and one-quarter period, respectively. AE absolute error, RMSE root mean squared error, SD standard deviation, SAT subcutaneous adipose tissue.
555:a Flowchart illustrating the generation of synthetic resistance signals. b i. Predicted and modeled arterial velocity fields plotted for radial and axial locations in the artery at five different indicated times. ii. Axial velocity profiles evaluated at inlet. c Example experimental and predicted BP waveforms. Analysis of BP and blood velocity predictions at d , systole and e , diastole. i. Correlation; ii. Bland-Altman plots; iii. Absolute prediction error histogram plots; and iv. Correlation plots for the artery cross-sectional mean velocity. f Framework to generate synthetic data with biological variability. g Systolic blood pressure (SBP) correlations. h Diastolic blood pressure (DBP) correlations. The x - and y - axes are consistent across columns. Scale bars in ( b i) and ( c ), 1 cm and one-quarter period, respectively. AE absolute error, RMSE root mean sq
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 6348,6365p 10.1038-s41467-026-72693-1.txt; echo ----; sed -n 7517,7525p 10.1038-s41467-026-72693-1.txt; echo ---; sed -n 5855,5866p 10.1038-s41467-026-72693-1.txt; grep -n "^Supplementary Discussion 8.2.1\|8\.2\.1\.3" 10.1038-s41467-026-72693-1.txt | head
```

```
8.3.2.2
Blood pressure and blood velocity for Group 1 experimental dataset
For our Group 1 experimental dataset (healthy lab cohort), results for our population-wide and subject-
specific models are presented in Supplementary Fig.25. Our population-wide sPINN models yielded
SBP and DBP regression coefficients of determination r2 = 0.575 (p <0.001) and r2 = 0.629 (p <0.001).
The corresponding MAE±SD for SBP and DBP predictions, respectively, are 7.24±6.98 and 5.45±5.19
mm Hg. A Bland-Altman analysis demonstrates the model displays a low prediction bias; the ME and
LOA, for SBP and DBP, respectively, are 0.10, [-16.54, 16.74] and -0.33, [-15.10, 14.44] mm Hg.
These results were evaluated on test sets that exclude test-exclusive subjects. Our subject-specific
sPINN models yielded SBP and DBP regression coefficients of determination r2 = 0.626 (p <0.001)
and r2 = 0.680 (p <0.001) The corresponding MAE±SD for SBP and DBP predictions, respectively,
are 6.62±6.42 and 4.99±4.78 mm Hg. A Bland-Altman analysis demonstrates the model displays a
low prediction bias; the ME and LOA, for SBP and DBP, respectively, are -0.22, [17.84, -18.28] and
-0.14, [13.40, -13.68] mm Hg.
The sPINN BP prediction metrics for the Group 2 dataset are broadly better than for Group 1; we
think this is at least partially explained by discrepancies between the datasets, rather than systemic
model issues. Summarily, the Group 1 dataset has a higher variance in its resistance signals than
Group 2 and Group 2 has a higher BP variance than Group 1. Specifically, we compute the sample
----
Supplementary Fig.20. Comparison of synthetically gener-
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "0\.860 (p\|0\.774 (p\|0\.895 (p\|0\.807 (p" 10.1038-s41467-026-72693-1.txt; grep -n "Group 1\b.*Wasserstein\|lowest Wasserstein" 10.1038-s41467-026-72693-1.txt | head -3
```

```
6276:sPINN models yielded SBP and DBP regression coefficients of determination r2 = 0.774 (p <0.001)
6277:and r2 = 0.807 (p <0.001) when evaluating all patients together, r2 = 0.752 (p <0.001) and r2 = 0.854
6294:yielded SBP and DBP regression coefficients of determination r2 = 0.860 (p <0.001) and r2 = 0.895
6460:regression coefficients of determination r2 = 0.774 (p <0.001) and r2 = 0.807 (p <0.001). The corre-
6515:and DBP values of r2 = 0.774 (p <0.001) and r2 = 0.807 (p <0.001), respectively (Supplementary
1321:Beyond predictive performance, the proposed physics-informed framework affords greater mechanistic interpretability than purely data-driven approaches. The sPINN regularization implicitly suppresses input signal artifacts by constraining fluid solutions to physiologically plausible hemodynamic BP and velocity fields within the artery. When benchmarked against traditional ML models, we found that the sPINN achieved the lowest Wasserstein distance between predicted and true BP distributions and the least amount of high-frequency noise, resulting in lower total variance and discrete cosine transform power (Supplementary Discussion 8 and Supplementary Fig. 29 ). We further evaluated sPINN prediction accuracy during physical and autonomic challenge protocols administered to Group 1 participants, leveraging these controlled perturbations to interrogate model behavior beyond aggregate performance metrics. Specifically, we stratified failure mode trials and explicitly quantified the sPINN PDE residual loss, a physics-informed regularization term absent in existing black-box cuffless BP studies. We also examined the relationship between physiological metrics and the SBP/DBP errors and, in both cases, we found no deviations from governing PDE loss and physiological constraints leading to systematic SBP/DBP prediction discrepancies (Supplementary Figs. 30 , 43 ).
```

**Agent**

Now applying the corrections.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/crandall-2026.yaml",
 "old_string": "  - quantity: SBP Bland-Altman mean error\n    value: 0.03\n    tolerance: 0.003\n    unit: mm Hg\n  - quantity: DBP Bland-Altman mean error\n    value: 0.45\n    tolerance: 0.045",
 "new_string": "  - quantity: SBP Bland-Altman mean error\n    value: 0.03\n    tolerance: 0.5\n    unit: mm Hg\n  - quantity: DBP Bland-Altman mean error\n    value: 0.45\n    tolerance: 0.5"
}
```

```
The file claims/crandall-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/crandall-2026.yaml",
 "old_string": "  criterion: The same model as fig4-nominal-bp-prediction. The reference is the forward fluid\n    model's velocity (O4). Cross-section average velocity is the sPINN axial velocity averaged over\n    the radius at the systolic and diastolic times of the reference BP (O2 sets those times). The\n    profile error is the RMSE between predicted and modelled axial velocity profiles at the five\n    snapshot times of Fig. 4b; which test periods and which axial location are not said, so the\n    maximum over the test periods at the inlet (Fig. 4b ii) is reading (a), and at all axial\n    positions reading (b). Reproduced when both r2 are within tolerance and the maximum profile\n    RMSE is below 1.8 cm/s under one reading.",
 "new_string": "  criterion: The same model as fig4-nominal-bp-prediction. The reference is the forward fluid\n    model's velocity (O4). Cross-section average velocity is the sPINN axial velocity averaged over\n    the cross-section at the systolic and diastolic times of the reference BP (O2 sets those\n    times); the axial position is not said, and the inlet (Fig. 4b ii) is used and named as an\n    assumption. The profile error is, as Supplementary Discussion 8.3.2.4 says, the RMSE between\n    predicted and modelled axial velocity profiles at five time snapshots of a single period, at\n    the inlet (Fig. 4 legend, b ii), maximum over the snapshots. Which period and which five times\n    are not said. Readings for the period are (a) every test period, judged on the largest\n    per-period maximum; (b) the median test period, judged on the median per-period maximum. The\n    five times are five equispaced times over the period, a standard choice. Reproduced when both\n    r2 are within tolerance and the profile RMSE is below 1.8 cm/s under one reading."
}
```

```
The file claims/crandall-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/crandall-2026.yaml",
 "old_string": "    waveform, while the arterial radius, hematocrit and plasma conductivity shift its mean value.",
 "new_string": "    waveform, while the arterial radius to length ratio, hematocrit and plasma conductivity shift\n    its mean value."
}
```

```
The file claims/crandall-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/crandall-2026.yaml",
 "old_string": "    reading, the four r2 and MAE values are within tolerance and SBP r2 exceeds DBP r2; partially\n    reproduced when SBP r2 exceeds DBP r2 by more than 0.2 but values fall outside tolerance. The\n    outcome rests on the O3 assumptions.",
 "new_string": "    reading, the four r2 and MAE values are within tolerance and SBP r2 exceeds DBP r2; partially\n    reproduced when SBP r2 exceeds DBP r2 and DBP r2 is below the nominal model's DBP r2 (0.974,\n    Table 3) but values fall outside tolerance. The outcome rests on the O3 assumptions."
}
```

```
The file claims/crandall-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/crandall-2026.yaml",
 "old_string": "    reported alongside. Reproduced when, in every set, SBP r2 exceeds DBP r2 and at least 12 of\n    the 14 r2 are within tolerance; partially reproduced when SBP r2 exceeds DBP r2 in every set\n    but fewer are within tolerance.",
 "new_string": "    reported alongside. Reproduced when, in every set, SBP r2 exceeds DBP r2 and all 14 r2 are\n    within tolerance; partially reproduced when SBP r2 exceeds DBP r2 in every set but some r2\n    fall outside tolerance."
}
```

```
The file claims/crandall-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd .. && python - <<'EOF'
p='claims/crandall-2026.yaml'
s=open(p).read()
old="""    radial BP. Reproduced when the correlation is negative with p < 0.05 under both readings;
    partially reproduced under one."""
assert old in s
s=s.replace(old, old+""" The correlation test is not the paper's method, which
    the dataset cannot repeat; the outcome rests on this adaptation.""")
old2="""    reading, mean resistance depends on radius and on hematocrit, and the shape measures depend on
    mean wall shear stress; partially reproduced when only part holds."""
assert old2 in s
s=s.replace(old2, old2+""" The correlation test and the shape
    measures are not the paper's method; the outcome rests on this adaptation.""")
open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'sed -n "/^checks:/,\$p" {} | head -25'
```

```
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
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
  - Open. Eq 1 and Eq 2 were lost in extracti
[... 22 more lines not kept]
```

**Agent**

Now adding the three missing claims and the checks entry.

**Agent calls Bash**

```bash
cat >> claims/crandall-2026.yaml <<'EOF'
- id: group1-bp-prediction
  statement: In the Group 1 healthy cohort, the population-wide sPINN with metadata predicts SBP and
    DBP with r2 = 0.575 and 0.629 (MAE 7.24 +/- 6.98 and 5.45 +/- 5.19 mm Hg), the population-wide
    sPINN without metadata with r2 = 0.428 and 0.448, and subject-specific models with r2 = 0.626
    and 0.680.
  source: Supplementary Discussion 8.3.2.2, paragraph 1; Table 3; Supplementary Fig. 25
  quote: Our population-wide sPINN models yielded SBP and DBP regression coefficients of
    determination r2 = 0.575 (p <0.001) and r2 = 0.629 (p <0.001)
  statistics:
  - about: SBP, population-wide with metadata
    test: linear regression
    statistic: r2 = 0.575
    p: 0.001
    p_relation: "<"
  - about: DBP, population-wide with metadata
    test: linear regression
    statistic: r2 = 0.629
    p: 0.001
    p_relation: "<"
  - about: SBP, subject-specific
    test: linear regression
    statistic: r2 = 0.626
    p: 0.001
    p_relation: "<"
  - about: DBP, subject-specific
    test: linear regression
    statistic: r2 = 0.680
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: SBP r2, population-wide with metadata
    value: 0.575
    tolerance: 0.0575
  - quantity: DBP r2, population-wide with metadata
    value: 0.629
    tolerance: 0.0629
  - quantity: SBP MAE, population-wide with metadata
    value: 7.24
    tolerance: 0.72
    unit: mm Hg
  - quantity: DBP MAE, population-wide with metadata
    value: 5.45
    tolerance: 0.55
    unit: mm Hg
  - quantity: SBP r2, population-wide without metadata
    value: 0.428
    tolerance: 0.0428
  - quantity: DBP r2, population-wide without metadata
    value: 0.448
    tolerance: 0.0448
  - quantity: SBP r2, subject-specific
    value: 0.626
    tolerance: 0.0626
  - quantity: DBP r2, subject-specific
    value: 0.680
    tolerance: 0.068
  criterion: Needs the Group 1 smartwatch BioZ and Finapres BP, which are not public (Data
    availability). Values from Table 3, without test-exclusive subjects.
- id: gsa-conductivity
  statement: In the global sensitivity analysis of the fluid and conductivity model, the BP
    waveform, radial artery radius and radial mean shear stress have the greatest effects on the
    peak-to-peak radial blood conductivity, while hematocrit and plasma conductivity influence only
    the mean conductivity.
  source: Results, Fluid parameters and blood conductivity, paragraph 3; Figure 2d; Supplementary
    Table 2
  quote: Specifically, BP waveform, radial artery radius, and radial mean shear stress had the
    greatest effects on the peak-to-peak radial blood conductivity ... Hematocrit and plasma
    conductivity influenced only the mean radial blood conductivity, without altering any other
    features of the conductivity waveform
  criterion: Needs the branched forward model run over 1.5M quasi-Monte-Carlo samples with
    first- and total-order Sobol indices (Methods, Sensitivity analysis, paragraph 2). The model
    code is not public and the dataset holds no such samples.
- id: gsa-resistance
  statement: In the global sensitivity analysis of the bioimpedance model, radial BP and arterial
    radius have the greatest impact on the times of minimum and maximum resistance, and
    peak-to-peak and mean resistance are most sensitive to electrode offset and radial artery
    radius.
  source: Results, Sources of bioimpedance signals, paragraph 2; Figure 3d; Supplementary Table 3
  quote: radial BP and arterial radius had the greatest impacts on the times of the minimum and
    maximum resistances (Supplementary Table 3 ). In comparison, the peak-to-peak resistance and
    mean resistance were the most sensitive to electrode offset and radial arterial radius
    variations
  criterion: Needs the forward model run over 700k quasi-Monte-Carlo samples with Sobol indices
    (Methods, Sensitivity analysis, paragraph 2), varying electrode offset, skin and adipose
    thickness, which the dataset does not vary together. The model code is not public.
checks:
- date: 2026-12-20
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig4-nominal-bp-prediction. The Bland-Altman mean errors had tolerances 0.003 and 0.045 mm Hg while the criterion judges them within 0.5 mm Hg, with its reason; the expected tolerances are now 0.5 to match.
  - fig4-nominal-velocity-prediction. The criterion took the profile RMSE as a maximum over all test periods; Supplementary Discussion 8.3.2.4 says the 1.75 cm/s maximum is over time snapshots of a single period, and the Fig. 4 legend (b ii) puts the profiles at the inlet. The criterion now says so, names the unstated period as readings (every period, median period), takes the five times as equispaced (a standard choice) and names the axial position of the cross-section average as an assumption.
  - fig3e-resistance-parameters. The statement said "arterial radius"; the paper says "the arterial radius to length ratio" (Fig. 2b iii is length scaling). Corrected. The criterion now says the correlation test and shape measures are not the paper's and the outcome rests on them.
  - fig2-hematocrit-mean-conductivity. The criterion now says the outcome rests on the correlation adaptation, which is not the paper's local sensitivity analysis.
  - fig4-biovar-aggregate. The partial rule used a margin of 0.2 between SBP and DBP r2 that the paper does not give; it now uses the paper's comparison, DBP r2 below the nominal model's 0.974 (Table 3).
  - biovar-per-parameter. The reproduced rule accepted 12 of 14 r2 within tolerance, a count the paper does not give; it now needs all 14, the expected values as recorded.
  - group1-bp-prediction. Added. The Group 1 BP results (Table 3, Supplementary Discussion 8.3.2.2) are a main finding and had no claim.
  - gsa-conductivity and gsa-resistance. Added. The global sensitivity analyses (Fig. 2d, Fig. 3d) are main Results findings and had no claim; neither is testable on the dataset.
  - Checked and unchanged. Quotes, sources and numbers of the other claims match the text, Table 3 and Supplementary Tables 1, 9, 10 and 12; the p < 0.001 values are results from Supplementary Discussion 8.3.2; the O5 note that 0.969 and 0.686 are the means of the per-set r2 holds.
  - Open. fig2 and fig3e test a correlation across the single-parameter test sets, a method the paper does not use; the paper's local sensitivity analysis needs the forward model, which is not public.
  - Open. The sPINN sizes and training settings (O3) and the baseline settings (O8) are not given and no code is public; every model claim rests on assumptions.
  - Open. Smaller findings have no claim (longitudinal pilot, ablation, failure-mode analysis, Wasserstein and noise comparison, FEM artery depth and tissue contributions). They rest on data that are not public and are not the main findings tested here.
EOF
python tools/claims_check.py claims/crandall-2026.yaml paper/10.1038-s41467-026-72693-1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/crandall-2026.yaml; git status --short
```

```
M claims/crandall-2026.yaml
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
?? scripts
```

**Agent**

I checked and corrected the claims file, and it is ready for an attempt. Nothing is committed or pushed.

**Checker result:** `claims/crandall-2026.yaml: 23 claims, 23 quotes, 18 statistical values, 0 problems`. Before my edits it read 20 claims, 20 quotes, 14 statistical values, 0 problems.

**Changes, by claim**
- **fig4-nominal-bp-prediction:** the tolerances on the Bland-Altman mean errors were 0.003 and 0.045 mm Hg, but the criterion judges them within 0.5 mm Hg and gives a reason. The tolerances are now 0.5 so the two agree.
- **fig4-nominal-velocity-prediction:** the criterion took the 1.75 cm/s profile error as a maximum over all test periods. Supplementary Discussion 8.3.2.4 says it is a maximum over time snapshots of one period, and the Fig. 4 legend places the profiles at the inlet. The criterion now says this. It names which period as open, with two readings (every period, or the median period), and states the remaining choices as assumptions.
- **fig3e-resistance-parameters:** the statement said "arterial radius"; the paper says "arterial radius to length ratio". I corrected it and noted that the correlation test is an adaptation the outcome rests on.
- **fig2-hematocrit-mean-conductivity:** the criterion now says the outcome rests on the correlation adaptation.
- **fig4-biovar-aggregate:** the "partially reproduced" rule required SBP r2 to beat DBP r2 by at least 0.2, a margin the paper never gives. It now uses the paper's own comparison: DBP r2 below the nominal model's 0.974 (Table 3).
- **biovar-per-parameter:** the "reproduced" rule accepted 12 of the 14 r2 values within tolerance, a count the paper does not give. It now requires all 14.
- **Added group1-bp-prediction:** the Group 1 healthy-cohort results (Table 3 and Supplementary Discussion 8.3.2.2) are a main finding and had no claim.
- **Added gsa-conductivity and gsa-resistance:** the global sensitivity analyses (Fig. 2d and 3d) are main Results findings and had no claim. Neither can be tested on this dataset.
- **Checked and unchanged:** the remaining quotes, sources, numbers and p-values match the paper, Table 3 and Supplementary Tables 1, 9, 10 and 12.

**Still open**
- **fig2 and fig3e** test a correlation across the single-parameter test sets. The paper used a local sensitivity analysis instead, which needs its forward model, and that code is not public.
- **Model settings:** the sPINN architecture and training settings (O3) and the baseline-model settings (O8) are not fully given, and the code is under patent. Every claim that trains a model therefore rests on assumptions.
- **Smaller findings without claims:** the longitudinal pilot, the ablation, the failure-mode analysis, the Wasserstein and noise comparison, and the FEM depth and tissue results. All rest on data that are not public.

## End of run

32 turns, 3 minutes, $1.57 at API prices, result: success.
