# mascalchi-2018 · claims-check · run 52882162250

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt; python tools/claims_check.py claims/mascalchi-2018.yaml paper/*.txt; cat claims/mascalchi-2018.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 45000
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa647085-c2d6-4ee6-87c1-d55fe31122bf/tool-results/b7qc54m40.txt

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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/mascalchi-2018.yaml"
}
```

```
1	# Claims for Mascalchi et al. (2018), "Histogram analysis of DTI-derived indices reveals
2	# pontocerebellar degeneration and its progression in SCA2", PLOS ONE, doi:10.1371/journal.pone.0200258.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC6042729, JATS flattened to text), with
8	# the Methods, Table 1 and the legends, and the supplement S1 Appendix (gray and white matter
9	# segmentation). No PDF was supplied, so Figures 1, 2 and 3 were read as images on the publisher's
10	# site. S1 Fig (an example segmentation in one patient) was not supplied and not seen; no claim
11	# rests on it. The dataset was not looked at beyond its title and description on OpenNeuro
12	# ("SCA2 Diffusion Tensor Imaging", which repeats the subjects and the MRI protocol).
13	#
14	# Code: the paper links no code. It names FreeSurfer 5.3, FSL 5.0.8, CAMINO, DTI-TK 2.3.1 and
15	# "in-house Bash shell scripts", which are not shared. Nothing below is settled by code.
16	#
17	# Data the paper used
18	# - 9 patients with genetically determined SCA2 (3 women, 6 men; 48.7 +/- 12.9 years) and 16 healthy
19	#   controls (7 women, 9 men; 50.3 +/- 18.8 years).
20	# - Each examined twice on one 1.5 T Philips Intera, patients 3.6 +/- 0.7 years apart (range 2.2 to
[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; python tools/claims_check.py claims/mascalchi-2018.yaml paper/*.txt; grep -n "Reader\|^#" docs/protocol.md
```

**Agent calls Bash**

```bash
head -c 16000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +16001 paper/*.txt | head -c 16000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 43,198p docs/protocol.md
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
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; which antiword catdoc libreoffice; python3 -I - <<'E'
import re
b=open('10.1371-journal.pone.0200258.supp-pone.0200258.s002.doc','rb').read()
for s in re.findall(rb'[\x09\x0a\x0d\x20-\x7e\x91-\x97]{40,}',b): print(s.decode('cp1252')); print('--')
for s in re.findall(rb'(?:[\x09\x0a\x0d\x20-\x7e]\x00){30,}',b): print(s.decode('utf-16le')); print('==')
E
```

```
S1 Appendix 
Gray and white matter segmentation 
Completely automated cortical reconstruction and segmentation of the subcortical WM of each subject by means of FreeSurfer image analysis includes removal of non-brain tissue using a hybrid watershed/surface deformation procedure, automated Talairach transformation, segmentation of the subcortical WM and deep GM volumetric structures, intensity normalization, tessellation of the GM/WM boundary, automated topology correction [1] and surface deformation, following intensity gradients to optimally place the GM/WM and GM/cerebrospinal fluid borders at the location where the greatest shift in intensity defines the transition to the other tissue class. Once the cortical models are complete, a number of deformable procedures can be performed for further data processing and analysis, including surface inflation, registration to a spherical atlas which is based on individual cortical folding patterns to match cortical geometry across subjects and creation of a variety of surface based data including maps of curvature and sulcal depth.
Given that the gross neuropathological appearance of SCA2 is a pontocerebellar atrophy with loss of bulk and predominant involvement of brainstem and cerebellum [2, 3] the FreeSurfer suite was employed to carry out also automated segmentation of GM/WM of each subject’s brainstem and cerebellum. 
Cortical reconstruction and GM/WM surfaces were manually inspected for defects. The correction techniques suggested by FreeSurfer developers, including editing of brain/WM masks as well as adding control points and re-running of the FreeSurfer pipeline (
--
 HYPERLINK "https://surfer.nmr.mgh.harvard.edu/fswiki/FsTutorial/TroubleshootingData" 
--
https://surfer.nmr.mgh.harvard.edu/fswiki/FsTutorial/TroubleshootingData
--
), were applied. All views (coronal, sagittal and axial) were used to confirm segmentation errors. The manual editing and re-running was carried out up to 2 times to assure that all defect
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && for i in 001 002 003; do curl -sSL -m 60 -o fig$i.png -w '%{http_code} %{content_type} %{size_download}\n' "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0200258.g$i"; done; echo $TMPDIR; file fig*
```

**Agent calls Bash**

```bash
grep -ln "^checks:" claims/*.yaml | head -3; f=$(grep -ln "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f
```

Result: the fetched text is not kept.

```
claims/abadchi-2020.yaml
claims/abramson-2023.yaml
claims/adams-2017.yaml
checks:
- date: 2026-12-27
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the figure images on the publisher's site (version 3). The six
    p-values the checker does not find were in the file before and are in the text as powers of ten.
  - Opening comment, M8, the length of the peri-SWR trace and whether later ripples of a bundle count as
    events of their own are open in the Methods and were not named; added, with readings.
  - fig1c-voltage-tracks-lfp, Pearson at zero lag was not marked as a choice; the paper names no
    coefficient.
  - fig1s2-emg-pupil, the 50 ms limit on zero lag was the only reading and is not in the paper; the panel
    spans 100 s, so 1 s is added as a reading. The maximum must be positive, as drawn, in place of
    the largest absolute value.
  - fig2s5-unrestrained-lfp, the criterion put M2 in the somatomotor subnetwork, but Figure 2C i does not,
    and the legend counts four regions of the five plotted; both sets are now readings.
[... 28 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig003.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig002.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig001.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 -c "
from PIL import Image
im=Image.open('$TMPDIR/fig003.png');print(im.size)
w,h=im.size
im.crop((0,h//2,w,h)).resize((w*2,h)).save('$TMPDIR/f3b.png')"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > crop.py <<'E'
import zlib,struct,sys
d=open(sys.argv[1],'rb').read();p=8;z=b''
while p<len(d):
    n,t=struct.unpack('>I4s',d[p:p+8]);c=d[p+8:p+8+n];p+=12+n
    if t==b'IHDR':W,H,bd,ct,_,_,il=struct.unpack('>IIBBBBB',c)
    if t==b'IDAT':z+=c
assert (bd,ct,il)==(8,2,0)
r=zlib.decompress(z);S=W*3;prev=bytearray(S);rows=[]
for y in range(H):
    f=r[y*(S+1)];l=bytearray(r[y*(S+1)+1:(y+1)*(S+1)])
    for i in range(S):
        a=l[i-3] if i>2 else 0;b=prev[i];c=prev[i-3] if i>2 else 0
        if f==1:q=a
        elif f==2:q=b
        elif f==3:q=(a+b)//2
        elif f==4:
            e=a+b-c;A,B,C=abs(e-a),abs(e-b),abs(e-c);q=a if A<=B and A<=C else b if B<=C else c
        else:q=0
        l[i]=(l[i]+q)&255
    rows.append(l);prev=l
def crop(name,x0,y0,x1,y1,k):
    out=b''
    for y in range(y0,y1):
        R=b''.join(bytes(rows[y][3*x:3*x+3])*k for x in range(x0,x1))
        out+=(b'\0'+R)*k
    ch=lambda t,c:struct.pack('>I',len(c))+t+c+struct.pack('>I',zlib.crc32(t+c))
    open(name,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',(x1-x0)*k,(y1-y0)*k,8,2,0,0,0))+ch(b'IDAT',zlib.compress(out))+ch(b'IEND',b''))
crop('md.png',60,1330,180,1425,8)
crop('rd.png',345,1820,465,1920,8)
crop('fa.png',645,1340,765,1435,8)
E
python3 -I crop.py fig003.png
```

```
Shell cwd was reset to
```

**Agent**

The numbers, quotes and figures match the paper so far. One point needs a closer look: whether Figure 3b supports the file's reading that voxels with no diffusion value are counted.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/md.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fa.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/rd.png"
}
```

Result: no output.

**Agent**

Figure 3b contradicts the evidence the file cites. The controls have about 1% of voxels at FA = 0 and a bump at MO = 0, but MD and RD are empty at 0. I'll correct that along with the smaller points.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/mascalchi-2018.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''#    nuclei, as S1 Appendix speaks of "subcortical WM and deep GM volumetric structures"; (b) cortex
#    and cerebral WM only. Ventricles are neither GM nor WM and are left out.
''','''#    nuclei, as S1 Appendix speaks of "subcortical WM and deep GM volumetric structures"; (b) cortex
#    and cerebral WM only. The paper names no labels, so hippocampus, amygdala and the ventral
#    diencephalon are not placed by it; they go with the deep gray nuclei in (a) and are left out in
#    (b), a choice to record. Ventricles are neither GM nor WM and are left out.
''')
r('''#    FSL FDT by an affine transformation to the b0 image; BET; gradient directions rotated by the
#    rotational part of that transformation; tensor fit by RESTORE in CAMINO.
#    Open: the BET threshold and the noise level given to RESTORE. The paper prints neither. The
#    BET default is a standard choice. For RESTORE the readings are (a) a noise level estimated from
#    the subject's own images; (b) an ordinary linear or weighted fit, as a check that the
#    outlier rejection does not decide the outcome.
''','''#    FSL FDT by an affine transformation (the paper does not name the reference image; the b0 image
#    is a standard choice); BET; b-matrix rotated by the rotational part of that transformation;
#    tensor fit by RESTORE in CAMINO.
#    Open: the BET threshold and the noise level given to RESTORE. The paper prints neither. The
#    BET default is a standard choice. For RESTORE the noise level is estimated from the subject's
#    own images, a choice to record. An ordinary linear or weighted fit is not a reading of the
#    paper, which names RESTORE; it may be shown as a variant and does not decide an outcome.
''')
r('''#    largest eigenvalue, RD the mean of the other two, MO the mode of anisotropy, from -1 to 1.
''','''#    largest eigenvalue, RD the mean of the other two, MO the mode of anisotropy, from -1 to 1.
#    The paper computed them with DTI-TK 2.3.1, FSL tools and its own scripts.
''')
r('''#    12 degrees of freedom; that transformation applied to the segmentations.
''','''#    12 degrees of freedom; that transformation applied to the segmentations, GM and WM already
#    merged (Figure 1).
''')
r('''34 points give 0.09, 0.12 and 0.18; 25 points give 0.92.
''','''34 points give 0.09, 0.12 and 0.18; 25 points give 0.92.
#    The printed 0.63 of RD is no such point; it is the midpoint of 0.61 and 0.66, which a median
#    over the 16 controls, an even number, can give.
''')
a=s.index('#    Open: whether voxels of the region with no diffusion');b=s.index('# M6 Group tests')
s=s[:a]+'''#    Open: whether voxels of the region with no diffusion value (zero, outside the brain mask) are
#    counted, in the histogram and in the median. Readings: (a) all voxels of the region, for every
#    index, as "normalized over the total number of voxels" says; (b) only voxels with a tensor;
#    (c) all voxels for FA and MO, only voxels above zero for MD, AD and RD. Figure 3b suggests (c):
#    the controls have about 0.01 of the voxels at FA = 0 and a bump at MO = 0, but MD and RD are
#    empty at 0, where (a) would put the same voxels.
'''+s[b:]
r('''#    prints p < 0.001 for its significant results; the threshold''','''#    prints p < 0.001 for its significant results, after correction (footnote of Table 1); the threshold''')
r('''# printed range is smaller than one histogram bin (0.05 x 10^-3 mm2/s, or 0.03 for FA), the tolerance
# is''','''# printed range is smaller than one histogram bin (0.05 x 10^-3 mm2/s, 0.03 for FA or 0.08 for MO), the
# tolerance is''')
r('''    M6. Reproduced when the corrected Mann-Whitney test has p < 0.05 with SCA2 higher and both
    values are within tolerance; partially reproduced when only the test holds.
''','''    M6. Reproduced when the corrected Mann-Whitney test has p < 0.05 with SCA2 higher and both
    values are within tolerance; partially reproduced when only the test holds. The open details
    of M1, M2, M4, M5 and M6 are run as listed there.
''')
r('''    printed interquartile range is 0.00, less than a bin). Not reproduced when the test is
    significant. The size of the difference is given either way.
''','''    printed interquartile range is 0.00, less than a bin). Partially reproduced when the test is
    not significant but a median is further from 0.92. Not reproduced when the test is
    significant. The size of the difference is given either way. The open details of M1, M2, M4,
    M5 and M6 are run as listed there.
''')
r('''    they all give. The group medians are shown''','''    they all give. The open details of M2, M4 and M5 are run as listed there. The group medians are
    shown''')
r('''    those bins is still higher in SCA2. Figure 3''','''    those bins is still higher in SCA2 (a rule set here, not by the paper); not reproduced
    otherwise. The open details of M1, M2, M4 and M5 are run as listed there. Figure 3''')
r('''    Reproduced when all 14 differ in the direction Table 1 gives for baseline; partially
''','''    Equal group medians count as no difference.
    Reproduced when all 14 differ in the direction Table 1 gives for baseline; partially
''')
r('''    x 10^-3 mm2/s per year) than in controls (-0.003), so it tracks the progression of the disease.
  source: Results, paragraph on rates of change (second after Figure 3); Table 1, Brainstem-cerebellum,
    Rate of change
''','''    x 10^-3 mm2/s per year) than in controls (-0.003), so it can track the progression of the
    degeneration.
  source: Results, paragraph on rates of change (second after Figure 3); Table 1, Brainstem-cerebellum,
    Rate of change; for the tracking of progression, Discussion, last paragraph
''')
r('''    c); each is run, and the outcome is the one they all give. The group medians are shown
    beside''','''    c); each is run, and the outcome is the one they all give. The open details of M1, M2, M4 and
    M5 are run as listed there. The group medians are shown beside''')
r('''    The largest coefficients and their uncorrected''','''    The p-value of the coefficient is two-sided, a standard choice. The open details of M1, M2, M4
    and M5 are run as listed there. The largest coefficients and their uncorrected''')
r('''    Reproduced when the value is within tolerance under either.
''','''    Reproduced when the value is within tolerance under either, not reproduced otherwise. The open
    details of M1, M2, M4 and M5 are run as listed there.
''')
r('''    the MD median lies between them. Partially reproduced when only the order holds.
''','''    the MD median lies between them. Partially reproduced when only the order holds; not
    reproduced when it does not.
''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-31
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, S1 Appendix and Figures 1 to 3 (images on the publisher's site). Every
    value, tolerance and p-value agrees with Table 1 and the Results; none was changed.
  - Opening comment, M1, the paper names no FreeSurfer labels, so where hippocampus, amygdala and ventral
    diencephalon go was open and not said; added to readings (a) and (b).
  - Opening comment, M2, the b0 image as reference of the motion correction was given as the paper's;
    the paper does not name it, so it is now a standard choice. The paper rotates the b-matrix.
  - Opening comment, M2, an ordinary tensor fit was listed as a reading, but the paper names RESTORE; it is
    now a variant that decides nothing.
  - Opening comment, M3 and M4, added the software named for the indices, and that GM and WM are merged
    before registration (Figure 1).
  - Opening comment, M5, the bumps at FA = 0 and MO = 0 in Figure 3b were given as support for counting all
    voxels for every index, but MD and RD are empty at 0 in the same figure; corrected, and reading (c)
    added. It is also said that the choice applies to the median.
  - Opening comment, M5, the printed RD peak location 0.63 does not fit the inferred bin centers and this
    was not said; explained as the midpoint of two centers.
  - Opening comment, M6, added that p < 0.001 is after correction (footnote of Table 1).
  - Opening comment, tolerances, the 0.08 bin of MO was used in a claim and not listed; added.
  - baseline-bc-mo-peak-location-same, a test without significance and a median away from 0.92 had no
    outcome; now partially reproduced.
  - fig3b-mo-negative-values, the rule for a partial outcome is not the paper's and is now marked so; the
    outcome otherwise is stated.
  - followup-same-pattern, equal group medians, likely for binned peak locations, had no rule; they count
    as no difference.
  - rate-bc-md-median, the statement said the median tracks the disease; the paper says it is capable to
    track the degeneration. Reworded, and the Discussion added to the source.
  - rate-clinical-no-correlation, the sidedness of the p-value is not in the paper; marked as a standard
    choice.
  - srm-bc-md-median and srm-md-between-clinical-scales, the outcome otherwise is stated.
  - baseline-bc-fa-peak-height, baseline-bc-mo-peak-location-same, baseline-cerebrum-no-difference,
    fig3b-mo-negative-values, rate-other-metrics-no-difference, rate-clinical-no-correlation and
    srm-bc-md-median did not say that the open details of the shared methods are run; added.
  - Not settled, M5, which voxels are counted. The text supports (a) and Figure 3b suggests (c).
  - Not settled, M5, the bin centers are inferred from the printed values and the figures.
  - Not settled, M6, the family of the Holm-Bonferroni correction is not stated. It can decide
    rate-bc-md-median and the claims of absence.
  - Not settled, M1, the manual edits of brainstem and cerebellum cannot be repeated from the paper.
  - Not settled, M7, the paper gives no formula for the SRM.
  - Not settled, followup-same-pattern, the paper prints no values or test at follow-up, so the direction
    rule and its cut-off are the reader's.
'''
open(p,'w').write(s)
E
python3 $TMPDIR/ed.py && python tools/claims_check.py claims/mascalchi-2018.yaml paper/*.txt; python -c "
import yaml;d=yaml.safe_load(open('claims/mascalchi-2018.yaml'));print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes'] if not isinstance(c,str)])"; git status --short; awk 'length>112' claims/mascalchi-2018.yaml; grep -nE '—|rather' claims/mascalchi-2018.yaml; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/ed.py';s=open(p).read()
a="""r('''    they all give. The group medians are shown''','''    they all give. The open"""
assert a in s
s=s.replace(a,"""r('''    all give. The group medians are shown''','''    all give. The open""")
open(p,'w').write(s)
E
python3 $TMPDIR/ed.py && python tools/claims_check.py claims/mascalchi-2018.yaml paper/*.txt; python -c "
import yaml;d=yaml.safe_load(open('claims/mascalchi-2018.yaml'));print(len(d['claims']),[c for c in d['checks'][0]['changes'] if not isinstance(c,str)])"; grep -nE '—|rather' claims/mascalchi-2018.yaml; git diff --stat; git diff | grep '^[-+]' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/mascalchi-2018.yaml';s=open(p).read()
for a,b in [(' (footnote of Table 1); the threshold that',' (footnote of Table 1);\n#    the threshold that'),
('SRM values have no stated spread, so 10%.','SRM values have\n# no stated spread, so 10%.'),
('listed there. Figure 3 does not say which examination it shows; its','listed there. Figure 3 does\n    not say which examination it shows; its'),
('beside those of Table 1, without deciding the outcome.\n- id: rate-clin','beside those of\n    Table 1, without deciding the outcome.\n- id: rate-clin'),
('largest coefficients and their uncorrected p-values','largest coefficients and their\n    uncorrected p-values')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/mascalchi-2018.yaml paper/*.txt; awk 'length>110' claims/mascalchi-2018.yaml; git diff --stat; rm -f $TMPDIR/{ed.py,crop.py,fig00*.png,md.png,fa.png,rd.png}
```

Result: not kept, because it reads the paper's text.

**Agent**

The cleanup `rm` was blocked, and the line rewrap in the same command didn't run either. I'll leave the temp files where they are and run only the rewrap and the final check.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/mascalchi-2018.yaml';s=open(p).read()
for a,b in [(' (footnote of Table 1); the threshold that',' (footnote of Table 1);\n#    the threshold that'),
('SRM values have no stated spread, so 10%.','SRM values have\n# no stated spread, so 10%.'),
('listed there. Figure 3 does not say which examination it shows; its','listed there. Figure 3 does\n    not say which examination it shows; its'),
('beside those of Table 1, without deciding the outcome.\n- id: rate-clin','beside those of\n    Table 1, without deciding the outcome.\n- id: rate-clin'),
('largest coefficients and their uncorrected p-values','largest coefficients and their\n    uncorrected p-values')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/mascalchi-2018.yaml paper/*.txt; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/mascalchi-2018.yaml: 16 claims, 15 quotes, 8 statistical values, 0 problems`

**Ready:** yes (`ready: true`). I checked every claim against the full text, S1 Appendix, and Figures 1 to 3, whose images I took from the publisher's site. All expected values, tolerances and p-values match the paper, so none changed. The main findings each have a claim, and no claim comes from another source.

**Changes to the shared methods (opening comment)**
- **M1:** the paper names no FreeSurfer labels, so I now say where hippocampus, amygdala and ventral diencephalon go under each reading.
- **M2:**
  - The b0 image as motion-correction reference is now marked as a standard choice, because the paper does not name one.
  - An ordinary tensor fit is now only a variant, because the paper names RESTORE.
- **M3, M4:** I added the software used for the indices, and that gray and white matter are merged before registration.
- **M5:**
  - The file cited Figure 3b as support for counting all voxels for every index. The figure does not support that, since MD and RD are empty at 0 while FA and MO are not. I corrected this and added reading (c).
  - I explained the printed RD peak location of 0.63, which fits no inferred bin center.
- **M6 and tolerances:** p < 0.001 is after correction, and the 0.08 MO bin is now listed.

**Changes by claim**
- `rate-bc-md-median`: "tracks the disease" is now "can track the progression of the degeneration", with the Discussion added to the source.
- `baseline-bc-mo-peak-location-same`: a non-significant test with a median away from 0.92 had no outcome; it is now partially reproduced.
- `fig3b-mo-negative-values`: the partial rule is marked as not the paper's, and the remaining outcome is stated.
- `followup-same-pattern`: equal group medians count as no difference.
- `rate-clinical-no-correlation`: the two-sided p-value is marked as a standard choice.
- `srm-bc-md-median`, `srm-md-between-clinical-scales`: the "not reproduced" outcome is stated.
- Seven claims now say that the open method details are run.

**Still open**
- Which voxels are counted: the text supports (a), Figure 3b suggests (c).
- The bin centers are inferred from printed values and figures.
- The Holm-Bonferroni family is not stated, and it could decide `rate-bc-md-median` and the claims of absence.
- The manual edits of brainstem and cerebellum cannot be repeated.
- The paper gives no SRM formula.
- The paper prints no follow-up values or test, so that claim's direction rule and cut-off are the reader's.

One cleanup command was blocked, so my temporary scripts and figure images remain in `/tmp/claude-1001`, outside the repository. Nothing was committed or pushed.

## End of run

24 turns, 2 minutes, $0.96 at API prices, result: success.
