# braboszcz-2017 · claims-check · run 53116158885

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; cat docs/protocol.md; for t in paper/*.txt; do wc $t; python tools/claims_check.py claims/braboszcz-2017.yaml $t; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/braboszcz-2017.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Braboszcz, Cahn, Levy, Fernandez & Delorme (2017), PLoS ONE, "Increased Gamma
2	# Brainwave Amplitude Compared to Control in Three Different Meditation Traditions",
3	# doi:10.1371/journal.pone.0170647. Dataset OPENNEURO:ds003969.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC5261734, JATS flattened), in
8	# paper/10.1371-journal.pone.0170647.txt: main text, Materials and Methods, Tables 1 to 3 and the
9	# figure legends. The JATS lists no supplementary material. No PDF was supplied. Tables 1 and 2 were
10	# also read in the JATS at Europe PMC, and Figures 3 to 6 as images at the publisher's site. Values
11	# read off a figure are marked as such and are approximate.
12	#
13	# Code read. The data availability statement (in the JATS, not in the stored text) points to Zenodo
14	# doi:10.5281/zenodo.57911. That record holds two short R scripts, R_code_ANOVA.r (md5 c54e3cd6...)
15	# and R_code_boxplot.R (md5 450b009c...), both read. No EEG processing, permutation or correlation
16	# code is there. By its description and file list the record also holds the preprocessed EEG, the
17	# 60-110 Hz and 7-11 Hz spectra and per-subject median power tables; none of these was opened. They
18	# are outside the OpenNeuro dataset. An author who uses them (for example to identify the 64
19	# subjects) uses an outside input.
20	#
[... 975 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33b30085-5cd5-42f6-9570-b9c34b5e00af/tool-results/bzszxg8q6.txt; grep -n "Reader\|readings\|^#" $F | head -60; tail -25 $F; ls -la paper; grep -l "^checks:" claims/*.yaml | head -3
```

```
51:# Protocol for an attempt
65:  it against the paper. Readers never see the dataset's data.
78:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
93:## Reader
95:### 1. Get the paper
109:### 2. Read the paper's code
119:### 3. Write the claims file
166:     readings the paper's text plausibly allows, before the analysis. The
180:     is chosen), the criterion names the readings the paper's text allows,
191:     several readings does not apply: absence is judged on the paper's test
215:### 4. Data from outside the paper's own recordings
223:### 5. Check
236:### 6. Answer questions
249:## Author
265:### 1. Establish what can be tested
378:     change the outcome, run every reading, as for the readings a criterion
380:   - When the readings give different outcomes, or the paper does not settle
393:     notes (what is open, the passages that bear on it, how the readings
424:### 2. Check the data against its description
452:### 3. Write the entry
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
fold -s -w 400 paper/10.1371-journal.pone.0170647.txt | head -c 45000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 400 paper/10.1371-journal.pone.0170647.txt | tail -c +29001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 400 paper/10.1371-journal.pone.0170647.txt | tail -c +58001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 93,247p docs/protocol.md; for f in claims/abadchi-2020.yaml claims/adams-2017.yaml; do sed -n '/^checks:/,$p' $f; done; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/braboszcz-2017.yaml'))
print(d.keys(),type(d['claims'][0].get('expected')))
E
grep -n "checks\|expected" tools/claims_check.py | head -60
```

```
- `statistics`: the statistical support the paper reports for the
     finding, one entry per test or interval: what it compares (`about`,
     when there is more than one), the `test` and `statistic` as named, the
     `p`-value as a number (a bound such as "p < 0.05" is `p: 0.05` with
     `p_relation: "<"`; a printed "P = 0" is recorded as 0), any `corrected`
     for multiple comparisons, a confidence interval (`ci`), and `n` in
     words. It records the paper; the
     numbers the attempt must match, with tolerances, stay in `expected`.
     Record only tests whose result is the finding. A significance threshold
     used to select or count units, cells or pairs ("238 of 288 neurons were
     better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
     interval, or the stated spread); otherwise 10% of the reported value.
     For a reported range ("2 to 13%"), the claim holds inside the range
     widened by 10% of each bound. Give the reason for any other tolerance.
   - `criterion`: how the claim will be judged, for any claim that is not
     settled by its expected values alone ("similar", "many", "tended to").
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/z; cd $TMPDIR/z; curl -sS -m 60 https://zenodo.org/api/records/57911 | head -c 6000; for f in R_code_ANOVA.r R_code_boxplot.R; do curl -sSL -m 60 -o $f "https://zenodo.org/records/57911/files/$f?download=1"; echo; echo "== $f"; md5sum $f; head -c 7000 $f; done; for n in 3 4 5 6; do curl -sSL -m 90 -o f$n.png "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0170647.g00$n"; done; file f*.png
```

Result: the fetched text is not kept.

**Agent**

The scripts are as cited. Next I check the figures, since several criteria rest on values read off the images.

**Agent calls Bash**

```bash
cd $TMPDIR/z && python -c "
from PIL import Image
a=Image.open('f4.png').convert('RGB');print(a.size)
w,h=a.size
b=a.copy();b.thumbnail((1400,1400));b.save('f4s.png')
a.crop((0,0,w,h//4)).resize((2000,int(2000*(h//4)/w))).save('f4a.png')
a.crop((0,h//4,w,h//2)).resize((2000,int(2000*(h//4)/w))).save('f4b.png')
a.crop((0,h//2,w,h)).resize((1800,int(1800*(h-h//2)/w))).save('f4cd.png')
for n in '56':
  c=Image.open(f'f{n}.png').convert('RGB');c.thumbnail((1500,1700));c.save(f'f{n}s.png')
print('$TMPDIR')
"; echo $TMPDIR
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
/tmp/claude-1001
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n 119,149p docs/protocol.md; sed -n 1,200p schemas/claims.schema.json
```

```
ambiguity is recorded as a deviation.
   - Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
     Methods, the figure legends, the supplement, or the code the paper
     links, and the criterion says which. Search all of them before
     treating a detail as open.
   - A detail none of them fixes is recorded as a deviation that says so.
     If it cannot change the outcome (a plotting bin, a random seed), use a
     standard choice and say that it is one. If it could change the outcome
     (how folds are formed, what a measure is compared with, how a penalty
     is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
     the one they all give; when they give different outcomes, the author
     adopts the reading the paper best supports, as an assumption, or blocks
     the claim as `methods_underspecified` when no choice is defensible
     (author, step 1.6), with every result shown. An outcome that rests on a
     choice the paper does not make is marked as resting on an assumption.
   - For a claim of absence ("no difference", "did not change"), the
     criterion names the test and threshold the paper used. The claim is
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
which convert magick ffmpeg gm; python -c "import cv2" ; python -c "import matplotlib,numpy;print('mpl')"; cd $TMPDIR/z && python - <<'E'
import zlib,struct
def rd(fn):
    b=open(fn,'rb').read();p=8;d=b''
    while p<len(b):
        n,=struct.unpack('>I',b[p:p+4]);t=b[p+4:p+8];c=b[p+8:p+8+n];p+=12+n
        if t==b'IHDR': w,h=struct.unpack('>II',c[:8])
        if t==b'IDAT': d+=c
    r=zlib.decompress(d);s=w*3;prev=bytearray(s);rows=[]
    for y in range(h):
        o=y*(s+1);f=r[o];l=bytearray(r[o+1:o+1+s])
        if f==1:
            for i in range(3,s): l[i]=(l[i]+l[i-3])&255
        elif f==2:
            for i in range(s): l[i]=(l[i]+prev[i])&255
        elif f==3:
            for i in range(s): l[i]=(l[i]+(((l[i-3] if i>2 else 0)+prev[i])>>1))&255
        elif f==4:
            for i in range(s):
                a=l[i-3] if i>2 else 0;u=prev[i];c=prev[i-3] if i>2 else 0
                pa=abs(u-c);pb=abs(a-c);pc=abs(a+u-2*c)
                l[i]=(l[i]+(a if pa<=pb and pa<=pc else u if pb<=pc else c))&255
        rows.append(l);prev=l
    return w,h,rows
def wr(fn,rows,x0,x1,y0,y1,k):
    out=[]
    for y in range(y0,y1-k+1,k):
        L=bytearray()
        for x in range(x0,x1-k+1,k):
            for c in range(3): L.append(sum(rows[y+j][3*(x+i)+c] for j in range(k) for i in range(k))//(k*k))
        out.append(b'\0'+bytes(L))
    w=(len(out[0])-1)//3
    ch=lambda t,c: struct.pack('>I',len(c))+t+c+struct.pack('>I',zlib.crc32(t+c))
    open(fn,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,len(out),8,2,0,0,0))+ch(b'IDAT',zlib.compress(b''.join(out)))+ch(b'IEND',b''))
w,h,r=rd('f4.png')
wr('f4s.png',r,0,w,0,h,3)
wr('f4a.png',r,0,w,0,h//4,2);wr('f4b.png',r,0,w,h//4,h//2+200,2)
w,h,r=rd('f5.png');wr('f5s.png',r,0,w,0,h,3)
w,h,r=rd('f6.png');wr('f6s.png',r,0,w,0,h,3)
E
ls
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import cv2
ModuleNotFoundError: No module named 'cv2'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import matplotlib,numpy;print('mpl')
    ^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'matplotlib'
R_code_ANOVA.r
R_code_boxplot.R
f3.png
f4.png
f4a.png
f4b.png
f4s.png
f5.png
f5s.png
f6.png
f6s.png
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/f3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/f4s.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/f4a.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/f4b.png"
}
```

Result: no output.

## Prompt

[Image: original 2095x502, displayed at 2000x479. Multiply coordinates by 1.05 to map to original image.]

Result: no output.

**Message**

[Image: original 2095x602, displayed at 2000x575. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/f5s.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/f6s.png"
}
```

Result: no output.

**Agent**

Most of it holds up. Before editing I need to zoom in on the Figure 4A electrode marks and see how the registry handles tolerances when a paper prints an SD.

**Agent calls Bash**

```bash
cd $TMPDIR/z && cat > crop.py <<'E'
import zlib,struct
b=open('f4.png','rb').read();p=8;d=b''
while p<len(b):
    n,=struct.unpack('>I',b[p:p+4]);t=b[p+4:p+8];c=b[p+8:p+8+n];p+=12+n
    if t==b'IHDR': w,h=struct.unpack('>II',c[:8])
    if t==b'IDAT': d+=c
s=w*3;N=910;r=zlib.decompressobj().decompress(d,(s+1)*N)
prev=bytearray(s);rows=[]
for y in range(N):
    o=y*(s+1);f=r[o];l=bytearray(r[o+1:o+1+s])
    for i in range(s) if f else ():
        a=l[i-3] if i>2 else 0;u=prev[i];c=prev[i-3] if i>2 else 0
        if f==1:q=a
        elif f==2:q=u
        elif f==3:q=(a+u)>>1
        else:
            pa=abs(u-c);pb=abs(a-c);pc=abs(a+u-2*c);q=a if pa<=pb and pa<=pc else u if pb<=pc else c
        l[i]=(l[i]+q)&255
    rows.append(l);prev=l
def wr(fn,x0,x1,y0,y1):
    raw=b''.join(b'\0'+bytes(rows[y][3*x0:3*x1]) for y in range(y0,y1))
    ch=lambda t,c: struct.pack('>I',len(c))+t+c+struct.pack('>I',zlib.crc32(t+c))
    open(fn,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',x1-x0,y1-y0,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw))+ch(b'IEND',b''))
for i,x in enumerate((150,1030,1890)): wr(f'z{i}.png',x,x+660,540,905)
E
time timeout 60 python crop.py
```

```
real	0m0.082s
user	0m0.053s
sys	0m0.029s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n -i "zenodo\|availability" paper/*.txt | head; grep -l -iE "tolerance.{0,80}(SD|standard deviation|spread)|(SD|spread).{0,80}tolerance" claims/*.yaml | wc -l; grep -h -iE -A1 "tolerance.{0,80}(SD|standard deviation|stated spread)|(SD|stated spread).{0,80}tolerance" claims/*.yaml | head -50
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/z0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/z1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/z2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/braboszcz-2017.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("""#    Oz, O2 and Iz; (b) every""","""#    Oz and O2 (Iz is marked for HYT and VIP; for ISY it carries a small dot with a stray square
#    beside it, so its mark is unclear); (b) every""")
r("""The region around 50 Hz is excluded (Figure 3 legend). Open""","""The region around 50 Hz is excluded (Figure 3 legend); its
#    bounds are not stated, and the image blanks about 47 to 53 Hz. Open""")
r("""# significance. Significance is p < 0.05 unless the criterion says otherwise.
""","""# significance. Significance is p < 0.05 unless the criterion says otherwise.
#
# Tolerances. Means in Tables 1 and 2 get 10% of the value. The printed SDs are the spread between
# subjects, not the uncertainty of the mean, and would admit almost any value (15475 +/- 12748
# hours), so they are not used. Correlations use the paper's confidence interval.
""")
r("""# largest value in Fig 4C (about 40), though both are said to show the same measure.
""","""# largest value in Fig 4C (about 40), though both are said to show the same measure. The depth scale is
# 1 to 10 in the Methods and 0 to 10 in the Results. The Discussion (Psychometric data, paragraph 2)
# says HYT scored lower on relaxation after meditation than after mind wandering, while the Results
# report no significant difference. The Abstract and Discussion give HYT a state-related 10-11 Hz
# decrease, while the Results and Discussion say no state effect was found.
""")
r("""partially reproduced when the tests hold but a mean does not, or when one of the two differences
    from ISY holds.""","""partially reproduced when the tests hold but a mean does not, when one of the two differences
    from ISY holds, or when both hold but HYT and VIP also differ.""")
r("""partially reproduced when one of the two
    differences from VIP holds.""","""partially reproduced when one of the two
    differences from VIP holds, or both do but ISY and HYT also differ.""")
r("""these with 16 subjects. Reproduced when ISY""","""these with 16 subjects. The coding is open too, since the hindrance means of 4.2 with an SD of 4.5
    in Table 2 suit sums only if items are counted from 0 and not from the stated 1; an offset does not
    change a signed-rank or rank-sum test. Table 2's relaxation means (first column, then second) are CTR
    10 and 10, HYT 10 and 11, ISY 13 and 11, VIP 12 and 10, given for comparison only, as the columns
    are headed Habitual and Exp. Reproduced when ISY""")
r("""higher after meditation at p < 0.05 and CTR does not differ; partially reproduced when two of the
    three effects hold.""","""higher after meditation at p < 0.05 and CTR does not differ; partially reproduced when two of the
    three effects hold, or all three do but CTR also differs. Table 2's hindrance means (first column,
    then second) are CTR 7.8 and 7.7, HYT 13 and 10, ISY 4.2 and 9.0, VIP 5.4 and 9, given for
    comparison only.""")
r("""tests. Figure 3 shows Oz, so the result is read at Oz. Reproduced when more than half of the 1 Hz
    bins in each of the two ranges are significant;""","""tests. Figure 3 shows Oz, so the result is read at Oz. The paper shades both ranges whole and states
    no rule for a range, so half of its bins is this file's dividing line. Reproduced when more than half
    of the 1 Hz bins in each of the two ranges are significant;""")
r("""    Hz power (M1 to M4). Reproduced when no cluster""","""    Hz power (M1 to M4). The sentence names no band; these two are the ranges of interest the same
    section defines, and the Discussion repeats the result for gamma in every group (Gamma activity as a
    trait effect, paragraph 1) and for alpha in VIP. Reproduced when no cluster""")
r("""    Band, (a) 60-110 Hz as""","""    Power in a band, not named, (a) mean or (b) median over its bins, as in M6.
    Band, (a) 60-110 Hz as""")
r("""Spectra as in M4, left and right pooled (Figure
    5D).""","""Spectra as in M4, left and right pooled, groups
    compared in MED (Figure 5D).""")
r("""wandering too the Vipassana group has higher 7-11 Hz power than each other group, mainly
    at frontal and central sites against controls and Isha Shoonya and at all sites against Himalayan yoga.""","""wandering too the Vipassana group has higher 7-11 Hz power than each other group, mainly
    at frontal and fronto-central sites against controls, at frontal and central sites against Isha
    Shoonya, and at all sites against Himalayan yoga.""")
r("""including frontal (Fp, AF,
    F or FC) electrodes against CTR and ISY and all electrodes against HYT;""","""including frontal (Fp, AF,
    F or FC) electrodes against CTR, frontal and central (C) electrodes against ISY, and all electrodes
    against HYT;""")
r("""stricter levels (0.01, and 0.005 for HYT) are met is reported.""","""stricter levels (0.01, and 0.005 for HYT) are met is reported, with the electrodes at p < 0.01, the
    level of the dots in Figure 6A.""")
s=s.rstrip('\n')+"""
checks:
- date: 2027-01-01
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, the images of Figures 3 to 6 at the publisher's site and the two R
    scripts on Zenodo (checksums as stated). No data file of the dataset or of Zenodo was opened.
  - Opening comment, M5, Iz was listed as marked in all three maps of Figure 4A; the ISY map does not
    clearly mark it, so it is out of the list and the doubt is stated.
  - Opening comment, M4, the bounds of the excluded region around 50 Hz were not named as open; added,
    with the range blanked in Figure 3.
  - Opening comment, tolerances, the 10% used for means printed with an SD had no reason; added.
  - Opening comment, inconsistencies, added the two depth scales, the Discussion's lower HYT relaxation
    against the Results, and the HYT 10-11 Hz decrease against the absence of state effects.
  - table1-meditation-experience, habitual-depth-between-groups and hindrance-within-groups, the case where
    the effects hold but the stated absence fails had no outcome; now partially reproduced.
  - relaxation-higher-after-meditation and hindrance-within-groups, Table 2's means were not given; added for
    comparison only, because the column headings conflict with the text. The item coding is named as open.
  - fig3-bands-differ-in-meditation, the rule of half the bins is not in the paper; now marked as this
    file's choice.
  - no-med-imw-difference-within-groups, the choice of the two bands had no source; the passages that
    support it are cited.
  - gamma-low-ratio-hyt-over-ctr, how power is summarised within a band is not stated and was not named as
    open; added, with readings. The two claims that depend on it take the same readings.
  - fig5d-muscle-components-no-difference, the group comparison is for meditation in the legend of Figure
    5D; added.
  - fig6a-vipassana-alpha-meditation, the dots of Figure 6A are at p < 0.01 by its legend; added to what is
    reported.
  - vipassana-alpha-mind-wandering, the statement gave central sites for the contrast with controls, where
    the paper says fronto-central; corrected, and the criterion now asks for central electrodes against ISY.
  - Not settled, M1, the paper does not list the 64 subjects or the matching rule, and every claim on
    groups rests on them.
  - Not settled, M3, the electrodes and components removed by eye are not listed, so an automatic stand-in
    is an assumption.
  - Not settled, M5, neither electrode set is listed; the readings of the frontal set are this file's.
  - Not settled, several dividing lines are this file's and not the paper's, namely p up to 0.10 for a trend
    (depth-not-different-from-habitual, gamma-imw-trend), half of the electrode set
    (fig4a-gamma-trait-topography) and half of the controls for "most" (fig4c-gamma-distribution).
  - Not settled, gamma-low-ratio-hyt-over-ctr, 15 degrees of freedom does not fit an unpaired test of two
    groups of 16; both readings stay.
  - Not settled, himalayan-lower-high-alpha, no test of it is in the Results, so its comparison stays open.
  - Not checked, the opening comment's account of the archive's four blocks, which is not from the paper.
  - No claim was added. The remark that the gamma difference is larger at medial frontal and occipital than
    at temporal sites (Analysis of muscular and ocular artifactual activity, last paragraph) has no test
    and no claim of its own.
"""
open(p,'w').write(s)
E
python $TMPDIR/ed.py && python tools/claims_check.py claims/braboszcz-2017.yaml paper/10.1371-journal.pone.0170647.txt; grep -n "—\|\brather\b" claims/braboszcz-2017.yaml; awk 'length>115' claims/braboszcz-2017.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/braboszcz-2017.yaml'));print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes']])"; git status --short; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/braboszcz-2017.yaml: 43 claims, 43 quotes, 59 statistical values, 0 problems` (same before and after my edits).

I read the claims against the full text, the images of Figures 3 to 6, and the two R scripts on Zenodo. I opened no data files. Quotes, statistics, expected values and source locations hold up.

## Changes by claim
- **Opening comment:**
  - **Figure 4A electrodes (M5):** Iz is removed from those marked in all three maps, because its mark is unclear in the ISY map.
  - **50 Hz exclusion (M4):** its bounds are now named as open.
  - **Tolerances:** the 10% used for means now has a stated reason.
  - **Inconsistencies:** three more in the paper are listed.
- **`vipassana-alpha-mind-wandering`:** the statement said central sites against controls, where the paper says fronto-central. I corrected it, and the criterion now asks for central electrodes against ISY.
- **`table1-meditation-experience`, `habitual-depth-between-groups`, `hindrance-within-groups`:** there was no outcome for when the effects hold but the stated absence fails. This now counts as partially reproduced.
- **`relaxation-higher-after-meditation`, `hindrance-within-groups`:** Table 2 means are added for comparison only. The item coding is named as open in the first.
- **`gamma-low-ratio-hyt-over-ctr`:** how power is summarised within a band is now named as open, with readings.
- **`no-med-imw-difference-within-groups`:** the choice of two bands now cites its source.
- **`fig3-bands-differ-in-meditation`:** the half-of-bins rule is now marked as this file's choice, not the paper's.
- **`fig5d-muscle-components-no-difference`, `fig6a-vipassana-alpha-meditation`:** details from the figure legends are added.

No claim was added or removed. Every main finding has a claim, and none comes from outside the paper.

## Still open
- The paper does not list the 64 subjects or its matching rule, and every group claim rests on them.
- It does not list the electrodes and components removed by eye, or the frontal and parieto-occipital electrode sets.
- Some cut-offs are this file's own: p up to 0.10 for a "trend", half of the electrode set, and half of the controls for "most".
- The 15 degrees of freedom given for the power ratio test do not fit an unpaired test of two groups of 16.
- The HYT 10-11 Hz decrease has no test in the Results, so what it is compared with is unclear.
- I did not check the opening comment's description of the archive's four blocks, which does not come from the paper.

**Ready for an attempt:** yes (`ready: true`). Nothing was committed or pushed.

## End of run

26 turns, 3 minutes, $1.32 at API prices, result: success.
