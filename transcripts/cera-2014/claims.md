# cera-2014 · claims · run 53049806940

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -80
```

```
<persisted-output>
Output too large (53.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60016ca5-61b4-4266-a039-f495d51f584e/tool-results/bnn51lgvt.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

**Agent calls Bash**

```bash
wc paper/*.txt; cat paper/*.txt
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0107145.txt",
 "offset": 28,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{p=1} p' docs/protocol.md | head -c 24000; ls paper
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
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
ls papers/datasets | grep -i cera; cat papers/datasets/cera-2014.yaml; grep -rl "cera-2014\|ds000133" --include=* . 2>/dev/null | grep -v '^./.git/' | head; ls claims | wc -l; grep -lE "voxel-wise|FDR" claims/*.yaml | head; which pdftotext; for f in paper/*.pdf; do pdftotext -layout $f - | head -c 14000; echo =======; done
```

**Agent calls Bash**

```bash
python -c "
import yaml,glob
for f in ['claims/martinez-saito-2019.yaml']:
    print(open(f).read()[:9000])"; ls -t claims | head
```

Result: not kept, because it reads the paper's text.

```
# Claims for Martinez-Saito, Konovalov, Piradov, Shestakova, Gutkin & Klucharev (2019), "Action in
# auctions: neural and computational mechanisms of bidding behaviour", Eur J Neurosci 50, 3327.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md. The dataset's data and files were not looked at.
#
# TEXT READ. The version of record as served by PubMed Central (PMC6899836, JATS flattened to
# text): main text, Methods, Tables 1 to 4, figure legends. The one supplementary file supplied
# (EJN-50-3327-s001.pdf) is the peer-review file (reviews and authors' response), read in full and
# cited below as "authors' response". The PMC page lists four supporting files; the other three were
# not supplied. The response names one of them, fig4c_supp.tif (a scatterplot), and no result below
# rests on it. No PDF of the article was supplied, so the figures were read from their legends only.
#
# CODE READ. github.com/mmartinezsaito/action-in-auctions, commit 6c4b22a92cc8f12b5aa38f1616baec51158fde63
# (18 Oct 2020): README.md and src/*.py. It holds the learning models, their fitting and simulation
# and the fitted values typed into src/fits_results_actioninauctions.py. It holds no fMRI code, no
# script for the behavioural statistics (ANOVA, mixed models, correlations) and no definition of the
# DL-compliance score. Its behavioural tables (data/, fitdat/) were not read, except that the column
# header line of data/data.csv was displayed; no criterion uses it.
#
# DATA THE PAPER USED. 29 subjects scanned, 2 dropped for head motion, 27 kept (9 male, 2
[... 108 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0107145.supp-pone.0107145.s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0107145.supp-pone.0107145.s002.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def w(o):
    if isinstance(o,dict):
        if any(v=='ds000133' for v in o.values() if isinstance(v,str)): print(json.dumps(o)[:2500]);return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
ls -la paper; python -c "import pypdf" ; python -c "import fitz"; which pdftoppm mutool
```

```
Exit code 1
{"id": "ds000133", "name": "Modafinil alters intrinsic functional connectivity of the right posterior insula: a pharmacological resting state fMRI study", "url": "https://openneuro.org/datasets/ds000133/versions/00001", "doi": "10.18112/openneuro.ds000133.v00001", "published_version": "00001", "git_commit": "e63f35a083684e11ef26031755d697a9c0c0cc81", "versions": 1, "latest": true, "published": "2018-07-16", "license": "PDDL", "bids_version": "1.0.0rc3", "modalities": ["mri"], "subjects": 26, "sessions": ["post", "pre"], "tasks": ["Resting State"], "asset_count": 632, "size_gb": 2.8443, "snapshot_size_gb": 2.6837, "data_standards": ["BIDS", "NIfTI"], "validation": {"errors": 1, "warnings": 7617, "codes": ["JSON_KEY_RECOMMENDED", "JSON_SCHEMA_VALIDATION_ERROR", "SIDECAR_KEY_RECOMMENDED", "TSV_ADDITIONAL_COLUMNS_UNDEFINED", "UNKNOWN_BIDS_VERSION"]}, "events": 0, "derivatives": ["mriqc"], "layout": {"CHANGES": {"files": 1, "size": 35}, "README": {"files": 1, "size": 1024}, "T1w.json": {"files": 52, "size": 20079}, "T1w.nii.gz": {"files": 51, "size": 362016921}, "bold.json": {"files": 157, "size": 67782}, "bold.nii.gz": {"files": 156, "size": 2321634201}, "dataset_description.json": {"files": 1, "size": 1888}, "derivatives/mriqc/*.aff12_fdfile.1D": {"files": 156, "size": 565500}, "derivatives/mriqc/*.csv": {"files": 2, "size": 92233}, "derivatives/mriqc/*.pdf": {"files": 54, "size": 159922699}, "participants.tsv": {"files": 1, "size": 747}}, "files": [{"path": "CHANGES", "size": 35, "id": "ef9e29aa51629940c5bbcb760bd9e6db6417ca00", "git_sha1": "ef9e29aa51629940c5bbcb760bd9e6db6417ca00"}, {"path": "README", "size": 1024, "id": "aa96187d8efb2bc54a333c795963d3f75f521bab", "git_sha1": "aa96187d8efb2bc54a333c795963d3f75f521bab"}, {"path": "dataset_description.json", "size": 1888, "id": "bc5913e57fb7780b8d515934813d9e6ea28736f8", "git_sha1": "bc5913e57fb7780b8d515934813d9e6ea28736f8"}, {"path": "T1w.json", "size": 401, "id": "59aa5781f945eca4bfe025860194081a9ce47c9
[... 14 more lines not kept]
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

Result: no output.

**Agent calls WebFetch**

```json
{
 "url": "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0069224",
 "prompt": "Give title, authors, and quote verbatim every sentence of Methods on: participants (number, age, sex, handedness, exclusions), design, drug dose and timing, fMRI acquisition (TR, voxel size, volumes, number of runs, duration, eyes open/closed, scanner), preprocessing (volumes discarded, filtering, motion), and statistics thresholds."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0107145",
 "prompt": "Quote verbatim: the reference list entries 14, 34, 36, 37, 40, 42, 43; the Data Availability statement; any links to code; table numbering and titles; and any corrections notice."
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p ref14 && curl -sSL -m 60 'https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0069224&type=manuscript' -o ref14/a.xml; ls -l ref14; python -I - ref14/a.xml <<'E'
import re,sys
s=open(sys.argv[1],errors='replace').read()
i=s.find('<body'); s=re.sub(r'<[^>]+>',' ',s[i:]); s=re.sub(r'\s+',' ',s)
for m in re.finditer(r'(Study Design|enrolled twenty|three runs|140 functional|Preprocess|preprocess|first \w+ (?:volumes|scans)|thirteen|n ?= ?13|100 mg)',s): print('>>',s[max(0,m.start()-250):m.end()+700],'\n')
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml
HEAD = '''# Claims for Cera, Tartaro & Sensi (2014), "Modafinil Alters Intrinsic Functional Connectivity of the
# Right Posterior Insula: A Pharmacological Resting State fMRI Study", PLoS ONE 9(9), e107145.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC4169531, JATS flattened to text),
# main text, Methods, Tables 1 and 2, figure legends. Both supplementary files were read. S001 is the
# CONSORT checklist. S002 (Protocol S1, in Italian) is the 2009 study protocol and ethics approval.
# No PDF of the article was supplied, so the figures were read from their legends only.
# The Methods send the reader to the original study (their reference 14, Esposito et al. 2013, PLoS
# ONE 8(7), e69224) for the study group, design and acquisition. Its Methods were read online for
# those details alone, and are cited below as "original study".
#
# CODE. The paper links none. The analysis was made in BrainVoyager QX 2.3.
#
# WHAT WAS SEEN OF THE DATASET. Title and description, and, from the registry's own index
# (targets/openneuro.json), its counts of subjects (26), sessions (pre, post) and files by type. No
# data, participants table, README or sidecar was opened. No criterion uses the counts.
#
# DATA THE PAPER USED. 26 right-handed men aged 25 to 35 (original study) in two groups of 13, drug and
# placebo, randomized and double blind. Drug is one 100 mg dose of modafinil. Each subject was scanned
# at rest before (T0) and three hours after (T1) the pill (original study). A session is three
# resting runs of four minutes, then a T1-weighted anatomical image. EPI at 3T (Philips Achieva), TR
# 1671 ms, 140 volumes per run, 30 slices, 4 mm isotropic voxels, eyes fixating a point (original study).
# In this file T0 and T1 are always the two time points, never the anatomical contrast.
#
# SHARED DETAILS, cited in the criteria by letter.
#
# [P] Preprocessing (MRI/fMRI data analysis). Slice timing correction, 3D motion correction, removal of
#   linear trends, coregistration to the subject's anatomical image, piecewise affine transformation
#   to Talairach space, resampling to 3 mm voxels, 6 mm FWHM Gaussian smoothing. No band-pass filter, no
#   scrubbing and no removal of initial volumes is described, so none is applied. Coordinates are
#   Talairach. If another normalization is used, coordinates are converted and that is a deviation.
#
# [S] Seeds (FC analysis; coordinates printed in Table 2, although the Methods cite Table 1). Spheres of
#   2.5 mm radius ("2,5 mm") at AIlh -38, 15, -2; AIrh 37, 16, 3; PIlh -42, -9, 4; PIrh 39, -9, 9. The seed
#   time course is the average over the ROI's voxels, from the preprocessed data. The sphere is
#   smaller than one 3 mm voxel, and how it was sampled is not said; the average is taken
#   over the 3 mm data interpolated at 1 mm points inside the sphere (a standard choice).
#
# [F] Subject maps (FC analysis; Statistical analysis). One regression model per seed, session and
#   subject, with the z-normalized seed and eight nuisance covariates (mean WM signal, mean CSF signal,
#   from the subject's segmentation, and six motion parameters). No global signal is among them.
#   OPEN, the value taken to the group level, since the paper names both. (F1) the correlation of seed and voxel
#   time courses after the nuisance covariates are regressed out, Fisher r-to-z transformed; (F2)
#   the regression weight of the seed. F1 is the main reading, as the Methods name the transform just
#   before the random-effects analysis.
#   OPEN, how a session's three runs are combined. (K1) one model over the three runs, with a
#   constant per run and z-normalization within run; (K2) one map per run, averaged. K1 is the main reading, as
#   the Methods give each subject one t-map per ROI.
#
# [W] Within-group maps (FC analysis; Results, paragraph 1; Table 2 note). Random-effects one-sample t test
#   over the 13 subjects of a group at one time point, p < 0.05 Bonferroni corrected. The number of voxels
#   corrected for is not given; the voxels of the brain mask at 3 mm are used (a standard choice, and the
#   number is reported).
#
# [B] Between-group maps (Statistical analysis). Per seed, a voxel-wise mixed-model ANOVA with group (drug,
#   placebo) between and time (T0, T1) within subjects. The drug effect is the contrast
#   T1(drug>placebo) > T0(drug>placebo), which is the group by time interaction, a t test on the
#   T1 minus T0 differences of the two groups (24 df with 13 per group). Positive means a larger rise with
#   the drug. The threshold is printed as "q<0.02 corresponding to t>3.93 and p<0.001 at voxel level".
#   OPEN, how it carries over to another run. (B1) FDR at q < 0.02 over the brain's voxels, each
#   map on its own, two-sided; (B2) the fixed cut t > 3.93. B1 is the main reading, as every result and
#   legend states "p<0.02 FDR corrected". No cluster-extent threshold is stated, so none is applied.
#
# [R] Finding a region. The paper gives no rule by which a cluster was named. The rule used here is a
#   choice of this file: a region is found when at least one voxel above the threshold, of the
#   stated sign, lies inside it. Regions come from a Talairach atlas (the paper cites Talairach and
#   Tournoux), by gyrus or nucleus name, with the Brodmann area the tables print where the name alone
#   does not fix the place. The nearest such voxel to the coordinate in the table, and its distance, are
#   reported and do not decide.
#
# HOW READINGS DECIDE. A claim that something is present is tested under every combination of the open
#   readings that bear on it (F1 or F2, K1 or K2, and B1 or B2 for between-group maps) and the notebook
#   shows them all. A claim of absence is judged on the main readings alone (F1, K1, B1), with
#   the others shown as variants. An outcome that differs between readings rests on an assumption.
#
# CONFLICTS IN THE PAPER, for the author.
#   - Voxel counts. Table 2 has single clusters of up to 91610 voxels. At 3 mm that is 2.5 litres, more
#     than a brain, so the tables' counts must be in 1 mm voxels, not the 3 mm of the Methods.
#   - Table 1 prints the y of the right MTG as "-407.", read here as -40.7.
#   - Table 1's first SFG cluster (55.3, -4.1, 23.1) is far too lateral for that gyrus; the other
#     (0.6, -13.9, 55.4) lies on the midline.
#   - The Results and Discussion name the left parahippocampus and the MCC, which Table 1 does not list.
#   - The Results call STG and dlPFC additions at T1, but Table 2 lists STG at T0 for both anterior seeds and
#     a dlPFC cluster at T0 for AIlh (placebo).
#
# NOT CLAIMS. Table 2's coordinates and sizes for each within-group cluster are covered by region, not as
# targets; the author can show them beside the result. Improved fluid reasoning and the
# network results of the original study are cited here, not found here. The mechanisms in the Discussion are
# interpretation.
'''
BON=lambda about=None:[{**({'about':about} if about else {}),'test':'random-effect analysis of Fisher z maps, per group and time point','p':0.05,'p_relation':'<','corrected':'Bonferroni','n':'13 subjects per group'}]
def FDR(rel='<',about=None):
    return [{**({'about':about} if about else {}),'test':'voxel-wise mixed model ANOVA, contrast T1 (drug>placebo) > T0 (drug>placebo)','p':0.02,'p_relation':rel,'corrected':'FDR','n':'13 drug and 13 placebo subjects'}]
MAIN='Seeds, maps and contrast as in [P], [S], [F] and [B], PIrh seed; regions as in [R]. '
READ=' Readings F1 and F2, K1 and K2, B1 and B2 are each run.'
R3='Results, paragraph 4 (the comparison of T1 versus T0)'
C=[]
def c(**k): C.append(k)
c(id='t0-no-group-difference',
 statement='Before treatment (T0) the drug and placebo groups did not differ in the functional connectivity of any of the four insular seeds.',
 source='Results, paragraph 1; Figure 4',
 quote='At T0, no differences were found in the two groups as far as FC of the four insular subregions with a p<0.02 FDR corrected',
 statistics=[{'about':'drug against placebo at T0, each of the four seeds','test':'voxel-wise mixed model ANOVA, contrast T0 (Drug>Placebo)','p':0.02,'p_relation':'>','corrected':'FDR','n':'13 drug and 13 placebo subjects'}],
 criterion='A claim of absence, judged on the paper\'s test, the contrast T0 (drug>placebo) of the mixed-model ANOVA at FDR q < 0.02 (Statistical analysis; Figure 4 legend), per seed, either sign, under the main readings F1, K1 and B1. Reproduced when no voxel passes for any of the four seeds, not reproduced when any does. The error term of this contrast is not given. The two-sample t test on the T0 maps (24 df) decides, as it uses only the time point compared, and the contrast with the error pooled over both time points is shown as a variant. The largest t and the number of voxels passing are reported per seed.')
c(id='t0-anterior-insula-fc',
 statement='At baseline both anterior insula seeds are functionally connected with the ipsilateral inferior frontal gyrus and posterior insula, the anterior middle cingulate, the anterior cingulate, the superior frontal gyrus, and the contralateral anterior and posterior insula.',
 source='Results, paragraph 2; Figure 2; Table 2 (AIlh and AIrh, T0)',
 quote='AIlh and AIrh showed significant FC with the ipsilateral inferior frontal gyrus (IFG), the posterior insular cortex, the anterior middle cingulate cortex (aMCC), the ACC, the superior frontal gyrus (SFG), the contralateral anterior and posterior insula.',
 statistics=BON(),
 criterion='Positive within-group maps at T0 for AIlh and AIrh in each group, as in [P], [S], [F] and [W]; regions as in [R]. The seven regions are those of the quote, with SFG and the cingulate regions counted in either hemisphere, as the text gives no side for them. Table 2 gives the maps for each group, so all four seed and group maps are tested. Reproduced when all seven regions are found in all four maps, partially reproduced when at least half of the 28 region and map pairs are found, not reproduced below that (the partial bound is a choice of this file). Readings F1 and F2, K1 and K2 are each run.')
c(id='t0-posterior-insula-fc',
 statement='At baseline both posterior insula seeds are functionally connected with the putamen on both sides, the dorsal anterior cingulate, the precentral and postcentral gyri, and the contralateral anterior and posterior insula.',
 source='Results, paragraph 2; Figure 2; Table 2 (PIlh and PIrh, T0)',
 quote='For PIlh and PIrh, FC was found with the putamen bilaterally, the dorsal ACC and the precentral and postcentral gyri as well as with the contralateral anterior and posterior insulae.',
 statistics=BON(),
 criterion='Positive within-group maps at T0 for PIlh and PIrh in each group, as in [P], [S], [F] and [W]; regions as in [R]. The seven regions are left putamen, right putamen, dorsal ACC, precentral gyrus, postcentral gyrus (these three in either hemisphere, as the text gives no side), contralateral anterior insula and contralateral posterior insula. Reproduced when all seven are found in all four seed and group maps, partially reproduced when at least half of the 28 pairs are found, not reproduced below that (the partial bound is a choice of this file). Readings F1 and F2, K1 and K2 are each run.')
c(id='anterior-posterior-patterns-differ',
 statement='The anterior and posterior insula have distinct connectivity patterns, the anterior seeds with frontal regions and the posterior seeds with the putamen and sensorimotor gyri.',
 source='Results, paragraphs 1 and 2; Discussion, paragraphs 1 and 5; Figures 2 and 5; Table 2',
 quote='Posterior and anterior insular cortices showed differential functional behavior',
 criterion='The paper compares the thresholded maps by eye and reports no test between seeds, so the measure is a choice of this file built on the regions the Results name for one seed type only (paragraph 2), which are IFG and SFG for the anterior seeds, and putamen, precentral and postcentral gyri for the posterior seeds. On the T0 maps of [W], per hemisphere and group, the share of voxels above the threshold is taken in each of the two region sets (both hemispheres together). Reproduced when, in both hemispheres and both groups, the anterior seed has the larger share in the first set and the posterior seed the larger share in the second. Partially reproduced when at least half of these eight comparisons go that way. The T1 maps (Figure 5) are shown as well. Readings F1 and F2, K1 and K2 are each run.')
c(id='t1-anterior-insula-largely-similar',
 statement='After treatment (T1) the connectivity maps of both anterior insula seeds were, in both groups, largely similar to those at T0.',
 source='Results, paragraph 3; Figure 5; Table 2 (AIlh and AIrh, T1)',
 quote='At T1, both study groups showed FC maps for AIlh and AIrh that were largely similar to the ones found at T0.',
 depends_on=['t0-anterior-insula-fc'],
 criterion='The paper gives no measure of similarity and lists the regions found, saying that the T1 maps show "the above listed T0 regions". So the T1 within-group maps for AIlh and AIrh ([W]) are searched for the regions found at T0 in the same seed and group (of the seven of t0-anterior-insula-fc). Reproduced when every region found at T0 is found at T1 in all four maps, partially reproduced when at least half are. The Dice overlap of the thresholded maps and the spatial correlation of the unthresholded group maps are reported and do not decide, as the paper sets no value for them. Readings F1 and F2, K1 and K2 are each run.')
c(id='t1-anterior-insula-adds-stg-dlpfc',
 statement='At T1 the anterior insula seeds were also connected with the superior temporal gyrus and the dorsolateral prefrontal cortex.',
 source='Results, paragraph 3; Figure 5; Table 2 (AIlh and AIrh, T1)',
 quote='AIlh and AIrh showed significant FC with the above listed T0 regions with the addition of the superior temporal gyrus (STG) and the dorsolateral prefrontal cortex (dlPFC).',
 statistics=BON(),
 criterion='Positive T1 within-group maps for AIlh and AIrh in each group ([W]), regions as in [R], either hemisphere. STG is BA 22, 41 and 42 and dlPFC is BA 9 (the areas Table 2 prints for them). "With the addition of" can be read as (a) both regions are found at T1, or (b) both are found at T1 and not at T0 in the same seed and group. Table 2 speaks against (b), as it lists STG at T0. Reproduced when, under one reading, both regions are found so in all four seed and group maps, partially reproduced when at least half of the eight region and map pairs are. Readings F1 and F2, K1 and K2 are each run.')
c(id='t1-posterior-insula-fc',
 statement='At T1 the posterior insula seeds were connected with the contralateral posterior and middle insula, putamen, parahippocampus, middle cingulate, precentral and postcentral gyri, and superior parietal lobule.',
 source='Results, paragraph 3; Figure 5; Table 2 (PIlh and PIrh, T1)',
 quote='At T1, maps for PIlh and PIrh indicated FC with the contralateral posterior/middle insula, the putamen, the parahyppocampus, the MCC, the precentral/postcentral gyri, and the superior parietal lobule (SPL).',
 statistics=BON(),
 criterion='Positive T1 within-group maps for PIlh and PIrh in each group ([W]), regions as in [R]. The seven regions are contralateral posterior or middle insula, putamen, parahippocampal gyrus, MCC, precentral gyrus, postcentral gyrus and SPL (BA 7, Table 2), in either hemisphere where the text gives no side. Reproduced when all seven are found in all four seed and group maps, partially reproduced when at least half of the 28 pairs are. Table 2 does not list each region in each map, so the reading that a region need be found in one group only is run beside it, and the claim is reproduced if either holds. Readings F1 and F2, K1 and K2 are each run.')
c(id='no-drug-effect-other-seeds',
 statement='Modafinil, compared with placebo, produced no significant change in the connectivity of the left anterior, right anterior or left posterior insula.',
 source=R3,
 quote='AIlh, AIrh and PIlh showed no significant differences.',
 statistics=FDR('>','AIlh, AIrh and PIlh, each'),
 criterion='A claim of absence, judged on the paper\'s test, the contrast of [B] at FDR q < 0.02 for AIlh, AIrh and PIlh, either sign, under the main readings F1, K1 and B1. Reproduced when no voxel passes for any of the three seeds, not reproduced when any does. The largest t and the number of voxels passing are reported per seed, and the other readings are shown as variants.')
c(id='drug-effect-pirh',
 statement='The connectivity of the right posterior insula changed with modafinil compared with placebo, the only one of the four seeds to do so, and the change was an increase.',
 source=R3+'; Figure 3; Table 1',
 quote='The only significant difference was observed for PIrh. The regions showed, bilaterally, a significant FC increase',
 statistics=FDR(),
 depends_on=['no-drug-effect-other-seeds'],
 criterion='Seeds, maps and contrast as in [P], [S], [F] and [B]. Reproduced when the PIrh map has voxels above the threshold, more of them positive than negative, and the claim no-drug-effect-other-seeds is reproduced. Partially reproduced when the PIrh part holds and another seed also has voxels above the threshold. Not reproduced when no PIrh voxel passes or most are negative. Readings F1 and F2, K1 and K2, B1 and B2 are each run for PIrh.')
c(id='pirh-sfg-putamen-acc-bilateral',
 statement='With modafinil the right posterior insula increased its connectivity, on both sides, with the superior frontal gyrus, the putamen and the dorsal anterior cingulate.',
 source=R3+'; Figure 3; Table 1',
 quote='The regions showed, bilaterally, a significant FC increase in the SFG, putamen, and dorsal ACC.',
 statistics=FDR(),
 criterion=MAIN+'The six regions are left and right SFG (BA 6), putamen and dorsal ACC (BA 24), with positive voxels. Table 1 lists SFG on the right only, in two clusters, one of them on the midline (x = 0.6), so the reading in which SFG need be found on one side only is run beside the text\'s. Reproduced when, under one reading, all its regions are found, partially reproduced when at least three of the six are, not reproduced below that (the partial bound is a choice of this file).'+READ)
c(id='pirh-right-mtg',
 statement='With modafinil the right posterior insula increased its connectivity with the middle temporal gyrus in the right hemisphere only.',
 source=R3+'; Figure 3; Table 1',
 quote='A lateralized effect was found in the right hemisphere with significant differences in the middle temporal gyrus',
 statistics=FDR(),
 criterion=MAIN+'Reproduced when positive voxels above the threshold are found in the right MTG and none in the left MTG, partially reproduced when they are found in both, not reproduced when none is found in the right. Table 1 prints BA 22 for this cluster, which also covers the superior temporal gyrus, so right BA 22 near the printed place is accepted as a second reading of the region, with the left side judged on the same region.'+READ)
c(id='pirh-left-insula-temporal-pole',
 statement='With modafinil the right posterior insula increased its connectivity with the left posterior insula and the left temporal pole, up to the parahippocampal region.',
 source=R3+'; Figure 3; Table 1; Discussion, paragraph 2',
 quote='significant between-group differences were observed, at T1>T0, for the left posterior insula and left temporal pole up to the parahippocampal region',
 statistics=FDR(),
 criterion=MAIN+'The three regions are left posterior insula (BA 13), left temporal pole (BA 38) and left parahippocampal gyrus (BA 34 in Table 1), with positive voxels. Reproduced when all three are found, partially reproduced when one or two are, not reproduced when none is.'+READ)
c(id='pirh-mcc-increase',
 statement='After modafinil the right posterior insula showed increased connectivity with the middle cingulate cortex, as well as with the putamen, left parahippocampus and left posterior insula.',
 source='Discussion, paragraph 2; Figure 3',
 quote='After modafinil administration, we found increased FC levels in the putamen, left parahippocampus, left posterior insula and MCC',
 criterion=MAIN+'Only the MCC is judged here, as the other regions have claims of their own. Table 1 has no cluster of that name. Its nearest are the right dorsal PCC (BA 31; 2.7, -20, 37.9) and the right ACC (BA 24; 10.2, -20, 31.5). MCC is taken as the cingulate gyrus between these two labels, the posterior part of BA 24 and the anterior part of BA 31, in either hemisphere, and the author states the atlas labels used. The increase can be read as (a) the contrast of [B], which Figure 3 shows, or (b) the change from T0 to T1 within the modafinil group ("In the modafinil group, after drug"), a paired t test at the same threshold. Reproduced when, under one reading, positive voxels above the threshold are found in it.'+READ)
c(id='pirh-table1-only-regions',
 statement='With modafinil the right posterior insula also increased its connectivity with the right precuneus, the right dorsal posterior cingulate and the left anterior prefrontal cortex.',
 source='Table 1',
 inferred='Read from three rows of Table 1 (Precuneus, dorsal PCC, Anterior prefrontal cortex); no sentence of the paper names these regions as results.',
 statistics=FDR(),
 criterion=MAIN+'The three regions are right precuneus (Table 1 prints BA 29/30), right dorsal PCC (BA 31) and left anterior prefrontal cortex (BA 10), with positive voxels. Reproduced when all three are found, partially reproduced when one or two are, not reproduced when none is.'+READ)
rows=[('SFG R, lateral',55.3,-4.1,23.1,60),('MTG R',46.9,-40.7,15.8,1053),('putamen R',27.8,9,1.1,197),('precuneus R',18.1,-55.9,28.5,159),('ACC R',10.2,-20,31.5,317),('SFG R, medial',0.6,-13.9,55.4,2643),('dorsal PCC R',2.7,-20,37.9,137),('ACC L',-12.7,-2.9,31.7,855),('putamen L',-22.8,1,-4.7,118),('posterior insula/temporal pole L',-45.4,-4,-0.1,2836),('anterior prefrontal cortex L',-33.2,26.9,20.2,68)]
exp=[]
for n,x,y,z,v in rows:
    for a,b in zip('xyz',(x,y,z)): exp.append(dict(quantity=f'{n}, mean {a}',value=b,tolerance=6,unit='mm (Talairach)'))
    exp.append(dict(quantity=f'{n}, cluster size',value=v,tolerance=round(v*.1,1),unit='voxels of 1 mm'))
c(id='pirh-table1-clusters',
 statement='The drug effect on right posterior insula connectivity consists of eleven clusters, seven right and four left, at the places and of the sizes Table 1 lists.',
 source='Table 1',
 inferred='Numbers from Table 1; no sentence states them.',
 depends_on=['drug-effect-pirh'],
 expected=exp,
 criterion='Clusters of positive voxels in the PIrh map of [B], with the mean Talairach coordinates and size of each, as the Table 1 note describes. How voxels were joined into clusters is not given; voxels sharing a face are joined (a standard choice), and joining by edges and corners is shown. The coordinate tolerance is 6 mm on each axis, the smoothing kernel\'s FWHM, as 10% of a coordinate has no meaning near zero. Sizes are compared in 1 mm voxels (see the header), with the size in 3 mm voxels as the second reading. The y of the right MTG is read as -40.7. A cluster matches in place when all three coordinates are within tolerance. Reproduced when all eleven match in place and size, partially reproduced when at least six match in place, not reproduced below that (the partial bound is a choice of this file).'+READ)
D=yaml.safe_dump({'schema_version':2,'paper':'doi:10.1371/journal.pone.0107145','claims':C},sort_keys=False,allow_unicode=True,width=98)
assert 'rather' not in (HEAD+D).lower().replace('  ',' ') and '—' not in HEAD+D
open('claims/cera-2014.yaml','w').write(HEAD+D)
E
python $TMPDIR/gen.py && python tools/claims_check.py claims/cera-2014.yaml paper/10.1371-journal.pone.0107145.txt
awk 'length>108' claims/cera-2014.yaml | head
grep -n ': .*: ' claims/cera-2014.yaml | head; sed -n '95,150p' claims/cera-2014.yaml
python -c "
import yaml;C=yaml.safe_load(open('claims/cera-2014.yaml'))['claims']
print(len(C),*[(k,sum(k in c for c in C)) for k in('quote','inferred','statistics','criterion','expected')])"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sSL -m 60 'https://api.crossref.org/works/10.1371/journal.pone.0107145' | python -I -c "
import json,sys
m=json.load(sys.stdin)['message'];print([a['family'] for a in m['author']],m['volume'],m['issue'],m['page'],m.get('update-to'),m.get('updated-by'))"; ls -la scripts | head -4; git diff --stat
```

Result: the fetched text is not kept.

**Agent**

I wrote `claims/cera-2014.yaml` with 15 claims. The checker reports 0 problems: every quote was found word for word, and the file fits the schema. A second reader has not checked it yet. Nothing was committed.

**Text read**
- **Paper:** the version of record from PubMed Central (PMC4169531), including the Methods, Tables 1 and 2 and the figure legends.
- **Supplements:** both files, the CONSORT checklist and the 2009 study protocol in Italian.
- **Original study:** the paper defers its group, design and acquisition details to its reference 14 (Esposito et al. 2013, `10.1371/journal.pone.0069224`). I read those details online and cite them as "original study".
- **Code:** the paper links none.

**Counts**

| Claims | Quotes | Marked `inferred` (Table 1 only) | With statistics | With criteria | With expected values |
|---|---|---|---|---|---|
| 15 | 13 | 2 | 11 | 15 | 1 (all 11 Table 1 clusters) |

**Details the paper leaves open, and the readings named**
- **Connectivity value taken to group level:** Fisher z of the correlation (main) or the regression weight.
- **Combining a session's three runs:** one model over all runs (main) or an average of per-run maps.
- **Drug-effect threshold:** FDR q < 0.02 (main) or the fixed cut t > 3.93.
- **Error term of the T0 group contrast:** a two-sample t test at T0 decides; the pooled error is a variant.
- **Single claims:**
  - what "with the addition of" means for the T1 regions
  - whether the superior frontal gyrus effect is on both sides
  - whether the T1 posterior insula regions must appear in both groups
  - which atlas area counts as the right middle temporal gyrus
  - which contrast the middle cingulate claim rests on
  - which voxel size the cluster counts use
- **Standard choices:** seed sampling, the brain mask for the Bonferroni count, and how voxels join into clusters.
- **My own choices, labelled as such:** the rule for when a region counts as found, the bounds for "partially reproduced", the measure for anterior against posterior patterns, and the 6 mm coordinate tolerance (the smoothing width).

**Missing or inconsistent in the paper**
- No article PDF was supplied, so I read the figures from their legends only.
- The paper gives no t values or effect sizes per cluster, no rule for naming regions and no measure behind "largely similar".
- Table 1 prints one coordinate as "−407.", which I read as −40.7.
- The cluster sizes only make sense in 1 mm voxels, not the 3 mm the Methods state.
- The text names the left parahippocampus and the middle cingulate, but Table 1 lists neither.
- The text calls the superior temporal gyrus and dorsolateral prefrontal cortex new at T1, but Table 2 already lists them in some T0 maps.

**Exposure to the dataset:** while looking up the title, I also printed the registry's index entry, which showed subject, session and file counts and a few file names. I opened no dataset files, and no criterion uses those counts. The claims file header records the counts I saw, but not the file names.

## End of run

18 turns, 3 minutes, $1.42 at API prices, result: success.
