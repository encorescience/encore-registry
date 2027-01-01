# eichert-2020 · claims-check · run 52910864558

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/eichert-2020.yaml $f; done; grep -n -i "reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/eichert-2020.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Eichert, Papp, Mars & Watkins (2020), "Mapping Human Laryngeal Motor Cortex during
2	# Vocalization", Cerebral Cortex, doi:10.1093/cercor/bhaa182, on OpenNeuro ds002634.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the full text as served by PubMed Central (PMC7610685, JATS flattened to text: main text,
7	# Methods, legends) and the supplement (EMS122731-supplement-Supplementary_Data.docx: Figures S1 to
8	# S3, Table S1, ROI definitions). The images of main Figures 1 to 5 were not supplied; what is said of
9	# them comes from the text and legends. The supplement is not in the text the quote checker reads, so
10	# findings stated only there carry an "inferred" note.
11	#
12	# Code read: git.fmrib.ox.ac.uk/neichert/project_larynx at 844974f (single commit, 2020-07-07):
13	# breathing traces, audio scoring, count maps (func_task_surf.sh), individual peaks (func_ROIs.sh),
14	# reliability, MPM surface mapping, Figure 5 values (func_plot_MPM_values.py), statistics
15	# (mpm_stats.r). It holds no FEAT design files, no ROI masks, no script that reads values out at the
16	# peaks, and no discriminant analysis. func_ROIs.sh as published lacks a closing "fi" and does not run.
17	# Seen of the dataset: its title and the registry's archive record, which names two tasks (ArtVoc and
18	# Factorial). No data and no file list. The hand localizer (Judgement in the code) is not named there;
19	# whether its data are held is for the author to find.
20	#
[... 691 more lines not kept]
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

**Agent calls Bash**

```bash
sed -n 1,130p paper/10.1093-cercor-bhaa182.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 131,215p paper/10.1093-cercor-bhaa182.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import zipfile,re
z=zipfile.ZipFile('paper/10.1093-cercor-bhaa182.supp-EMS122731-supplement-Supplementary_Data.docx')
print(z.namelist())
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:tr>','\n',x)
x=re.sub(r'</w:p>','\n',x);print(re.sub(r'<[^>]+>','',x))
E
ls; git log --oneline | head -3; ls claims | head; grep -ln "^checks" claims/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 45,90p paper/10.1093-cercor-bhaa182.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 91,130p paper/10.1093-cercor-bhaa182.txt; echo =======; sed -n 215,225p paper/10.1093-cercor-bhaa182.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec8702b0-c98c-4d10-9ef9-e435e07b10c7/tool-results/b1ylxm5ao.txt); sed -n '28,$p' "$F" | cut -c1-3500 | head -c 24000; mkdir -p $TMPDIR/s; python -c "
import zipfile,os
z=zipfile.ZipFile('paper/10.1093-cercor-bhaa182.supp-EMS122731-supplement-Supplementary_Data.docx')
for i in range(1,5): open(os.environ['TMPDIR']+f'/s/image{i}.png','wb').write(z.read(f'word/media/image{i}.png'))"; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^Fig\|^## \|^Table" paper/10.1093-cercor-bhaa182.txt; grep -n -i "figure [1-5]\b.*\." paper/10.1093-cercor-bhaa182.txt | tail -12 | cut -c1-2500; cd $TMPDIR && git clone -q https://git.fmrib.ox.ac.uk/neichert/project_larynx.git code; ls -R code | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; git log -1 --format='%h %ad'; cat func_ROIs.sh func_task_surf.sh mpm_stats.r func_dist_reliability.py
```

```
844974f Tue Jul 7 10:22:30 2020 +0100
'''extract individual fMRI peaks (Figure 4A).
Call for example as: bash func_ROIs.sh 01 Factorial 7 L dorsal'''

rootdir='/myDir/project_larynx'
subj_list='01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20'
GD=$rootdir/derivatives/group

subj=$1
OD=$rootdir/derivatives/sub-${subj}
# task: Factorial (syllable production task, task 1) 
# or ArtVoc (basic localizer task, task 2) 
task=$2
# cp: FEAT task contrast
cp=$3
# hemi: hemisphere
hemi=$4
# which ROI
ROI=$5
# size of sphere to exclude from tongue contrast
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat func_plot_MPM_values.py beh_breathing.py beh_audio.py README.md; cat MPM_process_maps.sh | head -120
```

```
'''derive the plots for cortical microstructure (Figure 5)'''

import numpy as np
import os
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.spatial.distance import cityblock

# ----------
# overhead
# ----------
rootdir = '/myDir/project_larynx'

colour_list = np.array([[0.,   0.6,  1.  ],
                         [0.,   0.7,  0.  ],
                         [0.,   0.63, 0.68],
                         [0.,   0.67, 0.34],
                         [0.68, 0.4,  1.  ],
                         [0.68, 0.5,  0.  ],
[... 635 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '35,44p;243,282p' paper/10.1093-cercor-bhaa182.txt; python - <<'E'
import zipfile,re
z=zipfile.ZipFile('paper/10.1093-cercor-bhaa182.supp-EMS122731-supplement-Supplementary_Data.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'<w:instrText.*?</w:instrText>','',x,flags=re.S)
x=re.sub(r'</w:p>','\n',x);t=re.sub(r'<[^>]+>','',x)
i=t.find('The ventral larynx representation lay');print(t[i:i+2500])
i=t.find('It has been suggested that the vert');print(t[i:i+1200])
E
tail -40 claims/abramson-2023.yaml; tail -25 claims/aerts-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
ls schemas; grep -n "inferred\|statistic\b\|required\|additionalProp\|anyOf\|oneOf" schemas/claims*.json | head -40; grep -n "inferred" tools/claims_check.py | head; grep -n -i "—\|rather" claims/eichert-2020.yaml; cat $TMPDIR/code/timing_file_to_BIDS_events.py | head -90; grep -l "" /dev/null; grep -n "^  inferred" -B3 claims/a*.yaml | grep "quote" | head -4
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
6:  "additionalProperties": false,
7:  "required": [
19:      "additionalProperties": false,
20:      "required": [
65:        "additionalProperties": false,
66:        "required": [
98:          "inferred": {
105:            "oneOf": [
123:              "$ref": "#/$defs/statistic"
164:              "required": [
166:                "inferred"
177:              "required": [
183:                "required": [
184:                  "inferred"
196:              "required": [
[... 101 more lines not kept]
```

**Agent**

The statements and numbers checked so far match the paper. I've found a few criteria that are looser, narrower or less explicit than the text. I'm checking the schema rules before editing.

**Agent calls Bash**

```bash
sed -n 60,345p schemas/claims.schema.json
```

```
"claims": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "id",
          "statement",
          "source"
        ],
        "properties": {
          "id": {
            "description": "Stable within the file, e.g. fig2b.",
            "type": "string",
            "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
          },
          "statement": {
            "description": "The finding in one or two sentences, in words. Not a copy of the figure.",
            "type": "string",
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
p='claims/eichert-2020.yaml'
t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
# header
r("""S3, Table S1, ROI definitions). The images of main Figures 1 to 5 were not supplied; what is said of
# them comes from the text and legends. The supplement is not in the text the quote checker reads, so
# findings stated only there carry an "inferred" note.
""","""S3, Table S1, ROI definitions). The images of main Figures 1 to 5 were not supplied; what is said of
# them comes from the text and legends. The supplement is not in the text the quote checker reads, so
# findings stated only there carry an "inferred" note, or, where the main text states part of the
# finding, a quote of that part with the supplement named under source.
""")
r("""# peaks, and no discriminant analysis. func_ROIs.sh as published lacks a closing "fi" and does not run.
""","""# peaks, and no discriminant analysis. func_ROIs.sh as published lacks a closing "fi" and does not run.
# Subject numbers differ between scripts: func_task_surf.sh lists 01 to 21 without 10, the others 01 to
# 20, so "subject 19" of the Figure 5 code need not be sub-19 of the dataset.
""")
r("""# - Hand localizer: a phonological and semantic judgement task of 9 min with right-hand button presses.
""","""# - Hand localizer: a phonological and semantic judgement task of 9 min with right-hand button presses.
#   The code (timing_file_to_BIDS_events.py) names three conditions: phonological, semantic and visual.
""")
r("""subject's tongue maximum masked out (O5). The maximum is mapped to the native surface, smoothed at
#    1 mm and binarized to a small patch.
""","""subject's tongue maximum masked out (O5). The maximum is mapped to the native surface, smoothed at
#    1 mm FWHM and binarized to a small patch. The code passes 1 to wb_command -metric-smoothing, which
#    reads it as a sigma in mm (2.4 mm FWHM); that is a variant.
""")
r("""#    thickness; all smoothed at 4 mm FWHM on the surface.
""","""#    thickness; all smoothed at 4 mm FWHM on the surface. The MPM maps are registered to the T1w image
#    with a rigid-body transform (Methods); the code uses 12 degrees of freedom, a variant.
""")
r("""# premotor cortex (BA 6), which the paper gives as speculation.
""","""# premotor cortex (BA 6), which the paper gives as speculation. Remarks without a measure of their own
# are also left out: the vocalization and vowel activations overlap, tongue activity remains in the vowel
# contrast, and the vowel areas are smaller than those of the articulators (Results, Basic Localizer Task;
# Discussion).
""")
# fig1c
r("""also low-pass filters at 50 Hz). Reproduced""","""also low-pass filters at 50 Hz and drops one vowel block of subject 15 in the syllable task, for
    jumps in the trace). Reproduced""")
r("""vowel production is the most gradual condition of the basic localizer and each syllable condition
    is more gradual than each of the other basic localizer conditions; partially reproduced when one of
    the two differences holds. Similarity""","""vowel production is the most gradual condition of the basic localizer and each syllable condition
    is more gradual than the mean of the four basic localizer conditions; partially reproduced when one
    of the two differences holds. The paper compares the syllable conditions with "the basic localizer
    task" as a whole; the comparison with each of its conditions is reported. Similarity""")
r("""paper uses); partially reproduced when in one only. The text does not name the side.
""","""paper uses); partially reproduced when in one only. The text does not name the side; the count map
    of this contrast in Supplementary Figure S1A shows it in both hemispheres.
""")
r("""the overlap and area differences hold but the clusters are not separate or not both present. The
    strip is that of O2 (a).
""","""the overlap and area differences hold but the clusters are not separate or not both present. The
    strip is that of O2 (a). The paper names no statistic for the areas or the overlap; the median and
    the maximum are standard choices.
""")
r("""both hemispheres; the Dice coefficient is reported.
""","""both hemispheres; partially reproduced when only (a) does. The Dice coefficient is reported.
""")
r("""central sulcus and precentral gyrus), in the ventral strip (below z = 30) and in superior temporal
    cortex. Partially""","""central sulcus and precentral gyrus), in the ventral strip anterior to the central sulcus (below z =
    30, in the Destrieux precentral or subcentral gyrus) and in superior temporal cortex. Partially""")
r("""(M3). The text does not say in which hemisphere. Readings are (a) in both and (b) in at least one.
""","""(M3). The text does not say in which hemisphere. Readings are (a) in both and (b) in at least one.
    Reproduced when either holds, and which one is stated; not reproduced when the peaks are in different
    clusters in both hemispheres.
""")
r("""For the right dorsal peak the paper gives two places, (50, -6, 40) in Table S1 and the sulcal (43,
    -13, 38) in the Discussion; a match to either counts, and which one is stated.
""","""The Discussion gives (43, -13, 38) for the sulcal part of the right dorsal activity; that place is
    tested in figs1-vowel-gyral-is-breathing and does not count as a match here.
""")
r("""reading, both contrasts activate the right dorsal precentral gyrus and the breathing maximum there is
    within""","""reading, both contrasts activate the right dorsal precentral gyrus (z 30 to 50, as in O2) and the
    breathing maximum there is within""")
r("""maxima within tolerance (O3) and higher in y and z than those of lip (-4, -1, 53) and tongue (-5, -1,
    53). Partially""","""maxima within tolerance (O3) and higher in y and z than the attempt's own lip and tongue maxima
    (printed at (-4, -1, 53) and (-5, -1, 53)). Partially""")
r("""Reproduced when p is 0.05 or more; not reproduced when below. The estimated difference is given either way.
""","""Reproduced when p is 0.05 or more (threshold as in fig5a-dorsal-larynx-like-articulators); not
    reproduced when below. The estimated difference is given either way.
""")
r("""(Tukey-adjusted p < 0.05); partially reproduced when all but the rise in F hold.
""","""(Tukey-adjusted p < 0.05, as the paper prints no post hoc p-value here; threshold as in
    fig5a-dorsal-larynx-like-articulators); partially reproduced when all but the rise in F hold.
""")
r("""exclusion of sensory maxima (Methods, last paragraph; M9). The analysis is not in the code, and the paper
    does not say""","""exclusion of sensory maxima (Methods, last paragraph; M9). The paper does not say that the hemispheres
    were pooled; it prints one equation, so one model is fitted to both. The analysis is not in the code, and
    the paper does not say""")
t=t.rstrip('\n')+'''
checks:
- date: 2026-12-31
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - tables1-vowel-peaks, criterion. It let a right dorsal peak at (43, -13, 38) count as a match to the Table S1 maximum of (50, -6, 40). The Discussion gives that place for the sulcal part of the activity, not as the group maximum, and figs1-vowel-gyral-is-breathing already tests it. Only the Table S1 value counts now.
  - fig3a-vowel-regions, criterion. The paper puts the ventral region anterior to the central sulcus; the criterion asked only for voxels below z = 30. The precentral or subcentral gyrus is now required.
  - fig1c-breathing-shape, criterion. The syllable conditions were compared with each basic localizer condition except the vowel, an exclusion the paper does not make. They are now compared with the mean of the four conditions, as the text speaks of the task as a whole.
  - fig3a-vowel-connected, criterion. It named two readings and no rule for the outcome. The text names no hemisphere, so either reading reproduces it.
  - fig3a-tongue-overlaps-articulation, criterion. Added when it is partially reproduced (shared voxels, but maxima outside the other region), which was not said.
  - lda-larynx-accuracy, criterion. It pooled the hemispheres as if the Methods said so. They do not; the single printed equation is now given as the reason.
  - figs2-sma-larynx, criterion. Said that the order is judged against the attempt's own lip and tongue maxima; it could be read as the printed coordinates.
  - fig2b-vocalization-count-map, criterion. The median area and the maximum count are now marked as standard choices, since the paper names no statistic.
  - fig2a-vocalization-auditory, criterion. Cited Supplementary Figure S1A, which shows the activity in both hemispheres, as the basis for requiring both.
  - fig1c-four-breathing-cycles, criterion. Added the block of subject 15 that beh_breathing.py drops.
  - figs1-breathing-dorsal-gyral, criterion. Defined dorsal as z 30 to 50, as in O2.
  - fig5b-thickness-no-hemisphere-effect and clean-ventral-larynx-lower-myelin, criteria. Said where the 0.05 threshold comes from; the paper prints none for these tests.
  - Header. Added code variants the file did not name (M5, smoothing of 1 as a sigma; M6, registration with 12 degrees of freedom), the subject numbers that differ between scripts, the three conditions of the hand task, and the remarks left without a claim. Corrected the sentence on "inferred" notes, as the two Figure S2 claims carry a quote.
  - Not settled, figs1-vowel-gyral-is-breathing. The Results and Table S1 report gyral activity for vowel against breathing only, and the Discussion says only the sulcal part remains. Only the authors can settle it.
  - Not settled, M7. The Methods describe z-scores per map and ROI, which would remove the ROI effect the paper reports. The code's z-scores per map are followed.
  - Not settled, M8. The denominator df of 600, 480 and 120 are not explained by the paper or the code.
  - Not settled, lda-larynx-accuracy. The paper does not say whether 0.94 was measured on the fitted data or by cross-validation. The readings stand.
  - Not settled, O1, O2 and O4. The haemodynamic model, the bounds of the somatomotor strip and the hand-drawn ventral ROIs are not in the paper or its code. The ventral ROI bears on every claim that uses individual ventral larynx maxima.
  - Not settled, clean-right-hemisphere-higher. The paper calls the hemisphere effect stronger after exclusion, while its F falls from 43.54 to 20.81. The criterion does not require a rise.
  - Open. The images of main Figures 1 to 5 were not supplied, so those claims were checked against the text and legends only. Supplementary Figures S1 and S2 were seen and agree with the values recorded.
'''
open(p,'w').write(t)
E
python $TMPDIR/edit.py && python tools/claims_check.py claims/eichert-2020.yaml paper/10.1093-cercor-bhaa182.txt; grep -n "—\|[Rr]ather" claims/eichert-2020.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/eichert-2020.yaml'));print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes'] if not isinstance(c,str)])"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/eichert-2020.yaml: 41 claims, 37 quotes, 9 statistical values, 0 problems` (same result before and after my edits)

**Ready:** yes. The check entry is at the end of the file with `ready: true`.

I compared every statement, coordinate, count and statistic with the paper, the supplement (including the images of Figures S1 and S2) and the authors' code at 844974f. All recorded values are the paper's. No statement, expected value, statistic or id needed changing, only criteria and header notes.

**Changes that can affect an outcome**
- **`tables1-vowel-peaks`**: a right dorsal peak at (43, -13, 38) no longer counts as a match. The Discussion gives it for the sulcal part, not as the group maximum, and another claim already tests it.
- **`fig3a-vowel-regions`**: the ventral region must now be anterior to the central sulcus, as the paper says.
- **`fig1c-breathing-shape`**: syllable conditions are now compared with the mean of all four localizer conditions. The old criterion left out the vowel condition, which the paper does not do.
- **`fig3a-vowel-connected`**: added the missing outcome rule. Either reading of the hemisphere reproduces it.
- **`fig3a-tongue-overlaps-articulation`**: added the missing rule for partial reproduction.
- **`figs2-sma-larynx`**: the order is judged against the attempt's own lip and tongue maxima.

**Clarifications of basis or source**
- **`lda-larynx-accuracy`**: pooling the hemispheres is now marked as inferred from the single printed equation.
- **`fig2b-vocalization-count-map`**: its measures are marked as standard choices.
- **`fig2a-vocalization-auditory`**: now cites Figure S1A for requiring both hemispheres.
- **`fig1c-four-breathing-cycles`**: names the block of subject 15 that the code drops.
- **`figs1-breathing-dorsal-gyral`**: "dorsal" is defined as z 30 to 50.
- **`fig5b-thickness-no-hemisphere-effect`, `clean-ventral-larynx-lower-myelin`**: the source of the 0.05 threshold is stated.
- **Header**: added code variants, subject numbering that differs between scripts, the hand task's three conditions, and the remarks left without a claim. Corrected the sentence on `inferred` notes.

**Still open**
- The paper contradicts itself on gyral activity for vowel production against breathing only.
- It calls the hemisphere effect stronger after exclusion, though its F falls from 43.54 to 20.81.
- The z-scoring described in the Methods would remove the reported ROI effect, so the code's version is followed.
- The paper does not explain its denominator df, or say which data the 0.94 accuracy was measured on.
- The haemodynamic model, the bounds of the somatomotor strip and the hand-drawn ventral ROIs are not given. The ventral ROIs affect every claim that uses individual ventral larynx maxima.
- The images of main Figures 1 to 5 were not supplied, so those claims were checked against the text and legends only.

## End of run

20 turns, 2 minutes, $1.52 at API prices, result: success.
