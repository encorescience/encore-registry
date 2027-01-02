# yang-2025-differential · claims · run 53241810284

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims; wc paper/*.txt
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

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; awk '/^#+ .*[Rr]eader/{print NR": "$0}' docs/protocol.md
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-brainsci15060546.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers/datasets | grep -i yang; cat papers/datasets/yang-2025-differential.yaml; grep -l "ds005385" -r claims papers --include=*.yaml | head; grep -n "sec 1.6\|^### 1.6\|1\.6" docs/protocol.md | head
```

```
yang-2019.yaml
yang-2024-hippocampal.yaml
yang-2024.yaml
yang-2025-differential.yaml
yang-2025-integrator.yaml
yang-2025-sensory.yaml
yang-2025.yaml
yang-2026-electrophysiological.yaml
yang-2026-flexible.yaml
yang-2026.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3390/brainsci15060546
title: 'The Differential and Interactive Effects of Aging and Mental Fatigue on Alpha Oscillations: A
  Resting-State Electroencephalography Study'
datasets:
- archive: openneuro
  id: ds005385
  relation: primary
papers/manifest.yaml
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig; cd $TMPDIR/fig; for u in "https://pmc.ncbi.nlm.nih.gov/articles/PMC12191227/" "https://www.mdpi.com/2076-3425/15/6/546/pdf" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12191227/fullTextXML" "https://europepmc.org/articles/PMC12191227?pdf=render"; do f=$(echo "$u"|md5sum|cut -c1-6); curl -sSL -m 60 -A "Mozilla/5.0" -o $f -w "%{http_code} %{size_download} %{content_type} $f $u\n" "$u"; done; file *
```

**Agent calls Bash**

```bash
ls -t claims | head -3; for f in $(grep -l "glmm\|wPLI\|FOOOF" -ri claims | head -3); do echo "== $f"; head -60 $f; done
```

```
200 254432 text/html; charset=utf-8 ea12e1 https://pmc.ncbi.nlm.nih.gov/articles/PMC12191227/
200 6508414 application/pdf 7c08e6 https://www.mdpi.com/2076-3425/15/6/546/pdf
200 157441 application/xml f31e91 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12191227/fullTextXML
403 5090 text/html; charset=UTF-8 0c460a https://europepmc.org/articles/PMC12191227?pdf=render
0c460a: HTML document, ASCII text, with very long lines (5090), with no line terminators
7c08e6: PDF document, version 1.7, 10 page(s) (zip deflate encoded)
ea12e1: HTML document, Unicode text, UTF-8 text, with very long lines (2611)
f31e91: exported SGML document, Unicode text, UTF-8 text, with very long lines (27721)
Shell cwd was reset to
```

```
zhu-2023.yaml
zhuang-2025.yaml
zhu-2026.yaml
== claims/fuentes-guerra-2026.yaml
# Claims for Fuentes-Guerra Toral et al. (2026), "Exogenously Driven Neural Reactivation of Spatially
# Matching Visual Working-Memory Contents", eNeuro, doi:10.1523/eneuro.0076-26.2026.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
#
# Text read: the full text served by PubMed Central (PMC13075773, open access JATS), with its
# Methods, legends and Table 1. No PDF was supplied, so Figures 1 to 4 were read through their
# legends only. The paper's "Supplementary Materials" are one figure in its OSF project (animacy
# decoding run separately for left and right cue trials), read there.
#
# Code read: the OSF project the paper links (osf.io/e3gxj, view-only link in the paper; it has no
# commits, files dated 2025-12-11 to 2026-03-04), read 2026-12-29. Files named in the criteria, with
# the start of their SHA-256:
#   get_1_prd_eeg_cutOutAndPreprocess_adapted.m (6fb53357a0f5) and its probe twin get_1_1 (3a3cf90a64bb)
#   get_2_prs_eeg_ica_adapted.m (01a448e08e46)
[... 166 more lines not kept]
```

**Agent**

Got the version-of-record PDF. I'll read the figures from it.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; mv 7c08e6 p.pdf; (which pdftoppm pdftotext; python3 -c "import fitz" ) 2>&1; pwd
pdftotext -layout p.pdf p.txt 2>/dev/null && grep -n "Figure [1-5]\.\|Table [12]\.\|Supplement" p.txt
grep -o "supplementary-material[^>]*" f31e91 | head; cd - >/dev/null
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
/tmp/claude-1001/fig
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p.pdf"
}
```

```
PDF file read: /tmp/claude-1001/fig/p.pdf (6.2MB)
```

**Agent calls Bash**

```bash
cd $TMPDIR/fig; grep -o 'https://cdn[^" ]*\.\(jpg\|png\)' ea12e1 | sort -u; python3 -c "import pypdf" ; python3 -c "import PIL; print('pil')"
```

```
Exit code 1
https://cdn.ncbi.nlm.nih.gov/pmc/banners/logo-brainsci.png
https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2064/12191227/394687b18db9/brainsci-15-00546-g001.jpg
https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2064/12191227/b9fad406c036/brainsci-15-00546-g002.jpg
https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2064/12191227/c5aa13f4a122/brainsci-15-00546-g005.jpg
https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2064/12191227/e1cc673f3f3b/brainsci-15-00546-g004.jpg
https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2064/12191227/ecf7e18262f4/brainsci-15-00546-g003.jpg
https://cdn.ncbi.nlm.nih.gov/pmc/cms/images/pmc-card-share.jpg
https://cdn.ncbi.nlm.nih.gov/pmc/pd-medc-pmc-cloudpmc-viewer/production/9b1d9d87/var/data/static/img/favicons/apple-touch-icon.png
https://cdn.ncbi.nlm.nih.gov/pmc/pd-medc-pmc-cloudpmc-viewer/production/9b1d9d87/var/data/static/img/favicons/favicon-16x16.png
https://cdn.ncbi.nlm.nih.gov/pmc/pd-medc-pmc-cloudpmc-viewer/production/9b1d9d87/var/data/static/img/favicons/favicon-32x32.png
https://cdn.ncbi.nlm.nih.gov/pmc/pd-medc-pmc-cloudpmc-viewer/production/9b1d9d87/var/data/static/img/favicons/favicon-48x48.png
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL; print('pil')
    ^^^^^^^^^^
[... 1 more lines not kept]
```

**Agent**

Figures are essential here (electrode regions in Figure 1b, significance marks in Figure 3, edges in Figure 4). I'll get larger versions of Figures 1, 3, 4 and 5.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; B=https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2064/12191227
for x in 394687b18db9/brainsci-15-00546-g001 ecf7e18262f4/brainsci-15-00546-g003 e1cc673f3f3b/brainsci-15-00546-g004 c5aa13f4a122/brainsci-15-00546-g005; do curl -sS -m 50 -A "Mozilla/5.0" -o ${x##*-}.jpg $B/$x.jpg & done; wait; file g00*.jpg; which convert magick ffmpeg; cat f31e91 | grep -o 'F4">.\{0,1500\}' | head -c 1500; grep -o '<mml:mfrac>.\{0,1200\}' f31e91 | sed -n 1,1p | head -c 300
```

```
g001.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 600x600, segment length 16, baseline, precision 8, 775x369, components 3
g003.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 600x600, segment length 16, baseline, precision 8, 781x969, components 3
g004.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 600x600, segment length 16, baseline, precision 8, 757x429, components 3
g005.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 600x600, segment length 16, baseline, precision 8, 672x829, components 3
<mml:mfrac><mml:mrow><mml:mo>−</mml:mo><mml:msup><mml:mrow><mml:mfenced separators="|"><mml:mrow><mml:mi>F</mml:mi><mml:mo>−</mml:mo><mml:mi>c</mml:mi></mml:mrow></mml:mfenced></mml:mrow><mml:mrow><mml:mn>2</mml:mn></mml:mrow></mml:msup></mml:mrow><mml:mrow><mml:mn>2</mml:mn><mml:mo>∗</mml:mo>
Shell cwd was reset to
```

**Agent**

The PDF is 6 MB, so it probably holds sharper originals. I'll extract those.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/scr; cat > $TMPDIR/scr/x.py <<'E'
import re,zlib,struct,sys
d=open(sys.argv[1],'rb').read(); out=sys.argv[2]
for m in re.finditer(rb'(\d+) 0 obj\s*(<<.*?>>)\s*stream\r?\n',d,re.S):
    h=m[2]
    if b'/Image' not in h or b'/Subtype' not in h: continue
    g=lambda k:(re.search(k+rb'\s+(\d+)',h) or [0,b'0'])[1]
    w,ht,L=int(g(rb'/Width')),int(g(rb'/Height')),int(g(rb'/Length'))
    s=d[m.end():d.find(b'endstream',m.end())]
    print(m[1],w,ht,L,len(s),h[:250].replace(b'\n',b' '))
    if w<1000: continue
    n=out+'/im'+m[1].decode()
    if b'DCT' in h: open(n+'.jpg','wb').write(s)
    elif b'Flate' in h:
        r=zlib.decompressobj().decompress(s); ch=round(len(r)/(w*ht)); rb=w*ch
        print('raw',len(r),ch)
        open(n+'.raw','wb').write(r)
E
python3 -I $TMPDIR/scr/x.py $TMPDIR/fig/p.pdf $TMPDIR/fig; ls -la $TMPDIR/fig
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g001.jpg"
}
```

```
b'55' 0 0 1003 1004 b'<</BBox[176.629 52.675 548.881 229.684]/Filter/FlateDecode/FormType 1/Length 1003/PTEX.FileName(./Definitions/brainsci-3577566-g001.pdf)/PTEX.InfoDict 56 0 R/PTEX.PageNumber 1/Resources<</ColorSpace<</Cs8 57 0 R>>/ExtGState<</GS1 59 0 R>>/Font<</TT4 '
b'63' 4150 1708 1119246 1119247 b'<</BitsPerComponent 8/ColorSpace 64 0 R/Filter/DCTDecode/Height 1708/Length 1119246/Subtype/Image/Type/XObject/Width 4150>>'
b'66' 4150 237 92637 92638 b'<</BitsPerComponent 8/ColorSpace 64 0 R/Filter/FlateDecode/Height 237/Length 92637/Subtype/Image/Type/XObject/Width 4150>>'
raw 2950650 3
b'97' 0 0 1338 1339 b'<</ColorSpace 8 0 R/ExtGState 9 0 R/Font<</F17 75 0 R/F220 10 0 R/F223 16 0 R/F228 21 0 R/F337 50 0 R/F338 80 0 R/F360 85 0 R/F364 90 0 R>>/Pattern 26 0 R/ProcSet[/PDF /Text]>> endobj 100 0 obj <</ColorSpace 8 0 R/ExtGState 9 0 R/Font<</F220 10 0 R/F'
b'112' 4042 1799 877734 877735 b'<</BitsPerComponent 8/ColorSpace 113 0 R/Filter/DCTDecode/Height 1799/Length 877734/Subtype/Image/Type/XObject/Width 4042>>'
b'115' 4042 251 105234 105235 b'<</BitsPerComponent 8/ColorSpace 113 0 R/Filter/DCTDecode/Height 251/Length 105234/Subtype/Image/Type/XObject/Width 4042>>'
b'126' 0 0 789 790 b'<</ColorSpace 8 0 R/ExtGState 9 0 R/Font<</F220 10 0 R/F223 16 0 R/F228 21 0 R>>/Pattern 26 0 R/ProcSet[/PDF /Text]/XObject<</Im7 127 0 R>>>> endobj 127 0 obj <</BBox[162.57 296.129 537.462 761.416]/Filter/FlateDecode/FormType 1/Length 789/PTEX.FileN'
b'135' 2039 2160 852037 852038 b'<</BitsPerComponent 8/ColorSpace 136 0 R/Filter/DCTDecode/Height 2160/Length 852037/Subtype/Image/Type/XObject/Width 2039>>'
b'138' 2039 430 145745 145746 b'<</BitsPerComponent 8/ColorSpace 136 0 R/Filter/DCTDecode/Height 430/Length 145745/Subtype/Image/Type/XObject/Width 2039>>'
b'141' 0 0 1269 1270 b'<</ColorSpace 8 0 R/ExtGState 9 0 R/Font<</F220 10 0 R/F223 16 0 R/F228 21 0 R/F360 85 0 R/F417 119 0 R>>/Pattern 26 0 R/ProcSet[/PDF /Text]/XObject<</Im8 142 0 R>>>> endobj 142 0 obj <</BBox[178.265 55
[... 33 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g004.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g005.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g003.jpg"
}
```

Result: no output.

**Agent**

Figure 1b settles the electrode regions, and several figure panels disagree with the text. I'll enlarge Figure 1 to read off the electrode names.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m pip install -q --target $TMPDIR/lib pillow 2>&1 | tail -2
cat > scr/c.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/lib')
from PIL import Image
t=sys.argv[1]; f=t+'/fig/'
a=Image.open(f+'im63.jpg').convert('RGB'); print(a.size)
a.crop((100,180,950,950)).resize((1700,1540)).save(f+'c1a.png')
a.crop((1050,150,1750,950)).resize((1400,1600)).save(f+'c1b.png')
b=Image.open(f+'im135.jpg').convert('RGB'); print(b.size)
b.crop((0,1050,2039,2160)).save(f+'c3.png')
E
python3 -I scr/c.py $TMPDIR
```

```
(4150, 1708)
(2039, 2160)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/c1a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/c1b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/c3.png"
}
```

Result: no output.

## Prompt

[Image: original 2039x1110, displayed at 2000x1089. Multiply coordinates by 1.02 to map to original image.]

**Agent**

The regions read cleanly: 17 frontal, 27 middle and 20 occipital electrodes. I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > $TMPDIR/scr/gen.py <<'E'
import yaml,sys
HEAD='''# Claims for Yang et al. (2025), "The Differential and Interactive Effects of Aging and Mental Fatigue
# on Alpha Oscillations: A Resting-State Electroencephalography Study", Brain Sci 15(6) 546,
# doi:10.3390/brainsci15060546, tested on OPENNEURO:ds005385.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
#
# Text read. The version of record, full text as served by PubMed Central (PMC12191227, JATS), in
# paper/10.3390-brainsci15060546.txt, with Methods, Tables 1 and 2 and the legends. No PDF was
# supplied; the publisher's open access PDF (mdpi.com/2076-3425/15/6/546) was fetched to read
# Figures 1 to 5 and the equations. The paper names no supplement and links no analysis code, so no
# detail below is settled by code.
#
# Data the paper used (Methods 2.1, 2.2; Figure 1a). Resting-state EEG of the Dortmund Vital Study,
# 608 adults aged 20 to 70, recorded before (pre) and after (post) a 2 h cognitive task battery, 3 min
# eyes closed (EC) then 3 min eyes open (EO) each time. 64 channels, reference FCz, 1000 Hz, online
# low-pass 250 Hz. Analysed are 198 younger adults (20 to 34 years, mean 27.12, SD 3.92, 66.67%
# female) and 227 older adults (51 to 70 years, mean 59.52, SD 5.75, 58.15% female), after 11
# exclusions for artifacts or too little data. Variables are low-alpha (8 to 10 Hz) and high-alpha
# (10 to 13 Hz) power, aperiodic offset and exponent, wPLI between electrodes, and weighted global
# (Eglob) and local (Eloc) network efficiency. Every claim is on these data.
#
# Shared methods, cited in the criteria as M1 to M8. "Open" marks what the paper does not fix.
# M1 Selection. Age groups as above (Methods 2.2). EC only, pre and post (Figure 1a draws "EC 3 min,
#    2 Hours Task, EC 3 min"; the text does not say which condition was analysed). First visit only,
#    as the paper calls the 5-year follow-up a future study (Limitations). Open, the identity of the
#    11 excluded participants; the paper gives only the two reasons. Counts are to be compared with
#    198 and 227.
# M2 Preprocessing (Methods 2.2), in this order. Resample to 250 Hz; band-pass 0.5 to 45 Hz and 50 Hz
#    notch; visual rejection of artifacts; ICA to remove eye movement, blink and muscle components;
#    average reference; discard pieces beyond +/-100 uV; segment by the start and end markers. FCz is
#    among the 64 electrodes of Figure 1a and 1b, so the reference channel is restored. Open, the
#    artifacts and components removed by hand, for which the paper gives no list or rule; any
#    automatic substitute is an assumption. Open, the length of a discarded "piece"; readings (a) the
#    samples beyond the limit, (b) whole 6 s windows (the Welch window) that contain such a sample.
# M3 Spectra (Methods 2.3). Per channel, Welch, 6 s Hamming window, 50% overlap; FOOOF on 1 to 30 Hz,
#    peak width 1 to 8 Hz, at most 6 peaks, peak threshold 2, minimum peak height 0.1, fixed mode.
#    Offset and exponent are the fit's. Alpha power is "1/f-corrected" (Results 3.1). Open, its
#    formula. Readings (a) the spectrum divided by the aperiodic fit in linear units (10 to the power
#    of log spectrum minus log fit), over the band; Figure 2b draws the corrected spectrum on a
#    baseline near 1; (b) the same from the fitted peaks alone; the hard lower edge of the values in
#    Figure 3a and 3b suggests it; (c) log spectrum minus log fit, over the band. Sum, mean or
#    integral over the band differ by a near-constant factor and change no test here. The plotted
#    levels (about 2.6 to 2.9 low alpha, 4.0 to 4.4 high alpha, a.u.) follow from no formula given.
# M4 Regions (Figure 1b, electrodes named from Figure 1a). Frontal (F), 17 electrodes, Fp1 Fpz Fp2 AF7
#    AF3 AFz AF4 AF8 F7 F5 F3 F1 Fz F2 F4 F6 F8. Middle (M), 27, FT7 FC5 FC3 FC1 FCz FC2 FC4 FC6 FT8
#    T7 C5 C3 C1 Cz C2 C4 C6 T8 TP7 CP5 CP3 CP1 CPz CP2 CP4 CP6 TP8. Occipital (O), 20, P9 P7 P5 P3
#    P1 Pz P2 P4 P6 P8 P10 PO7 PO3 POz PO4 PO8 O1 Oz O2 Iz. A participant's regional value is the mean
#    over its electrodes of the per-channel values (fits are per channel, Methods 2.3; Figure 3 has
#    one point per participant; the averaging itself is not stated).
# M5 GLMM (Methods 2.6). One model per metric and region (Table 1) or per band and efficiency metric
#    (Table 2), glmmTMB, beta family, logit link, fixed effects age group, task and their interaction,
#    random effects for interindividual variability, taken as an intercept per participant (two
#    values per participant support no more). Wald z, Pr < 0.05 uncorrected. Open, two points.
#    Coding; readings (a) R's default treatment coding with younger and pre as references, so that
#    "task" is post minus pre in the younger and "age" is older minus younger at pre; the signs in
#    Table 1, and high-alpha task z near 0 beside flat younger means in Figure 3b, fit it; (b)
#    sum-to-zero coding, where these are main effects. The interaction test is the same test. Scaling;
#    a beta model needs values inside (0, 1), which all spectral metrics exceed, and no rescaling is
#    described. Readings (a) min-max over all values of the model, then (y(n - 1) + 0.5)/n; (b)
#    min-max with the two end values moved inside by a small constant. Efficiencies lie within
#    (0, 1) and are used as they are.
# M6 Post hoc tests (Methods 2.6; legends of Figures 3 and 5). Wilcoxon rank-sum, two-sided (sidedness
#    not stated, R's default), Bonferroni-corrected p < 0.05. Open, the Bonferroni family; readings
#    (a) the 4 comparisons drawn in each panel (younger against older at pre and at post; pre against
#    post in each group), (b) those 4 over all panels of the metric (12 for a spectral metric, 8 for
#    a band's Eglob and Eloc). For pre against post the named test ignores the pairing; readings (i)
#    rank-sum as written, (ii) the paired signed-rank test, as the same participants are compared.
# M7 wPLI (Methods 2.4). Band-pass to 8 to 10 or 10 to 13 Hz, Hilbert transform, cross-spectrum Z(t),
#    wPLI per electrode pair, averaged over segments. Equation 6 as printed divides by |<imag(Z)>|,
#    which makes it 1 always; the index of the reference it cites (Vinck et al. 2011) divides by
#    <|imag(Z)|> and is used. Open, the filter (a zero-phase filter is standard) and the segments;
#    readings (a) each uninterrupted piece left after M2, (b) 6 s segments, the only window length the
#    paper states. Mean wPLI in Figure 4a and 4d is about 0.26 to 0.43, to be compared. Edge tests, over
#    the 2016 pairs of 64 electrodes, "p < 0.05, Bonferroni-corrected" (Figure 4 legend); the test is
#    not named there and is taken from Methods 2.6 (M6, readings (i) and (ii) for pre against post).
#    Open, the family; readings (a) 2016 pairs, (b) 2016 pairs times 4 comparisons.
# M8 Efficiency (Methods 2.5). Brain Connectivity Toolbox, weighted, on each participant's wPLI matrix
#    thresholded from 0.20 to 0.45 in steps of 0.01, Eglob and Eloc averaged over thresholds. Open,
#    what the threshold is; readings (a) the proportion of strongest edges kept (the paper cites van
#    den Heuvel 2017 on proportional thresholding and Ginestet 2011 on cost integration), (b) an
#    absolute wPLI value. Open, which weighted Eloc of the toolbox; readings (a) the plain mean
#    efficiency of each node's neighbourhood subgraph, as Equation 8, (b) the toolbox's other
#    weighted version.
# Readings. A claim of presence is reproduced if it holds under any one combination of the readings,
# used alike in all its regions or metrics; all are shown. A claim of absence is judged on the paper's
# test as written, M5 coding (a) and scaling (a), M6 families (a) and rank-sum (i), M7 family (a);
# the others are variants. Where the measure itself is open (M2, M3, M7 segments, M8) an absence must
# hold under every reading, or the author adopts one as an assumption.
#
# z and p values are recorded as statistics, not as targets with a tolerance, because they depend on
# hand-made artifact rejection and unlisted exclusions; the criteria ask for sign and significance.
#
# Places where the paper disagrees with itself, each noted in its claim. Table 1 prints the same age z
# values for offset and exponent (-7.123, -8.448, -8.895), probably a copying slip. The text calls the
# older group's post-task changes in offset and in middle high-alpha power decreases, while Figures 3b
# and 3c draw higher means post-task. Results 3.1 names a "parietal" region where Figure 3c and the
# Discussion have the frontal one. The Discussion says the older group's exponent steepens less, against
# the positive interaction in Table 1. Results 3.3 gives significant high-alpha efficiency changes in
# the older group, which Figure 5b marks ns. The Discussion finds a high-alpha wPLI decrease only in
# older adults, the Results and Figure 4e in younger ones too.
'''
N='198 younger and 227 older adults, pre and post'
NY='198 younger adults, pre and post'; NO='227 older adults, pre and post'
C=[]
def claim(id,st,src,q,stats,crit,dep=None):
    c=dict(id=id,statement=st,source=src,quote=q)
    if stats: c['statistics']=stats
    c['data']='dataset'; c['criterion']=crit
    if dep: c['depends_on']=dep
    C.append(c)
def z(eff,rows):
    o=[]
    for r,v,p in rows:
        d=dict(about=f'{eff}, {r}',test='GLMM fixed effect (beta family, logit link), Wald z',statistic=f'z = {v}')
        if isinstance(p,str): d.update(p=float(p[1:]),p_relation=p[0])
        else: d['p']=p
        o.append(d|{'n':N})
    return o
def w(about,p,rel,n,corr='Bonferroni'):
    d=dict(about=about,test='Wilcoxon rank-sum test',p=p)
    if rel: d['p_relation']=rel
    return d|{'corrected':corr,'n':n}
R=['frontal','middle','occipital']
def zz(e,vs,ps): return z(e,list(zip(R,vs,ps)))
S='Results 3.1, paragraph 2; Table 1'
MS='Measures as M1 to M4, model as M5. '
LA='GLMM analysis of spectral metrics showed significant reductions in low-alpha power under the influence of both age and task factors (all Pr values < 0.05)'
def reg(eff,cond,part='one or two'):
    return MS+f'Reproduced when {cond} in all three regions; partially reproduced in {part}; not reproduced in none.'
claim('table1-low-alpha-task','Low-alpha (8 to 10 Hz) 1/f-corrected power is lower after the 2 h task than before it, in all three regions.',S,LA,
 zz('task',['-7.685','-8.555','-8.551'],['<0.001']*3),reg('task','the task coefficient (post minus pre) is negative with Pr < 0.05'))
claim('table1-low-alpha-age','Low-alpha power is lower in older than in younger adults in the GLMM, in all three regions.',S,LA,
 zz('age',['-2.570','-3.112','-2.170'],[.010,.002,.030]),reg('age','the age coefficient (older minus younger) is negative with Pr < 0.05')+' The post hoc tests found no age difference (fig3a-low-alpha-no-age-difference), which is judged apart.')
claim('table1-low-alpha-interaction','Age and task interact in low-alpha power in all three regions, the post-task decrease being smaller in older adults.',S,
 'GLMM analysis of spectral metrics showed significant reductions in low-alpha power ... with a significant interaction effect between age and task (all Pr values < 0.05)',
 zz('age by task interaction',['3.513','4.425','3.662'],['<0.001']*3),reg('','the interaction coefficient is positive (the sign in Table 1, a smaller decrease in older adults) with Pr < 0.05'))
claim('table1-high-alpha-age','High-alpha (10 to 13 Hz) 1/f-corrected power is lower in older than in younger adults in all three regions.',S,
 'High-alpha power was significantly lower in the older group compared to in the young group (all Pr values < 0.05)',
 zz('age',['-6.141','-6.434','-6.172'],['<0.001']*3),reg('','the age coefficient (older minus younger) is negative with Pr < 0.05'))
claim('table1-high-alpha-no-task-effect','High-alpha power shows no significant task effect in any region.',S,
 'with no significant task-related changes ( Pr > 0.05)',zz('task',['-0.089','-0.343','-1.203'],[.929,.732,.229]),
 'A claim of absence. '+MS+'Judged on the task coefficient under treatment coding (M5 coding (a), scaling (a)) at Pr < 0.05. Reproduced when it is not significant in any region; not reproduced when it is in any. Estimates are reported per region, with sum-to-zero coding as a variant.')
claim('table1-high-alpha-interaction-occipital','Age and task interact in high-alpha power in the occipital region only.',S,
 'with no significant task-related changes ( Pr > 0.05), except for a significant interaction effect in the occipital region ( Pr = 0.019)',
 zz('age by task interaction',['1.367','1.894','2.344'],[.172,.058,.019]),
 MS+'Reproduced when the interaction has Pr < 0.05 with a positive coefficient (the sign in Table 1) in the occipital region and Pr >= 0.05 in the frontal and middle regions; partially reproduced when it is significant and positive in the occipital region and also significant in another; not reproduced otherwise.')
claim('table1-offset-age','The aperiodic offset is lower in older than in younger adults in all three regions.',S,
 'Aperiodic offset was significantly lower in the older group (all Pr values < 0.05)',zz('age',['-7.123','-8.448','-8.895'],['<0.001']*3),
 reg('','the age coefficient (older minus younger) is negative with Pr < 0.05')+' Table 1 prints the same three z values for the exponent, so one set is probably a copying slip; the z values are not used to judge.')
claim('table1-offset-task-frontal','The aperiodic offset shows a significant task effect in the frontal region only, positive in sign.',S,
 'with significant task-related effects observed only in the frontal region ( Pr = 0.021)',zz('task',['2.303','1.877','1.083'],[.021,.061,.279]),
 MS+'Reproduced when the task coefficient (post minus pre) is positive (the sign in Table 1) with Pr < 0.05 in the frontal region and has Pr >= 0.05 in the middle and occipital regions; partially reproduced when it is significant and positive in the frontal region and also significant in another; not reproduced otherwise.')
claim('table1-offset-no-interaction','Age and task do not interact in the aperiodic offset in any region.',S,
 'There was no significant interaction effect between age and task for the aperiodic offset (all Pr values > 0.05)',zz('age by task interaction',['1.089','1.575','1.264'],[.276,.115,.206]),
 'A claim of absence. '+MS+'Judged on the interaction term at Pr < 0.05 (M5 scaling (a)). Reproduced when it is not significant in any region; not reproduced when it is in any. Estimates are reported per region.')
EX='The aperiodic exponent was significantly lower in the older group (all Pr values < 0.05) and significantly increased post-task in both age groups (all Pr values < 0.05)'
claim('table1-exponent-age','The aperiodic exponent is lower in older than in younger adults in all three regions.',S,
 'The aperiodic exponent was significantly lower in the older group (all Pr values < 0.05)',zz('age',['-7.123','-8.448','-8.895'],['<0.001']*3),
 reg('','the age coefficient (older minus younger) is negative with Pr < 0.05')+' Table 1 prints the same three z values for the offset, so one set is probably a copying slip; the z values are not used to judge.')
claim('table1-exponent-task','The aperiodic exponent is higher after the task than before it in all three regions.',S,EX,zz('task',['4.378','4.886','4.028'],['<0.001']*3),
 reg('','the task coefficient (post minus pre) is positive with Pr < 0.05')+' The increase within each age group is judged in fig3d-exponent-task.')
claim('table1-exponent-interaction','Age and task interact in the aperiodic exponent in all three regions.',S,
 'The aperiodic exponent was significantly lower in the older group ... with a significant interaction effect between age and task (all Pr values < 0.05)',
 zz('age by task interaction',['2.310','3.876','2.270'],[.021,'<0.001',.023]),
 reg('','the interaction has Pr < 0.05 with a positive coefficient (the sign in Table 1, a larger increase in older adults)')+' The Discussion reads the direction the other way, which is judged in discussion-exponent-older-steepen-less; the sign is reported either way.')
claim('discussion-exponent-older-steepen-less','Older adults show a smaller task-induced increase of the aperiodic exponent than younger adults.','Discussion 4.2, paragraph 2',
 'The significant interaction between aging and mental fatigue on the aperiodic exponent suggests that older adults exhibit less task-induced steepening of the aperiodic component compared to younger individuals',None,
 MS+'The Discussion rests this on the interaction of Table 1. Reproduced when the interaction has Pr < 0.05 in at least one region with a smaller mean post minus pre change in older than in younger adults there, and no region has a significant interaction in the other direction; not reproduced otherwise. The paper disagrees with itself here. Table 1 has positive interaction z values with a positive task effect, and the means in Figure 3d rise more in the older group, both against this sentence.')
F='Results 3.1, paragraph 3; Figure 3'
MP='Measures as M1 to M4, tests as M6. '
ABS='Reproduced when no such comparison is significant; not reproduced when any is. Group differences are reported for each.'
AB6='A claim of absence. '+MP+'Judged on the rank-sum test as written, Bonferroni-corrected over the 4 comparisons of a panel (M6 (a)), at p < 0.05. '
claim('fig3a-low-alpha-no-age-difference','In post hoc tests low-alpha power does not differ between younger and older adults before or after the task, in any region.',F+'a',
 'For low-alpha power, no significant differences were observed between the young and older groups before or after the task (all p values > 0.05)',[w('younger against older, pre and post, each region',.05,'>',N)],
 AB6+'Younger against older at pre and at post in three regions (six comparisons). '+ABS)
claim('fig3a-low-alpha-younger-decrease','In younger adults low-alpha power decreases after the task in all three regions.',F+'a',
 'in the young group, low-alpha power significantly decreased post-task across all brain regions (all p values < 0.05)',[w('pre against post in younger adults, each region',.05,'<',NY)],
 MP+'Pre against post in younger adults. Reproduced when post is lower with corrected p < 0.05 in all three regions; partially reproduced in one or two; not reproduced in none.')
claim('fig3a-low-alpha-older-occipital-decrease','In older adults low-alpha power decreases after the task in the occipital region only.',F+'a',
 'In the older group, significant decreases were only observed in the occipital region post-task ( p = 0.019)',[w('pre against post in older adults, occipital',.019,None,NO)],
 MP+'Pre against post in older adults. Reproduced when post is lower with corrected p < 0.05 in the occipital region and corrected p >= 0.05 in the frontal and middle regions; partially reproduced when the occipital decrease is significant and another region also differs; not reproduced otherwise. Figure 3a marks the occipital comparison ** (p < 0.01), against p = 0.019 in the text.')
claim('fig3b-high-alpha-age','High-alpha power is lower in older than in younger adults both before and after the task.',F+'b',
 'For high-alpha power, the older group exhibited lower values than those of the young group before and after the task (all p values < 0.05)',[w('younger against older, pre and post, each region',.05,'<',N)],
 MP+'Younger against older at pre and at post in three regions (six comparisons). Reproduced when older is lower with corrected p < 0.05 in all six; partially reproduced in three to five; not reproduced below three.')
claim('fig3b-high-alpha-younger-no-change','In younger adults high-alpha power does not change after the task in any region.',F+'b',
 'no significant task-related changes were observed in the young group (all p values > 0.05)',[w('pre against post in younger adults, each region',.05,'>',NY)],
 AB6+'Pre against post in younger adults in three regions. '+ABS+' The paired signed-rank test is shown as a variant.')
TWO='The text calls the change a decrease, but the figure draws the mean higher post-task than pre-task, in line with '
claim('fig3b-high-alpha-older-middle-change','In older adults high-alpha power changes significantly after the task in the middle region (a decrease in the text, a higher post-task mean in the figure).',F+'b',
 'while the older group showed a significant decrease in high-alpha power in the middle brain region post-task ( p = 0.018)',[w('pre against post in older adults, middle',.018,None,NO)],
 MP+TWO+'the positive interaction in Table 1. Both directions are readings of the paper, (a) decrease as in the text, (b) increase as in Figure 3b. Pre against post in older adults, middle region. Reproduced when corrected p < 0.05 in either direction, and the direction found is stated with the outcome; not reproduced otherwise. The frontal and occipital comparisons, ns in Figure 3b, are reported.')
claim('fig3c-offset-age','The aperiodic offset is lower in older than in younger adults both before and after the task.',F+'c',
 'For aperiodic offset, the older group showed significantly lower values compared to those of the young group before and after the task (all p values < 0.05)',[w('younger against older, pre and post, each region',.05,'<',N)],
 MP+'Younger against older at pre and at post in three regions (six comparisons). Reproduced when older is lower with corrected p < 0.05 in all six; partially reproduced in three to five; not reproduced below three.')
claim('fig3c-offset-younger-no-change','In younger adults the aperiodic offset does not change significantly after the task.',F+'c',
 'in the young group, no significant task-related differences were observed',None,
 AB6+'Pre against post in younger adults in three regions, all marked ns in Figure 3c. '+ABS+' The paired signed-rank test is shown as a variant.')
claim('fig3c-offset-older-change','In older adults the aperiodic offset changes significantly after the task in two regions, the middle and the frontal one (a decrease in the text, higher post-task means in the figure).',F+'c; Discussion 4.2, paragraph 2',
 'in the older group, significant decreases were found in the parietal ( p = 0.017) and middle brain regions ( p = 0.002)',
 [w('pre against post in older adults, the region the text calls parietal (frontal in Figure 3c)',.017,None,NO),w('pre against post in older adults, middle',.002,None,NO)],
 MP+'The paper has no parietal region. Figure 3c marks the frontal (*) and middle (**) comparisons and the occipital one ns, and the Discussion says frontal and middle, so parietal is read as frontal. '+TWO+'the positive task effect in Table 1. Both directions are readings of the paper, (a) decrease as in the text, (b) increase as in Figure 3c. Pre against post in older adults. Reproduced when corrected p < 0.05 in the frontal and middle regions, in the same direction, and not in the occipital region; partially reproduced when only one of the two is significant, or the occipital region is as well; not reproduced otherwise. The direction found is stated with the outcome.')
XQ='For the aperiodic exponent, the older group showed significantly lower values compared to those of the young group, and both groups showed significant increases in the exponent post-task (all p values < 0.05)'
claim('fig3d-exponent-age','The aperiodic exponent is lower in older than in younger adults before and after the task.',F+'d',XQ,[w('younger against older, pre and post, each region',.05,'<',N)],
 MP+'Younger against older at pre and at post in three regions (six comparisons, all *** in Figure 3d). Reproduced when older is lower with corrected p < 0.05 in all six; partially reproduced in three to five; not reproduced below three.')
claim('fig3d-exponent-task','The aperiodic exponent increases after the task in both younger and older adults.',F+'d',XQ,[w('pre against post in each age group, each region',.05,'<',N)],
 MP+'Pre against post in each age group in three regions (six comparisons, all *** in Figure 3d). Reproduced when post is higher with corrected p < 0.05 in all six; partially reproduced in three to five; not reproduced below three.')
G='Results 3.2, paragraph 1; Figure 4'
MW='Measure and edge tests as M1, M2 and M7. '
def e(a,n): return [dict(about=a,test='pairwise comparison of wPLI per electrode pair, test not named in the legend',p=.05,p_relation='<',corrected='Bonferroni',n=n)]
WD='The number of significant decreasing and increasing pairs is reported.'
claim('fig4b-low-alpha-wpli-younger-decrease','In younger adults low-alpha wPLI decreases after the task across many electrode pairs.',G+'a and 4b',
 'For the low-alpha wPLI, the younger individuals showed a significant decrease in connectivity post-task compared to pre-task',e('post against pre in younger adults, low alpha',NY),
 MW+'Post against pre in younger adults. Every edge in Figure 4b is a decrease; the count is not given. Reproduced when significant pairs exist and most of them are decreases; not reproduced otherwise. '+WD)
claim('fig4c-low-alpha-wpli-older-mixed','In older adults low-alpha wPLI changes after the task in both directions, with some electrode pairs increasing and others decreasing.',G+'a and 4c',
 'whereas older individuals exhibited mixed trends of both increases and decreases in connectivity',e('post against pre in older adults, low alpha',NO),
 MW+'Post against pre in older adults. Reproduced when at least one pair increases and at least one decreases significantly; partially reproduced when significant pairs exist in one direction only; not reproduced when none is significant. '+WD)
claim('fig4e-high-alpha-wpli-younger-decrease','In younger adults high-alpha wPLI decreases after the task, across most of the scalp.',G+'d and 4e',
 'For the high-alpha wPLI, the younger individuals showed a significant decrease in connectivity post-task compared to pre-task',e('post against pre in younger adults, high alpha',NY),
 MW+'Post against pre in younger adults. Every edge in Figure 4e is a decrease; the count is not given. Reproduced when significant pairs exist and most of them are decreases; not reproduced otherwise. '+WD+' Discussion 4.3 says the decrease is observed only in older adults, against the Results and Figure 4e, which are followed.')
claim('fig4f-high-alpha-wpli-older-decrease','In older adults high-alpha wPLI mainly decreases after the task.',G+'d and 4f',
 'while older individuals mainly showed a decrease in connectivity post-task',e('post against pre in older adults, high alpha',NO),
 MW+'Post against pre in older adults. "Mainly" is read as more than half of the significant pairs. Reproduced when significant pairs exist and more than half are decreases; not reproduced otherwise. '+WD)
AQ='Pre-task, the older group exhibited significantly lower connectivity compared to the young group, but no significant differences were observed post-task'
claim('fig4g-high-alpha-wpli-age-pre','Before the task high-alpha wPLI is lower in older than in younger adults.',G+'d and 4g',AQ,e('older against younger adults at pre, high alpha',N),
 MW+'Older against younger at pre (independent groups, rank-sum). Every edge in Figure 4g is a decrease; the count is not given. Reproduced when significant pairs exist and most of them are lower in older adults; not reproduced otherwise. '+WD)
claim('fig4-high-alpha-wpli-no-age-post','After the task high-alpha wPLI does not differ significantly between older and younger adults.',G+' (non-significant comparisons are omitted from it)',AQ,None,
 'A claim of absence. '+MW+'Older against younger at post, rank-sum, Bonferroni-corrected over 2016 pairs (M7 family (a)), at p < 0.05. Reproduced when no pair is significant; not reproduced when any is, with their number and direction. The sentence follows those on high alpha and is read as about that band; low alpha, where Figure 4 shows no age comparison, is reported as well.')
T='Results 3.3, paragraph 1; Table 2'
TQ='GLMM analysis of the efficiency metrics, Eglob (weighted global efficiency), and Eloc (local efficiency) for the low- and high-alpha bands revealed the significant main effects for task and age, as well as a significant interaction effect (all Pr values < 0.05)'
def t2(b,ta,ag,it):
    s=[]
    for nme,rows in(('task',ta),('age',ag),('age by task interaction',it)): s+=z(nme,list(zip([b+' Eglob',b+' Eloc'],*rows)))
    return s
TC='Measures as M1, M2, M7 and M8, model as M5. Six terms are judged, task, age and interaction for Eglob and Eloc. Reproduced when all six have Pr < 0.05 with the signs of Table 2 (task negative, age negative, interaction positive); partially reproduced when three to five do; not reproduced below three.'
claim('table2-low-alpha-efficiency','Low-alpha global and local network efficiency are lower after the task and in older adults, with an interaction of age and task (a smaller decrease in older adults).',T,TQ,
 t2('low alpha',(['-4.739','-4.587'],['<0.001']*2),(['-2.165','-2.216'],[.030,.027]),(['2.784','2.845'],[.005,.004])),TC)
claim('table2-high-alpha-efficiency','High-alpha global and local network efficiency are lower after the task and in older adults, with an interaction of age and task (a smaller decrease in older adults).',T,TQ,
 t2('high alpha',(['-6.912','-6.432'],['<0.001']*2),(['-6.049','-5.786'],['<0.001']*2),(['3.158','2.893'],[.002,.004])),TC)
H='Results 3.3, paragraph 2; Figure 5'
ME='Measures as M1, M2, M7 and M8, tests as M6. '
AE='A claim of absence. '+ME+'Judged on the rank-sum test as written, Bonferroni-corrected over the 4 comparisons of a panel (M6 (a)), at p < 0.05. '
claim('fig5a-low-alpha-efficiency-no-age-difference','In post hoc tests low-alpha network efficiency does not differ between younger and older adults before or after the task.',H+'a',
 'no significant differences in the low-alpha network efficiency between younger and older adults across pre-task and post-task conditions (all p values > 0.05)',[w('younger against older, pre and post, Eglob and Eloc',.05,'>',N)],
 AE+'Younger against older at pre and at post for Eglob and Eloc (four comparisons). '+ABS)
claim('fig5a-low-alpha-efficiency-younger-decline','In younger adults low-alpha global and local efficiency decline after the task.',H+'a',
 'A task-induced decline in low-alpha efficiency was observed exclusively in younger adults (all p values < 0.01)',[w('pre against post in younger adults, Eglob and Eloc',.01,'<',NY)],
 ME+'Pre against post in younger adults. Reproduced when post is lower with corrected p < 0.05 (the threshold of Methods 2.6) for both Eglob and Eloc; partially reproduced for one; not reproduced for none. That older adults show no decline is judged in fig5a-low-alpha-efficiency-older-no-change.')
claim('fig5a-low-alpha-efficiency-older-no-change','In older adults low-alpha global and local efficiency do not change significantly after the task.',H+'a',
 'In contrast, older adults showed no significant pre–post changes in low-alpha power (all p values > 0.05)',[w('pre against post in older adults, Eglob and Eloc',.05,'>',NO)],
 AE+'The sentence says "power" but describes Figure 5a, so it is read as efficiency; older low-alpha power did change in the occipital region (Figure 3a). Pre against post in older adults for Eglob and Eloc. '+ABS+' The paired signed-rank test is shown as a variant.')
claim('fig5b-high-alpha-efficiency-age-baseline','Before the task high-alpha network efficiency is higher in younger than in older adults.',H+'b',
 'For high alpha, younger adults demonstrated superior baseline network efficiency compared to older adults',None,
 ME+'Younger against older at pre (*** for Eglob and Eloc in Figure 5b). Reproduced when younger is higher with corrected p < 0.05 for both Eglob and Eloc; partially reproduced for one; not reproduced for none. The post-task comparison, marked * for Eglob and *** for Eloc in Figure 5b, is reported.')
claim('fig5b-high-alpha-efficiency-younger-decline','In younger adults high-alpha global and local efficiency decline after the task.',H+'b',
 'In the younger group, significant decreases in high-alpha power were observed post-task (all p values < 0.001)',[w('pre against post in younger adults, Eglob and Eloc',.001,'<',NY)],
 ME+'The sentence says "power" but describes Figure 5b, so it is read as efficiency; younger high-alpha power did not change (Figure 3b). Pre against post in younger adults. Reproduced when post is lower with corrected p < 0.05 (the threshold of Methods 2.6) for both Eglob and Eloc; partially reproduced for one; not reproduced for none.')
claim('fig5b-high-alpha-efficiency-older-change','In older adults high-alpha global and local efficiency change significantly after the task, according to the text; the figure marks both comparisons as not significant.',H+'b',
 'whereas in the older group, global weighted efficiency ( p = 0.005) and local efficiency ( p = 0.017) showed significant changes',
 [w('pre against post in older adults, Eglob',.005,None,NO,'Bonferroni, by the Figure 5 legend'),w('pre against post in older adults, Eloc',.017,None,NO,'Bonferroni, by the Figure 5 legend')],
 ME+'The text is followed for the claim; Figure 5b marks both comparisons ns, and the paper does not explain the difference. Pre against post in older adults. Reproduced when corrected p < 0.05 for both Eglob and Eloc, in either direction, as the text gives none (the means in Figure 5b are slightly lower post-task); partially reproduced for one; not reproduced for none. Uncorrected p values are shown as a variant, since a missing correction could explain the conflict.')
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
D.ignore_aliases=lambda *a:True
open(sys.argv[1],'w').write(HEAD+yaml.dump(dict(schema_version=2,paper='doi:10.3390/brainsci15060546',claims=C),Dumper=D,sort_keys=False,allow_unicode=True,width=98))
print(len(C),sum('quote' in c for c in C),sum('statistics' in c for c in C),sum('criterion' in c for c in C))
E
python3 $TMPDIR/scr/gen.py claims/yang-2025-differential.yaml
python tools/claims_check.py claims/yang-2025-differential.yaml paper/10.3390-brainsci15060546.txt
grep -nE "—|[Rr]ather" claims/yang-2025-differential.yaml; grep -nE "^ +[a-z_]+: .*: |^    [^-].*[^a-z_]: " claims/yang-2025-differential.yaml|head; sed -n 110,150p claims/yang-2025-differential.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

My indent override broke the YAML output, so I'm removing it. The other untracked names are probably sandbox placeholders, which I'll confirm.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/scr/gen.py';s=open(p).read()
s=s.replace("class D(yaml.SafeDumper):\n    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)\n","class D(yaml.SafeDumper): pass\n")
open(p,'w').write(s)
E
python3 $TMPDIR/scr/gen.py claims/yang-2025-differential.yaml
python tools/claims_check.py claims/yang-2025-differential.yaml paper/10.3390-brainsci15060546.txt
grep -niE "—|\brather\b" claims/yang-2025-differential.yaml
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/yang-2025-differential.yaml'))
def w(o,p):
    if isinstance(o,dict): [w(v,p+'/'+k) for k,v in o.items()]
    elif isinstance(o,list): [w(v,p) for v in o]
    elif isinstance(o,str) and ': ' in o: print('COLON',p,o)
w(d,''); ids=[c['id'] for c in d['claims']]; print(len(ids),len(set(ids)),sum(len(c.get('statistics',[])) for c in d['claims']))
for c in d['claims']:
    for i in ids:
        pass
E
sed -n 100,150p claims/yang-2025-differential.yaml; ls -ld scripts .bashrc .idea; awk 'length>110' claims/yang-2025-differential.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/yang-2025-differential.yaml`. The checker finds all 38 quotes and 70 statistical values in the text, with 0 problems.

**Text read**
- I read the PubMed Central full text (PMC12191227), including Methods, Tables 1 and 2 and the legends.
- `paper/` had no PDF, so I downloaded the publisher's open-access version and the figure images to a temp folder. I needed them for Figures 1 to 5 and the equations.
- The paper names no supplement and links no code.

**Counts**
- There are 38 claims: all have quotes and criteria, and 34 have statistics.
- None has `expected` values. The z and p values depend on hand-made artifact rejection, so criteria are judged on sign and significance.
- All claims use `data: dataset`.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Length of a discarded ±100 µV "piece" | samples beyond the limit, or whole 6 s windows |
| Formula for 1/f-corrected alpha power | linear ratio to the aperiodic fit, fitted peaks only, or log difference |
| GLMM coding | treatment coding (fits the table's signs), or sum-to-zero |
| Rescaling to (0, 1) for the beta model | min-max with a standard squeeze, or min-max with a small constant |
| Bonferroni family | 4 comparisons per panel, or all panels of the metric; for wPLI, 2016 pairs, or 2016 × 4 |
| Pre against post test | rank-sum as written, or paired signed-rank |
| wPLI segments | uninterrupted pieces, or 6 s segments |
| Network threshold 0.20 to 0.45 | proportion of edges kept, or absolute wPLI |
| Weighted local efficiency | Equation 8, or the toolbox's other version |

- **wPLI edge test:** the Figure 4 legend does not name it, so I took it from Methods 2.6.
- **wPLI formula:** Equation 6 as printed always gives 1. The criteria use the formula from the reference it cites (Vinck et al. 2011), which I supplied from knowledge, not from that paper.

**Missing from the paper**
- The 11 excluded participants are not identified.
- There is no list or rule for the artifacts and ICA components removed by hand, so any automatic substitute is an assumption.
- The wPLI filter and the number of significant edges are not given.

**Where the paper contradicts itself (noted in the claims)**
- **Older adults' offset and middle high-alpha power:** the text says both decrease after the task, but Figure 3 draws higher means. Either direction counts, and the one found is to be reported.
- **"Parietal" offset result:** I read it as frontal, following Figure 3c and the Discussion.
- **Older adults' high-alpha efficiency:** the text calls the change significant, but Figure 5b marks it ns.
- **Exponent interaction:** the Discussion says older adults steepen less, against the sign in Table 1. This has its own claim.
- **High-alpha wPLI decrease:** the Discussion limits it to older adults, but the Results and Figure 4e show it in younger adults too.
- **Table 1 age effects:** offset and exponent have identical z values, probably a copying slip.

## End of run

25 turns, 5 minutes, $1.82 at API prices, result: success.
