# reddy-2024 · claims-check · run 53231694506

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; wc paper/*.txt claims/reddy-2024.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/reddy-2024.yaml $f; done; grep -n -i "reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/reddy-2024.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Reddy, Clements, Brooks & Bright (2024), Cerebral Cortex, "Simultaneous cortical,
2	# subcortical, and brainstem mapping of sensory activation", doi:10.1093/cercor/bhae273, with data
3	# in OPENNEURO:ds005009.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-21.
6	#
7	# Text read: the article as served by PubMed Central (PMC11212354, JATS XML flattened to text), in
8	# paper/10.1093-cercor-bhae273.txt (main text, Methods, figure legends), and the supplement as a PDF
9	# (Supplementary Table 1, Figures 1 to 5, the tSNR methods), read in full. The main figures were not
10	# supplied. Figures 2 and 3 were read as images from the same PMC deposit, through Europe PMC.
11	# Figure 4 was seen only as a thumbnail, so the claims on it rest on its legend and the Results.
12	#
13	# Code read.
14	# - BrightLab-ANVIL/Reddy_SensoryWholeBrain at b4f5aac35459b076f20a72baab2b8d0aebf1c84a (2024-04-15):
15	#   the subject-level model (x.GLM_REML_ICA.sh), 3dMEMA (x.GLM_Group_WholeBrain.sh) and randomise
16	#   (x.GLM_Group_Brainstem.sh). It has no script for clustering, the paired tests, tSNR, the
17	#   regressor or the medulla mask, and no component labels.
18	# - BrightLab-ANVIL/PreProc_BRAIN at 4cbe1dc3b704b6532ba6435cc17a8406333581f0 (2025-10-08): a shared
19	#   preprocessing library. It holds no script for the tedana call or the percent signal change.
20	# - Both group scripts loop over "subject" but build file names from "sub_ID", which is never set in
[... 601 more lines not kept]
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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhae273.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhae273.supp-reddy_brainstemsensory_cerebralcortex_supplementary_revisioncercor_bhae273.pdf",
 "pages": "1-12"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; pdftotext -layout paper/*.pdf - ; grep -n -A12 "^  checks\|^checks" claims/abramson-2023.yaml | head -40; cat papers/datasets/reddy-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import importlib.util as u
for m in ['fitz','pypdf','PyPDF2','pdfminer','pdfplumber','pypdfium2','PIL']: print(m, bool(u.find_spec(m)))"; which mutool gs qpdf convert uv pip; cd $TMPDIR; pwd; git clone -q https://github.com/BrightLab-ANVIL/Reddy_SensoryWholeBrain 2>&1 | tail -2; git clone -q https://github.com/BrightLab-ANVIL/PreProc_BRAIN 2>&1|tail -2; ls
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -m venv pdfenv 2>&1 | tail -1; pdfenv/bin/pip install -q pypdfium2 pillow 2>&1 | tail -2; pdfenv/bin/python -c "import pypdfium2; print('ok')"
```

```
fitz False
pypdf False
PyPDF2 False
pdfminer False
pdfplumber False
pypdfium2 False
PIL False
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/tmp/claude-1001
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
PreProc_BRAIN
Reddy_SensoryWholeBrain
bash-edit-diff
plugin-tool-staging
Shell cwd was reset to
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/pdfenv/bin/python -m pip install --upgrade pip
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p pg scr && cat > scr/r.py <<'E'
import sys,pypdfium2 as p
d=p.PdfDocument(sys.argv[1])
for i,g in enumerate(d):
    print('=== page',i+1); print(g.get_textpage().get_text_range())
    g.render(scale=2.2).to_pil().save(f'{sys.argv[2]}/p{i+1}.png')
E
pdfenv/bin/python -I scr/r.py paper/*.pdf pg; ls pg
```

**Agent calls Bash**

```bash
cd $TMPDIR; for r in Reddy_SensoryWholeBrain PreProc_BRAIN; do echo "## $r"; git -C $r log -3 --format='%H %ci'; git -C $r ls-files; done; cd Reddy_SensoryWholeBrain; for f in $(git ls-files | grep '\.sh$'); do echo "##### $f"; cat "$f"; done; cat README.md
```

Result: not kept, because it reads the paper's text.

```
## Reddy_SensoryWholeBrain
b4f5aac35459b076f20a72baab2b8d0aebf1c84a 2024-04-15 11:55:37 -0500
32bcd07a1c2d8fc47d22885af5cf617c5ca603b1 2024-03-06 16:55:18 -0600
cf7ce9406c37eb93b64f6dc7a7c836833be0f7ee 2024-03-05 11:45:19 -0600
LICENSE
README.md
x.GLM_Group_Brainstem.sh
x.GLM_Group_WholeBrain.sh
x.GLM_REML_ICA.sh
## PreProc_BRAIN
4cbe1dc3b704b6532ba6435cc17a8406333581f0 2025-10-08 12:26:52 -0500
308b08138207ef948a05b27860e5d55d5b118ab2 2025-08-20 10:31:50 -0500
1ee858965473470c799d48fdaeae35bd69be762d 2025-08-20 10:18:45 -0500
DistortCorrect_singleTE_GE-bold.mov
README.md
topup_datain_example.txt
x.PreProc_BET-3D
x.PreProc_BET-4D
x.PreProc_DistortCorrect
x.PreProc_DistortCorrect_FUGUE_ME.sh
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/PreProc_BRAIN; for f in x.PreProc_BET-4D x.PreProc_BET-3D x.PreProc_DistortCorrect_FUGUE_ME.sh x.PreProc_fmapPrep.sh x.PreProc_VolReg-4D_ME.sh x.PreProc_TissueReg_func2anat_fmap.sh x.PreProc_TissueReg_anat2stand.sh x.PreProc_TissueReg_func2standConcat.sh x.PreProc_Transform_nonlin.sh x.PreProc_ME_Conservative_Model.sh; do echo "##### $f"; grep -v '^ *echo\|^$' "$f"; done
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p1.png"
}
```

```
##### x.PreProc_BET-4D
#!/bin/sh
# x.PreProc_BET-4D
# Runs brain extraction on a 4D dataset (e.g. motion corrected functional image)
if [ $# -ne 2 ]
then
  exit
fi
#define inputs
input_file=${1}
output_dir=${2}
#Check the input file exists
if [ ! -f "${input_file}.nii.gz" ]
then
  exit
fi
#If output directory is not present, make it
if [ ! -d ${output_dir} ]
then
  mkdir ${output_dir}
[... 523 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > scr/z.py <<'E'
import sys,pypdfium2 as p
d=p.PdfDocument(sys.argv[1]); o=sys.argv[2]
im=d[1].render(scale=8).to_pil(); s=8/2.2
im.crop([int(v*s) for v in (170,250,720,790)]).save(o+'/z2.png')
im=d[4].render(scale=8).to_pil()
im.crop([int(v*s) for v in (1010,260,1190,660)]).resize((900,2000),0).save(o+'/z5.png')
E
pdfenv/bin/python -I scr/z.py paper/*.pdf pg
grep -v '^ *echo\|^$' PreProc_BRAIN/x.PreProc_Mask-4D | tail -15
git -C PreProc_BRAIN log --format='%h %ci %s' -- x.PreProc_ME_Conservative_Model.sh
mkdir -p figs; curl -sSL -m 60 -o figs/supp.zip "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11212354/supplementaryFiles?includeInlineImage=true"; ls -la figs; python -I -m zipfile -l figs/supp.zip
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/z2.png"
}
```

Result: no output.

## Prompt

[Image: original 2000x1963, displayed at 1940x1904. Multiply coordinates by 1.03 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/z5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/figs; curl -sSL -m 25 -A "Mozilla/5.0" -o pmc.html -w '%{http_code}\n' https://pmc.ncbi.nlm.nih.gov/articles/PMC11212354/ & 
curl -sSL -m 50 -o $TMPDIR/figs/supp.zip -w '%{http_code}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11212354/supplementaryFiles" & wait; ls -la $TMPDIR/figs; grep -o 'https://cdn[^"]*\.jpg' $TMPDIR/figs/pmc.html | sort -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/figs; B=https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7fc9/11212354
for p in 15486512105d/bhae273f2 71d4556cf42b/bhae273f3 ade9a3820531/bhae273f4; do curl -sS -m 25 -A "Mozilla/5.0" -o $(basename $p).jpg -w '%{http_code} %{size_download}\n' $B/$p.jpg & done; wait; file *.jpg
```

```
200 38096
200 138857
200 102701
bhae273f2.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 96x96, segment length 16, baseline, precision 8, 800x902, components 3
bhae273f3.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 96x96, segment length 16, baseline, precision 8, 800x260, components 3
bhae273f4.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 96x96, segment length 16, baseline, precision 8, 800x789, components 3
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/bhae273f2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/bhae273f3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/bhae273f4.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/scr/e.py <<'E'
f='claims/reddy-2024.yaml'; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#   Figure 4 was seen""","") if 0 else None
r("""# Figure 4 was seen only as a thumbnail, so the claims on it rest on its legend and the Results.
""","""# Figure 4 was seen only as a thumbnail, so the claims on it rest on its legend and the Results. The
# second reader saw Figures 2 to 4 at 800 pixels wide (PMC), and Figure 4 agrees with those claims.
""")
r("""#   preprocessing library. It holds no script for the tedana call or the percent signal change.
""","""#   preprocessing library. It holds no script for the tedana call or the percent signal change. Its
#   x.PreProc_ME_Conservative_Model.sh makes rejected components orthogonal to the accepted ones. That
#   script is written for breath-hold data (it needs a CO2 trace), and neither the paper nor
#   x.GLM_REML_ICA.sh mentions such a step, so the components are used as they are (M2).
""")
r("""From the code: bet with -R; field map by fsl_prepare_fieldmap with
#   a TE difference of 2.46 ms; fugue with its default direction.
""","""From the code: bet with -R for a 3D image
#   (x.PreProc_BET-3D, for the T1 or the SBRef) and with -F, then one erosion, for a 4D series
#   (x.PreProc_BET-4D). The paper does not say which was used on the functional scans, and the first
#   script asks for its flags to be adjusted by eye. Field map by fsl_prepare_fieldmap with a TE
#   difference of 2.46 ms; fugue with its default direction.
""")
r("""Smoothness from 3dFWHMx on the subject
#   residuals, averaged, as (i)""","""The paper does not say what 3dFWHMx was run on. The
#   subject residuals, averaged, are the standard choice, as (i)""")
# fissure
a=s.index("  criterion: Right-hand map by M1 to M4. The paper does not bound"); b=s.index("- id: m1-contralateral")
s=s[:a]+"""  criterion: Right-hand map by M1 to M4. The paper does not bound the region, and Supplementary Figure 1
    labels it "Primary somatosensory cortex (foot)". It is taken as the part of the left pre- and
    postcentral gyri (Harvard-Oxford, 25%) within 10 mm of the midline. The 10 mm is the registry's
    bound, not the paper's, and the result at 5 and 15 mm is shown. Reproduced when a significant
    right-hand cluster, separate from the lateral hand cluster, has voxels there. Partially reproduced
    when significant right-hand voxels lie there but belong to the lateral cluster. Whether the
    cluster shares voxels with the significant right-foot cluster in S1 is reported and does not
    decide, since the paper compares it with the homunculus and not with the foot map. Open details
    O1 to O4.
"""+s[b:]
r("""middle of its MNI y extent, as the paper gives no border), and neither hand has significant
    voxels in the contralateral insula. Partially reproduced when the foot part holds and a hand is
    active there too.""","""middle of its MNI y extent, as the paper gives no border), and neither hand has significant
    voxels in the posterior half of the left insula (Results) nor of its contralateral insula
    (Discussion, Whole-brain sensory activation, paragraph 5, which for the left hand is the right
    one). Partially reproduced when the foot part holds and a hand is active there too. Hand voxels in
    the anterior half are reported.""")
r("""    says activity was "similarly seen in the ipsilateral medulla". Open details O1 to O4.""","""    says activity was "similarly seen in the ipsilateral medulla". Open details O1 to O5.""")
r("""than half of the voxels of its smaller cluster. The""","""than half of the voxels of its smaller cluster (the registry's bound, the paper gives none). The""")
r("""    Supplementary Figure 2A, which are, for the hand that is favoured, contralateral S1, thalamus and
    putamen and ipsilateral cerebellar lobules V/VI and VIIIa/b, by M7. Reproduced when all five are
    active in both contrasts. Partially reproduced when at least three are in each. M1 and S2 are
    reported. Open""","""    Supplementary Figure 2A, which are, for the hand that is favoured, contralateral S1, M1, S2,
    thalamus and putamen and ipsilateral cerebellar lobules V/VI and VIIIa/b, by M7 (M1 and S2 are
    labelled for left minus right only, but outlined in both). Reproduced when all seven are active in
    both contrasts. Partially reproduced when at least four are in each (the registry's bound). Open""")
r("""    cerebellum (lobules I to VI and VIIIa/b) and the medulla mask M6, each by the median of its voxels on
    both sides.""","""    cerebellum (lobules I to VI and VIIIa/b) and the medulla mask M6, each by the median of its voxels on
    both sides (the median is a standard choice, the paper names no summary).""")
r("""(same legend), positive
    effects only. The""","""(same legend), positive
    effects only (the legend does not say so; it follows the right-sided group tests). The""")
a=s.index("    sub-06 to sub-10. Reproduced when none has a significant right-foot"); b=s.index("- id: subject-level-overlap")
s=s[:a]+"""    sub-06 to sub-10. The sentence is about the cuneate and gracile nuclei, so the region is the right
    gracile nucleus, by the atlases of brainstem-nuclei, moved to right-hand functional space (same
    legend). Reproduced when no subject has a significant right-foot cluster with a voxel in it; not
    reproduced when any has. No cluster size is given. Supplementary Figure 5 shows, for sub-10, one
    right-foot voxel beside the midline and a group of three that touch by faces far to the right,
    which the legend calls activity with "noise" in the surrounding voxels. So neither a single voxel
    nor a cluster elsewhere in the brainstem can be what the sentence excludes. A cluster is read as
    two or more voxels that touch by (a) faces or (b) faces, edges or corners. The result for the whole
    right half of the medulla mask is shown as a variant that does not decide, and every significant
    voxel is listed. The FDR readings are those of subject-level-hand-lateralization. Open details O1
    to O3 and O5.
"""+s[b:]
r("""under both. Partially reproduced under one. As""","""under both. Partially reproduced under one. The resemblance to the group maps and the variation
    between subjects have no measure in the paper, so the regions active in each subject are listed
    beside those of the group and do not decide. As""")
s=s.rstrip("\n")+"""
checks:
- date: 2027-01-02
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Scope. Read the article text, the supplement PDF with its figures, Figures 2 to 4 from PMC at 800 pixels wide, and both code repositories at the commits named. The checker finds every quote. It does not find p < 0.0001 (tsnr-improvement) because the value is only in the supplement, in the legend of Supplementary Figure 3, where it was confirmed.
  - Header, M1. "bet with -R" was given for all images. The code uses -R for 3D images and -F with an erosion for 4D series, and the paper does not say which was used on the functional scans. Both are now named.
  - Header, code read. Added that the shared library has a script that orthogonalizes rejected components, and why it is not used here (neither the paper nor the subject-level script mentions it).
  - Header, O4. The input of 3dFWHMx was stated as if the paper gave it. It is now marked as a standard choice.
  - right-hand-fissure-cluster, criterion. It required an overlap with the right-foot cluster, which the paper does not report. The overlap no longer decides. The 10 mm bound is marked as the registry's, with 5 and 15 mm shown.
  - insula-foot-only, criterion. The hands were tested in the whole contralateral insula, while the paper speaks of the posterior insula. They are now tested in the posterior half, on the left (Results) and contralaterally (Discussion).
  - whole-brain-no-foot-brainstem, criterion. O5 added to the open details, since the region uses the downward extension of M6.
  - brainstem-clusters-distinct, criterion. The bound of half a cluster for a partial outcome is marked as the registry's.
  - paired-hands-whole-brain, criterion. It said five regions are outlined for both contrasts. Supplementary Figure 2A also outlines M1 and S2 in both, so seven regions decide, and the bound for a partial outcome is four, marked as the registry's.
  - optimal-echo-time, criterion. The median per region is marked as a standard choice, as the paper names no summary.
  - subject-level-hand-lateralization, criterion. "Positive effects only" was attributed to the legend, which does not say it. It is now marked as following the right-sided group tests.
  - subject-level-no-foot-brainstem, criterion. The region was the right half of the medulla mask, where the three touching right-foot voxels that Supplementary Figure 5 shows for sub-10 could count as a cluster and make the paper's own result fail. The region is now the right gracile nucleus, which the sentence is about, and the wider region is a variant.
  - subject-level-overlap, criterion. The statement also says the maps resemble the group maps and vary, which the criterion did not mention. It now says these parts are reported and do not decide.
  - Not settled, thalamus-hand-medial-to-foot. The Results and the Discussion contradict each other. Figure 3 shows most foot voxels lateral to the hand voxels, with some above them, and supports the Discussion, which the claim follows. Only the authors can confirm it.
  - Not settled, all activation claims. The manual component labels (O1) are not in the paper or its code, and every map rests on them.
  - Not settled, region tests by M7. The paper sets no minimum extent, so one significant voxel is enough. This is a low bar, and a reproduced outcome should be read with the voxel counts.
  - Not settled, m1-somatotopy. The precentral gyrus lies in front of the postcentral one, so the anterior part of the test holds almost by anatomy. The distance from the midline is the informative part.
  - Not settled, optimal-echo-time. The paper does not name the "relevant regions", and the six used are a reading.
"""
open(f,'w').write(s)
E
python $TMPDIR/scr/e.py && python tools/claims_check.py claims/reddy-2024.yaml paper/*.txt; git status --short; git diff | grep '^+' | grep -n '—\|rather'; awk 'length>112' claims/reddy-2024.yaml | head -3 | cut -c1-80
python -c "
import yaml;d=yaml.safe_load(open('claims/reddy-2024.yaml'));print(len(d['claims']),all(isinstance(c,str) for c in d['checks'][0]['changes']),type(d['checks'][0]['date']))"
```

Result: not kept, because it reads the paper's text.

**Agent**

**The claims file is ready for an attempt (`ready: true`).**

**Checker:** `claims/reddy-2024.yaml: 30 claims, 30 quotes, 17 statistical values, 1 problems`. The one problem is p < 0.0001 in `tsnr-improvement`. That value is only in the supplement PDF, which the checker does not read. I confirmed it in the legend of Supplementary Figure 3.

I read the article, the supplement with its figures, Figures 2 to 4 from PubMed Central, and both code repositories at the commits the file names. Every main finding has a claim, and no claim comes from outside the paper. No id, statement, quote, statistic or expected value needed changing.

**Changes, by claim**
- **Header:**
  - The brain extraction flags now match the code, which uses different ones for 3D images and 4D series.
  - The input to 3dFWHMx is marked as a standard choice, because the paper does not give it.
  - The shared library's script for orthogonalizing components is noted, with why it is not used.
- **`right-hand-fissure-cluster`:** overlap with the foot cluster no longer decides, because the paper does not report it. The 10 mm bound is marked as the registry's.
- **`insula-foot-only`:** the hands are now tested in the posterior insula, as the paper says, not the whole insula.
- **`paired-hands-whole-brain`:** seven regions now decide, not five. Supplementary Figure 2A also outlines M1 and S2 in both contrasts.
- **`subject-level-no-foot-brainstem`:** the region is now the right gracile nucleus. Under the old region, the paper's own sub-10 figure could have failed the claim.
- **`subject-level-overlap`:** resemblance to the group maps and variation between subjects are now reported, but do not decide.
- **`whole-brain-no-foot-brainstem`:** the medulla mask is added to its open details.
- **`brainstem-clusters-distinct`, `optimal-echo-time`, `subject-level-hand-lateralization`:** choices the paper does not make are now labelled as such.

**What remains open**
- **Thalamus:** the Results and the Discussion contradict each other on whether the hand or the foot is medial. The claim follows the Discussion, which Figure 3 supports.
- **Component labels:** the manual ICA labels are not in the paper or its code, and every activation map rests on them.
- **Region tests:** the paper sets no minimum extent, so one significant voxel is enough, which is a low bar.
- **`m1-somatotopy`:** the "anterior to S1" part holds almost by anatomy.
- **`optimal-echo-time`:** the paper does not name its "relevant regions", so the six used are a reading.

Only `claims/reddy-2024.yaml` was edited, and nothing was committed or pushed.

## End of run

26 turns, 3 minutes, $1.60 at API prices, result: success.
