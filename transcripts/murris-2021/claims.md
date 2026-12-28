# murris-2021 · claims · run 50991403142

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
[... 413 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "^#",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims schemas; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 160
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; python -c "
import json;print(json.dumps(json.load(open('schemas/claims.schema.json')),indent=1))" | cut -c1-900; ls claims | grep -i -E "arsenault|murris|vanduffel"; grep -rl -i murris --include=* . 2>/dev/null | grep -v .git/ | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -E "murris" -A12 papers/keys.yaml | head -40; ls papers/datasets | grep -i -E "murris|arsenault"; cat papers/datasets/murris-2021.yaml; head -c 3000 paper/*.txt; grep -n -E "^(#|=|---)" paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/arsenault-2019.yaml",
 "limit": 260
}
```

```
1	# Claims for Arsenault & Vanduffel (2019), Nature Communications 10:3591, "Ventral midbrain
2	# stimulation induces perceptual learning and cortical plasticity in primates",
3	# doi:10.1038/s41467-019-11527-9, on EBRAINS dataset 12x0-nby (doi:10.25493/12X0-NBY).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the version of record as served by Europe PMC (PMC6689065, open access JATS XML
8	# flattened to text), in paper/10.1038-s41467-019-11527-9.txt, with its Results, figure legends
9	# and Methods, and the Supplementary Information (41467_2019_11527_MOESM1_ESM.pdf, from the
10	# publisher's site, as extracted text appended to the same file): Supplementary Figures 1 to 5
11	# and Supplementary Tables 1 to 4. The supplement's figure panels and the layout of
12	# Supplementary Table 2 are garbled in the extracted text, and no PDF renderer was available
13	# in this run, so no page image was read. In Supplementary Table 2 the first test (accuracy,
14	# pre-association, chi-squared 4.570, p = 0.206) is placed; the other five Friedman results
15	# (p from 0.448 to 0.950) cannot be assigned to their phase and measure from the text. The
16	# paper links no code. Its Data availability says the data "will be available upon reasonable
17	# request", and that a Source Data file published with the paper holds the data behind Figs.
18	# 1a, b, 4f, g, Supplementary Fig. 4a, b and Supplementary Tables 1, 2a, b and 3a, b. Software
19	# named: Plexon Offline Sorter (spike sorting), SPM5 (GLM), JIP (registration), CoSMoMVPA
20	# (searchlight naive Bayes), lme4 in R (mixed models).
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -E "Results|RESULTS|STAR|References|REFERENCES|DISCUSSION|Supplement|supp[12]|Table S|Figure S" paper/*.txt | head -80; which pdftotext pdftoppm
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 114,560p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 560,1000p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1000,1130p paper/*.txt; echo ======; sed -n 1347,1530p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1530,1730p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1730,2160p paper/*.txt | paste -sd'~' | sed 's/~/ | /g' | fold -w 20000
```

Result: not kept, because it reads the paper's text.

**Agent**

I've read the main text and Methods. Next are the supplementary tables, which hold most of the numbers.

**Agent calls Bash**

```bash
sed -n 2148,3265p paper/*.txt | sed 's/ *$//' | grep -v '^$' | paste -sd'~' | sed 's/~/ | /g' | fold -w 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 3265,4240p paper/*.txt | sed 's/ *$//' | grep -v '^$' | paste -sd'~' | sed 's/~/ | /g' | fold -w 28000; which pdftoppm; python -c "import fitz"
```

Result: not kept, because it reads the paper's text.

**Agent calls WebFetch**

```json
{
 "url": "https://doi.org/10.25493/2WE9-RYF",
 "prompt": "Give the dataset title and full description text verbatim. Do not follow file listings."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
n=$(grep -n "Visual non-specific model" paper/*.txt | tail -1 | cut -d: -f1); a=$(grep -n "=== page 16 ===" paper/*.txt | sed -n 2p | cut -d: -f1); b=$(grep -n "=== page 17 ===" paper/*.txt | sed -n 2p | cut -d: -f1); sed -n "$((a-20)),$((b+190))p" paper/*.txt | sed 's/ *$//' | grep -v '^$' | paste -sd'~' | sed 's/~/ | /g' | cut -c1-9000
```

Result: not kept, because it reads the paper's text.

**Agent calls WebFetch**

```json
{
 "url": "https://kg.ebrains.eu/search/instances/Dataset/87a63af5-06ac-4fec-89e0-b7f1a9d6c192",
 "prompt": "Give only the dataset title and its description text verbatim. Do not list or follow files."
}
```

**Agent calls Bash**

```bash
grep -l -i ebrains claims/*.yaml | head -30; grep -i -h -E "code.{0,80}(same|inside|within|in the dataset|in the deposit)" claims/*.yaml | head -15; sed -n 260,420p claims/arsenault-2019.yaml
```

Result: the fetched text is not kept.

```
claims/arsenault-2019.yaml
claims/beest-2019.yaml
claims/bellet-2021.yaml
claims/bianchi-2022.yaml
claims/brondi-2020.yaml
claims/brys-2023.yaml
claims/cecchini-2023.yaml
claims/celotto-2020.yaml
claims/chen-2018.yaml
claims/cogno-2023.yaml
claims/domhof-2021.yaml
claims/duvelle-2021.yaml
claims/erb-2018.yaml
claims/fayat-2024.yaml
claims/fiorilli-2024.yaml
claims/gardner-2022.yaml
claims/jacobsen-2022.yaml
claims/kroon-2019.yaml
claims/locatelli-2021.yaml
claims/lohuis-2022.yaml
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A4 "Code read: none" claims/*.yaml | head -20; which pdftoppm mutool gs convert; python -c "import pypdfium2" ; sed -n 1,30p claims/locatelli-2021.yaml
```

```
claims/allen-2026.yaml:15:# Code read: none. The paper links no code repository. Its Data availability says the
claims/allen-2026.yaml-16-# bioinformatics code and "custom scripts, if any" are in the Dryad deposit itself, which the
claims/allen-2026.yaml-17-# reader does not open; statistics were run in GraphPad Prism v10.2.3 and R v4.3.2 (logistic
claims/allen-2026.yaml-18-# regression). Where the deposit's scripts fix a detail left open here, the author may take it
claims/allen-2026.yaml-19-# from them, citing the file.
--
claims/alvarez-estevez-2022.yaml:19:# Code read: none. The paper links the Polyman software and the source of non-licensed versions
claims/alvarez-estevez-2022.yaml-20-# of its automatic scoring algorithms (ref 33), and a Matlab implementation of ICC(A,1) (ref
claims/alvarez-estevez-2022.yaml-21-# 38). Neither is analysis code for the kappa, Wilcoxon or Cohen's D results, and their URLs are
claims/alvarez-estevez-2022.yaml-22-# not in the extracted text, so no repository or commit was read. Every method below comes from
claims/alvarez-estevez-2022.yaml-23-# the Methods and the table footnotes.
--
claims/andreassen-2022.yaml:18:# Code read: none. The R code for the statistical analyses and figures is deposited in the same
claims/andreassen-2022.yaml-19-# Figshare item as the data (doi:10.6084/m9.figshare.19640805, "Data and R script for ..."), and
claims/andreassen-2022.yaml-20-# the reader does not open the dataset's files. It may settle details named as open below
claims/andreassen-2022.yaml-21-# (outlier handling, temperature binning, the p-value method of the mixed models, the Q10
claims/andreassen-2022.yaml-22-# endpoints); the author should read it and record what it fixes.
--
claims/asari-2009.yaml:15:# Code read: none. The paper links no code; it says all analysis was done in MATLAB.
claims/asari-2009.yaml-16-#
[... 34 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2021.02.013.pdf",
 "pages": "7"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls WebFetch**

```json
{
 "url": "https://search.kg.ebrains.eu/instances/Dataset/87a63af5-06ac-4fec-89e0-b7f1a9d6c192",
 "prompt": "Give only the dataset title and its description text verbatim. Do not list or follow files."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sS -m 25 https://api.datacite.org/dois/10.25493/2we9-ryf | python -c "
import json,sys
a=json.load(sys.stdin)['data']['attributes'];print([t['title'] for t in a['titles']],[d['description'] for d in a['descriptions']])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 230,240p paper/*.txt | cat -A | cut -c1-300 | head; grep -n "c2 =\|�" paper/*.txt | sed -n 1,5p | cat -A | cut -c1-200; python - <<'E'
import glob
t=open(glob.glob('paper/*.txt')[0]).read()
import re
for k in ['SNR 0 = ','Friedman’s test, ','3 10','mm = ']:
    i=t.find(k); print(ascii(t[i:i+60]))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
try:
    from scipy.stats import f,chi2
    print('F1.37(2,359)',f.sf(1.37,2,359),'F4.63(2,374)',f.sf(4.63,2,374),'F4.63(2,359)',f.sf(4.63,2,359))
    print('.094 df1,df2',f.sf(.094,1,1106),f.sf(.094,2,1106))
    print('.78 df2,3,4',[f.sf(.78,k,1187) for k in (1,2,3,4)])
    print('chi 1.64',[chi2.sf(1.64,k) for k in (2,3,4,7,8)])
    print('.3176',f.sf(.3176,2,1106),'67.424',f.sf(67.424,4,374),f.sf(67.424,4,359),'77.82',f.sf(77.82,4,374),f.sf(77.82,4,359),'191.83',f.sf(191.83,4,1106),'19.351',f.sf(19.351,2,246))
except ImportError as e: print(e)
import glob,re
t=open(glob.glob('paper/*.txt')[0]).read()
s=t[t.index('Visual non-specific model: β'):]; s=s[:s.index('Table S4.')]
l,r=s.split('\nright',1)
for n,x in (('L',l),('R',r)):
    x=re.sub(r'\s+',' ',x)
    m=re.findall(r'(-?\d+\.\d+)(\*?) ?\( ?-?\d',x); print(n,len(m),'up',sum(float(a)>0 and b=='*' for a,b in m),'down',sum(float(a)<0 and b=='*' for a,b in m), sum(float(a)>0 for a,b in m))
E
sed -n 1,3p requirements*.txt; grep -n "Bonferroni\|�a" paper/*.txt | sed -n 1,3p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/murris-2021.yaml <<'EOF'
# Claims for Murris, Arsenault, Raman, Vogels & Vanduffel (2021), Neuron 109:1381-1395,
# "Electrical stimulation of the macaque ventral tegmental area drives category-selective
# learning without attention", doi:10.1016/j.neuron.2021.02.013, on EBRAINS dataset 2WE9-RYF
# (doi:10.25493/2WE9-RYF).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record (PDF supplied by a person, text extracted with PyMuPDF), with
# its Results, figure legends and STAR Methods, and the supplement (Figures S1 to S6, Tables S1
# to S6). The second supplement PDF opens with the article again; its start was seen, and it was
# not read through. Videos S1 and S2 are not under paper/; no claim rests on them. The PDF could
# not be rendered here, so no figure was read beyond its legend. In the text a minus sign prints
# as an unreadable glyph and a multiplication sign as "3"; minus signs were confirmed from Tables
# S1 to S6, which print them, and quotes are cut around the glyph.
#
# Code read: none. The paper says the scripts that generate the main figures and statistical
# outcomes are "available in the same online repository" as the data (EBRAINS 2WE9-RYF), and the
# reader does not open the dataset's files. They may settle details named as open below (the
# handling of hit rates of 0 and 1, the random-effects structure, the scope of the bins, the
# labels of Table S5, the type of bootstrap). The author should read them and record what they fix.
#
# The dataset's archive title is "Stimulation of the ventral tegmental area in macaques drives
# category-selective learning in the absence of attention"; its description is close to the
# paper's abstract and covers the behavior and the fMRI. Title and description were read from
# the DOI's DataCite record, as the archive page did not answer. The paper calls the deposit "the
# behavioral and functional datasets" and says raw data can be had on request, so what is
# deposited may be processed data; that is the author's to find.
#
# Data the paper used, as it reports them. Two adult male rhesus monkeys (M1, about 6.5 kg, 7
# years; M2, about 8.5 kg, 8 years; Table S6 calls them D and T, and its run counts match M1 to D
# and M2 to T), each with a 34-wire micro-brush array in the right VTA. VTA-EM was 200 ms at 100
# Hz, starting at cue offset; bipolar in M1, unipolar in M2.
# - Profile task: report the left or right orientation of a face or body by saccade; cue at 3
#   degrees in the lower left (LVF) or lower right (RVF) visual field, for 100 ms (M1) or 150 ms
#   (M2), in 60 Hz noise. Six SNR levels, called 0 to 5: faces 0, 5, 10, 15, 25, 50%; bodies 0, 7,
#   15, 25, 45, 65%. Faces and bodies in alternating blocks of about 400 trials.
# - SNR test (Fig. 1D): a variant of it; runs M1 17 face, 18 body; M2 12 face, 11 body.
# - Color task: red or blue target 7.5 degrees above fixation, answered by hand, with a
#   task-irrelevant face or body in the LVF or RVF, or no cue (1 in 9 trials). Interference tests
#   use five cue durations, levels 0 to 4 (M1 33, 66, 100, 200, 400 ms; M2 50, 100, 150, 300, 500
#   ms); level 2 is the duration used elsewhere. Measure, % correct per run of about 400 trials.
# - Main experiment: five rounds per monkey, each a pre-association behavior phase, a cue-VTA-EM
#   association phase and a post-association behavior phase. In each round one category in one
#   visual field is paired with VTA-EM. In rounds 2 to 5 the pre phase is the post phase of the
#   round before. Pairing in round 1 was RVF body (M1) and LVF face (M2); the pairing of rounds 2
#   to 5 is not in the text. Interference tests, 47 (M1) and 28 (M2) runs; association sessions,
#   144 and 94 runs. Profile task bins of 400 trials, M1 151 pre and 152 post, M2 128 and 129.
# - fMRI (round 1 only): 3 T, contrast agent, TR 2 s, 500 volumes per run, color task with cues and
#   no VTA-EM, before and after association; per-run betas for 2 visual fields x 2 categories x 2
#   orientations and fixation, in D99 space. A separate face, body and object localizer (M1 54
#   runs, M2 38 runs).
# - Classifier: 18,000 images per category made from the 300 base images at 6 SNR levels.
#
# Inconsistencies in the paper, left as found.
# - fMRI runs. Figs. 4, 5 and S6 give M1 49 pre and 63 post, M2 51 pre and 40 post. The Methods
#   give M1 49 pre and 51 post, M2 63 pre and 40 post, and Table S6 agrees with the Methods.
# - High SNR interference test. Results give F(2, 359) = 1.37, p = 0.01 for the main effect of
#   cue. Table S1 gives F = 4.63, p = 0.01 for that effect and F = 1.37, p = 0.21 for the
#   interaction, so 1.37 is the wrong F.
# - The same tests' runs. Residual df of 374 and 359 fit 26 and 25 runs of 15 cells with 16
#   parameters. Results give 374 to the parathreshold test and 359 to the high SNR test, and the
#   mean squares of Table S1 fit that, though the table prints 374 for both. The legend of Fig. 1E
#   gives 25 runs (16 + 9) at parathreshold and 26 (15 + 11) at high SNR, the reverse.
# - Visual field tests in the color task. F(2, 1106) = 0.094 with p = 0.76 fits 1 numerator df, not
#   2; F(2, 1187) = 0.78 with p = 0.51 fits 3, not 2.
# - Cluster thresholds. Results and Fig. 4A give p < 0.005 for the group and p < 0.05 for the
#   conjunction; the Methods give p < 0.002 and p < 0.005; Fig. 6 uses p < 0.0025.
# - Table S5B gives 0.43 to "pairing x patch_category (type)" and 0.52 to "(paired)"; Results give
#   0.43 to the paired category and 0.52 to the object category.
# - Interval bounds that differ between Results and Table S3: RT at SNR 1, -1.33 and -1.35; RVF
#   d-prime at SNR 2 in M2, 1.06 and 1.01.
# - The highest body SNR is 65% in the Methods and 60% in the Discussion.
# - The Methods define % correct over trials answered "with a saccade", but the color task was
#   answered by hand.
#
# Methods shared by the behavioral claims (STAR Methods, "Behavioral metrics", "data partitioning"
# and "LME models"; Table S3). Called "the profile analysis" below.
# - Trials of each phase, round and monkey are grouped into bins of 400. Per bin, SNR level,
#   visual field and category, d-prime = z(H) - z(F) and c = -(z(H) + z(F)) / 2, with H the
#   proportion of saccades toward the VTA-EM side on trials oriented to that side and F the same
#   on trials oriented to the other side. Mean RT, from stimulus onset to the saccade, is taken
#   per bin, visual field, category and orientation.
# - At each SNR level a random-intercept model (lme4) with the formula of Table S3. Reference
#   levels follow from the table's labels: LVF, post and paired are the levels estimated.
#   "Significant" means that the interval from 5,000 parametric bootstrap simulations, with
#   percentiles at alpha/2/6 and 1 - alpha/2/6 (alpha = 0.05, six SNR levels), excludes zero.
# Open in the profile analysis, with the readings each claim that uses it is run under:
#   (R) random effects. Table S3 prints (1|round); the Methods say monkeys and rounds are both
#       random factors in the group models. Readings are (R1) one intercept per round number, 1
#       to 5; (R2) one per monkey and round, 10 in all; (R3) crossed intercepts for monkey and
#       round. Single-monkey models have rounds only, as stated.
#   (Z) hit or false alarm rates of 0 or 1, for which z is infinite, are not mentioned. Readings
#       are (Z1) such bins left out; (Z2) rates of 0 and 1 replaced by 1/(2N) and 1 - 1/(2N);
#       (Z3) 0.5 added to counts and 1 to N. Does not apply to RT.
#   (B) the scope of a bin. Readings are (B1) 400 consecutive trials of one category, as the
#       alternating blocks imply; (B2) 400 consecutive trials of both categories together. The
#       reading that gives the bin counts of Fig. 3 is preferred. If the dataset holds binned
#       values, these are used and Z and B are settled.
#   (T) for RT, whether error trials count is not stated. Readings are (T1) all answered trials;
#       (T2) correct trials only.
schema_version: 2
paper: doi:10.1016/j.neuron.2021.02.013
claims:
- id: fig1d-parathreshold-snr
  statement: The SNR at which profile discrimination reached the parathreshold level (60% correct
    for M1, 70% for M2) was 9.6% for faces and 17.8% for bodies in M1, and 10.3% and 20.1% in M2.
  source: Results, Establishing parathreshold cue parameters, last paragraph; Figure 1D
  quote: "the sigmoids were used to determine the parathreshold SNR levels for each monkey (Figure 1D;
    M1: faces, 9.6%, bodies, 17.8%; M2: faces, 10.3%, bodies, 20.1%)"
  expected:
  - quantity: M1 faces, SNR at 60% correct
    value: 9.6
    tolerance: 0.96
    unit: "%"
  - quantity: M1 bodies, SNR at 60% correct
    value: 17.8
    tolerance: 1.78
    unit: "%"
  - quantity: M2 faces, SNR at 70% correct
    value: 10.3
    tolerance: 1.03
    unit: "%"
  - quantity: M2 bodies, SNR at 70% correct
    value: 20.1
    tolerance: 2.01
    unit: "%"
  criterion: A cumulative Gauss sigmoid fitted per monkey and category to the SNR test performance
    against SNR (Results; Fig. 1D; psignifit toolbox, Key Resource Table), read at 60% correct for
    M1 and 70% for M2. Reproduced when all four values are within tolerance; partially reproduced
    when two or three are. The paper does not give the guess and lapse rates. The guess rate is
    taken as 0.5, chance in a two-choice task; the readings for the lapse rate are (a) free and
    (b) fixed at 0. Whether the fit is to trial counts or to run means is not stated either;
    trial counts are used, as psignifit takes them, and run means are shown.
- id: threshold-snr-interference-m1
  statement: In M1, face and body cues shown at the 70% correct threshold SNR impaired color task
    performance, which is why a lower criterion of 60% was used for this monkey.
  source: Results, Establishing parathreshold cue parameters, last paragraph
  quote: For M1, subsequent interference tests indicated that when face and body cues were displayed
    at this threshold SNR, color task performance was impaired (ANOVA, main effect of cue, F(2, 246)
    = 19.351
  statistics:
  - test: ANOVA, main effect of cue
    statistic: F(2, 246) = 19.351
    p: 1.57e-8
    n: M1 only; runs not stated
  expected:
  - quantity: F, main effect of cue
    value: 19.351
    tolerance: 1.935
  criterion: The interference test analysis of the Methods (Behavioral analysis, interference test),
    for M1 only and so without the monkey factor. A linear model of squared % correct per run on
    cue duration (5 levels), cue (face, body, none) and their interaction. Reproduced when the
    main effect of cue has p < 0.05 with lower % correct with cues than without, and F is within
    tolerance; partially reproduced when the effect and its direction hold but F is outside.
- id: fig1e-high-snr-cue-effect
  statement: When the irrelevant cues were shown at high SNR, color discrimination was significantly
    reduced, which shows that the interference test can detect shifts of attention.
  source: Results, Attention was not oriented toward irrelevant cues, paragraph 3; Figure 1E, right;
    Table S1, bottom
  quote: When high SNR cues were presented, color discrimination performance was significantly reduced
    (Table S1; ANOVA, main effect of cue, F(2, 359) = 1.37, p = 0.01)
  statistics:
  - about: main effect of cue, as printed in the Results
    test: ANOVA
    statistic: F(2, 359) = 1.37
    p: 0.01
  - about: main effect of cue (distractor), as printed in Table S1
    test: ANOVA
    statistic: F = 4.63, df = 2, residual df = 374
    p: 0.01
  expected:
  - quantity: F, main effect of cue, from Table S1
    value: 4.63
    tolerance: 0.463
  criterion: From the Methods (Behavioral analysis, interference test) and Table S1, a linear model
    of squared % correct per run on monkey and cue duration x cue (face, body, none). The F of
    1.37 in the Results is the interaction in Table S1 and does not give p = 0.01, so the table's
    F of 4.63 is the expected value. Reproduced when the main effect of cue has p < 0.05 with
    lower % correct with cues than without, and F is within tolerance; partially reproduced when
    the effect and its direction hold but F is outside. The type of sums of squares is not
    stated; sequential sums in the order of Table S1 are used, which equal the others when every
    run has all 15 cells.
- id: fig1e-parathreshold-duration-effect
  statement: With parathreshold cues, cue duration significantly affected color discrimination, with
    better performance at the parathreshold duration than at shorter ones and better still at the
    longest.
  source: Results, Attention was not oriented toward irrelevant cues, paragraph 3; Figure 1E, left;
    Table S1, top
  quote: Using parathreshold SNR levels, we observed that cue duration significantly affected color
    discrimination performance (Figure 1E; Table S1; ANOVA, F(4, 374) = 67.424
  statistics:
  - about: main effect of cue duration
    test: ANOVA
    statistic: F(4, 374) = 67.424
    p: 6.36e-43
  - about: level 2 against level 0
    test: Tukey's HSD
    p: 1.0e-7
    p_relation: "<"
  - about: level 2 against level 1
    test: Tukey's HSD
    p: 8.10e-7
  - about: level 2 against level 4
    test: Tukey's HSD
    p: 3.55e-3
  expected:
  - quantity: F, main effect of cue duration
    value: 67.424
    tolerance: 6.742
  criterion: The model of fig1e-high-snr-cue-effect fitted to the parathreshold test, then Tukey's
    HSD between cue durations. Reproduced when the main effect of duration has p < 0.05 with F
    within tolerance, and level 2 is above levels 0 and 1 and below level 4, each with Tukey p <
    0.05; partially reproduced when the main effect holds but F or one comparison does not. The
    Results attach the comparisons with levels 0 and 1 to "higher durations improved" and that
    with level 4 to "shorter durations reduced"; the direction used here follows from the levels,
    0 being the shortest (Methods).
- id: fig1e-parathreshold-no-cue-effect
  statement: Parathreshold face and body cues did not affect color discrimination performance.
  source: Results, Attention was not oriented toward irrelevant cues, paragraph 3; Figure 1E, left;
    Table S1, top
  quote: the presence of parathreshold cues did not affect color discrimination performance (Table S1;
    ANOVA, main effect of cue, F(2, 374) = 0.26, p = 0.77)
  statistics:
  - about: main effect of cue
    test: ANOVA
    statistic: F(2, 374) = 0.26
    p: 0.77
  criterion: A claim of absence, judged on the paper's test, the main effect of cue (face, body, none)
    in the model of fig1e-high-snr-cue-effect fitted to the parathreshold test. Reproduced when p
    >= 0.05 and not reproduced when p < 0.05. F and the mean % correct per cue are reported either
    way.
- id: fig2c-duration-effect
  statement: In the interference tests of the main experiment, color discrimination depended on cue
    duration, worse at durations shorter than the parathreshold one and better at longer ones.
  source: Results, Attention is not oriented toward cues before, during, and after VTA-EM association
    sessions, paragraph 1; Figure 2C; Table S2
  quote: We found a significant effect of cue duration (Table S2; ANOVA, F(4, 1106) = 191.83 ... with
    monkeys performing worse at shorter durations ... and better with longer durations
  statistics:
  - about: main effect of cue duration
    test: ANOVA
    statistic: F(4, 1106) = 191.83
    p: 6.29e-125
    n: 47 runs in M1 and 28 in M2
  - about: level 2 against level 0
    test: Tukey's HSD
    p: 1.0e-7
    p_relation: "<"
  - about: level 2 against level 1
    test: Tukey's HSD
    p: 1.0e-7
  - about: level 2 against level 3
    test: Tukey's HSD
    p: 1.0e-7
    p_relation: "<"
  - about: level 2 against level 4
    test: Tukey's HSD
    p: 1.0e-7
    p_relation: "<"
  expected:
  - quantity: F, main effect of cue duration
    value: 191.83
    tolerance: 19.183
  criterion: The model of fig1e-high-snr-cue-effect (Methods, Behavioral analysis, interference test;
    Table S2) fitted to the interference tests of the association phases of all five rounds, then
    Tukey's HSD between durations. Reproduced when the main effect of duration has p < 0.05 with F
    within tolerance, levels 0 and 1 are below level 2 and levels 3 and 4 above it, each with
    Tukey p < 0.05; partially reproduced when the main effect holds but F or one comparison does
    not.
- id: fig2c-no-cue-effect
  statement: In the same interference tests, the irrelevant cues had no general effect on color
    discrimination and none at the parathreshold cue duration.
  source: Results, Attention is not oriented toward cues before, during, and after VTA-EM association
    sessions, paragraph 1; Figure 2C; Table S2
  quote: we did not find a general effect of task-irrelevant cues (Table S2; ANOVA, F(2, 1106) =
    0.3176, p = 0.73), a specific effect at parathreshold cue durations (Table S2; level 2,
    Friedman's test
  statistics:
  - about: main effect of cue
    test: ANOVA
    statistic: F(2, 1106) = 0.3176
    p: 0.73
    n: 47 runs in M1 and 28 in M2
  - about: effect of cue at duration level 2
    test: Friedman's test
    statistic: chi-squared = 1.18, df = 2
    p: 0.55
  criterion: A claim of absence, judged on the paper's two tests, the main effect of cue in the model
    of fig2c-duration-effect, and Friedman's test across face, body and no cue at duration level 2
    with runs of both monkeys as blocks (Table S2, "on the group data"). Reproduced when both have
    p >= 0.05 and not reproduced when either has p < 0.05. Friedman's test at the other four
    levels (Table S2; chi-squared 4.78, 0.27, 4.20 and 3.91, p 0.09, 0.87, 0.12 and 0.14) is
    reported as well.
- id: fig2c-no-visual-field-effect
  statement: In the interference tests, the visual field of the cues, relative to the side of the
    electrodes, did not affect color discrimination.
  source: Results, Attention is not oriented toward cues before, during, and after VTA-EM association
    sessions, paragraph 1
  quote: or an effect of the VF in which the cues were presented relative to the placement of the
    electrodes (ANOVA, F(2, 1106) = 0.094, p = 0.76)
  statistics:
  - test: ANOVA
    statistic: F(2, 1106) = 0.094
    p: 0.76
  criterion: A claim of absence, judged on an ANOVA of squared % correct per run (the transformation
    is from the Methods). Reproduced when the visual field effect has p >= 0.05 and not reproduced
    when p < 0.05. The Methods do not describe this model. The printed p fits 1 numerator df and
    the printed df is 2, so the readings are (a) LVF against RVF, cue trials only, and (b) LVF,
    RVF and no cue, each with monkey, cue duration and visual field x duration, the structure of
    the paper's other model. If they disagree, (a) is preferred, as it fits the printed p.
- id: fig2d-association-no-condition-difference
  statement: During the cue-VTA-EM association sessions, color discrimination did not differ between
    trials with VTA-EM and trials without it.
  source: Results, Attention is not oriented toward cues before, during, and after VTA-EM association
    sessions, paragraph 1; Figure 2D
  quote: Again, no significant difference in color performance was found (Friedman's test ... p = 0.80),
    indicating that attentional allocation in the color task during VTA-EM trials did not differ
    from trials without VTA-EM
  statistics:
  - test: Friedman's test
    statistic: chi-squared = 1.64
    p: 0.80
    n: 144 runs in M1 and 94 in M2
  criterion: A claim of absence, judged on the paper's test, Friedman's test of % correct per run
    across cue conditions, runs of both monkeys as blocks. The conditions are not listed; a
    chi-squared of 1.64 with p = 0.80 has 4 df, hence five conditions, read as the four visual
    field and category combinations (paired or control category, in the paired or the other field)
    and no cue. Reproduced when p >= 0.05 and not reproduced when p < 0.05. The mean difference
    between the VTA-EM condition and the others is reported either way.
- id: fig2d-no-hemifield-effect
  statement: During the association sessions, color discrimination did not depend on the hemifield in
    which the cues were shown.
  source: Results, Attention is not oriented toward cues before, during, and after VTA-EM association
    sessions, paragraph 1
  quote: "color discrimination performance did not change as a function of hemifield (RVF or LVF) in
    which the cues were presented (ANOVA: F(2,1187) = 0.78, p = 0.51)"
  statistics:
  - test: ANOVA
    statistic: F(2, 1187) = 0.78
    p: 0.51
  criterion: A claim of absence, judged on an ANOVA of squared % correct per run (the transformation
    is from the Methods) in the association sessions, 238 runs. Reproduced when the hemifield
    effect has p >= 0.05 and not reproduced when p < 0.05. The Methods do not describe this model,
    and the printed F, df and p do not agree with each other. The readings are (a) RVF, LVF and no
    cue, which gives the 2 numerator df printed, and (b) RVF against LVF as the sentence says,
    each with monkey as a factor. If they disagree, (a) is preferred, as it fits the printed df.
- id: fig3a-dprime-snr5-interaction
  statement: At the highest SNR, profile discrimination sensitivity (d-prime) improved more after
    cue-VTA-EM association for the paired category than for the control category.
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 1; Figure
    3A; Table S3
  quote: "At the highest SNR, we found an interaction of pairing and category (linear mixed effects
    [LME] model parameter estimates: SNR 5 = 0.41, bootstrapped 95% Bonferroni corrected confidence
    interval (CIBonf): (0.25, 0.56) ... with the paired category exhibiting stronger learning after
    VTA-EM association than the control category"
  statistics:
  - about: pairing x category at SNR 5, group
    test: LME, parametric bootstrap
    statistic: estimate = 0.41
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.25
      high: 0.56
    n: 400-trial bins, M1 151 pre and 152 post, M2 128 pre and 129 post
  expected:
  - quantity: pairing x category estimate, d-prime, SNR 5, group
    value: 0.41
    tolerance: 0.15
  criterion: The profile analysis (opening comment), with the model of Table S3 for Figure 3A, d-prime
    on visual_field + pairing x category + pairing x visual_field + (1|round), both monkeys, SNR
    level 5. The tolerance is the distance to the nearer bound of the paper's interval. Open are
    R, Z and B. Reproduced when the interval excludes zero with a positive estimate within
    tolerance; partially reproduced when the interval excludes zero with a positive estimate
    outside it.
- id: fig3a-dprime-snr5-consistency
  statement: The category-selective gain in d-prime at the highest SNR was found in each monkey, and
    in four out of five rounds in each.
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 1; Figure
    3A, right inset; Table S3
  quote: "This effect was consistent, with both monkeys exhibiting stronger learning for the paired
    category in four out of five rounds (Figure 3A, right inset) and the individual monkeys both
    showing a significant interaction of pairing and category (LME: M1 = 0.52 (0.29, 0.74), M2 =
    0.28 (0.07, 0.50); Table S3)"
  statistics:
  - about: pairing x category at SNR 5, M1
    test: LME, parametric bootstrap
    statistic: estimate = 0.52
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.29
      high: 0.74
  - about: pairing x category at SNR 5, M2
    test: LME, parametric bootstrap
    statistic: estimate = 0.28
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.07
      high: 0.50
  expected:
  - quantity: pairing x category estimate, d-prime, SNR 5, M1
    value: 0.52
    tolerance: 0.22
  - quantity: pairing x category estimate, d-prime, SNR 5, M2
    value: 0.28
    tolerance: 0.21
  - quantity: rounds with a larger gain for the paired category, M1
    value: 4
    tolerance: 0
    unit: rounds of 5
  - quantity: rounds with a larger gain for the paired category, M2
    value: 4
    tolerance: 0
    unit: rounds of 5
  criterion: The model of fig3a-dprime-snr5-interaction fitted to each monkey with rounds as the
    random factor (Methods, LME models). For the rounds, the mean d-prime at SNR 5 over the bins
    of each phase, post minus pre, paired against control category, both visual fields pooled
    (Fig. 3A inset; Fig. S4B). Open are Z and B. Reproduced when both intervals exclude zero, both
    estimates are within tolerance and each monkey has four rounds of five; partially reproduced
    when both estimates are positive but one interval includes zero or a count or estimate
    differs.
- id: fig3a-dprime-general-improvement
  statement: Sensitivity also improved after association at SNR levels 2 to 4 without selectivity for
    the paired category.
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 1; Figure
    3A; Table S3
  quote: "We also found a general improvement in performance at SNR levels 2-4 (LME: SNR 2 = 0.21 (0.06,
    0.35), SNR 3 = 0.33 (0.17, 0.47), SNR 4 = 0.14 (0.00, 0.28))"
  statistics:
  - about: pairing at SNR 2, group
    test: LME, parametric bootstrap
    statistic: estimate = 0.21
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.06
      high: 0.35
  - about: pairing at SNR 3, group
    test: LME, parametric bootstrap
    statistic: estimate = 0.33
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.17
      high: 0.47
  - about: pairing at SNR 4, group
    test: LME, parametric bootstrap
    statistic: estimate = 0.14
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.00
      high: 0.28
  expected:
  - quantity: pairing estimate, d-prime, SNR 2, group
    value: 0.21
    tolerance: 0.14
  - quantity: pairing estimate, d-prime, SNR 3, group
    value: 0.33
    tolerance: 0.14
  - quantity: pairing estimate, d-prime, SNR 4, group
    value: 0.14
    tolerance: 0.14
  criterion: The model and readings of fig3a-dprime-snr5-interaction, SNR levels 2, 3 and 4, main
    effect of pairing. With the paper's coding this is the change for the control category in the
    reference visual field. Reproduced when all three estimates are positive and within tolerance,
    the intervals at SNR 2 and 3 exclude zero, and the pairing x category interval includes zero
    at all three levels, as in Table S3; partially reproduced when that holds for two of the three
    levels. At SNR 4 the paper's lower bound prints as 0.00, so its exclusion of zero is reported
    and does not decide.
- id: fig3a-no-selective-dprime-low-snr
  statement: At SNR levels 1 and 2 the category-selective change in sensitivity was at most a small
    trend.
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 4; Figure
    3A; Table S3
  quote: while only a small trend for category-selective improvements in sensitivity was observed at SNR
    levels 1 and 2 (Figure 3A)
  statistics:
  - about: pairing x category at SNR 1, group
    test: LME, parametric bootstrap
    statistic: estimate = 0.04
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -0.09
      high: 0.19
  - about: pairing x category at SNR 2, group
    test: LME, parametric bootstrap
    statistic: estimate = 0.09
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -0.07
      high: 0.27
  criterion: A claim of absence, judged on the paper's test, the pairing x category interval of the
    model of fig3a-dprime-snr5-interaction at SNR 1 and 2. Reproduced when both intervals include
    zero and not reproduced when either excludes it; the estimates are reported either way. The
    choices R, Z and B are those adopted for fig3a-dprime-snr5-interaction.
  depends_on:
  - fig3a-dprime-snr5-interaction
- id: fig3b-pairing-visual-field-trend
  statement: At SNR 3 there was a trend, not significant, for a larger gain in sensitivity in the left
    visual field, contralateral to the electrodes.
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 2; Figure
    3B; Table S3
  quote: "We found a trend for the interaction of pairing and VF at SNR level 3 (LME: SNR 3 = 0.13"
  statistics:
  - about: pairing x visual field at SNR 3, group
    test: LME, parametric bootstrap
    statistic: estimate = 0.13
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -0.04
      high: 0.30
  expected:
  - quantity: pairing x visual field estimate, d-prime, SNR 3, group
    value: 0.13
    tolerance: 0.17
  criterion: The model and readings of fig3a-dprime-snr5-interaction at SNR 3, pairing x visual field
    (LVF). Reproduced when the estimate is positive and within tolerance and is the largest of the
    six SNR levels, as in Table S3; partially reproduced when it is positive and within tolerance
    only. The paper gives no rule for a trend; whether the interval excludes zero is reported.
- id: fig3b-dprime-snr5-by-visual-field
  statement: At the highest SNR the category-selective gain in sensitivity was significant in each
    visual field at group level, and in the individual monkeys only in the left visual field.
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 2; Figure
    3B; Table S3
  quote: At the group level, sensitivity improvements for the paired category were observed at the
    highest SNR level for both VFs ... this effect was only significant for individual animals in the
    LVF (M1 = 0.74 (0.40, 1.06), M2 = 0.36 (0.04, 0.68))
  statistics:
  - about: pairing x category at SNR 5, LVF, group
    test: LME, parametric bootstrap
    statistic: estimate = 0.56
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.33
      high: 0.80
  - about: pairing x category at SNR 5, RVF, group
    test: LME, parametric bootstrap
    statistic: estimate = 0.25
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.04
      high: 0.47
  - about: pairing x category at SNR 5, LVF, M1
    test: LME, parametric bootstrap
    statistic: estimate = 0.74
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.40
      high: 1.06
  - about: pairing x category at SNR 5, LVF, M2
    test: LME, parametric bootstrap
    statistic: estimate = 0.36
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.04
      high: 0.68
  - about: pairing x category at SNR 5, RVF, M1 (Table S3)
    test: LME, parametric bootstrap
    statistic: estimate = 0.29
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -0.02
      high: 0.62
  - about: pairing x category at SNR 5, RVF, M2 (Table S3)
    test: LME, parametric bootstrap
    statistic: estimate = 0.20
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -0.10
      high: 0.52
  expected:
  - quantity: pairing x category estimate, d-prime, SNR 5, LVF, group
    value: 0.56
    tolerance: 0.23
  - quantity: pairing x category estimate, d-prime, SNR 5, RVF, group
    value: 0.25
    tolerance: 0.21
  - quantity: pairing x category estimate, d-prime, SNR 5, LVF, M1
    value: 0.74
    tolerance: 0.32
  - quantity: pairing x category estimate, d-prime, SNR 5, LVF, M2
    value: 0.36
    tolerance: 0.32
  criterion: The profile analysis (opening comment) with the model of Table S3 for Figure 3B, d-prime
    on pairing x category + (1|round), fitted to each visual field, for the group and each monkey.
    Open are R (group only), Z and B. Reproduced when both group intervals and both single-monkey
    LVF intervals exclude zero, both single-monkey RVF intervals include it, and the four
    estimates are within tolerance; partially reproduced when both group intervals exclude zero
    but the pattern in single monkeys or an estimate differs.
- id: fig3b-dprime-snr2-rvf
  statement: At SNR 2 a category-selective gain in sensitivity was found in the right visual field
    only, driven by M2.
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 2; Table
    S3; Figure S4
  quote: An additional isolated category-specific improvement was found at a lower SNR level, restricted
    to the RVF ... but this effect was driven by a single animal
  statistics:
  - about: pairing x category at SNR 2, RVF, group
    test: LME, parametric bootstrap
    statistic: estimate = 0.25
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.01
      high: 0.50
  - about: pairing x category at SNR 2, RVF, M1
    test: LME, parametric bootstrap
    statistic: estimate = -0.07
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -0.37
      high: 0.24
  - about: pairing x category at SNR 2, RVF, M2 (upper bound 1.01 in Table S3)
    test: LME, parametric bootstrap
    statistic: estimate = 0.62
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.19
      high: 1.06
  expected:
  - quantity: pairing x category estimate, d-prime, SNR 2, RVF, group
    value: 0.25
    tolerance: 0.24
  - quantity: pairing x category estimate, d-prime, SNR 2, RVF, M1
    value: -0.07
    tolerance: 0.3
  - quantity: pairing x category estimate, d-prime, SNR 2, RVF, M2
    value: 0.62
    tolerance: 0.39
  criterion: The models and readings of fig3b-dprime-snr5-by-visual-field at SNR 2. Reproduced when the
    RVF intervals of the group and of M2 exclude zero with positive estimates, those of M1 in the
    RVF and of the group in the LVF include it, and the estimates are within tolerance; partially
    reproduced when M2's interval excludes zero and M1's does not but the group's does not either,
    or an estimate is outside tolerance. The M2 tolerance uses the nearer bound, that of Table S3.
- id: tables3-lvf-sensitivity
  statement: Sensitivity was higher in the left than in the right visual field over the rounds,
    whichever visual field had been paired with VTA-EM.
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 2; Table
    S3, models d-prime_CONTROL and d-prime_PAIRED
  quote: We also found a robust increase in sensitivity in the LVF over rounds, independent of the
    location of the cue-VTA-EM association (Table S3)
  statistics:
  - about: visual field (LVF), control category, SNR 2
    test: LME, parametric bootstrap
    statistic: estimate = 0.52
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.37
      high: 0.67
  - about: visual field (LVF), control category, SNR 3
    test: LME, parametric bootstrap
    statistic: estimate = 0.76
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.59
      high: 0.93
  - about: visual field (LVF), control category, SNR 4
    test: LME, parametric bootstrap
    statistic: estimate = 0.61
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.46
      high: 0.78
  - about: visual field (LVF), control category, SNR 5
    test: LME, parametric bootstrap
    statistic: estimate = 0.31
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.14
      high: 0.47
  - about: visual field (LVF), paired category, SNR 2
    test: LME, parametric bootstrap
    statistic: estimate = 0.30
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.16
      high: 0.46
  - about: visual field (LVF), paired category, SNR 3
    test: LME, parametric bootstrap
    statistic: estimate = 0.69
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.52
      high: 0.85
  - about: visual field (LVF), paired category, SNR 4
    test: LME, parametric bootstrap
    statistic: estimate = 0.57
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.42
      high: 0.73
  - about: visual field (LVF), paired category, SNR 5
    test: LME, parametric bootstrap
    statistic: estimate = 0.48
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: 0.33
      high: 0.63
  criterion: The profile analysis (opening comment) with the two models of Table S3 that split the data
    by category, d-prime on vfabs (LVF) + vfstim (the field paired with VTA-EM) + pairing +
    (1|round), group data. The models hold a main effect of visual field and no interaction with
    pairing, so the sentence is read as higher sensitivity in the LVF. Open are R, Z and B.
    Reproduced when the vfabs interval is above zero at SNR 2, 3, 4 and 5 in both models;
    partially reproduced when it is in at least five of these eight tests. The vfstim estimates
    are reported.
- id: fig3c-rt-interaction
  statement: At SNR levels 1 and 2, reaction times changed in favor of the paired category after
    association, by about 5 and 7 ms relative to the control category.
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 3; Figure
    3C; Table S3
  quote: At group level, a significant interaction of pairing and category was found at SNR levels 1 and
    2 ... with VTA-EM association reducing RT more strongly for the paired category
  statistics:
  - about: pairing x category at SNR 1, group (upper bound -1.35 in Table S3)
    test: LME, parametric bootstrap
    statistic: estimate = -5.06 ms
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -8.77
      high: -1.33
      unit: ms
  - about: pairing x category at SNR 2, group
    test: LME, parametric bootstrap
    statistic: estimate = -6.92 ms
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -10.5
      high: -3.38
      unit: ms
  expected:
  - quantity: pairing x category estimate, RT, SNR 1, group
    value: -5.06
    tolerance: 3.71
    unit: ms
  - quantity: pairing x category estimate, RT, SNR 2, group
    value: -6.92
    tolerance: 3.54
    unit: ms
  criterion: The profile analysis (opening comment) with the model of Table S3 for Figure 3C, RT on
    visual_field + pairing x category + (1|round), group data, SNR 1 and 2. Open are R, B and T.
    Reproduced when both intervals exclude zero with negative estimates within tolerance;
    partially reproduced when one does. The main effect of pairing in Table S3 is positive (5.64
    and 4.06 ms), so the control category slowed; the change for each category is reported.
- id: fig3c-rt-snr2-each-monkey
  statement: At SNR 2 the category-selective reduction in reaction time was significant in each monkey.
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 3; Table
    S3
  quote: At SNR level 2, each animal displayed a significant interaction
  statistics:
  - about: pairing x category at SNR 2, M1
    test: LME, parametric bootstrap
    statistic: estimate = -5.43 ms
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -7.54
      high: -3.30
      unit: ms
  - about: pairing x category at SNR 2, M2
    test: LME, parametric bootstrap
    statistic: estimate = -8.62 ms
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -16.1
      high: -1.47
      unit: ms
  expected:
  - quantity: pairing x category estimate, RT, SNR 2, M1
    value: -5.43
    tolerance: 2.11
    unit: ms
  - quantity: pairing x category estimate, RT, SNR 2, M2
    value: -8.62
    tolerance: 7.15
    unit: ms
  criterion: The model of fig3c-rt-interaction fitted to each monkey, rounds as the random factor. Open
    are B and T. Reproduced when both intervals exclude zero with negative estimates within
    tolerance; partially reproduced when one does and the other estimate is negative.
- id: fig3d-criterion-bias
  statement: After association, saccades were biased toward the visual field that had been paired with
    VTA-EM at SNR levels 0 to 2 (a lower c-criterion).
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 5; Figure
    3D; Table S3
  quote: At group level, we found a significant effect of pairing on the c-criterion at SNR levels 0-2
    ... with an increased saccade bias toward the VF associated with VTA-EM
  statistics:
  - about: pairing at SNR 0, group
    test: LME, parametric bootstrap
    statistic: estimate = -0.20
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -0.30
      high: -0.10
  - about: pairing at SNR 1, group
    test: LME, parametric bootstrap
    statistic: estimate = -0.16
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -0.25
      high: -0.06
  - about: pairing at SNR 2, group
    test: LME, parametric bootstrap
    statistic: estimate = -0.09
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -0.17
      high: 0.00
  expected:
  - quantity: pairing estimate, c-criterion, SNR 0, group
    value: -0.20
    tolerance: 0.1
  - quantity: pairing estimate, c-criterion, SNR 1, group
    value: -0.16
    tolerance: 0.09
  - quantity: pairing estimate, c-criterion, SNR 2, group
    value: -0.09
    tolerance: 0.08
  criterion: The profile analysis (opening comment) with the model of Table S3 for Figure 3D, c on
    visual_field + pairing x category + (1|round), group data, main effect of pairing. H and F are
    defined toward the field paired in that round (Methods, Behavioral metrics), for the pre as
    well as the post phase, so a phase shared by two rounds is scored once for each. Open are R, Z
    and B. Reproduced when the three estimates are negative and within tolerance and the intervals
    at SNR 0 and 1 exclude zero; partially reproduced when that holds at SNR 0 only. At SNR 2 the
    paper's upper bound prints as 0.00, so its exclusion of zero is reported and does not decide.
- id: fig3d-criterion-snr0-each-monkey
  statement: The bias toward the paired visual field was found in both monkeys and was strongest with no
    visual information (SNR 0); the interval excluded zero in M2 but not in M1.
  source: Results, Category-selective effects of cue-VTA-EM association, behavior, paragraph 5; Table
    S3
  quote: This effect was consistent for each monkey, with SNR level 0 showing the strongest effect ...
    indicating that when information was absent, the bias to make a saccade toward the paired VF was
    strongest
  statistics:
  - about: pairing at SNR 0, M1
    test: LME, parametric bootstrap
    statistic: estimate = -0.14
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -0.29
      high: 0.02
  - about: pairing at SNR 0, M2
    test: LME, parametric bootstrap
    statistic: estimate = -0.27
    corrected: Bonferroni, six SNR levels
    ci:
      level: 0.95
      low: -0.39
      high: -0.14
  expected:
  - quantity: pairing estimate, c-criterion, SNR 0, M1
    value: -0.14
    tolerance: 0.15
  - quantity: pairing estimate, c-criterion, SNR 0, M2
    value: -0.27
    tolerance: 0.12
  criterion: The model of fig3d-criterion-bias fitted to each monkey, rounds as the random factor. Open
    are Z and B. Reproduced when in both monkeys the pairing estimate at SNR 0 is negative, within
    tolerance and the most negative of the six levels, and M2's interval excludes zero; partially
    reproduced when both estimates at SNR 0 are negative but one of the other conditions fails.
- id: fig4a-increased-categorical-response
  statement: After association, the fMRI response to the paired category relative to the control
    category increased in early visual cortex, the upper bank of the STS, putamen and hippocampus of
    the right hemisphere (ipsilateral to the electrodes), and in the left cerebellum and prefrontal
    cortex.
  source: Results, Category-selective effects of cue-VTA-EM association, physiology, paragraph 2;
    Figure 4A; Table 1, group data
  quote: Significantly enhanced responses to the paired category (LM, p < 0.005, cluster size = 10
    voxels) were found, after pairing, in visual regions (early visual cortex and upper bank of the
    superior temporal sulcus [STS]) and subcortical regions involved in associative learning (putamen
    and hippocampus) within the hemisphere ipsilateral to the electrodes. Contralaterally, increased
    responses to the paired category were also found in the cerebellum and prefrontal cortex
  statistics:
  - test: second-level linear model, effect of pairing, cluster size 10 voxels
    p: 0.005
    p_relation: "<"
    n: M1 49 runs pre, M2 40 runs post; M1 post and M2 pre are 63 and 51 (Fig. 4) or 51 and 63
      (Methods)
  data: with_labels
  criterion: From the Methods (fMRI analysis, pre- and post-association fMRI phases), a voxelwise linear
    model of per-run betas of the categorical response (paired minus control category) on visual
    field, orientation, pairing (pre or post) and monkey, effect of pairing. The threshold differs
    within the paper, so the readings are (a) p < 0.005 with clusters of 10 voxels (Results; Fig.
    4) and (b) p < 0.002 with clusters over 10 voxels (Methods); the Results state the finding
    under (a). The match is judged at the Table 1 peaks in D99 space, right V1 (18.75, -36.75,
    15.5), right TAa (25.75, -0.75, -10.5), right striatum (13.75, -7.75, 2.5), right DG (12.75,
    -13.75, -5.5), left cerebellum (-8.25, -31.75, -5.5) and left 46v (-12.25, 14.25, 6.5). A
    region counts when a surviving cluster with post above pre covers the peak or lies in the same
    D99 region and hemisphere. Reproduced when all six count; partially reproduced when three to
    five do. Table 1 gives no sign and no rule for matching clusters; this matching rule is the
    reader's. How voxels connect into clusters is not stated; 18-connectivity, the SPM standard,
    is used. The D99 atlas (Reveley et al. 2017) supplies the region names.
- id: fig4a-decreased-categorical-response
  statement: After association, the response to the paired category relative to the control category
    decreased in orbitofrontal cortex, anterior cingulate cortex and claustrum.
  source: Results, Category-selective effects of cue-VTA-EM association, physiology, paragraph 2;
    Figure 4A; Table 1, group data
  quote: while decreased responses were found in the orbito-frontal cortex, anterior cingulate, and
    claustrum
  statistics:
  - test: second-level linear model, effect of pairing, cluster size 10 voxels
    p: 0.005
    p_relation: "<"
  data: with_labels
  criterion: The analysis, threshold readings and matching rule of
    fig4a-increased-categorical-response, with post below pre. The Table 1 peaks are right 12o
    (17.75, 12.25, -2.5), right 24c (5.75, 14.25, 6.5, the table printing "14,25") and right
    claustrum (14.75, 1.25, -5.5). The sentence opens with "Contralaterally", but the table puts
    all three in the right, ipsilateral hemisphere, and the table is followed. Reproduced when all
    three count; partially reproduced when one or two do.
- id: figs6a-conjunction
  statement: The changes in categorical response in these regions were consistent across the two
    monkeys, as shown by a conjunction of their separate models.
  source: Results, Category-selective effects of cue-VTA-EM association, physiology, paragraph 2; Table
    1, conjunction data; Figure S6A
  quote: To examine the consistency of these effects across animals, we fitted separate LMs for each
    animal and performed a conjunction analysis across animals. To avoid false positives, we only
    presented activation clusters in the group analysis that were also significantly modulated in the
    conjunction analysis (Figures S6A, S6C, and S6D; LM conjunction, p < 0.05, cluster size 10
  statistics:
  - test: linear model per monkey, conjunction, cluster size 10 voxels
    p: 0.05
    p_relation: "<"
  data: with_labels
  depends_on:
  - fig4a-increased-categorical-response
  - fig4a-decreased-categorical-response
  criterion: The model of fig4a-increased-categorical-response fitted to each monkey without the monkey
    factor, then a conjunction (Methods). Threshold readings are (a) p < 0.05, clusters of 10
    voxels (Results; Table 1; Fig. S6) and (b) p < 0.005, clusters over 10 voxels (Methods); Table
    1 lists clusters under (a). The type of conjunction is not stated; the readings are (c) both
    monkeys past the threshold in the same direction (minimum statistic) and (d) SPM's global
    null. Judged for the nine regions of the two claims named above, by their matching rule, at
    the Table 1 conjunction peaks, which list V1, TAa, striatum, DG, 12o and claustrum on the
    right and cerebellum and 46v on the left; no 24c cluster is listed. Reproduced when those
    eight have a conjunction cluster with the group's sign; partially reproduced when four to
    seven do.
- id: fig4b-right-hemisphere-positions
  statement: Within the face and body responsive cortex of the right hemisphere, the categorical
    response increased after association at posterior (-17, -16, -13, -12, -7 mm) and anterior (+26,
    +27 mm) positions and decreased at intermediate ones (-3, -2 mm).
  source: Results, Effects of VTA-EM pairing on fMRI response within the temporal lobe, paragraph 1;
    Figure 4B
  quote: Within the RH (ipsilateral to the electrodes), we found an increased response to the paired
    category (LM, effect of pairing, Bonferroni corr., p < 0.005) within posterior ... and anterior
    (mm = +26, +27) visual cortical positions, while the categorical response at intermediate
    positions ... was suppressed (Figure 4B)
  statistics:
  - test: linear model per position, effect of pairing
    p: 0.005
    p_relation: "<"
    corrected: Bonferroni, 46 positions per hemisphere
  criterion: From the Methods (fMRI analysis, categorical response along temporal lobe), the region of
    interest is the visual cortex voxels with a main effect of visual field on the visual response
    (p < 0.05), with the temporal voxels that prefer faces, bodies or objects in the group
    localizer (FWE p < 0.05). At each anterior-posterior position with more than five voxels, a
    linear model of the categorical response on visual field, orientation, pairing and monkey. A
    position counts when its group p, corrected for 46 positions, is below 0.005 and both monkeys
    show the same direction. Reproduced when positions increase in both the posterior and the
    anterior range and decrease in the intermediate range, each within 1 mm of a named position,
    for at least seven of the nine; partially reproduced when at least one posterior and one
    anterior position increase but the rest differ. The 1 mm margin, one step between positions,
    and the count are the reader's. Open is the unit of observation, (a) each voxel's per-run beta
    or (b) the mean over the voxels of a position per run.
- id: fig4b-left-hemisphere-positions
  statement: In the left hemisphere the categorical response increased at anterior positions (+23, +24
    mm) and decreased at intermediate ones (-4, +1, +6 mm), with no posterior increase, so posterior
    enhancement was restricted to the right hemisphere and anterior modulation was bilateral.
  source: Results, Effects of VTA-EM pairing on fMRI response within the temporal lobe, paragraph 2;
    Figure 4B
  quote: While posterior enhancements of the categorical response were restricted to the RH, anterior
    modulations were bilateral
  statistics:
  - test: linear model per position, effect of pairing
    p: 0.005
    p_relation: "<"
    corrected: Bonferroni, 46 positions per hemisphere
  depends_on:
  - fig4b-right-hemisphere-positions
  criterion: The analysis, readings and margin of fig4b-right-hemisphere-positions in the left
    hemisphere. Reproduced when no left position at or behind -7 mm shows an increase, at least
    one of +23 and +24 mm does, and at least two of -4, +1 and +6 mm show a decrease; partially
    reproduced when the posterior increase is absent on the left and present on the right but one
    of the other two conditions fails. The limit of -7 mm is the most anterior of the positions
    the paper calls posterior.
- id: tables4-no-categorical-change-in-patches
  statement: No single face, body or object patch of either monkey changed its categorical response
    after association.
  source: Results, Effects of VTA-EM pairing on fMRI response within the temporal lobe, paragraph 3;
    Table S4, top
  quote: "a region of interest (ROI) analysis did not reveal significant modulations of the categorical
    response in any of the face, body, and object patches of either animal (LME: Tables S4 and S5)"
  criterion: A claim of absence, judged on the paper's test (Methods, face, body and object patch ROI
    analysis; Table S4). Per monkey and patch, a linear model of the mean per-run categorical beta
    on visual field, orientation and pairing, with the 95% interval of the pairing effect from
    5,000 bootstrap simulations. Patches come from each monkey's localizer (FWE p < 0.05).
    Reproduced when every interval includes zero and not reproduced when any excludes it; the
    number that do is reported, as the test is not corrected over some 40 patches. The type of
    bootstrap for the linear models is not stated; a parametric one, as for the behavioral models,
    is used and a residual one is shown.
- id: tables5-no-network-categorical-interaction
  statement: The change in categorical response after association did not differ between the networks of
    patches selective for the paired, control and object categories.
  source: Results, Effects of VTA-EM pairing on fMRI response within the temporal lobe, paragraph 4;
    Table S5A
  quote: No significant interaction of pairing and functional networks was found (LME; Table S5; STAR
    methods)
  statistics:
  - about: pairing x patch_category (type)
    test: linear model, bootstrap
    statistic: estimate = -0.38
    ci:
      level: 0.95
      low: -0.90
      high: 0.15
  - about: pairing x patch_category (paired)
    test: linear model, bootstrap
    statistic: estimate = -0.15
    ci:
      level: 0.95
      low: -0.70
      high: 0.41
  criterion: A claim of absence, judged on the paper's test (Methods, face, body and object patch
    network analysis; Table S5A), a linear model of the categorical response, averaged over the
    patches of a network per run, on visual field, orientation, monkey, patch hemisphere, pairing
    x patch category and pairing x patch hemisphere, control network as reference, with 95%
    bootstrap intervals. Reproduced when both pairing x patch category intervals include zero and
    not reproduced when either excludes it. The number and type of simulations are not stated for
    this model; 5,000 parametric ones are used, as elsewhere in the Methods.
- id: fig5b-visual-response-by-network
  statement: The general visual response (cues against fixation) increased more after association in the
    networks selective for the paired category and for objects than in the control category network.
  source: Results, Effects of VTA-EM pairing on fMRI response within the temporal lobe, paragraph 5;
    Figure 5B; Table S5B
  quote: "visual responses were enhanced in both the paired and the object category patch networks (Figure
    5B) with a larger increase in visual responses after pairing within the paired category (LME: 0.43
    (0.06, 0.80); see Table S5) and the object category (LME: 0.52, (0.14, 0.90)) networks relative
    to the control category network"
  statistics:
  - about: pairing x paired category network
    test: linear model, bootstrap
    statistic: estimate = 0.43
    ci:
      level: 0.95
      low: 0.06
      high: 0.80
  - about: pairing x object category network
    test: linear model, bootstrap
    statistic: estimate = 0.52
    ci:
      level: 0.95
      low: 0.14
      high: 0.90
  expected:
  - quantity: pairing x paired category network estimate
    value: 0.43
    tolerance: 0.37
  - quantity: pairing x object category network estimate
    value: 0.52
    tolerance: 0.38
  criterion: From the Methods (patch network analysis) and Table S5B, a linear model of the visual
    response, averaged over the patches of a network per run, on visual field, orientation,
    monkey, category, patch hemisphere, pairing x patch category and pairing x patch hemisphere,
    control network as reference, with the bootstrap of tables5-no-network-categorical-interaction.
    The paired network is body patches in M1 and face patches in M2. Reproduced when both
    interactions are positive, exclude zero and are within tolerance; partially reproduced when
    one does. Table S5B labels the row with 0.43 "type" and the row with 0.52 "paired". The
    readings are (a) the assignment of the Results, used in the expected values, and (b) the two
    swapped, which the labels allow.
- id: fig5c-hemisphere-interaction
  statement: The visual response in category-selective patches increased more after association in the
    right hemisphere, that of the electrodes, than in the left, in the group and in each monkey.
  source: Results, Effects of VTA-EM pairing on fMRI response within the temporal lobe, paragraph 5;
    Figure 5C; Table S5B and S5C
  quote: "We found a significant interaction of pairing and hemisphere (LME: 0.65 (0.36, 0.95); Table S5)
    indicating that fMRI responses in category-selective patches of the hemisphere with the VTA
    electrodes increased more after pairing. A further dissection of the fMRI results shows that this
    hemispheric bias was present also in each animal"
  statistics:
  - about: pairing x hemisphere, group
    test: linear model, bootstrap
    statistic: estimate = 0.65
    ci:
      level: 0.95
      low: 0.36
      high: 0.95
  - about: pairing x hemisphere, M1
    test: linear model, bootstrap
    statistic: estimate = 0.69
    ci:
      level: 0.95
      low: 0.34
      high: 1.06
  - about: pairing x hemisphere, M2
    test: linear model, bootstrap
    statistic: estimate = 0.71
    ci:
      level: 0.95
      low: 0.24
      high: 1.16
  expected:
  - quantity: pairing x hemisphere estimate, group
    value: 0.65
    tolerance: 0.29
  - quantity: pairing x hemisphere estimate, M1
    value: 0.69
    tolerance: 0.35
  - quantity: pairing x hemisphere estimate, M2
    value: 0.71
    tolerance: 0.45
  criterion: The model of fig5b-visual-response-by-network, pairing x hemisphere (right against left),
    for the group and for each monkey without the monkey factor. Reproduced when all three
    estimates are positive, exclude zero and are within tolerance; partially reproduced when the
    group interval excludes zero but a single monkey's does not, or an estimate is outside
    tolerance.
- id: tables4-right-patches-more-affected
  statement: Taken patch by patch, the visual response tended to change more in right than in left
    hemisphere patches.
  source: Results, Effects of VTA-EM pairing on fMRI response within the temporal lobe, paragraph 5;
    Table S4, visual non-specific model
  quote: RH patches tended to be more affected than LH patches
  expected:
  - quantity: right hemisphere patches with a significant increase, both monkeys (Table S4)
    value: 11
    tolerance: 1.1
    unit: patches of 23
  - quantity: left hemisphere patches with a significant increase, both monkeys (Table S4)
    value: 5
    tolerance: 0.5
    unit: patches of 21
  criterion: From the Methods (patch ROI analysis) and Table S4, per monkey and patch a linear model of
    the mean per-run visual response on visual field, orientation, category and pairing, with the
    bootstrap of tables4-no-categorical-change-in-patches. A patch counts as increased when the
    95% interval of the pairing effect is above zero. The counts are the reader's, from the
    asterisks of Table S4. Reproduced when both counts are within tolerance; partially reproduced
    when a larger share of patches increases on the right than on the left but a count differs.
    Decreases (3 of 23 on the right and 4 of 21 on the left in the table) are reported.
- id: tables6-no-tsnr-asymmetry
  statement: In the fMRI sessions of this study, temporal SNR did not differ between the hemispheres in
    either monkey, before or after association.
  source: Table S6A and its legend
  quote: indicating that none of the interhemispheric differences in the current study are significant
    (p>0.05)
  statistics:
  - about: M1 (Monkey D), pre, left against right
    test: Wilcoxon signed rank test
    p: 0.34
    n: 49 runs
  - about: M2 (Monkey T), pre, left against right
    test: Wilcoxon signed rank test
    p: 0.73
    n: 63 runs
  - about: M1 (Monkey D), post, left against right
    test: Wilcoxon signed rank test
    p: 0.14
    n: 51 runs
  - about: M2 (Monkey T), post, left against right
    test: Wilcoxon signed rank test
    p: 0.22
    n: 40 runs
  criterion: A claim of absence, judged on the paper's test, a Wilcoxon signed rank test across runs of
    left against right hemisphere tSNR, for each monkey and phase. Reproduced when all four have p
    >= 0.05 and not reproduced when any has p < 0.05; means are reported either way. The paper
    does not define its tSNR (which voxels, before or after preprocessing). The readings are the
    temporal mean over the temporal SD per voxel, averaged over (a) all brain voxels of a
    hemisphere or (b) its category-responsive patches. If they disagree and the scripts do not
    settle it, the claim is underspecified.
- id: fig6-plasticity-location-differs
  statement: Pairing faces or bodies with VTA-EM changed early visual and anterior temporal cortex,
    where the authors' earlier study with gratings found no change, so the site of plasticity depended
    on the cue.
  source: Discussion, paragraph on the location of cortical plasticity; Figure 6
  quote: increases in functional activity in early visual and anterior temporal cortex established for
    complex face and body cues here were absent in our previous study (see Figure 6 for a comparison
    across studies)
  statistics:
  - test: conjunction analysis, cluster size over 10
    p: 0.0025
    p_relation: "<"
  data: with_inputs
  depends_on:
  - figs6a-conjunction
  criterion: From the legend of Figure 6, ROIs from the conjunction of both monkeys at p < 0.0025 with
    clusters over 10, for the categorical response of this study and for the orientation response
    (paired against control orientation, post against pre) of Arsenault and Vanduffel (2019),
    doi:10.1038/s41467-019-11527-9, right hemisphere, with the mean t-score of both responses in
    both sets of ROIs. Reproduced when the categorical ROIs include early visual and anterior
    temporal cortex, no orientation ROI overlaps them, and in each set the mean t-score is higher
    for the response that defined it; partially reproduced when one of the two categorical regions
    survives. The paper runs no test between studies. The type of conjunction is open, as in
    figs6a-conjunction. The needed inputs are the fMRI maps of the 2019 study; this paper does not
    say where they are deposited. The retinotopic maps drawn on the figure are unpublished and are
    not needed.
- id: figs5-pixel-svm
  statement: A linear classifier on the pixel values of the noisy stimuli discriminated left from right
    profiles with close to perfect accuracy already at an SNR of 5%, for faces and for bodies.
  source: Figure S5A and S5B, and the additional discussion under its legend
  quote: both classifiers show already close to perfect accuracy at an SNR level of 5%
  criterion: From the Methods (Classifier implementation, pre-processing and statistics), 18,000 images
    of 164 x 164 pixels per category (300 base images, 6 SNR levels of 0, 5, 10, 15, 25 and 50%,
    10 random instances), pixels scaled to 0 to 1, a linear SVM with C = 1 and five-fold
    cross-validation, with Model I (trained and tested at each SNR) and Model II (trained on all
    SNRs above 0, tested at each). The paper gives no number for "close to perfect"; the readings
    are accuracy at 5% SNR of (a) at least 95% and (b) at least 90%, limits set by the reader.
    Reproduced when faces and bodies pass in both models and accuracy at 0% SNR is near chance;
    partially reproduced when they pass in one model. How folds are formed is not stated and could
    matter, as noise instances of one base image can fall in training and test sets; the readings
    are (c) folds over images at random and (d) folds over the 50 identities.
- id: figs5-alexnet-svm
  statement: The same classification on the first-layer activations of AlexNet gave similar results,
    close to perfect at an SNR of 5%.
  source: Figure S5C and S5D, legend, and the additional discussion under it
  quote: An SVM trained on layer 1 activations of the DCNN Alexnet, rendering similar results as for the
    pixel gray levels
  data: with_inputs
  criterion: As figs5-pixel-svm, with its readings, on the z-scored responses of the layer 1 units of an
    AlexNet pre-trained on ImageNet (Caffe Model Zoo, imported in MATLAB), images resized to 227 x
    227 pixels and normalized as ImageNet requires (Methods, Classifier implementation, statistics).
    Reproduced when faces and bodies pass at 5% SNR in both models; partially reproduced when they
    pass in one. Whether z-scores are taken per unit over all images or within training folds is not
    stated; per unit over the training images is used, as a standard choice. The outside input is
    the pre-trained network.
- id: figs5-monkeys-below-classifiers
  statement: The monkeys needed much more stimulus information than the classifiers, most clearly at low
    SNR.
  source: Discussion, last part, on the comparison with classifiers; Figure S5; Figure 1D
  quote: a comparison of behavioral data with categorization performance of machine-learning-based
    classifiers using low-level features revealed that the animals required substantially more
    information than the classifiers, particularly at low SNR levels (Figure S5)
  data: with_inputs
  depends_on:
  - figs5-pixel-svm
  - figs5-alexnet-svm
  criterion: The paper sets the classifier accuracies of Figure S5 beside the psychometric curves of
    Figure 1D and runs no test. Compared here are each monkey's % correct in the SNR test at 5%
    SNR (faces) and 7% SNR (bodies, the lowest non-zero level in the Methods) with the classifier
    accuracy at 5% SNR, for pixels and for AlexNet layer 1. Reproduced when both monkeys are below
    both classifiers for faces and for bodies, by more than the SEM of the monkeys' runs, and the
    gap is larger there than at the highest SNR; partially reproduced when that holds for one
    category. If the SNR test levels in the data differ (Fig. 1B speaks of five levels), the
    lowest non-zero level is used.
EOF
python tools/claims_check.py claims/murris-2021.yaml paper/10.1016-j.neuron.2021.02.013.txt
grep -n -i -E "—|\brather\b" claims/murris-2021.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/murris-2021.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""(Friedman's test ... p = 0.80),
    indicating that attentional allocation in the color task during VTA-EM trials did not differ
    from trials without VTA-EM""","""(Friedman's test ... p = 0.80),
    indicating that attentional allocation in the color task during VTA-EM trials did not differ
    from trials without""")
r("""machine-learning-based
    classifiers using low-level features revealed""","""machine-learning-based
    classifiers ... revealed""")
r("""    n: M1 49 runs pre, M2 40 runs post; M1 post and M2 pre are 63 and 51 (Fig. 4) or 51 and 63
      (Methods)""","""    n: M1 49 runs pre and 63 post, M2 51 pre and 40 post (Fig. 4); the Methods swap 63 and 51""")
r("""# the DOI's DataCite""","""# the DOI's DataCite""")
open(p,'w').write(s)
import glob,re
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.index('##### Supplement: ebrains-2we9-ryf.supp2.pdf')
j=t.index('##### Supplement: ebrains-2we9-ryf.supp1.pdf')
n=lambda x:set(l.strip() for l in x.splitlines() if l.strip())
d=n(t[i:])-n(t[:i]); print(len(d), sorted(d)[:25])
flat=re.sub(r'\s+',' ',t)
for k in ['1.57 3 10','8.10 3 10','3.55 3 10','6.29 3 10','8.77, �1.33','6.36 3 10']: print(k, k in flat)
E
python tools/claims_check.py claims/murris-2021.yaml paper/10.1016-j.neuron.2021.02.013.txt
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/murris-2021.yaml'))['claims']
ids={x['id'] for x in c}
assert len(ids)==len(c) and all(d in ids for x in c for d in x.get('depends_on',[]))
for k in ('quote','statistics','criterion','expected'): print(k,sum(k in x for x in c))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

Every quote now checks. The second supplement turns out to repeat the article and first supplement line for line, so I'll correct my note about it and record the four values I confirmed by reading.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/murris-2021.yaml'; s=open(p).read()
a="""# to S6). The second supplement PDF opens with the article again; its start was seen, and it was
# not read through. Videos"""
assert a in s
s=s.replace(a,"""# to S6). The second supplement PDF holds the article and the same supplement again; a line by
# line comparison of the texts found nothing new in it. Videos""")
a="# S1 to S6, which print them, and quotes are cut around the glyph.\n"
assert a in s
s=s.replace(a,"""# S1 to S6, which print them, and quotes are cut around the glyph. For the same reason the quote
# checker does not find four values, which were confirmed by reading (p = 1.57e-8, 8.10e-7 and
# 3.55e-3, and the interval bound -1.33).
""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/murris-2021.yaml paper/10.1016-j.neuron.2021.02.013.txt; sed -n 1,30p claims/murris-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/murris-2021.yaml'; s=open(p).read()
i=s.index("# to S6). The second"); j=s.index("#\n# Code read: none.")
s=s[:i]+"""# to S6). The second supplement PDF holds the article and the same supplement again; a line by
# line comparison of the texts found nothing new in it. Videos S1 and S2 are not under paper/; no
# claim rests on them. The PDF could not be rendered here, so no figure was read beyond its legend.
# In the main text a minus sign prints as an unreadable glyph and a multiplication sign as "3".
# Minus signs of model estimates were confirmed from Table S3, which prints them; those of the
# Table 1 coordinates and the Figure 4B positions are read from the glyph alone. Quotes are cut
# around the glyph. For the same reason the quote checker does not find four values, which were
# confirmed by reading (p = 1.57e-8, 8.10e-7 and 3.55e-3, and the interval bound -1.33).
"""+s[j:]
open(p,'w').write(s)
E
python tools/claims_check.py claims/murris-2021.yaml paper/10.1016-j.neuron.2021.02.013.txt | tail -1; awk 'length>104' claims/murris-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/murris-2021.yaml` with 37 claims. All quotes pass the checker and there are no schema errors. Its last run still exits non-zero, with four "confirm by reading" flags. These are values the PDF text garbles (p = 1.57e-8, 8.10e-7 and 3.55e-3, and the interval bound -1.33); I confirmed each by reading.

**Text read**
- I read the version of record: main text, STAR Methods, figure legends, and the supplement (Figures S1 to S6, Tables S1 to S6). The second supplement PDF only repeats the same text.
- PDF pages could not be rendered here, so I read no figure beyond its legend. Minus signs on the Table 1 coordinates and Figure 4B positions are inferred from a garbled glyph.
- I read no code. The paper's scripts are deposited with the data, which I did not open.
- The archive title and description came from the DOI's DataCite record, because the EBRAINS page did not respond.

**Counts**

| | Claims |
|---|---|
| Total | 37 |
| With a quote | 37 |
| With statistics | 31 |
| With expected values | 18 |
| With a criterion | 37 |

**Details the paper leaves open, with the readings named**
- **Profile task models:**
  - Random effects: round only, monkey by round, or crossed.
  - Hit or false alarm rates of 0 or 1: dropped, replaced by 1/(2N), or a 0.5 correction.
  - 400-trial bins: per category or across both.
  - Reaction times: all answered trials or correct trials only.
- **SNR threshold fit:** lapse rate free or fixed at 0.
- **Visual field tests in the color task:** with or without the no-cue condition. The printed F, df and p disagree.
- **fMRI clusters:** Results or Methods thresholds, and minimum-statistic or global-null conjunction.
- **Figure 4B:** voxels or per-run means as observations.
- **Table S5B:** row labels as the Results assign them, or swapped.
- **Temporal SNR:** all brain voxels or category patches.
- **Classifier:** folds by image or by identity, and "close to perfect" as at least 95% or at least 90%.
- **Standard choices, not separate readings:** the bootstrap type for the fMRI linear models, voxel connectivity and AlexNet z-scoring.
- **My own judging rules, marked as such in the file:** how clusters match Table 1 peaks, and the 1 mm margin and position count for Figure 4B. The second reader should check these.

**Inconsistencies in the paper, listed in the opening comment**
- The high-SNR cue effect is printed as F = 1.37 in the Results. Table S1 gives 4.63, which I used as the expected value.
- The M1 post and M2 pre fMRI run counts (63 and 51) are swapped between the figure legends and the Methods. Table S6 agrees with the Methods.
- The Figure 1E run counts look swapped between its two panels.
- Two interval bounds differ slightly between the Results and Table S3.

**Missing from the paper**
- The category and visual field paired with VTA stimulation in rounds 2 to 5. The profile task claims need this from the dataset.
- A sign for each cluster in Table 1.
- Where the 2019 fMRI maps needed for the Figure 6 claim are deposited.

## End of run

31 turns, 6 minutes, $2.26 at API prices, result: success.
