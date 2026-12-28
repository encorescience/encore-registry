# buffolo-2021 · claims-check · run 52053496316

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs | head -60; grep -n -i "reader" -A70 docs/protocol.md | head -230; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/buffolo-2021.yaml"
}
```

```
1	# Claims for Buffolo, Petrosino, Albini et al. (2021), Cell Death & Disease 12:180, on ZENODO:17805854.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
3	# protocol as stated in docs/protocol.md (pilot-20).
4	#
5	# Text read: the version of record, full text with Methods and figure legends (Europe PMC JATS,
6	# PMC7884694), and the supplement (41419_2021_3465_MOESM1_ESM.docx, Supplementary Figures 1 to 3
7	# with legends). The significance marks are printed only in the figures, so Figures 1 to 6 were read
8	# in the PMC open-access PDF and Supplementary Figures 1 to 3 in the docx. The correction of
9	# 2023-05-08 (doi:10.1038/s41419-023-05805-0) was read too: it changes the funding statement only.
10	# The paper links no analysis code, so none was read. It names Minianalysis, Prism 7, SigmaStat 13
11	# and ImageJ. Of the dataset only the title and description on Zenodo were read; they say that it is
12	# the dataset of this paper, without listing experiments.
13	#
14	# The data the paper used, as it reports them (all in vitro, mouse):
15	# - N2a neuroblastoma cells, differentiated 3 days in retinoic acid, 24 h in supernatant of activated
16	#   (Stim) or non-activated (NS) T cells (Figure 1a to 1d), or treated with IL-1beta (Suppl. Figure 1).
17	# - Primary cortical neurons, C57BL/6J, embryonic day 17. T cell supernatant from 7 to 8 DIV
18	#   (Figure 1e to 1h); contactless co-culture for 24 h with LPS-activated or vehicle-treated microglia
19	#   from 14 DIV (Figure 2); TNF-alpha, IL-1beta, IFN-gamma, IL-6 or their mix, 20 ng/ml each, from
20	#   7 DIV for 24 h, and IL-1beta for 20 min to 72 h (Figure 3; Figure 4a to 4c); IL-1beta or vehicle
[... 862 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/buffolo-2021.yaml paper/10.1038-s41419-021-03465-6.txt; sed -n 155,175p docs/protocol.md; ls -la paper; grep -n "" paper/*.txt | sed -n 1,150p | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -ln "^checks:" claims/*.yaml | head -3; f=$(grep -ln "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -40; mkdir -p $TMPDIR/d; cd $TMPDIR/d && python3 -I -c "
import zipfile,sys
z=zipfile.ZipFile('paper/10.1038-s41419-021-03465-6.supp-41419_2021_3465_MOESM1_ESM.docx')
for i in z.infolist(): print(i.filename,i.file_size)
import re
x=z.read('word/document.xml').decode()
print(re.sub('<[^>]+>','',x.replace('</w:p>','\n')))
for i in z.namelist():
    if 'media' in i: open(i.split('/')[-1],'wb').write(z.read(i))
"; ls -la $TMPDIR/d
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41419-021-03465-6.txt",
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/d; python3 -c "import PIL; print(PIL.__version__)"; which convert pdftoppm tiffutil; python3 -c "import fitz" ; file *; curl -sSIL -m 20 "https://europepmc.org/articles/PMC7884694?pdf=render" | head -20
```

Result: the fetched text is not kept.

**Agent**

Europe PMC's PDF link is behind a bot challenge, so I'll leave that alone and try the publisher's own open-access copy for the figures.

**Agent calls Bash**

```bash
sed -n 151,185p paper/10.1038-s41419-021-03465-6.txt | cut -c1-9000; mkdir -p $TMPDIR/fig; cd $TMPDIR/fig; curl -sSL -m 60 -o p.pdf -w '%{http_code} %{content_type}\n' https://www.nature.com/articles/s41419-021-03465-6.pdf; file p.pdf; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install pymupdf pillow 2>&1 | tail -2
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 185,200p paper/10.1038-s41419-021-03465-6.txt | cut -c1-1500; cd $TMPDIR/fig; head -c 600 p.pdf; for i in 1 2 3 4 5 6; do curl -sSL -m 60 -o f$i.png -w '%{http_code} %{content_type}\n' https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41419-021-03465-6/MediaObjects/41419_2021_3465_Fig${i}_HTML.png; done; curl -sSL -m 60 "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC7884694" | head -c 800; curl -sS -m 60 "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC7884694" | head -c 2500; file *
$TMPDIR/v/bin/python - <<E
from PIL import Image
import os
d=os.environ['TMPDIR']+'/d/'
for f in ['image1.tiff','image2.png','image3.tiff']:
    im=Image.open(d+f).convert('RGBA'); b=Image.new('RGBA',im.size,'white'); b.alpha_composite(im); b=b.convert('RGB'); b.thumbnail((1500,1900)); b.save(d+f.split('.')[0]+'_s.png'); print(b.size)
E
```

Result: the fetched text is not kept.

**Agent**

The official PMC open-access bucket holds the paper's files.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; curl -sS -m 60 "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC7884694" | grep -o '<Key>[^<]*'; curl -sS -m 90 -o p.pdf https://pmc-oa-opendata.s3.amazonaws.com/PMC7884694.1/PMC7884694.1.pdf; file p.pdf
$TMPDIR/v/bin/python - <<E
import fitz
d=fitz.open('p.pdf')
for i,p in enumerate(d):
    print(i,p.rect,[ (p.get_image_rects(x[0])[0],x[2],x[3]) for x in p.get_images()], len(p.get_drawings()))
    t=p.get_text()
    import re
    print(re.findall(r'Fig\. \d [A-Z][^\n]{0,60}',t))
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/image1_s.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/image2_s.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/image3_s.png"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; $TMPDIR/v/bin/python -W ignore - <<E
import pymupdf as fitz
from PIL import Image
d=fitz.open('p.pdf')
for k,i in enumerate(range(6,12),1):
    x=[y for y in d[i].get_images()][0][0]
    p=fitz.Pixmap(d,x); 
    if p.n>3: p=fitz.Pixmap(fitz.csRGB,p)
    p.save(f'F{k}.png'); print(k,p.width,p.height)
im=Image.open('F1.png');w,h=im.size
im.crop((0,0,w,h//2)).save('F1a.png'); im.crop((0,h//2,w,h)).save('F1b.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/F1a.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/F1b.png"
}
```

```
1 1650 2163
2 1350 922
3 1400 1206
4 1350 1836
5 1400 1762
6 1400 1462
Shell cwd was reset to
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/F2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/F3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/F4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/F5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/F6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; $TMPDIR/v/bin/python - <<E
from PIL import Image
a=Image.open('F5.png').crop((350,510,770,770)).resize((1260,780))
b=Image.open('../d/image3.tiff').convert('RGB'); s=b.size[0]/1409
b=b.crop([int(v*s) for v in (760,790,950,1050)]); b=b.resize((570,780))
c=Image.new('RGB',(1830,780)); c.paste(a,(0,0)); c.paste(b,(1260,0)); c.save('z.png')
E
curl -sS -m 40 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1038/s41419-023-05805-0%22&format=json&resultType=core" | head -c 2500; echo; curl -sS -m 40 https://api.crossref.org/works/10.1038/s41419-023-05805-0 | head -c 1500
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; curl -sS -m 40 https://pmc-oa-opendata.s3.amazonaws.com/PMC10167359.1/PMC10167359.1.txt | head -c 2500
cd - >/dev/null; cat > $TMPDIR/e.py <<'E'
import re,textwrap
F='claims/buffolo-2021.yaml'
s=open(F).read()
def sub1(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a,s.count(a)); s=s.replace(a,b)
# header
sub1("""#   20 ng/ml""","#   20 ng/ml",0) if False else None
sub1("""#   7 DIV for 24 h, and IL-1beta for 20 min to 72 h (Figure 3; Figure 4a to 4c); IL-1beta or vehicle
#   for 20 min at 7 DIV, recorded or stained at 14 DIV (Figure 4d to 4f; Suppl. Figure 2).
""","""#   7 DIV for 24 h, and IL-1beta for 20 min to 72 h (Figure 3); IL-1beta for 24 h (Figure 4a, 4b) or
#   20 min (Figure 4c), age not stated; IL-1beta or vehicle for 20 min at 7 DIV, recorded or stained
#   at 14 DIV (Figure 4d to 4f; Suppl. Figure 2).
""")
sub1("""# - Sample sizes printed: Figure 4e, 4f vehicle 23 and IL-1beta 22 neurons; Figure 5 mEPSCs 16, 18, 13
#   and 15, mIPSCs 27, 29, 30 and 26 neurons (deltaCre vehicle, deltaCre IL-1beta, Cre vehicle, Cre
#   IL-1beta); Suppl. Figure 2, 8 samples from 3 preparations. Elsewhere only "at least" 2 or 3
#   independent experiments, with every data point plotted.
""","""# - Sample sizes printed: Figure 4e, 4f vehicle 23 and IL-1beta 22; Figure 5 mEPSCs 16, 18, 13 and 15,
#   mIPSCs 27, 29, 30 and 26 (deltaCre vehicle, deltaCre IL-1beta, Cre vehicle, Cre IL-1beta); Figure
#   2d, three preparations; Suppl. Figure 2, 8 samples from 3 preparations; Suppl. Figure 3, 5 to 9
#   points. Elsewhere only "at least" 2 or 3 independent experiments or preparations, with the data
#   points plotted. The legends do not name the unit of the Figure 4 and 5 counts; the Figure 4 legend
#   says that points come from distinct culture dishes. One point per recorded neuron is this file's
#   reading, from the Methods and Results, which describe recordings of single patched neurons.
# - Data availability: "from the corresponding author on reasonable request". The paper cites no
#   deposit and no dataset version.
""")
i=s.index('claims:\n'); head,body=s[:i],s[i:]
parts=re.split(r'(?m)^(?=- id: )',body)
def get(b):
    m=re.search(r'(?m)^  criterion: (.*(?:\n    .*)*)',b); return m
def edit(cid,pairs):
    for k,b in enumerate(parts):
        if b.startswith(f'- id: {cid}\n'):
            m=get(b); c=' '.join(m.group(1).split())
            for a,r in pairs:
                assert c.count(a)==1,(cid,a,c.count(a)); c=c.replace(a,r)
            assert ': ' not in c and ' #' not in c
            w=textwrap.fill('criterion: '+c,width=104,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
            parts[k]=b[:m.start()]+w+b[m.end():]; return
    raise KeyError(cid)
def ids(): return [re.match(r'- id: (\S+)',p).group(1) for p in parts if p.startswith('- id')]
P1='relative to the control mean, which the figure puts at 1.'
edit('fig1e-neuron-rest-mrna-trend',[(P1,'relative to control (the NS bar is drawn at about 1).')])
edit('fig1f-neuron-rest4-unchanged',[(P1,'relative to control. The NS bar is drawn at about 0.3 and not at 1, so what the values were scaled to is open; the tests do not depend on a common scale factor.'),
 ('The NS mRNA bar (about 0.3) lies below','The NS mRNA bar lies below')])
edit('fig2d-microglia-rest-mrna-up',[('(c) the same with the correction.','(c) the same with the correction. With three points per group only (b) can fall below 0.05 (0.0495 when the groups do not overlap), so it is the reading that the printed p < 0.05 supports.')])
edit('fig3a-il1b-selective-rest-mrna',[('The figure plots as few as two points for some treatments, so their','The figure plots as few as three points for a treatment (the mix), so the other treatments\'')])
edit('fig3c-il1b-rest-mrna-fast',[('Partially reproduced when only one of the two holds. The results at 24, 48 and 72 h are reported against the marks in the figure.','Partially reproduced when only one of the two holds, not reproduced when neither does. The results at 24, 48 and 72 h are reported against the marks in the figure and do not decide.')])
edit('figs1-n2a-il1b-rest-rest4-up',[('The dose and duration','The figure labels the two groups NS and Stim; the legend says that they are control and IL-1β-treated cells. The dose and duration')])
edit('figs3-cre-lowers-rest',[('Unpaired two-tailed','The protein panel appears to plot four points per group, fewer than the 5 to 9 of the legend. Unpaired two-tailed')])
old='the only hint is that the cumulative amplitude curves leave zero near 5 pA.'
new='the only hint is that the cumulative amplitude curves of Figure 5c leave zero near 5 pA, except that of ΔCre IL-1β, which leaves it at 2 to 3 pA and is at about 0.2 by 5 pA.'
for c in ['fig5b-control-mepsc-frequency-down','fig5c-control-mepsc-amplitude-down','fig5bc-rest-ko-mepsc-upscaling','fig5b-rest-ko-occludes-frequency','fig5c-rest-ko-occludes-amplitude']: edit(c,[(old,new)])
SYN=['fig6b-control-excitatory-density-down','fig6bd-rest-ko-synapse-density-up','fig6b-rest-ko-occludes-excitatory-density','fig6d-il1b-spares-inhibitory-density']
for c in SYN: edit(c,[('Counting was manual, so images without counts leave the measure open.','Puncta count when the area of co-localization is 0.1 to 2 μm² (printed as mm², Methods, Immunofluorescence). Counting was manual, so images without counts leave the measure open. The legend says that points come from independent coverslips, and not whether a point is one dendrite or a coverslip mean; where the dataset gives several counts per coverslip, the readings are (i) each count and (ii) the mean per coverslip.')])
edit(SYN[1],[('or both are and the excitatory increase is not larger.','or both are and the excitatory increase is not larger. Not reproduced when neither is.')])
for c in ['fig6e-control-calcium-frequency-down','fig6e-rest-ko-occludes-calcium']: edit(c,[('The legend says that points come from independent coverslips.','The legend says that points come from independent coverslips, while regions of interest were drawn around single cells (Methods); how cells are combined is not given, so where the dataset gives values per cell the readings are (i) the mean per coverslip and (ii) each cell.')])
body=''.join(parts)
# n strings: unit not named by the legends
body,n1=re.subn(r'(?m)^(    n: \d+ .*) neurons$',r'\1 (unit not named in the legend)',body); print('n edits',n1)
a='n: 5 to 9 points per group, as the legend gives for the whole figure'
assert body.count(a)==2
j=body.rindex(a); body=body[:j]+'n: 5 to 9 per group in the legend for the whole figure, about 4 plotted in this panel'+body[j+len(a):]
s=head+body
open(F,'w').write(s)
E
python3 $TMPDIR/e.py && grep -n "    n:" claims/buffolo-2021.yaml && git diff --stat
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sS -m 40 https://pmc-oa-opendata.s3.amazonaws.com/PMC10167359.1/PMC10167359.1.txt | tail -c +2900 | head -c 1800; echo
python3 - <<'E'
F='claims/buffolo-2021.yaml'
s=open(F).read().rstrip('\n')+'\n'
ch=["Header. Figure 4a to 4c was described as treated from 7 DIV; the paper gives no age for those panels, so the header now says so and gives the times (24 h, 24 h, 20 min).",
"Header. Added the sample sizes the paper prints for Figure 2d and Supplementary Figure 3, which the header said were not printed, and the Data availability statement (on request, no deposit or version cited).",
"Header, all mEPSC and mIPSC claims. The sample sizes were given as neurons; the legends of Figures 4 and 5 print n without a unit, and Figure 4 says points come from distinct culture dishes. The `n` fields now say that the unit is not named, and one point per neuron is stated as this file's reading.",
"fig1e-neuron-rest-mrna-trend, fig1f-neuron-rest4-unchanged. The criterion said that the figure puts the control mean at 1; the NS bar is at about 1 in Figure 1e and at about 0.3 in Figure 1f. Corrected, and the scaling of Figure 1f named as open.",
"fig2d-microglia-rest-mrna-up. Added that only the normal approximation without continuity correction can give p < 0.05 with three points per group, so the printed mark supports that reading.",
"fig3a-il1b-selective-rest-mrna. The criterion said that the figure plots as few as two points; that is Figure 3b. Figure 3a plots at least three.",
"fig3c-il1b-rest-mrna-fast. Added when the claim is not reproduced, and that the 24, 48 and 72 h results do not decide.",
"figs1-n2a-il1b-rest-rest4-up. Added that the figure labels the groups NS and Stim, so that the author can match them to the legend's control and IL-1β.",
"figs3-cre-lowers-rest. The `n` of the protein test repeated the legend's 5 to 9; the panel shows about four points per group. Both are now given.",
"fig5b-control-mepsc-frequency-down, fig5c-control-mepsc-amplitude-down, fig5bc-rest-ko-mepsc-upscaling, fig5b-rest-ko-occludes-frequency, fig5c-rest-ko-occludes-amplitude. The criterion said that the cumulative amplitude curves leave zero near 5 pA; in Figure 5c the ΔCre IL-1β curve leaves it at 2 to 3 pA. Corrected.",
"All four Figure 6b and 6d claims. Added the size limit for co-localization puncta (0.1 to 2, Methods, Immunofluorescence), which was missing, and the open question of whether a point is one dendrite or a coverslip mean, with both readings.",
"fig6bd-rest-ko-synapse-density-up. Added when the claim is not reproduced.",
"Both Figure 6e claims. Added that the Methods draw regions around single cells while the legend's points come from coverslips; how cells are combined is open, with both readings.",
"Open. The family of the Bonferroni comparisons (Figures 3, 5 and 6) and the test used in each panel of Figure 1 are not given anywhere in the paper; the criteria name the readings.",
"Open. The NS bars of Figures 1e and 1f look closer to the median than to the mean of their points, although the legend says mean and sem. This was read by eye and cannot be settled from the paper.",
"Open. The puncta areas are printed in mm²; μm² is a reading, since boutons cannot be that large.",
"Open. The paper gives no event detection threshold, recording length, densitometry method or nuclear outline, so claims on those measures need per-point values in the dataset."]
s+="checks:\n- date: 2026-12-27\n  kind: agent\n  model: claude-opus-5-6\n  ready: true\n  changes:\n"
for c in ch:
    assert ': ' not in c and ' #' not in c; s+="  - "+c+"\n"
open(F,'w').write(s)
E
python tools/claims_check.py claims/buffolo-2021.yaml paper/10.1038-s41419-021-03465-6.txt | head -5
grep -n -i "rather\|—" claims/buffolo-2021.yaml; git status --short
git show HEAD:claims/buffolo-2021.yaml > $TMPDIR/o.yaml
python - <<'E'
import yaml,os
a=yaml.safe_load(open(os.environ['TMPDIR']+'/o.yaml'));b=yaml.safe_load(open('claims/buffolo-2021.yaml'))
assert [c['id'] for c in a['claims']]==[c['id'] for c in b['claims']]
for x,y in zip(a['claims'],b['claims']):
    d=[k for k in x if x[k]!=y.get(k)]
    if d: print(x['id'],d)
print(len(b['checks'][0]['changes']), b['checks'][0]['date'])
E
```

Result: the fetched text is not kept.

**Agent**

**The claims file is ready for an attempt** (`ready: true`). I made corrections and recorded them under `checks`; no claim id changed and nothing was committed.

**Checker, after the edits:** `claims/buffolo-2021.yaml: 42 claims, 41 quotes, 45 statistical values, 0 problems`

I checked every claim against the full text and the supplement. I read Figures 1 to 6 from the open-access PDF in the PMC public bucket, because `paper/` holds no PDF. Every significance mark in the file matches the figures. Each main finding has a claim, and no claim comes from outside this paper. The 2023 correction changes only the funding statement, as the file says.

## Changes
- **Header:**
  - It dated Figure 4a to 4c from 7 DIV, but the paper gives no age for them.
  - I added the sample sizes for Figure 2d and Supplementary Figure 3, and the data availability statement.
- **mEPSC and mIPSC claims (Figures 4 and 5):** the file gave `n` as neurons, but the legends name no unit. One point per neuron is now stated as a reading.
- **fig1e mRNA, fig1f:** the control bar is not at 1 in Figure 1f (it is about 0.3), so the scaling is now named as open. In Figure 1e it is at about 1.
- **fig2d:** only the normal approximation without correction can give p < 0.05 with three points per group. The criterion now says so.
- **fig3a:** the smallest group has three points, not two.
- **fig3c, fig6bd:** I added when each claim is not reproduced. In fig3c, the 24, 48 and 72 h results do not decide.
- **figs1:** I noted that the figure labels the groups NS and Stim.
- **figs3:** the protein panel plots about four points per group, while the legend says 5 to 9. Both are now given.
- **Five mEPSC claims (Figure 5b, 5c):** the ΔCre IL-1β amplitude curve leaves zero at 2 to 3 pA, not near 5 pA.
- **Figure 6b and 6d claims:** I added the missing puncta size limit from the Methods. Whether a point is one dendrite or a coverslip mean is now open, with both readings.
- **Figure 6e claims:** how cells are combined per coverslip is now open, with both readings.

## Still open
The paper does not settle these:
- Which comparisons the Bonferroni correction covers, and which test each Figure 1 panel used. The criteria list the readings.
- The control bars in Figures 1e and 1f look closer to medians than means, by eye, although the legend says means.
- Puncta areas are printed in mm²; μm² is a reading.
- The event detection threshold, recording length, densitometry method and nuclear outline are not given. Claims on those measures need per-point values in the dataset.

## End of run

25 turns, 2 minutes, $1.55 at API prices, result: success.
