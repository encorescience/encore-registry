# erb-2018 · claims-check · run 49485575722

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/; cat claims/erb-2018.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/erb-2018.yaml"
}
```

```
1	# Claims for Erb, Armendariz, De Martino, Goebel, Vanduffel & Formisano (2019), "Homology and
2	# Specificity of Natural Sound-Encoding in Human and Monkey Auditory Cortex", Cerebral Cortex 29(9),
3	# 3636-3650 (doi:10.1093/cercor/bhy243), tested on EBRAINS dataset 10.25493/1CC5-0BE.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
5	# protocol as stated in docs/protocol.md (pilot-20).
6	#
7	# Text read: the version of record, from the PDF supplied by a person, as extracted to
8	# paper/10.1093-cercor-bhy243.txt: main text, Materials and Methods, figure legends, and the
9	# supplement (bhy243_supplementary_material.pdf, the figures and legends of Supplementary Figures
10	# S1 to S8). The supplement holds figures and legends only; it adds no methods or statistics.
11	#
12	# Code: the paper links no analysis code. It names the software used: BrainVoyager QX and
13	# BrainVoyager 20 (preprocessing, cortex-based alignment, surface maps), the NSL Tools package
14	# (http://www.isr.umd.edu/Labs/NSL/Software.htm) and "customized Matlab code" (not provided) for the
15	# sound features, and GLMdenoise (Kay et al. 2013) for denoising. No repository was read.
16	#
17	# Data the paper used. Macaque: three adult rhesus monkeys (M1 to M3; 2 females; 6 to 8 years),
18	# awake, passive fixation, contrast-agent (MION) fMRI at 3 T with implanted 8-channel coils, TR 2600
19	# ms, TA 1200 ms, TE 30 ms, 33 slices, 0.75 mm isotropic voxels, sounds in the 1400 ms silent gap.
20	# Runs collected over 4 days (M1 60, M2 80, M3 57; about 10 min each); runs with too much movement
[... 1050 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "Reader" docs/protocol.md | head; python tools/claims_check.py claims/erb-2018.yaml paper/10.1093-cercor-bhy243.txt; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '1,140p' docs/protocol.md
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '140,260p' docs/protocol.md
```

```
when it does; give the size of the effect either way. The rule for
     several readings does not apply: absence is judged on the paper's test
     alone, as written, even when the test mixes in a condition that does
     not belong (show the cleaner test as a variant).
   - If a criterion turns out unable to decide (two candidates tied), break
     the tie as the paper's methods or code imply, record it as a deviation,
     and show the other result.
   - `data`: what the paper's test of the finding uses, from the paper:
     `dataset` (the default: the data the paper describes recording),
     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
     4). Whether the dataset holds those data is the author's to find.
   - `depends_on`: the claims whose result this one uses, such as the cells
     another claim selects.
   - `datasets`: only when the paper is tested on more than one dataset (its
     `papers/datasets/<paper>.yaml` lists several): the folder names of the
     ones the claim rests on. With one dataset, leave it out; every claim
     rests on it. A claim on data in none of them is `data: elsewhere`, or
     rests on a dataset listed as not available.
   - A paper that reuses its datasets (`relation: reuses` in
     `papers/datasets/<paper>.yaml`) is read like any other: its claims are
[... 101 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhy243.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhy243.txt",
 "offset": 983,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "=== page\|Supplement\|Figure S\|Fig. S" paper/10.1093-cercor-bhy243.txt | sed -n '1,200p' | awk -F: '$1>1282'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '1282,1345p;1769,1839p' paper/10.1093-cercor-bhy243.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "
import fitz
d=fitz.open('paper/10.1093-cercor-bhy243.pdf')
for pn in (5,6):
  for b in d[pn].get_text('blocks'):
    t=b[4].replace('\n',' ')
    print(pn+1, round(b[0]),round(b[1]), t[:90])
" | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  which pdftotext pdftoppm; python -c "import pypdf" 2>&1; python -c "import pdfplumber" 2>&1
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhy243.pdf",
 "pages": "6-7"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

I've read the paper and the claims. Checker passed (34 claims, 0 problems). Now applying the corrections I can support from the text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/erb-2018.yaml",
 "old_string": "    O4. The p-value is the fraction of 200 label permutations (the same permutation for all voxels,\n    lambda fixed at its unpermuted value) with accuracy at or above the observed one. The paper gives",
 "new_string": "    O4. The p-value is the fraction of 200 label permutations (the same permutation for all voxels,\n    lambda fixed at its unpermuted value) with accuracy at or above the observed one; the Model\n    Evaluation section does not define p, and this is the definition the Methods give for the\n    decoding permutation test (Estimation of Multivoxel MTFs). The paper gives"
}
```

```
The file claims/erb-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/erb-2018.yaml",
 "old_string": "  source: Results, Preferred Feature Maps, paragraphs 2 and 3; Figure 1B; Figure S3",
 "new_string": "  source: Results, Preferred Feature Maps, paragraph 2; Figure 1B; Figure S3"
}
```

```
The file claims/erb-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/erb-2018.yaml",
 "old_string": "  source: Results, Preferred Feature Maps, paragraph 3; Figure 1B; Figure S3",
 "new_string": "  source: Results, Preferred Feature Maps, paragraph 2; Figure 1B; Figure S3"
}
```

```
The file claims/erb-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/erb-2018.yaml",
 "old_string": "    posterior high-frequency region, in the medial part of the plane. Reproduced when it is present\n    in 2 monkeys; partially reproduced in 1 or 3. Judged on the profiles and shown on the maps.",
 "new_string": "    posterior high-frequency region, in the medial part of the plane. Reproduced when it is present\n    in at least 2 monkeys (the Discussion, paragraph 2, calls it \"consistently observed\"); partially\n    reproduced in 1. Judged on the profiles and shown on the maps."
}
```

```
The file claims/erb-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/erb-2018.yaml",
 "old_string": "  source: Results, Preferred Feature Maps, paragraph 4; Supplementary Figure S4",
 "new_string": "  source: Results, Preferred Feature Maps, paragraph 3; Supplementary Figure S4"
}
```

```
The file claims/erb-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/erb-2018.yaml",
 "old_string": "    the claim needs T2-weighted images in the dataset. Reproduced when the supra-threshold voxels fall\n    mainly (more than half) within the A1 ROI (O5) in the posterior lateral sulcus.",
 "new_string": "    the claim needs T2-weighted images in the dataset. The paper judges the overlay by eye (Fig. S4B);\n    measure fixed here, a standard choice: per monkey, the share of supra-threshold voxels inside the\n    A1 ROI (O5). Reproduced when more than half fall within A1 in the posterior lateral sulcus in at\n    least 2 monkeys; the share in each monkey is shown."
}
```

```
The file claims/erb-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/erb-2018.yaml",
 "old_string": "    modulations lie in anterior-lateral regions; individual maps vary more than the group map.",
 "new_string": "    modulations lie in anterior-lateral regions, in the group map; the topography varies across\n    monkeys."
}
```

```
The file claims/erb-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/erb-2018.yaml",
 "old_string": "    Spearman's rho over the 12 rates between the group profiles (below 2 kHz, Fig. 3 red profiles),\n    group as mean or median over hemispheres (O7). Reproduced when, under one reading, all three",
 "new_string": "    Spearman's rho over the 12 rates between the group profiles (below 2 kHz, Fig. 3 red profiles),\n    group as the mean over hemispheres (Fig. 3 legend and Methods, Post Hoc Statistical Analysis;\n    the median of O7 concerns the whole-cortex Fig. S6 only). Reproduced when, under one reading, all three"
}
```

```
The file claims/erb-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/erb-2018.yaml",
 "old_string": "    F = 4.41, P = 0.038; R/RT-PP F = 20.46, P < 0.001), so tuning to the 3 to 5 Hz speech timescale is\n    characteristic of humans and not of monkeys.",
 "new_string": "    F = 4.41, P = 0.038; R/RT-PP F = 20.46, P < 0.001); the paper takes this to suggest that tuning\n    to the 3 to 5 Hz speech timescale is characteristic of humans and not of monkeys."
}
```

```
The file claims/erb-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/erb-2018.yaml",
 "old_string": "    Preferred Feature Maps, paragraph 4, for tonotopy; Discussion, paragraph 3, for the posterior-to-\n    anterior high-to-low rate gradient); partially reproduced when one of the three is not.",
 "new_string": "    Preferred Feature Maps, paragraph 4, for tonotopy; Discussion, paragraph 3, for the posterior-to-\n    anterior high-to-low rate gradient; the Abstract and the Fig. 2D,E legend for both modulations);\n    partially reproduced when one of the three is not."
}
```

```
The file claims/erb-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/erb-2018.yaml",
 "old_string": "    and R/RT-PP. Reproduced when no pair shows a significant interaction; not reproduced when any\n    does. F and p for each pair are reported, and the whole-cortex ANOVA as a variant.",
 "new_string": "    and R/RT-PP. Which frequencies enter is not said: readings (a) all frequencies, (b) below 2 kHz,\n    (c) above 2 kHz (Fig. S8A splits the profiles at 2 kHz), as in figs8a-spectral-a1-only.\n    Reproduced when no pair shows a significant interaction; not reproduced when any does. F and p\n    for each pair and reading are reported, and the whole-cortex ANOVA as a variant."
}
```

```
The file claims/erb-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='claims/erb-2018.yaml'
s=open(p).read()
a=s.index('- id: human-speech-removed-control')
b=s.index('- id: fig3-high-frequency-highpass-macaque')
s=s[:a]+s[b:]
s=s.rstrip('\n')+'\n'+'''- id: macaque-modulations-decodable
  statement: >-
    The spectrotemporal modulations of natural sounds can be decoded from macaque auditory cortex
    fMRI response patterns.
  source: Discussion, paragraph 1; Methods, Estimation of Multivoxel MTFs; Supplementary Figure S6A
  quote: >-
    We further demonstrate that we can decode the spectrotemporal modulations of natural sounds
    from macaque fMRI response patterns
  data: with_inputs
  criterion: >-
    Whole-cortex decoding per monkey as the Methods give it (Estimation of Multivoxel MTFs), under O1
    to O4 and O7: for each of the 5040 features, a null from 500 permutations of the stimulus labels
    of the reconstructed features, chance as the mean of the null, p as the fraction of permutations
    with r equal to or more extreme than the observed one. The paper reports no count of decodable
    features; it shows, per bin of the marginal profiles, the number of monkeys with p < 0.05 (Fig.
    S6A shading). Measure fixed here, a standard choice: per monkey, the fraction of the 5040 features
    with p < 0.05 and r above chance, against the 5% expected under the null (one-sided binomial
    test). Reproduced when it exceeds 5% with p < 0.05 in all three monkeys; partially reproduced in
    two. The number of monkeys significant per marginal bin is shown as in Fig. S6A.
'''
open(p,'w').write(s)
EOF
grep -n "human-speech" claims/erb-2018.yaml; tail -5 claims/erb-2018.yaml
```

```
features; it shows, per bin of the marginal profiles, the number of monkeys with p < 0.05 (Fig.
    S6A shading). Measure fixed here, a standard choice: per monkey, the fraction of the 5040 features
    with p < 0.05 and r above chance, against the 5% expected under the null (one-sided binomial
    test). Reproduced when it exceeds 5% with p < 0.05 in all three monkeys; partially reproduced in
    two. The number of monkeys significant per marginal bin is shown as in Fig. S6A.
```

**Agent**

Now the checks entry.

**Agent calls Bash**

```bash
cd  grep -n "^checks\|kind:" claims/*.yaml | head; grep -n -A12 "^checks" $(ls claims/*.yaml | head -3) | head -40
```

```
claims/adams-2017.yaml:423:checks:
claims/adams-2017.yaml:425:  kind: agent
claims/aimon-2019.yaml:578:checks:
claims/aimon-2019.yaml:580:  kind: agent
claims/aksenov-2026.yaml:578:checks:
claims/aksenov-2026.yaml:580:  kind: agent
claims/alasfour-2024.yaml:698:  kind: link
claims/alasfour-2024.yaml:714:checks:
claims/alasfour-2024.yaml:716:  kind: agent
claims/allen-2026.yaml:339:  kind: finding
claims/adams-2017.yaml:423:checks:
claims/adams-2017.yaml-424-- date: 2026-12-03
claims/adams-2017.yaml-425-  kind: agent
claims/adams-2017.yaml-426-  model: claude-opus-5-5
claims/adams-2017.yaml-427-  ready: true
claims/adams-2017.yaml-428-  changes:
claims/adams-2017.yaml-429-  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
claims/adams-2017.yaml-430-  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
claims/adams-2017.yaml-431-  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
claims/adams-2017.yaml-432-  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/erb-2018.yaml <<'EOF'
checks:
- date: 2026-12-15
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1b-mirror-symmetric-tonotopy, source. The mirror-symmetric pattern is in paragraph 2 of Preferred Feature Maps; paragraph 3 is on area borders and myelin. Source now paragraph 2.
  - fig1b-posterior-low-frequency-area, source. The sentence is the end of paragraph 2 (paragraph 3 begins "Note that putative area borders"). Source now paragraph 2.
  - fig1b-posterior-low-frequency-area, criterion. Finding the area in all 3 monkeys was scored as partial, though the Discussion (Homologies, paragraph 1) says it "was consistently observed". Now reproduced in at least 2 monkeys, partial in 1.
  - figs4-myelin-a1, source. The myelin sentence is in paragraph 3 of Preferred Feature Maps (paragraph 4 is the human tonotopy). Source now paragraph 3.
  - figs4-myelin-a1, criterion. The more-than-half rule was not in the paper and not named as a choice; the paper judges the Fig. S4B overlay by eye. Now named as a measure fixed here, per monkey, with at least 2 monkeys required and each share shown.
  - fig1a-modulation-model-above-chance, criterion. The p-value definition was stated as the paper's; the Model Evaluation section gives none. Now cited as the definition the Methods give for decoding.
  - fig2b-temporal-modulation-topography, statement. "Individual maps vary more than the group map" is not in the paper, which says the topography "was more variable and complex across monkeys" and that the group data confirm the preferences. Reworded to the paper's sense.
  - fig3-macaque-human-temporal-profiles-anticorrelated, criterion. It allowed the group profile as a median (O7), but Fig. 3 legend and the Methods (Post Hoc Statistical Analysis) give ROI group profiles as the mean; the median of Fig. S6 applies to the whole cortex only. Now the mean.
  - fig3-species-rate-interaction-rois, statement. It said the result means 3 to 5 Hz tuning is characteristic of humans; the paper says the results "suggest" it. Reworded as the paper's interpretation.
  - maps-homologous-to-human, criterion. The human direction of the spectral modulation gradient had no cited source; added the Abstract and the Fig. 2D,E legend.
  - spectral-no-species-interaction, criterion. Which frequencies enter the test is not said, and Fig. S8A splits the spectral profiles at 2 kHz; named readings all, below 2 kHz and above 2 kHz, as in figs8a-spectral-a1-only.
  - human-speech-removed-control, removed. The paper cites this control and its r values from Santoro et al. 2017 (Results, paragraph 3 of the temporal section, and Discussion, Specificity, paragraph 3); it is not a finding of this paper.
  - macaque-modulations-decodable, added. The Discussion (paragraph 1) names decodability of spectrotemporal modulations from macaque fMRI as a main finding and no claim covered it. The paper reports no count, so the measure is fixed here and named as a choice; the permutation test is from the Methods.
  - Open. spectral-no-species-interaction is a claim of absence whose test the paper does not name; the ANOVA of O11 is a reading, and the outcome rests on it.
  - Open. O10 (pairing of the signed-rank tests by hemisphere and bin) and O11 (ANOVA df equal to N - 1) are inferred from the reported statistics, not stated in the paper; z and F tolerances depend on them.
  - Open. Topography claims (fig1b-mirror-symmetric-tonotopy, fig1b-posterior-low-frequency-area, fig2b, fig2c, figs4-myelin-a1, fig3-caudal-faster-modulations, macaque-modulations-decodable) are judged by eye or without a count in the paper; their measures are fixed in this file, not by the paper.
  - Open. The paper does not describe the T2-weighted acquisition behind Fig. S4; figs4-myelin-a1 is testable only if such images are in the dataset.
EOF
python tools/claims_check.py claims/erb-2018.yaml paper/10.1093-cercor-bhy243.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -i 's/in at least 2 monkeys (the Discussion, paragraph 2, calls it/in at least 2 monkeys (Discussion, Homologies, paragraph 1, calls it/' claims/erb-2018.yaml; grep -n "—\|rather" claims/erb-2018.yaml; sed -n '/^checks:/,$p' claims/erb-2018.yaml | grep -n ": " | grep -v "^[0-9]*:- date\|kind:\|model:\|ready:"; python tools/claims_check.py claims/erb-2018.yaml paper/10.1093-cercor-bhy243.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/erb-2018.yaml: 34 claims, 34 quotes, 46 statistical values, 0 problems`. I ran it before and after my edits and got the same line both times; one claim was removed and one added.

**Changes, by claim**
- **fig1b-mirror-symmetric-tonotopy:** the source now points to paragraph 2 of Preferred Feature Maps. Paragraph 3 is about area borders and myelin.
- **fig1b-posterior-low-frequency-area:** the source now points to paragraph 2, where the sentence is. The criterion used to score the area as only partly reproduced if it showed up in all 3 monkeys. The Discussion says it "was consistently observed", so it now counts as reproduced in at least 2 monkeys.
- **figs4-myelin-a1:** the source now points to paragraph 3. The "more than half inside A1" rule is not from the paper, so it is now labelled as a measure fixed in this file. It is applied per monkey, and at least 2 monkeys must meet it.
- **fig1a-modulation-model-above-chance:** the criterion presented its p-value definition as the paper's, but the paper only defines p for the decoding test. It now says the definition is borrowed from that test.
- **fig2b-temporal-modulation-topography:** the statement said "individual maps vary more than the group map", which the paper does not say. It now follows the paper: the topography varies across monkeys.
- **fig3-macaque-human-temporal-profiles-anticorrelated:** the criterion let the group profile be a median. The Fig. 3 legend and the Methods say mean, and the median applies only to the whole-cortex Fig. S6. It now uses the mean.
- **fig3-species-rate-interaction-rois:** the statement said the result shows that 3 to 5 Hz tuning is characteristic of humans. The paper only says it "suggests" this, and the statement now says that.
- **maps-homologous-to-human:** the human direction of the spectral modulation gradient had no source. I added the Abstract and the Fig. 2D,E legend.
- **spectral-no-species-interaction:** the paper does not say which frequencies enter this test, and Fig. S8A splits the profiles at 2 kHz. The criterion now names three readings: all frequencies, below 2 kHz, and above 2 kHz.
- **human-speech-removed-control:** removed. The paper takes this control and its r values from Santoro et al. 2017, so it is not this paper's finding.
- **macaque-modulations-decodable:** added. The Discussion names decoding of the sound modulations from macaque fMRI as a main finding, and no claim covered it. The permutation test comes from the Methods. The paper gives no count of decodable features, so the measure is fixed in this file and labelled as such.

**Still open (recorded under `checks`)**
- **spectral-no-species-interaction:** this claims an absence, and the paper does not name its test. The 2-way ANOVA used here is a reading, so the outcome depends on it.
- **O10 and O11:** how the signed-rank tests pair their values, and the ANOVA degrees of freedom, are worked back from the reported statistics. The paper does not state them, and the z and F tolerances depend on them.
- **Topography claims and the new decodability claim:** the paper judges these by eye or gives no count, so their measures are set by this file, not by the paper.
- **figs4-myelin-a1:** the paper does not describe how the T2-weighted images were acquired. The claim can only be tested if those images are in the dataset.

**Ready:** yes. The file is fit for an attempt, and the last check says `ready: true`. Nothing was committed.

## End of run

28 turns, 3 minutes, $1.49 at API prices, result: success.
