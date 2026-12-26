# washington-2024 · claims · run 51949135917

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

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

**Agent calls Bash**

```bash
ls -la paper claims tools schemas targets 2>&1 | head -80; wc paper/*; grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rl "ds005233" --include=* . 2>/dev/null | grep -v '^./.git/' | head; head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24000 paper/*.txt | head -c 46000 | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +53000 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +82000 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +111000 paper/*.txt; cat papers/datasets/washington-2024.yaml papers/match/openneuro-ds005233.yaml; grep -n -B3 -A25 "ds005233" targets/openneuro.json | cut -c1-1500; grep -n -A12 -B3 "2306029121" papers/manifest.yaml; which pdftotext pdftoppm
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text and supplement are both here. Several overlap findings exist only as supplement bar charts, so I'll read those pages next and check a recent claims file for conventions.

**Agent calls Bash**

```bash
which pdftoppm; python -c "import fitz; print(fitz.__doc__)"; python -c "import pypdfium2" ; ls claims | tail -5; grep -L "^dataset:" claims/*.yaml | wc -l; head -60 claims/arbabi-2023.yaml; grep -l "openneuro\|OpenNeuro" claims/*.yaml | head
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2306029121.supp-pnas.2306029121.sapp.pdf",
 "pages": "1-3"
}
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz; print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
zhu-2022.yaml
zhu-2023.yaml
zhu-2026.yaml
zhuang-2025.yaml
zynudheen-2026.yaml
360
# Claims for Arbabi, Jiang, Howard, Inoue, Gonzalez, Felsky & Tripathy (2023), "Investigating
# microglia-neuron crosstalk by characterizing microglial contamination in human and mouse
# patch-seq datasets", iScience 26: 107329, doi:10.1016/j.isci.2023.107329, tested on DANDI:000020
# (mouse visual cortex Patch-seq, Gouwens et al. 2020) and DANDI:000209 (human MTG Patch-seq,
# Berg et al. 2021).
[... 65 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

There's no PDF renderer, but the figures are probably embedded images, so I'll see what can extract them.

**Agent calls Bash**

```bash
for t in mutool gs pdfimages convert magick qpdf inkscape google-chrome chromium libreoffice; do which $t; done; python -c "import PIL; print('PIL',PIL.__version__)"; python -c "import pypdf; print('pypdf')"; python -c "import numpy; print('numpy')"; P=paper/*.pdf; cat > $TMPDIR/ex.py <<'E'
import re,sys
d=open(sys.argv[1],'rb').read()
n=0
for m in re.finditer(rb'(\d+) 0 obj\s*(<<.*?>>)\s*stream',d,re.S):
    if b'/Subtype/Image' in m[2].replace(b' ',b''):
        n+=1; print(m[1].decode(), re.sub(rb'\s+',b' ',m[2])[:230].decode('latin1'))
print(n)
E
python -I $TMPDIR/ex.py $P
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ex2.py <<'E'
import re,sys,zlib,struct
d=open(sys.argv[1],'rb').read(); out=sys.argv[2]
want={2701:'s01',3:'s02',6:'s03',18:'s06',21:'s07',27:'s09',33:'s11',36:'s12',39:'s13',45:'s16',58:'s19',66:'s21',63:'s20',72:'s23',78:'s24',83:'s25',86:'s26',94:'s28',97:'s29',108:'s30',111:'s31'}
def png(w,h,c,raw,p):
    st=w*c; rows=b''.join(b'\0'+raw[i*st:(i+1)*st] for i in range(h))
    ch=lambda t,b: struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b))
    open(p,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,{1:0,3:2}[c],0,0,0))+ch(b'IDAT',zlib.compress(rows,6))+ch(b'IEND',b''))
for m in re.finditer(rb'(\d+) 0 obj\s*(<<.*?>>)\s*stream\r?\n',d,re.S):
    i=int(m[1]); h=m[2]
    if i not in want or b'/Image' not in h: continue
    g=lambda k:int(re.search(rb'/'+k+rb' (\d+)',h)[1])
    s=d[m.end():m.end()+g(b'Length')]
    if b'DCT' in h: open(f'{out}/{want[i]}.jpg','wb').write(s); print(want[i],'jpg'); continue
    r=zlib.decompress(s); W,H=g(b'Width'),g(b'Height'); print(want[i],W,H,len(r)/(W*H))
    c=len(r)//(W*H)
    if c in(1,3): png(W,H,c,r,f'{out}/{want[i]}.png')
    elif len(r)==0: pass
E
mkdir -p $TMPDIR/fig; python -I $TMPDIR/ex2.py paper/*.pdf $TMPDIR/fig; ls $TMPDIR/fig; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s01.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s09.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s25.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s26.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s30.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s31.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s23.png"
}
```

Result: no output.

## Prompt

[Image: original 1299x2052, displayed at 1266x2000. Multiply coordinates by 1.03 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s24.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s29.png"
}
```

Result: no output.

Result: no output.

**Message**

[Image: original 1289x2031, displayed at 1269x2000. Multiply coordinates by 1.02 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s02.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s12.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s06.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s07.png"
}
```

Result: no output.

**Agent**

Some images are off by one, so I still need S6, S9 and S12.

**Agent calls Bash**

```bash
sed -i "s/^want=.*/want={15:'t06',24:'t09'}/" $TMPDIR/ex2.py; python -I $TMPDIR/ex2.py paper/*.pdf $TMPDIR/fig
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s11.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s20.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/t06.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/t09.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python - <<'E'
import math
def p2(t,df):
    # numeric integration of t pdf
    c=math.gamma((df+1)/2)/math.sqrt(df*math.pi)/math.gamma(df/2)
    n=20000;h=abs(t)/n
    s=sum((c*(1+((i+.5)*h)**2/df)**(-(df+1)/2))*h for i in range(n))
    return 1-2*s
for z,v,p in [(.4838,.078,.0008),(.4086,.043,.0004),(.3029,.074,.0103),(.2803,.026,.0008),(.2631,.043,.0052),(.1823,.014,.0019),(-.1856,.015,.0018),(-.1908,.047,.0292),(-.1376,.006,.0007),(.1296,.025,.0388)]:
    print(z,p,round(p2(z/math.sqrt(v/9),8),4))
ps=[.0008,.0004,.0103,.0008,.0028,.0044,.0067,.0052,.0161,.0094,.0191,.0012,.0183,.0118,.0334,.0028,.0019,.0205,.0275,.0388,.0119,.0377,.0183,.0202,.0048,.0292,.0208,.0258,.0018,.0287,.0033,.0128,.0016,.0158,.0007,.0023,.0373]
ps.sort(); k=max(i+1 for i,p in enumerate(ps) if p<=.05*(i+1)/105); print(len(ps),'BH survivors',k,ps[k-1])
E
sed -n 60,150p claims/arbabi-2023.yaml; sed -n '/Establish what can be tested/,/### 2/p' docs/protocol.md | head -170
```

```
0.4838 0.0008 0.0008
0.4086 0.0004 0.0004
0.3029 0.0103 0.0102
0.2803 0.0008 0.0008
0.2631 0.0052 0.0052
0.1823 0.0019 0.0017
-0.1856 0.0018 0.0019
-0.1908 0.0292 0.0297
-0.1376 0.0007 0.0007
0.1296 0.0388 0.0394
37 BH survivors 16 0.0067
# Method details used throughout.
# - Contamination score. Methods, Microglial contamination score: (summed log2 CPM of 50 microglia
#   markers in the cell minus the median in dissociated cells of its type) over (the median in
#   reference microglia minus that in its type), floored at 0. The code (1-calculate-qc-metrics.Rmd)
#   uses patchseqtools calculatePatchSeqQCMetrics2 with the Lee et al. markers ("Macrophage" for
#   mouse) and then rescales the scores of each dataset to 0 to 1 (range01), a step the Methods do
#   not state. Claims use the paper's per-cell scores from the code repository at bb5c0e2 (the
#   paper's own values); recomputing them from the Allen counts with the repository's code is a
#   variant.
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/washington-2024.yaml <<'E'
# Claims for Washington, Shattuck, Steckel, ... Van der Linden & Keliris (2024), "Auditory cortical
# regions show resting-state functional connectivity with the default mode-like network in
# echolocating bats", PNAS, doi:10.1073/pnas.2306029121, tested on OpenNeuro ds005233.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, open access JATS from Europe PMC (PMC11228507), in
# paper/10.1073-pnas.2306029121.txt (Results, Discussion, Materials and Methods, legends of Figures 1
# to 4), and its supplement, SI Appendix (39 pages, Figures S1 to S33, Tables S1 to S3), in the same
# file. The figures S1, S2, S6 to S10, S12 to S14, S20, S23 to S26 and S29 to S31 were read as images
# from the supplement's PDF. No PDF of the main text was supplied, so main Figures 1 to 4 were read
# from their legends only; the values of Figure 3 are in the table of Figure S19. The reference list
# is empty in the text supplied, so methods given only by citation (refs. 26, 27, 45, 49, 50) were
# not followed to the papers cited.
#
# Code. The paper links no analysis code. It names the software: SPM12, the Geodesic Shooting
# Toolbox in SPM, and GIFT (https://icatb.sourceforge.net/) under MATLAB R2022b with default
# parameters. The GIFT version is not given.
#
# The dataset. OpenNeuro ds005233, "Bat rsfMRI", by its archive description holds resting-state and
# ultrasonic noise scans of the pale spear-nosed bat. The paper cites a different accession,
# OpenNeuro ds005229 (doi:10.18112/openneuro.ds005229.v1.0.0). This reader opened no data file. While
# confirming the target it did read the registry's own match note
# (papers/match/openneuro-ds005233.yaml), which says that ds005233 lacks some of the nine bats' scans
# and has no echolocation run. No criterion below was changed or set by that note.
#
# Data the paper used, as it reports them.
# - Nine pale spear-nosed bats (Phyllostomus discolor), five female, 40 plus or minus 3 g, under
#   medetomidine (0.025 mg/kg bolus, 0.050 mg/kg/h infusion). Bats 1 to 4 are male and 5 to 9 female
#   (Figure S20 legend). 7 T scanner.
# - Resting state, one run per bat. Gradient echo EPI, TR 2 s, TE 18 ms, 64 x 64 matrix, 30 x 30 mm
#   field of view, 10 slices of 0.8 mm with a 0.3 mm gap, 300 volumes, 10 min.
# - Ultrasonic noise ripples, one run per bat. Same sequence, 816 volumes, 27.2 min; 50 blocks of
#   noise (20 to 130 kHz, 10 ms on, 10 ms off, 70 dB SPL) of 16 s, each followed by 16 s of silence.
# - T2-weighted 3D RARE scans, 256 x 256 x 32; the study template is made from those of 13 bats.
# - Echolocation signals, block design, eight of the nine bats (Figure S31), acquisition not
#   described; the paper reserves the full analysis for later studies.
# - Delineations of cortex, subcortical structures and auditory cortex subfields, drawn by the
#   authors on the template after the atlas of Radtke-Schuller et al. (ref. 13). The paper does not
#   say where these masks can be had. Every claim on overlap with a named region needs them.
#
# Method details used throughout, cited by letter in the criteria.
# - P, preprocessing (Methods, Preprocessing and Registration). First five volumes removed; two-pass
#   realignment, to the first image and then to the mean; the mean image coregistered to the bat's
#   T2 scan; nonlinear normalization to the study template of 13 bats with SPM's Geodesic Shooting,
#   with a 0.8 mm FWHM Gaussian kernel. The voxel size of the normalized images is open; it cannot
#   be fixed from the paper, and the resolution of the template is a standard choice. Regression of
#   motion parameters is not mentioned, so none is applied.
# - I, networks (same section). Spatial group ICA in GIFT, Infomax, 15 components, default
#   parameters, voxel time courses detrended by the mean, the slope and period pi, 2 pi and 4 pi
#   sines and cosines, no other temporal filter. The random seed is a standard choice; since an
#   Infomax solution can depend on it, results from several seeds are shown. How a component gets its
#   label is only described ("labeled based on their spatial overlap", Results, paragraph 1;
#   "that best allowed them to be distinguished", Figure 2 legend). Open, with two readings.
#   (I-a) each label goes to the component whose per-region overlap best matches the bars of Figures
#   S1 to S15; (I-b) each label goes to the component whose peak lies where Figure 2A and the slice
#   planes of the Figure 4 legend put it. Labels are assigned one to one and before any time course
#   correlation is looked at.
# - T, extent of a network (Results, paragraph 1; Figure 2 and 4 legends). The percentage of a
#   region's voxels that the thresholded map covers, per hemisphere. The threshold behind the
#   percentages in Figures S1 to S15 is not given. Open, with two readings, the only thresholds the
#   paper prints for these maps. (T-a) Z = 2.0 (Figure 2B legend); (T-b) 1 (Figure 4 legend, "All ICA
#   maps and contrast maps are thresholded at T = 1").
# - F, correlations between networks (Results, paragraph 3; Figure 3; Figure S19). Pearson's r
#   between two components' time courses in each bat, Fisher transformed to Z, averaged over bats.
#   The test is not named. The table of Figure S19 fixes it. Its mean Z, variance and nine bats give
#   its printed P-values under a two-sided one-sample t test against zero (0.3029 with variance 0.074
#   gives 0.010; 0.2803 with 0.026 gives 0.0008). The FDR procedure is given by citation (ref. 26);
#   Benjamini-Hochberg at 0.05 over the 105 pairs keeps exactly the 16 starred correlations when
#   applied to the printed P-values, so it is used.
# - S, seed analysis (Results, paragraph 6; legends of Figures S23 and S24). Spherical ROIs of 4 mm
#   diameter centred on the peak voxels of the group maps; each bat's connectivity of the ACC ROI with
#   a target ROI and with control ROIs in the left and right cochlear nucleus (S23) or lateral
#   occipital cortex (S24). "Specific" means Z of 2.3 or more in the target and below 2.3 in the
#   control. No vascular or ventricle signal regression. How the individual Z is computed is open,
#   with two readings. (S-a) voxelwise regression of each bat's data on the mean time course of the
#   ACC ROI, the statistic converted to Z and averaged in the target ROI; (S-b) correlation of the
#   two ROI mean time courses, Fisher transformed and multiplied by the square root of the number of
#   volumes minus 3. Both give a Z for which 2.3 is p < 0.01 one-tailed, as the legend says.
# - G, block design (Results, paragraph 12; Figure 4 legend; Methods, Stimuli). SPM12, voxelwise
#   contrast of 50 noise blocks against 50 silence blocks, preprocessing P, cluster-level FWE
#   correction. The haemodynamic model, high-pass filter and noise model are not given; SPM12's
#   defaults are a standard choice. Two details are open. The group model: (G-a) a one-sample t test
#   over bats of the first-level contrast; (G-b) one fixed-effects model of all bats. The voxel
#   threshold that forms clusters: (V-a) p < 0.001 uncorrected, SPM12's default; (V-b) T = 1, the
#   threshold the Figure 4 legend prints for the contrast maps. The 816 volumes last 32 s longer than
#   100 blocks of 16 s. Methods, Stimuli, puts noise first in each pair; whether the extra 32 s comes
#   before or after the blocks is not said, and is taken from the recorded onsets if there are any,
#   otherwise both are run. Onsets are shifted by the five volumes removed.
# - Tolerances. For a mean correlation, the half width of the 95% interval that its printed variance
#   implies with nine bats (2.306 times the square root of variance over 9, rounded to two
#   decimals). For means over jack-knife runs, the printed SD. Everything else 10%.
#
# Inconsistencies in the paper, named in the claims they touch.
# - Methods, Preprocessing, says eight bats were used for rsfMRI; Animals, Results and every figure
#   say nine. Nine is taken as the paper's sample.
# - Results say Te-OC-IC falls below the seed threshold in 6 of 9 bats; Figure S23D shows 7.
# - Results say PCC-RSC-IC-Hpc is more connected to ACC than the cochlear nucleus is in all bats;
#   Figure S23A shows one bat at about -2.9, below its cochlear nucleus values.
# - The bats needed for Far-Left-AC are 1, 3, 4 and 9 in the Results; the Figure S28 legend repeats
#   the list of Quasi-Left-AC.
# - Results cite Figure S19 for the penetrance of LAPC and RAPC; the penetrance maps are Figure S18.
schema_version: 2
paper: doi:10.1073/pnas.2306029121
claims:
- id: fig2a-fifteen-networks
  statement: >-
    Group ICA of resting-state data from nine bats gives 15 networks, which cover cortical and
    subcortical structures; the two with the highest peak Z are midline cingulate networks, ACC
    (11.7) and PCC-RSC-IC-Hpc (11), followed by MidCC-Amy (6.8).
  source: Figure 2A and its legend; Results, paragraph 1
  quote: >-
    Fifteen maps of BOLD signal resulting from group independent component analysis (ICA) presented in
    order of peak voxel-wise Z-score ... 1. cingulate cortex–anterior (ACC; Z = 11.7); 2. cingulate
    cortex–posterior, retrosplenial cortex, inferior colliculus, and hippocampus (PCC-RSC-IC-Hpc; Z =
    11); 3. cingulate cortex–middle and amygdala (MidCC-Amy; Z = 6.8)
  expected:
  - quantity: peak voxel-wise Z of ACC
    value: 11.7
    tolerance: 1.17
  - quantity: peak voxel-wise Z of PCC-RSC-IC-Hpc
    value: 11
    tolerance: 1.1
  - quantity: peak voxel-wise Z of MidCC-Amy
    value: 6.8
    tolerance: 0.68
  criterion: >-
    Preprocessing P and networks I (header). The number of components is set to 15 by the method and is
    not a result. The networks are reproduced when each of the 15 labels can be given to a component
    of its own under reading I-a or I-b, with the peak in the region and hemisphere that names it.
    Reproduced when that holds and the three peak Z values are within tolerance; partially reproduced
    when ACC and PCC-RSC-IC-Hpc are found and have the two highest peaks, but other labels find no
    component or the values are outside tolerance; not reproduced otherwise. The paper gives no
    measure of a match, so the spatial match of every pair is shown.
- id: results-top-three-midline-bilateral
  statement: >-
    The three networks with the greatest statistical weights (ACC, PCC-RSC-IC-Hpc and MidCC-Amy) are
    largely bilateral and lie along the midline.
  source: Results, paragraph 2; Figures S1 to S3
  quote: >-
    The three networks with the greatest statistical weights (ACC, PCC-RSC-IC-Hpc, and MidCC-Amy) are
    notable for being largely bilateral and situated along the midline.
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Networks I, extent T. The paper judges this from the maps and gives no measure of bilaterality. For
    each of the three networks, the share of suprathreshold voxels in each hemisphere and the distance
    of the peak from the midline are computed, and set beside the same values for LAPC and RAPC, the
    networks the paper calls lateralized. Reproduced when, under readings T-a and T-b, each of the
    three has a smaller left to right imbalance and a peak nearer the midline than both LAPC and RAPC.
    That comparison is this file's operational form of the sentence and the outcome rests on it.
- id: results-hippocampus-most-networks
  statement: >-
    More networks intersect the hippocampus than any other structure; 12 of the 15 cover more than 5%
    of its voxels in both hemispheres.
  source: Results, paragraph 1; Figures S1 to S15
  quote: >-
    More networks intersected the hippocampus than any other structure. Specifically, greater than 5%
    of hippocampal voxels in both hemispheres were intersected by 12 of the 15 networks
  expected:
    quantity: networks covering more than 5% of hippocampal voxels in both hemispheres
    value: 12
    tolerance: 1.2
    unit: networks
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Networks I, extent T, with the authors' delineations (Figure 1). For each non-cortical structure,
    count the networks that cover more than 5% of its voxels in both hemispheres (Results, paragraph
    1). Reproduced when, under T-a or T-b, the count for the hippocampus is within tolerance and no
    other non-cortical structure has a higher one.
- id: results-cingulate-most-cortical
  statement: >-
    Among cortical regions the cingulate cortex is included most often, with more than 5% bilateral
    overlap in 10 of the 15 networks, followed by parietal (eight) and occipital cortex (seven).
  source: Results, paragraph 2; Figures S1 to S15
  quote: >-
    ICA networks included the cingulate cortex most often, having >5% bilateral overlap with 10 out of
    15 networks ... Other cortical regions commonly included in resting-state networks were the
    parietal (eight networks: ... occipital (seven networks:
  expected:
  - quantity: networks with more than 5% bilateral overlap with cingulate cortex
    value: 10
    tolerance: 1
    unit: networks
  - quantity: networks with more than 5% bilateral overlap with parietal cortex
    value: 8
    tolerance: 0.8
    unit: networks
  - quantity: networks with more than 5% bilateral overlap with occipital cortex
    value: 7
    tolerance: 0.7
    unit: networks
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Networks I, extent T, with the authors' delineations (Figure 1), counting networks that cover more
    than 5% of a cortical region in both hemispheres. Reproduced when, under T-a or T-b, the three
    counts are within tolerance and cingulate cortex has the highest count; partially reproduced when
    cingulate cortex has the highest count but a count is outside tolerance.
- id: fig2b-dmln-node-overlap
  statement: >-
    ACC covers more than 60% of the cingulate cortex and at least 20% of the retrosplenial cortex in
    both hemispheres, and PCC-RSC-IC-Hpc overlaps the retrosplenial, posterior parietal, occipital and
    cingulate cortices, so that together they sit where a default mode-like network would.
  source: Results, paragraph 5; Figure 2B; Figures S1 and S2
  quote: >-
    Bilaterally, ACC overlaps with > 60% of voxels in the cingulate cortex and ≥ 20% of voxels in the
    retrosplenial cortex, with the remaining voxels largely residing in adjacent areas.
    PCC-RSC-IC-Hpc overlaps the retrosplenial, posterior parietal, occipital, and cingulate cortices.
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Networks I, extent T, with the authors' delineations (Figure 1). Reproduced when, under T-a or T-b,
    ACC covers more than 60% of cingulate and at least 20% of retrosplenial voxels in each hemisphere,
    and PCC-RSC-IC-Hpc covers more than 5% (the cut the Results use for an overlap) of each of the four
    regions named, in each hemisphere. Each bound is widened by 10% of itself. Partially reproduced
    when only one of the two networks meets its part.
- id: figs18-penetrance
  statement: >-
    All nine bats contribute to the peak loci of 10 of the 15 networks; eight contribute to IC-SC,
    Te-OC-IC, RAPC and MGB-Dien, and seven to CG-CN-LL.
  source: Results, paragraph 2; Figure S18
  quote: >-
    the time courses of prominent loci in all bats (9/9) contributed to the prominent loci of BOLD
    signal in 10 out of 15 networks, with the exceptions being IC-SC (N = 8/9 contributing bats),
    Te-OC-IC (N = 8/9 contributing bats), RAPC (N = 8/9 contributing bats), MGB-Dien (N = 8/9
    contributing bats), and CG-CN-LL (N = 7/9 contributing bats)
  expected:
    quantity: networks whose peak locus has a contribution from every bat
    value: 10
    tolerance: 1
    unit: networks
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Networks I. The penetrance map counts, at each voxel, the bats whose own map of the network passes a
    threshold (Figure S18 legend). That threshold is not given. Open, with the readings of T applied to
    each bat's back-reconstructed map, Z = 2.0 (T-a) and 1 (T-b). The value of a network is the maximum
    of its penetrance map at the peak locus of the group map. Reproduced when, under T-a or T-b, the
    number of networks reached by every bat is within tolerance and no network is reached by fewer than
    seven of nine bats.
- id: tables1-tsnr
  statement: >-
    The temporal signal-to-noise ratio over the whole brain averages 139.74 across the nine bats (SD
    26.00), from 98.56 in Bat 9 to 166.18 in Bat 1.
  source: Table S1, column brainmask; cited in Results, paragraph 2
  inferred: >-
    Numbers from Table S1; the Results only say that the table shows the tSNR of the whole brain and of
    each network.
  expected:
    quantity: whole-brain tSNR of the resting-state data, mean over bats
    value: 139.74
    tolerance: 26.0
  criterion: >-
    Results, paragraph 2, says the whole-brain tSNR is taken "in raw data signal". For each bat, the
    mean over time divided by the SD over time at each voxel of the raw resting-state series, averaged
    over a brain mask. The formula is the standard definition of tSNR, which the paper does not write
    out. Open is whether the first five volumes are left out; both are run. The tolerance is the
    printed SD over bats. Reproduced when the mean is within tolerance under both. Per-bat values are
    shown beside the table's.
- id: fig3-correlation-counts
  statement: >-
    Among the 105 pairs of networks, 24 time course correlations are positive and 13 negative at
    uncorrected P < 0.05, and 10 positive and six negative survive FDR correction.
  source: Results, paragraph 3; Figure 3; Figure S19
  quote: >-
    At an uncorrected 95% CI ( P < 0.05), there are 24 positive and 13 negative correlations between
    network time courses. Following previously outlined statistical correction procedures ( 26 ), 10
    positive ... and six negative ... correlations are reported as significant based on FDR correction.
  expected:
  - quantity: positive correlations at P < 0.05 uncorrected
    value: 24
    tolerance: 2.4
    unit: pairs
  - quantity: negative correlations at P < 0.05 uncorrected
    value: 13
    tolerance: 1.3
    unit: pairs
  - quantity: positive correlations surviving FDR
    value: 10
    tolerance: 1
    unit: pairs
  - quantity: negative correlations surviving FDR
    value: 6
    tolerance: 0.6
    unit: pairs
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Correlations F on the networks of I. Reproduced when all four counts are within tolerance; partially
    reproduced when positive correlations outnumber negative ones at both levels but a count is outside
    tolerance. How many of the paper's 16 starred pairs are found again is shown.
- id: fig3-acc-pcc-rsc-connectivity
  statement: >-
    The two midline networks proposed as the anterior and posterior nodes of the bat's default mode-like
    network, ACC and PCC-RSC-IC-Hpc, are positively correlated (Z = 0.3029, P = 0.01 uncorrected), a
    correlation that does not survive FDR correction.
  source: Results, paragraphs 4 and 5; Figure 3; Figure S19, entry +3
  quote: >-
    some mean correlations with relatively high magnitudes do not survive FDR due to population variance.
    Indeed, mean time course correlations with one of the strongest positive (ACC↔PCC-RSC-IC-Hpc, Z =
    0.3029; P = 0.01)
  statistics:
  - test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.0103
    n: 9 bats
  expected:
    quantity: mean Fisher Z, ACC with PCC-RSC-IC-Hpc
    value: 0.3029
    tolerance: 0.21
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Correlations F. Reproduced when the mean Z is positive and within tolerance and P < 0.05 uncorrected.
    Partially reproduced when the mean is positive and within tolerance but P is 0.05 or more. Whether
    the pair survives FDR is shown and does not decide.
- id: fig3-acc-lapc-connectivity
  statement: >-
    ACC, the anterior node, is positively correlated with the left auditory and parietal network LAPC (Z
    = 0.2803, P = 0.0008), and the correlation survives FDR correction.
  source: Results, paragraph 8; Figure 3; Figure S19, entry +4
  quote: >-
    the highly significant ACC time course correlation with LAPC (ACC↔LAPC, Z = 0.2803; P = 0.0008*)
    makes LAPC’s lack of a correlation with RAPC all the more surprising
  statistics:
  - test: test of the mean Fisher Z over bats against zero (not named)
    p: 0.0008
    corrected: survives FDR at Q < 0.05; the P-value is uncorrected
    n: 9 bats
  expected:
    quantity: mean Fisher Z, ACC with LAPC
    value: 0.2803
    tolerance: 0.12
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Correlations F. Reproduced when the mean Z is within tolerance and the pair survives FDR over the 105
    pairs. Partially reproduced when the mean is positive with P < 0.05 uncorrected but either
    condition fails.
- id: fig3-rapc-no-connectivity
  statement: >-
    The right auditory and parietal network RAPC is not correlated with its left counterpart LAPC (Z =
    0.0109, P = 0.84), nor with either node of the default mode-like network (ACC, Z = 0.0512, P = 0.56;
    PCC-RSC-IC-Hpc, Z = 0.0337, P = 0.57).
  source: Results, paragraph 8; Figure 3
  quote: >-
    makes LAPC’s lack of a correlation with RAPC all the more surprising (RAPC↔LAPC, Z = 0.0109; P =
    0.84). Likewise, RAPC correlates with neither ACC (ACC↔RAPC, Z = 0.0512; P = 0.56) nor
    PCC-RSC-IC-Hpc (RAPC↔PCC-RSC-IC-Hpc, Z = 0.0337; P = 0.57).
  statistics:
  - about: RAPC with LAPC
    test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.84
    n: 9 bats
  - about: RAPC with ACC
    test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.56
    n: 9 bats
  - about: RAPC with PCC-RSC-IC-Hpc
    test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.57
    n: 9 bats
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    A claim of absence, judged on the paper's test, correlations F at uncorrected P < 0.05. Reproduced when
    none of the three pairs is significant; not reproduced when any is. The mean Z of each pair and its
    95% interval are given either way.
- id: fig3-dmln-left-over-right
  statement: >-
    The anterior node's connectivity favours the left auditory and parietal network, since ACC correlates
    with LAPC and not with its near homologue RAPC.
  source: Discussion, paragraph 4; Results, paragraph 8; Figure 3
  quote: >-
    A more revelatory finding was the ACC network’s preferential connectivity to the LAPC network relative
    to RAPC.
  depends_on:
  - fig2a-fifteen-networks
  - fig3-acc-lapc-connectivity
  - fig3-rapc-no-connectivity
  criterion: >-
    The paper rests the preference on one correlation being significant and the other not, and reports no
    test of the difference. Correlations F. Reproduced when ACC with LAPC has P < 0.05 uncorrected and a
    higher mean Z than ACC with RAPC, which has P of 0.05 or more. A paired two-sided t test over bats of
    the two Z values is shown as a variant and does not decide, as the paper does not make it.
- id: fig3-strongest-correlations
  statement: >-
    The strongest positive correlation between networks is that of PCC-RSC-IC-Hpc with IC-SC (Z = 0.4838),
    followed by ACC with PCC-PPC-RAC (Z = 0.4086); both survive FDR correction.
  source: Results, paragraph 7; Figure 3; Figure S19, entries +1 and +2
  quote: >-
    The strongest positive internetwork connection observed in our study was PCC-RSC-IC-Hpc↔IC-SC (Z =
    0.4838; P = 0.0008*) followed by ACC↔PCC-PPC-RAC (Z = 0.4086; P = 0.0004*).
  statistics:
  - about: PCC-RSC-IC-Hpc with IC-SC
    test: test of the mean Fisher Z over bats against zero (not named)
    p: 0.0008
    corrected: survives FDR at Q < 0.05; the P-value is uncorrected
    n: 9 bats
  - about: ACC with PCC-PPC-RAC
    test: test of the mean Fisher Z over bats against zero (not named)
    p: 0.0004
    corrected: survives FDR at Q < 0.05; the P-value is uncorrected
    n: 9 bats
  expected:
  - quantity: mean Fisher Z, PCC-RSC-IC-Hpc with IC-SC
    value: 0.4838
    tolerance: 0.21
  - quantity: mean Fisher Z, ACC with PCC-PPC-RAC
    value: 0.4086
    tolerance: 0.16
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Correlations F. Reproduced when these are the two highest mean Z values of the 105 pairs, both within
    tolerance and surviving FDR. Partially reproduced when both are within tolerance with P < 0.05
    uncorrected but the ranking or FDR fails.
- id: fig3-dmln-auditory-networks
  statement: >-
    Both nodes of the default mode-like network are positively correlated with the other networks that hold
    temporal and parietal-temporal cortex. PCC-RSC-IC-Hpc correlates with PCC-PPC-RAC (0.2782) and
    BG-Hpc-LAC (0.2631), and ACC with BG-Hpc-LAC (0.1881), all surviving FDR; ACC with IC-SC (0.1284)
    is significant uncorrected.
  source: Results, paragraph 7; Figure 3; Figure S19, entries +6, +8, +16 and +21
  quote: >-
    The PCC-RSC-IC-Hpc↔PCC-PPC-RAC (Z = 0.2782; P = 0.0044*) and PCC-RSC-IC-Hpc↔BG-Hpc-LAC (Z = 0.2631; P
    = 0.0052*) underscore the posterior DMLN node’s connectivity with networks containing both left- and
    right-lateralized posterior-temporal cortices. Likewise, ACC↔IC-SC (Z = 0.1284; P = 0.01) and
    ACC↔BG-Hpc-LAC (Z = 0.1881; P = 0.0028*)
  statistics:
  - about: PCC-RSC-IC-Hpc with PCC-PPC-RAC
    test: test of the mean Fisher Z over bats against zero (not named)
    p: 0.0044
    corrected: survives FDR at Q < 0.05; the P-value is uncorrected
    n: 9 bats
  - about: PCC-RSC-IC-Hpc with BG-Hpc-LAC
    test: test of the mean Fisher Z over bats against zero (not named)
    p: 0.0052
    corrected: survives FDR at Q < 0.05; the P-value is uncorrected
    n: 9 bats
  - about: ACC with BG-Hpc-LAC
    test: test of the mean Fisher Z over bats against zero (not named)
    p: 0.0028
    corrected: survives FDR at Q < 0.05; the P-value is uncorrected
    n: 9 bats
  - about: ACC with IC-SC
    test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.0119
    n: 9 bats
  expected:
  - quantity: mean Fisher Z, PCC-RSC-IC-Hpc with PCC-PPC-RAC
    value: 0.2782
    tolerance: 0.16
  - quantity: mean Fisher Z, PCC-RSC-IC-Hpc with BG-Hpc-LAC
    value: 0.2631
    tolerance: 0.16
  - quantity: mean Fisher Z, ACC with BG-Hpc-LAC
    value: 0.1881
    tolerance: 0.1
  - quantity: mean Fisher Z, ACC with IC-SC
    value: 0.1284
    tolerance: 0.09
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Correlations F. Reproduced when all four means are within tolerance with P < 0.05 uncorrected, and the
    three starred pairs survive FDR. Partially reproduced when at least two of the four are positive with
    P < 0.05 uncorrected.
- id: fig3-pcc-rsc-lapc
  statement: >-
    The posterior node PCC-RSC-IC-Hpc has a moderate correlation with LAPC (Z = 0.1296, P = 0.039
    uncorrected).
  source: Results, paragraph 8; Figure 3; Figure S19, entry +20
  quote: >-
    MidCC-Amy spatially overlaps the likely posterior DMLN node PCC-RSC-IC-Hpc, which has a moderate degree
    of connectivity with LAPC (PCC-RSC-IC-Hpc↔LAPC, Z = 0.1296; P = 0.039).
  statistics:
  - test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.039
    n: 9 bats
  expected:
    quantity: mean Fisher Z, PCC-RSC-IC-Hpc with LAPC
    value: 0.1296
    tolerance: 0.12
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Correlations F. Reproduced when the mean Z is within tolerance and P < 0.05 uncorrected. Partially
    reproduced when the mean is positive and within tolerance but P is 0.05 or more.
- id: fig3-midcc-amy-correlations
  statement: >-
    MidCC-Amy correlates positively with LAPC (0.1823, surviving FDR), more weakly with RAPC (0.1451) and
    BG (0.1185), and negatively with IC-SC (-0.1856, surviving FDR).
  source: Results, paragraph 8; Figure 3; Figure S19, entries +17, +19, +22 and -5
  quote: >-
    LAPC positively correlates with MidCC-Amy (MidCC-Amy↔LAPC, Z = 0.1823; P = 0.0019*), a midline network
    which had only moderate positive correlations with RAPC (MidCC-Amy↔RAPC, Z = 0.1451; P = 0.028) and BG
    (MidCC-Amy↔BG, Z = 0.1185; P = 0.038) and a strong negative correlation with IC-SC (MidCC-Amy↔IC-SC, Z
    = −0.1856; P = 0.0018*).
  statistics:
  - about: MidCC-Amy with LAPC
    test: test of the mean Fisher Z over bats against zero (not named)
    p: 0.0019
    corrected: survives FDR at Q < 0.05; the P-value is uncorrected
    n: 9 bats
  - about: MidCC-Amy with RAPC
    test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.028
    n: 9 bats
  - about: MidCC-Amy with BG
    test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.038
    n: 9 bats
  - about: MidCC-Amy with IC-SC
    test: test of the mean Fisher Z over bats against zero (not named)
    p: 0.0018
    corrected: survives FDR at Q < 0.05; the P-value is uncorrected
    n: 9 bats
  expected:
  - quantity: mean Fisher Z, MidCC-Amy with LAPC
    value: 0.1823
    tolerance: 0.09
  - quantity: mean Fisher Z, MidCC-Amy with RAPC
    value: 0.1451
    tolerance: 0.12
  - quantity: mean Fisher Z, MidCC-Amy with BG
    value: 0.1185
    tolerance: 0.11
  - quantity: mean Fisher Z, MidCC-Amy with IC-SC
    value: -0.1856
    tolerance: 0.09
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Correlations F. Reproduced when all four means are within tolerance with P < 0.05 uncorrected, and the
    pairs with LAPC and IC-SC survive FDR. Partially reproduced when the pairs with LAPC and IC-SC have
    the paper's signs with P < 0.05 uncorrected but another condition fails.
- id: fig3-left-networks-not-interconnected
  statement: >-
    The right-lateralized PCC-PPC-RAC is more strongly correlated with the left-lateralized BG-Hpc-LAC
    (0.2336) and LAPC (0.1897) than those two are with each other (-0.0196, P = 0.80).
  source: Results, paragraph 7; Figure 3
  quote: >-
    the right lateralized PCC-PPC-RAC network displays greater connectivity to both the BG-Hpc-LAC
    (PCC-PPC-RAC↔BG-Hpc-LAC, Z = 0.2336; P = 0.02) and LAPC (PCC-PPC-RAC↔LAPC, Z = 0.1897; P = 0.03)
    networks than these left-lateralized networks show with each other (BG-Hpc-LAC↔LAPC, Z = −0.0196; P =
    0.80).
  statistics:
  - about: PCC-PPC-RAC with BG-Hpc-LAC
    test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.02
    n: 9 bats
  - about: PCC-PPC-RAC with LAPC
    test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.03
    n: 9 bats
  - about: BG-Hpc-LAC with LAPC
    test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.8
    n: 9 bats
  expected:
  - quantity: mean Fisher Z, PCC-PPC-RAC with BG-Hpc-LAC
    value: 0.2336
    tolerance: 0.18
  - quantity: mean Fisher Z, PCC-PPC-RAC with LAPC
    value: 0.1897
    tolerance: 0.17
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Correlations F. Reproduced when both PCC-PPC-RAC pairs are within tolerance with P < 0.05 uncorrected,
    BG-Hpc-LAC with LAPC has P of 0.05 or more, and its mean Z is below both. Partially reproduced when
    only the ordering of the three means holds.
- id: fig3-cgcn-mgb-negative
  statement: >-
    Correlations that involve the CG-CN-LL or MGB-Dien networks are, on average, negative.
  source: Results, paragraph 4; Figure 3; Figure S19
  quote: >-
    any correlations that include the CG-CN-LL or MGB-Dien component networks are, on average, negative
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Correlations F. The sentence speaks of "all 37 correlations", those at P < 0.05 uncorrected, and
    can be read as (a) the mean of the correlations with P < 0.05 that involve each network, or (b) the
    mean over all 14 pairs of each network. (In the table of Figure S19 one significant pair of
    MGB-Dien, with RAPC, is positive, so the sentence is about the average.) Reproduced when, under (a) or
    (b), the mean is below zero for both networks; partially reproduced when it is for one.
- id: figs23a-seed-pcc-rsc
  statement: >-
    In a seed-based analysis PCC-RSC-IC-Hpc is specifically connected with the peak of ACC in five of nine
    bats (average Z = 2.83), more strongly than the cochlear nucleus is.
  source: Results, paragraph 6; Figure S23A
  quote: >-
    PCC-RSC-IC-Hpc has consistently stronger connectivity with an ROI centered on the peak voxel location
    of ACC than with a subcortical, auditory-stimulus-driven structure (i.e., cochlear nucleus, see below)
    in all bats and passes the “specific functional connectivity threshold” (Z thresh =2.3) established for
    anterior–posterior DMLN node connectivity in ref. 27 in 5/9 bats (average Z PCC-RSC-IC-Hpc =2.83
  expected:
  - quantity: average Z between the ACC and PCC-RSC-IC-Hpc ROIs
    value: 2.83
    tolerance: 0.283
  - quantity: bats with specific connectivity
    value: 5
    tolerance: 0.5
    unit: of 9 bats
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Seed analysis S, control in the left and right cochlear nucleus. Reproduced when, under S-a or S-b, the
    average Z and the count of bats are within tolerance. Partially reproduced when the average Z is 2.3
    or more, with the mean of the cochlear nucleus below 2.3, but a value is outside tolerance. "In all
    bats" is shown per bat and does not decide, as Figure S23A itself has one bat (target about -2.9)
    where it fails.
- id: figs23b-seed-midcc-amy
  statement: >-
    MidCC-Amy is specifically connected with the ROI at the peak of ACC in seven of nine bats (average Z =
    4.03), although its network time course does not correlate with that of ACC.
  source: Results, paragraph 6; Figure S23B; Figure 3
  quote: >-
    its time course significantly correlates with the ROI centered on ACC’s peak voxel location in 7/9 bats
    (average Z MidCC-Amy = 4.03; SI Appendix , Fig. S23 B ). However, MidCC-Amy shows no correlation with
    voxels across the entire ACC network
  expected:
  - quantity: average Z between the ACC and MidCC-Amy ROIs
    value: 4.03
    tolerance: 0.403
  - quantity: bats with specific connectivity
    value: 7
    tolerance: 0.7
    unit: of 9 bats
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Seed analysis S, control in the cochlear nucleus, and correlations F for the pair ACC with MidCC-Amy.
    Reproduced when, under S-a or S-b, the average Z and the count are within tolerance and the network
    correlation has P of 0.05 or more. Partially reproduced when the average Z is 2.3 or more but another
    condition fails.
- id: figs23cd-seed-below-threshold
  statement: >-
    PCC-PPC-RAC and Te-OC-IC fall below the threshold for specific connectivity with the peak of ACC in
    most bats (average Z = 0.66 and 1.32).
  source: Results, paragraph 6; Figure S23C and S23D
  quote: >-
    its connectivity with the ROI centered on ACC’s peak voxel location falls below the anterior–posterior
    DMLN connectivity threshold in the seed-based analysis in 8/9 bats (average Z PCC-PPC-RAC = 0.66 ...
    Te-OC-IC’s connectivity to an ROI in ACC also falls below the anterior–posterior DMLN connectivity
    threshold in the seed-based analysis in 6/9 bats (average Z Te-OC-IC = 1.32
  expected:
  - quantity: average Z between the ACC and PCC-PPC-RAC ROIs
    value: 0.66
    tolerance: 0.066
  - quantity: average Z between the ACC and Te-OC-IC ROIs
    value: 1.32
    tolerance: 0.132
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Seed analysis S, control in the cochlear nucleus. Bats below 2.3 are 8 of 9 for PCC-PPC-RAC. For
    Te-OC-IC the readings are 6 of 9 (Results) and 7 of 9 (the points of Figure S23D). Reproduced when,
    under S-a or S-b, both averages are within tolerance and the counts are 8, and 6 or 7. Partially
    reproduced when both averages are below 2.3 and most bats are below it for both networks, but a
    value differs.
- id: figs23e-seed-overlap
  statement: >-
    Among ROIs placed where posterior networks overlap, the one between MidCC-Amy and PCC-RSC-IC-Hpc is the
    most specifically connected with ACC, passing the threshold in seven of nine bats (average Z = 4.25).
  source: Results, paragraph 6; Figure S23E to S23H
  quote: >-
    The most specific connectivity between ACC and overlapping posterior networks was between MidCC-Amy and
    PCC-RSC-IC-Hpc passes the specific connectivity threshold in 7/9 bats (average Z
    MidCC-Amy/PCC-RSC-IC-Hpc = 4.25
  expected:
  - quantity: average Z between the ACC ROI and the MidCC-Amy and PCC-RSC-IC-Hpc overlap ROI
    value: 4.25
    tolerance: 0.425
  - quantity: bats with specific connectivity
    value: 7
    tolerance: 0.7
    unit: of 9 bats
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Seed analysis S, with 4 mm ROIs "centered on the overlaps" (Figure S23 legend) of networks 2 and 3, 2
    and 7, 3 and 7, and 2, 3 and 7. How the centre of an overlap is found is open, with two readings: the
    centre of mass of the voxels in all the thresholded maps (T-a and T-b), or the voxel where their
    lowest Z is highest. Reproduced when, under one combination of readings, the average Z and count for
    networks 2 and 3 are within tolerance and that average is the highest of the four. Partially
    reproduced when it is 2.3 or more but a condition fails.
- id: figs24-seed-occipital-control
  statement: >-
    The seed-based result is much the same when the control ROI is in lateral occipital (visual) cortex and
    not in the cochlear nucleus.
  source: Results, paragraph 6; Figure S24
  quote: >-
    Comparable levels of connectivity emerge in all of the ROIs above when we replace our subcortical
    control structure (i.e., cochlear nucleus) with a cortical one (i.e., lateral visual cortex
  depends_on:
  - figs23a-seed-pcc-rsc
  - figs23b-seed-midcc-amy
  - figs23cd-seed-below-threshold
  criterion: >-
    Seed analysis S with controls in the left and right lateral occipital cortex, clear of every network
    (Figure S24 legend). The exact position of the control ROI is not given, so results for the centre of
    the region's lateral part are shown with neighbouring positions. The Figure S24 legend counts bat and
    side comparisons, 18 per network. Reproduced when at least 9 of the 18 comparisons are specific for
    PCC-RSC-IC-Hpc and for MidCC-Amy (the legend's 9 of 18 for the first and 13 of 18 for the second), and
    fewer than 9 are for PCC-PPC-RAC and Te-OC-IC. Partially reproduced when that holds for three of the
    four networks.
- id: figs6-s7-s12-lateralized-networks
  statement: >-
    IC-SC and BG-Hpc-LAC contain more of the left than of the right parietal-temporal cortex (BG-Hpc-LAC
    also more of the left temporal cortex), and PCC-PPC-RAC more of the right.
  source: Results, paragraph 7; Figures S6, S7 and S12
  quote: >-
    The IC-SC contains left more so than right parietal-temporal cortex ( SI Appendix , Fig. S6 ), whereas
    PCC-PPC-RAC contains the right parietal-temporal cortex to a greater extent than its left homologue (
    SI Appendix , Fig. S7 ). The BG-Hpc-LAC network contains both parietal-temporal and temporal cortices
    on the left more so than those on the right
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Networks I, extent T, with the authors' delineations (Figure 1). Compare the percentage of the left and
    right parietal-temporal cortex each network covers, and of the temporal cortex for BG-Hpc-LAC.
    Reproduced when all four differences have the paper's direction under T-a and T-b. Partially reproduced
    when at least three do.
- id: figs9-s13-homologous-networks
  statement: >-
    LAPC and RAPC hold largely homologous parts of the parietal, posterior parietal and parietal-temporal
    cortices in the left and right hemispheres, yet each contains more of the medial geniculate body (MGB)
    of the opposite side.
  source: Results, paragraph 8; Figures S9 and S13
  quote: >-
    LAPC and RAPC contain largely homologous portions of the parietal, posterior parietal, and
    parietal-temporal cortices in the left and right hemispheres, respectively. Surprisingly, LAPC and RAPC
    each contained a greater portion of the MGB contralateral to their predominant cortical representations
    (i.e., more right MGB in LAPC and more left MGB in RAPC).
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Networks I, extent T, with the authors' delineations (Figure 1). Reproduced when, under T-a and T-b,
    LAPC covers more of the left than the right and RAPC more of the right than the left for each of the
    three cortical regions, LAPC covers more of the right than the left MGB, and RAPC more of the left
    than the right. Partially reproduced when the cortical part or the MGB part holds alone.
- id: figs25-auditory-subfields
  statement: >-
    LAPC covers over 35 percentage points more of the posterior dorsal field (PDF) of the auditory cortex
    on the left than on the right, and RAPC covers little of the left anterior and posterior dorsal
    fields.
  source: Results, paragraph 9; Figure S25B and S25C
  quote: >-
    LAPC intersects >35% more voxels within PDF on the left than on the right. RAPC intersects relatively
    few ADF or PDF voxels on the left
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Networks I, extent T, with the authors' auditory subfields (Figure 1; Figure S25A). ">35% more" is read
    as a difference in the percentage of PDF covered, since the bars of Figure S25B are at about 54% on the
    left and 19% on the right. Reproduced when, under T-a or T-b, that difference is above 31.5 points (35
    less 10%) and RAPC covers less of ADF and of PDF on the left than on the right. Partially reproduced
    when only one part holds.
- id: figs26-icsc-pdf
  statement: >-
    IC-SC contains about twice as much of the left as of the right posterior dorsal field of the auditory
    cortex.
  source: Results, paragraph 9; Figure S26, bottom
  quote: >-
    the IC-SC component contains more of auditory cortex subregion PDF in the left than right hemisphere by
    a factor of two
  expected:
    quantity: percentage of left PDF over percentage of right PDF covered by IC-SC
    value: 2
    tolerance: 0.4
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Networks I, extent T, with the authors' auditory subfields. The bars of Figure S26 are at about 32% and
    13.5%, a ratio of 2.4, which the text rounds to two; the tolerance is widened to include it.
    Reproduced when the ratio is within tolerance under T-a or T-b; partially reproduced when the left
    share is larger but the ratio is outside.
- id: figs27-jackknife-eleven-networks
  statement: >-
    Eleven of the 15 networks emerge in all nine jack-knife runs of the ICA, each leaving out one bat.
  source: Results, paragraph 10; Figure S27; Methods, Iterative Jack-Knife Independent Components Analysis
  quote: >-
    Over 70% (11/15) of the ICA networks emerged across all nine jack-knife iterations
  expected:
    quantity: networks that emerge in all nine runs
    value: 11
    tolerance: 1.1
    unit: of 15 networks
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Nine further ICAs, each without one bat, with the procedure of I (Methods, Iterative Jack-Knife). The
    paper does not say what counts as a network emerging. Open, with two readings: (a) the run has a
    component that gets the network's label by rule I-a or I-b; (b) the run has a component whose
    thresholded map (T-a, T-b) covers the peak locus of the nine-bat map, as the penetrance maps of
    Figure S27 count it. Reproduced when, under one reading, the count is within tolerance and ACC,
    PCC-RSC-IC-Hpc, LAPC and BG-Hpc-LAC are among the networks. Partially reproduced when the count is
    outside tolerance but ACC, PCC-RSC-IC-Hpc and LAPC emerge in every run.
- id: figs28-jackknife-unstable-networks
  statement: >-
    Four networks do not emerge in every jack-knife run, L-Hpc-MGB (7 of 9), RAPC (7), IC-SC (6) and
    PCC-PPC-RAC (6), and three others appear in some runs, two of them left auditory (Quasi-Left-AC, 5;
    Far-Left-AC, 4) and Hpc-OC (1).
  source: Results, paragraph 10; Figure S28
  quote: >-
    the four networks that did not emerge in each ICA iteration were L-Hpc-MGB (7/9; required inclusion of
    Bats 1 and 4), RAPC (7/9; required inclusion of Bats 3 and 4), IC-SC (6/9; required inclusion of Bats 3,
    5, and 6), and PCC-PPC-RAC (6/9; required inclusion of Bats 1, 2, and 9) ... We have named these
    networks Quasi-Left-AC (5/9; ... Far-Left-AC (4/9; ... and Hpc-OC (1/9;
  expected:
  - quantity: runs with L-Hpc-MGB
    value: 7
    tolerance: 0.7
    unit: of 9 runs
  - quantity: runs with RAPC
    value: 7
    tolerance: 0.7
    unit: of 9 runs
  - quantity: runs with IC-SC
    value: 6
    tolerance: 0.6
    unit: of 9 runs
  - quantity: runs with PCC-PPC-RAC
    value: 6
    tolerance: 0.6
    unit: of 9 runs
  depends_on:
  - figs27-jackknife-eleven-networks
  criterion: >-
    The runs and the two readings of "emerge" of figs27-jackknife-eleven-networks. Reproduced when, under one
    reading, the four counts are within tolerance and at least one left-lateralized auditory network that
    is not among the 15 appears in a run without RAPC, IC-SC, PCC-PPC-RAC or L-Hpc-MGB. Partially
    reproduced when each of the four is missing from at least one run but a count differs. The three
    added networks are identified from the maps of Figure S28, and which runs they appear in is shown.
- id: tables3-jackknife-dmln-lapc-robust
  statement: >-
    Two connections are significant (P < 0.05 uncorrected) in every jack-knife run, ACC with PCC-RSC-IC-Hpc
    (mean Z = 0.320, mean P = 0.014) and ACC with LAPC (mean Z = 0.271, mean P = 0.003).
  source: Results, paragraph 11; Table S3
  quote: >-
    two had mean p-values that never exceeded P < 0.05 across all nine “jack knife” iterations (i.e.,
    significant across all exclusions): ACC↔PCC-RSC-IC-Hpc (mean Z-Score = 0.320 ± 0.044; mean P = 0.014 ±
    0.010) and ACC↔LAPC (mean Z-Score = 0.271 ± 0.038; mean P = 0.003 ± 0.002)
  statistics:
  - about: ACC with PCC-RSC-IC-Hpc, mean P over nine runs
    test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.014
    n: 8 bats per run, 9 runs
  - about: ACC with LAPC, mean P over nine runs
    test: test of the mean Fisher Z over bats against zero (not named; uncorrected)
    p: 0.003
    n: 8 bats per run, 9 runs
  expected:
  - quantity: mean over runs of the mean Fisher Z, ACC with PCC-RSC-IC-Hpc
    value: 0.32
    tolerance: 0.044
  - quantity: mean over runs of the mean Fisher Z, ACC with LAPC
    value: 0.271
    tolerance: 0.038
  depends_on:
  - figs27-jackknife-eleven-networks
  criterion: >-
    Correlations F in each of the nine jack-knife runs. Reproduced when both connections have P < 0.05
    uncorrected in every run and both means are within tolerance. Partially reproduced when that holds for
    one connection, or when both are significant in every run but a mean is outside tolerance.
- id: figs29-jackknife-eight-connections
  statement: >-
    Across the 11 stable networks the eight strongest connections over the jack-knife runs join the default
    mode-like nodes with one another and with left auditory and parietal networks; only MidCC-Amy with
    LAPC and PCC-RSC-IC-Hpc with SC-CG-Hpc miss P < 0.05 in more than one run.
  source: Results, paragraph 11; Figure S29; Table S3
  quote: >-
    The strongest, most significant eight correlations across the consistent 11/15 ICA networks included
    connections between potential DMLN nodes ... and connections between DMLN nodes and left
    auditory/parietal cortical networks ... The P -values of only two out of eight connections exceeded a P
    < 0.05 threshold in more than one jack-knife iteration
  depends_on:
  - figs27-jackknife-eleven-networks
  criterion: >-
    Correlations F in each jack-knife run, for the 55 pairs of the 11 networks, with Z and P averaged over
    runs (Figure S29 and Table S3 legends). The eight are the pairs with mean P < 0.05 in Figure S29.
    Reproduced when at least seven of the paper's eight pairs have mean P < 0.05, no more than one other
    pair does, and at most two of the eight reach P of 0.05 or more in more than one run. Partially
    reproduced when at least four of the eight have mean P < 0.05.
- id: fig4c-noise-activation
  statement: >-
    Ultrasonic noise ripples raise BOLD signal over silence in a cluster that peaks in the auditory
    brainstem (cluster P = 5.27e-5, FWE corrected) and covers the cerebellum, inferior colliculus, lateral
    lemniscus, central gray, superior colliculus and cochlear nucleus.
  source: Results, paragraph 12; Figure 4C; Figure S30A
  quote: >-
    BOLD activation elicited by the presentation of ultrasonic noise ripples (NOISE>SILENCE) peaked within
    the auditory brainstem (cluster-level: P = 5.27 × 10 −5 , FWE correction, k E = 7,613). Ultrasonic
    noise ripples primarily drove activation in the cerebellum, inferior colliculus, lateral lemniscus,
    central gray, superior colliculus, and cochlear nucleus
  statistics:
  - test: SPM12 voxelwise contrast, noise over silence, cluster level
    p: 5.27e-05
    corrected: FWE
    n: 9 bats, 50 blocks each of noise and silence
  criterion: >-
    Block design G, contrast noise over silence. Reproduced when the same combination of group model (G-a or
    G-b) and voxel threshold (V-a or V-b) gives a cluster with P < 0.05 FWE at cluster level whose peak
    lies in the auditory brainstem (cochlear nucleus, superior olivary complex, lateral lemniscus or
    inferior colliculus) and which reaches the inferior colliculus and cochlear nucleus. Partially
    reproduced when such a cluster exists but only with a peak elsewhere in the brainstem, midbrain or
    cerebellum. The size of 7,613 voxels and the peak T of 5.57 (Figure 4 legend) are shown beside the
    values found and do not decide, because the paper gives neither the voxel size of the normalized
    images nor the voxel threshold.
- id: fig4d-noise-deactivation
  statement: >-
    The noise lowers BOLD signal mainly in the cortex, in a largely bilateral cluster over parietal, insular,
    cingulate, posterior parietal, temporal and parietal-temporal cortices (cluster P = 2.08e-9, FWE
    corrected).
  source: Results, paragraph 12; Figure 4D; Figure S30B
  quote: >-
    Noise ripple presentation also elicited BOLD deactivation predominantly within the cortex ( SI Appendix
    , Fig. S30 B ). Peak deactivation (SILENCE>NOISE) pervaded parietal, insula, cingulate,
    posterior-parietal, temporal, and parietal-temporal cortices (cluster-level: P = 2.08 × 10 −9 , FWE
    correction, k E = 17,452).
  statistics:
  - test: SPM12 voxelwise contrast, silence over noise, cluster level
    p: 2.08e-09
    corrected: FWE
    n: 9 bats, 50 blocks each of noise and silence
  criterion: >-
    Block design G, contrast silence over noise. Reproduced when one combination of G-a or G-b with V-a or
    V-b gives a cluster with P < 0.05 FWE at cluster level that has more voxels in cortex than in any other
    delineated structure (Figure S30B) and reaches the parietal, temporal and parietal-temporal cortices.
    Partially reproduced when a significant cortical cluster exists but misses one of the three. The size
    of 17,452 voxels and the peak T of 9.48 (Figure 4 legend) are shown and do not decide, for the reason
    given in fig4c-noise-activation.
- id: figs30c-deactivation-right-larger
  statement: >-
    The noise deactivates over twice as many voxels in the right as in the left parietal-temporal cortex.
  source: Results, paragraph 12; Figure S30C
  quote: >-
    ultrasonic noise ripples deactivated over twice as many voxels within the right parietal-temporal cortex
    than in the left parietal-temporal cortex
  depends_on:
  - fig4d-noise-deactivation
  criterion: >-
    The silence over noise cluster of fig4d-noise-deactivation and the authors' delineation of
    parietal-temporal cortex. Figure S30C gives the share of the cluster in each region, about 5.2% on the
    right and 1.75% on the left. Count the cluster's voxels in each side. Reproduced when the right count
    is over 1.8 times the left (two less 10%) under a combination of readings that gives the cluster;
    partially reproduced when the right count is larger but by less.
- id: fig4d-networks-overlap-deactivation
  statement: >-
    LAPC, RAPC, BG-Hpc-LAC and PCC-PPC-RAC overlap cortex that the noise deactivates, including subfields of
    the auditory cortex.
  source: Results, paragraph 12; Figure 4D
  quote: >-
    Some of the areas overlapped by the LAPC, RAPC, BG-Hpc-LAC, and PCC-PPC-RAC networks and the cortical
    areas deactivated by ultrasonic noise were identifiable as auditory cortex subregions
  depends_on:
  - fig2a-fifteen-networks
  - fig4d-noise-deactivation
  criterion: >-
    Network maps and the silence over noise contrast map, both thresholded at 1 (Figure 4 legend), with the
    authors' auditory subfields. The paper shows overlap on slices and gives no amount or test. Reproduced
    when each of the four networks shares voxels with the deactivated area inside at least one auditory
    cortex subfield; partially reproduced when two or three do. The number of shared voxels, and the number
    expected if the deactivated voxels were spread evenly over cortex, are shown.
- id: figs31-noise-deactivates-auditory-cortex
  statement: >-
    In an ROI in the auditory cortex the ultrasonic noise lowers BOLD signal in each of eight bats.
  source: Results, paragraph 13; Figure S31, right columns
  quote: >-
    the BOLD signal within an ROI located in the auditory cortex displays cortical deactivation in response
    to the ultrasonic noise stimuli
  criterion: >-
    Block-averaged percent signal change in the ROI from 2 s before to 16 s after noise onset; the value of a
    bat is the mean from 6 to 12 s (the red lines of Figure S31). The ROI is not located in the paper.
    Open, with two readings: the auditory cortex subfields of Figure S25A together, or a 4 mm sphere (the
    paper's ROI size elsewhere) at the peak of the silence over noise contrast inside auditory cortex, for
    which the choice is circular and is said to be. The baseline is not given either; the mean of the run
    is a standard choice and the time point before onset is shown. Reproduced when the value is negative
    in at least seven of the eight bats (all eight are in Figure S31) and on average, under one reading.
    Partially reproduced when only the average is negative.
- id: figs31-echolocation-activates-auditory-cortex
  statement: >-
    In the same auditory cortex ROI, each bat's own echolocation signals raise BOLD signal in the bats in
    which the noise lowers it.
  source: Results, paragraph 13; Figure S31
  quote: >-
    displays cortical deactivation in response to the ultrasonic noise stimuli while showing cortical
    activation in response to each bat’s own echolocation signal
  depends_on:
  - figs31-noise-deactivates-auditory-cortex
  criterion: >-
    The ROI and measure of figs31-noise-deactivates-auditory-cortex, applied to the echolocation block
    design of Bats 1 to 8 (Bat 9 was left out for motion, Figure S31 legend). Reproduced when the value for
    echolocation is positive in at least seven of the eight bats and on average, and that for noise
    negative on average. The paper does not describe the timing of the echolocation blocks beyond the time
    axis of Figure S31, so the test needs the recorded onsets.
- id: figs33-epi-noise-below-hearing
  statement: >-
    The gradient noise of the EPI sequence has its main harmonics below 3 kHz, near or below the lower edge
    of the bat's hearing (about 4 to 142 kHz).
  source: Discussion, paragraph 11; Figure S33
  quote: >-
    The EPI sequence used to acquire these data produced gradient noise with predominant harmonics that fell
    below 3 kHz ( SI Appendix , Fig. S33 ) and thus near or below the lower edge of the pale spear-nosed
    bat’s range of hearing (~4 to 142 kHz).
  criterion: >-
    Power spectrum of the sound recorded with a high-frequency microphone in the waveguide during the EPI
    sequence, against a recording with no sequence running (Figure S33 legend). Reproduced when the highest
    peaks of the difference lie below 3 kHz. The paper names no deposit for these sound recordings.
E
python tools/claims_check.py claims/washington-2024.yaml paper/10.1073-pnas.2306029121.txt
grep -niE '\brather\b' claims/washington-2024.yaml; grep -n '—' claims/washington-2024.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/washington-2024.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','expected','criterion')])
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
awk '/^## Results/{f=1} /^## Discussion/{print "DISC";n=0} /^## Materials/{exit} f&&NF{n++;print n": "substr($0,1,90)}' paper/*.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

Every quote passes. Two fixes are needed: I put co-author names in the header that the supplied text doesn't give (it only has initials), and one Discussion paragraph number is off by one.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/washington-2024.yaml';s=open(p).read()
a='''# Claims for Washington, Shattuck, Steckel, ... Van der Linden & Keliris (2024), "Auditory cortical
# regions show'''
assert a in s
s=s.replace(a,'''# Claims for Washington, ... & Keliris (2024), "Auditory cortical
# regions show''')
assert s.count('Discussion, paragraph 11')==1
s=s.replace('Discussion, paragraph 11','Discussion, paragraph 10')
open(p,'w').write(s)
E
python tools/claims_check.py claims/washington-2024.yaml paper/10.1073-pnas.2306029121.txt; rm -rf $TMPDIR/fig $TMPDIR/ex.py $TMPDIR/ex2.py; head -4 claims/washington-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/washington-2024.yaml` with 38 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- **Main text:** the version of record (PMC11228507, open access JATS), including Methods and legends.
- **Supplement:** the full 39-page SI Appendix text. I read about 20 of its figures as images extracted from the PDF.
- **Code:** the paper links none. It names only SPM12, the Geodesic Shooting Toolbox and GIFT with default parameters.

**Counts**

| Claims with | Number |
|---|---|
| Quotes | 37 |
| `inferred` note (tSNR, Table S1) | 1 |
| Statistics | 11 (23 values) |
| Expected values | 21 |
| Criteria | 38 |

**Details the paper leaves open, with the readings named**
- **Labelling of ICA components:** by overlap with the bars of Figures S1 to S15, or by peak location.
- **Threshold for network extent and penetrance:** Z = 2.0, or 1.
- **Seed connectivity Z per bat:** voxelwise regression, or correlation of the ROI means. The centre of an overlap ROI also has two readings.
- **Noise analysis:** random or fixed effects, and clusters formed at p < 0.001 or T = 1. The position of the 32 s that the blocks do not account for is also open.
- **When a network "emerges" in a jack-knife run:** by its label, or by covering the original peak.
- **Auditory cortex ROI in Figure S31:** all subfields together, or a 4 mm sphere.
- **Averages of the CG-CN-LL and MGB-Dien correlations:** significant pairs only, or all pairs.
- **tSNR:** with or without the first five volumes.

The paper does not name its correlation test or spell out its FDR step. The numbers in Figure S19 fit a two-sided one-sample t test over nine bats. Benjamini-Hochberg over 105 pairs then keeps exactly the 16 starred correlations. The criteria use both.

Some criteria also rest on cut-offs I set because the paper gives none, mainly for "bilateral" and for partial reproduction. The bilateral comparison is marked as such in its criterion.

**Missing from the paper**
- **Region masks:** no location is given for the authors' delineations, which every regional-overlap claim needs.
- **Echolocation runs:** the acquisition is not described.
- **Scanner sound recordings:** no deposit is named.
- **Main-text PDF:** not supplied, so main Figures 1 to 4 were read from their legends.
- **Reference list:** empty, so methods given only by citation were not followed.

**For the second reader**
- **Accession:** the paper cites OpenNeuro ds005229, not ds005233.
- **Inconsistencies:** the paper contradicts itself in places, such as eight or nine bats, and 6 or 7 of 9 bats for Te-OC-IC. These are listed in the opening comment.
- **Exposure to dataset contents:** I opened no data files, but I did read the registry's match note. It says ds005233 lacks some bats' scans and has no echolocation run. The opening comment discloses this, and no criterion was based on it.

## End of run

37 turns, 5 minutes, $2.42 at API prices, result: success.
