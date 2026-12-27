# mikkelsen-2017 · claims · run 51955034058

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1} /^## .*Author/{p=0} p' docs/protocol.md | head -c 28000; grep -n '^#' docs/protocol.md; ls -la paper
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
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls claims | head -80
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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; head -c 28000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +28001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +57001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/xml $TMPDIR/figs; cd $TMPDIR
curl -sS -m 60 -o xml/p.xml -w '%{http_code}\n' https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5606130/fullTextXML
curl -sSL -m 120 -o figs/s.zip -w '%{http_code}\n' 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5606130/supplementaryFiles?includeInlineImage=true'
ls -l xml figs; unzip -l figs/s.zip; grep -o '<disp-formula.*</disp-formula>' xml/p.xml | head -c 6000; grep -o '<fn .\{0,400\}' xml/p.xml | head; echo $TMPDIR
```

**Agent calls Bash**

```bash
cat papers/datasets/mikkelsen-2017.yaml; grep -rl "mikkelsen-2017\|ds004348" --include=* . 2>/dev/null | grep -v '^./.git/' | head; grep -lE "read from the (figure|image)|figure image|digiti[sz]ed" claims/*.yaml | head
```

Result: the fetched text is not kept.

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1186/s12938-017-0400-5
title: Automatic sleep staging using ear-EEG
datasets:
- archive: openneuro
  id: ds004348
  relation: primary
./targets/openneuro.json
./papers/manifest.yaml
./papers/match/openneuro-ds004348.yaml
./papers/datasets/mikkelsen-2017.yaml
./papers/keys.yaml
./transcripts/match/openneuro-ds004348/paper-match-report.md
./transcripts/match/openneuro-ds004348/paper-match.md
claims/aksenov-2026.yaml
claims/arsenault-2019.yaml
claims/atanas-2023.yaml
claims/bellet-2021.yaml
claims/blackwell-2020.yaml
[... 5 more lines not kept]
```

**Agent**

Europe PMC returned server errors, so I'll retry it alongside the publisher and NCBI in parallel, with short time limits.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p a b c d
curl -sSL -m 40 -o a/p.xml -w 'epmc %{http_code} %{size_download}\n' https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5606130/fullTextXML &
curl -sSL -m 40 -o b/p.xml -w 'ncbi %{http_code} %{size_download}\n' 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5606130' &
curl -sSL -m 40 -o c/p.html -w 'bmc %{http_code} %{size_download}\n' https://biomedical-engineering-online.biomedcentral.com/articles/10.1186/s12938-017-0400-5 &
curl -sSL -m 40 -o d/p.pdf -w 'pdf %{http_code} %{size_download}\n' https://biomedical-engineering-online.biomedcentral.com/counter/pdf/10.1186/s12938-017-0400-5.pdf &
wait; file a/* b/* c/* d/*
grep -o 'https\?:[^" ]*Fig[0-9]*_HTML[^" ]*' c/p.html | sort -u | head -20
grep -oE '//media[^" ]*Fig[0-9]*_HTML[^" ]*' c/p.html | sort -u | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR
python3 -I - a/p.xml <<'E'
import re,sys
t=open(sys.argv[1]).read()
for m in re.findall(r'<disp-formula.*?</disp-formula>',t,re.S): print(re.findall(r'<tex-math.*?</tex-math>',m,re.S) or m[:1500]); print('--')
print(re.findall(r'<fn\b.*?</fn>',t,re.S))
print(re.findall(r'<graphic[^>]*>',t))
print(re.findall(r'<supplementary.*?>',t))
E
mkdir -p e f
(curl -sSL -m 50 -o e/s.zip -w 'zip %{http_code} %{size_download}\n' 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5606130/supplementaryFiles?includeInlineImage=true'; unzip -l e/s.zip) &
for i in 4 6; do curl -sSL -m 50 -o f/fig$i.jpg -w "fig$i %{http_code} %{size_download} %{content_type}\n" "https://media.springernature.com/full/springer-static/image/art%3A10.1186%2Fs12938-017-0400-5/MediaObjects/12938_2017_400_Fig${i}_HTML.gif" & done
wait; file f/*
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR
python3 -I - a/p.xml <<'E'
import re,sys
t=open(sys.argv[1]).read()
for m in re.findall(r'<disp-formula.*?</disp-formula>',t,re.S):
  print(re.sub(r'\s+','',re.sub(r'<[^>]+>','',m.replace('</mml:mtr>','; ').replace('open="〈"','>AVG(<x').replace('</mml:mfenced>',')'))))
E
B="https://media.springernature.com"; P="springer-static/image/art%3A10.1186%2Fs12938-017-0400-5/MediaObjects/12938_2017_400_Fig"
g(){ curl -sSL -m 20 -o "f/$1" -w "$1 %{http_code} %{size_download} %{content_type}\n" "$2"; }
g 6a "$B/full/${P}6_HTML.gif" & g 6b "$B/lw685/${P}6_HTML.gif" & g 6c "$B/full/${P}6_HTML.jpg" & g 4c "$B/full/${P}4_HTML.jpg" & g 7a "$B/full/${P}7_HTML.gif" & g 5a "$B/full/${P}5_HTML.gif" & g 8a "$B/full/${P}8_HTML.gif" &
wait; file f/*; cp f/fig4.jpg f/fig4.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/fig4.jpg"
}
```

```
L-R:ELA,ELB,ELE,ELI,ELG,ELK);-ERA,ERB,ERE,ERI,ERG,ERK);L:ELA,ELB)-ELE,ELI,ELG,ELK);R:ERA,ERB)-ERE,ERI,ERG,ERK);
5a 200 23023 image/png
4c 503 8738 text/html; charset=utf-8
6a 503 8738 text/html; charset=utf-8
7a 200 9735 image/png
8a 200 14316 image/png
6b 503 8738 text/html; charset=utf-8
6c 503 8738 text/html; charset=utf-8
f/4c:       HTML document, ASCII text, with very long lines (6192)
f/5a:       PNG image data, 379 x 290, 8-bit colormap, non-interlaced
f/6a:       HTML document, ASCII text, with very long lines (6192)
f/6b:       HTML document, ASCII text, with very long lines (6192)
f/6c:       HTML document, ASCII text, with very long lines (6192)
f/7a:       PNG image data, 379 x 298, 8-bit colormap, non-interlaced
f/8a:       PNG image data, 379 x 287, 8-bit colormap, non-interlaced
f/fig4.jpg: PNG image data, 473 x 313, 8-bit colormap, non-interlaced
f/fig6.jpg: HTML document, ASCII text, with very long lines (6192)
Shell cwd was reset to
```

Result: no output.

**Agent**

Figure 4 is readable. I'll measure its bars from pixels and try again for Figure 6.

**Agent calls Bash**

```bash
cd $TMPDIR
g(){ curl -sSL -m 25 -o "f/$1" -w "$1 %{http_code} %{size_download} %{content_type}\n" "$2"; }
U="https://media.springernature.com"; P="springer-static/image/art%3A10.1186%2Fs12938-017-0400-5/MediaObjects/12938_2017_400_Fig6_HTML"
g 6d "$U/full/$P.gif" & g 6e "$U/m685/$P.gif" & g 6f "https://europepmc.org/articles/PMC5606130/bin/12938_2017_400_Fig6_HTML.jpg" & g 6g "https://static-content.springer.com/image/art%3A10.1186%2Fs12938-017-0400-5/MediaObjects/12938_2017_400_Fig6_HTML.gif" &
g oa.xml "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC5606130" & 
wait; file f/6[d-g]; head -c 900 f/oa.xml; echo
python3 -I - f/fig4.png <<'E'
import sys
try:
    from PIL import Image
except ImportError: sys.exit("no PIL")
im=Image.open(sys.argv[1]).convert('RGB'); w,h=im.size; p=im.load()
def runs(x,f):
    r=[];s=None
    for y in range(h):
        k=f(p[x,y])
        if k and s is None: s=y
        if not k and s is not None: r.append((s,y-1)); s=None
    return r
red=lambda c:c[0]>200 and c[1]<120 and c[2]<120
print('axis ticks',[y for y in range(h) if red(p[48,y])],[y for y in range(h) if red(p[46,y])])
for x in (118,142,166,214,238,262,310,334,358):
    print(x,'top',[r for r in runs(x,red) if r[0]>30][:3],'dash',[r for r in runs(x,lambda c:max(c)<70)])
E
```

```
Exit code 1
6g 503 8739 text/html; charset=utf-8
oa.xml 404 1584 text/html; charset=ISO-8859-1
6f 403 5222 text/html; charset=UTF-8
6e 503 8738 text/html; charset=utf-8
6d 503 8738 text/html; charset=utf-8
f/6d: HTML document, ASCII text, with very long lines (6192)
f/6e: HTML document, ASCII text, with very long lines (6192)
f/6f: HTML document, ASCII text, with very long lines (5222), with no line terminators
f/6g: HTML document, ASCII text, with very long lines (6192)
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.1//EN" "http://www.w3.org/TR/xhtml11/DTD/xhtml11.dtd"> 
<html>
<head>
<title>NCBI/xpmc21 - WWW Error 404 Diagnostic</title>
<style type="text/css"> 
h1.error {color: red; font-size: 40pt}
div.diags {text-indent: 0.5in }
</style> 
</head>
<body>
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/8a"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 5 7 8; do cp f/${i}a f/fig$i.png; done; ls f; cd - >/dev/null; for f in arsenault-2019 bellet-2021; do head -30 claims/$f.yaml; grep -n -iE "digiti|read from the figure" claims/$f.yaml|head -5; done
```

```
4c
5a
6a
6b
6c
6d
6e
6f
6g
7a
8a
fig4.jpg
fig4.png
fig5.png
fig6.jpg
fig7.png
fig8.png
oa.xml
# Claims for Arsenault & Vanduffel (2019), Nature Communications 10:3591, "Ventral midbrain
# stimulation induces perceptual learning and cortical plasticity in primates",
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; (curl -sSL -m 20 -o f/6h -w '6h %{http_code} %{content_type}\n' "https://media.springernature.com/full/springer-static/image/art%3A10.1186%2Fs12938-017-0400-5/MediaObjects/12938_2017_400_Fig6_HTML.gif")
cat > $TMPDIR/png.py <<'E'
import sys,zlib,struct
def load(fn):
    d=open(fn,'rb').read();i=8;z=b'';pal=None
    while i<len(d):
        n,=struct.unpack('>I',d[i:i+4]);t=d[i+4:i+8];b=d[i+8:i+8+n];i+=12+n
        if t==b'IHDR': w,h,bd,ct,_,_,il=struct.unpack('>IIBBBBB',b); assert bd==8 and ct==3 and il==0
        if t==b'PLTE': pal=[tuple(b[k:k+3]) for k in range(0,n,3)]
        if t==b'IDAT': z+=b
    r=zlib.decompress(z);prev=bytearray(w);rows=[]
    for y in range(h):
        f=r[y*(w+1)];l=bytearray(r[y*(w+1)+1:(y+1)*(w+1)])
        for x in range(w):
            a=l[x-1] if x else 0;b=prev[x];c=prev[x-1] if x else 0
            if f==1:l[x]=(l[x]+a)&255
            elif f==2:l[x]=(l[x]+b)&255
            elif f==3:l[x]=(l[x]+(a+b)//2)&255
            elif f==4:
                q=a+b-c;pa,pb,pc=abs(q-a),abs(q-b),abs(q-c)
                l[x]=(l[x]+(a if pa<=pb and pa<=pc else b if pb<=pc else c))&255
        rows.append([pal[v] for v in l]);prev=l
    return w,h,rows
w,h,R=load(sys.argv[1])
red=lambda c:c[0]>200 and c[1]<130 and c[2]<130
dark=lambda c:max(c)<90
def runs(x,f):
    ys=[y for y in range(h) if f(R[y][x])];o=[]
    for y in ys:
        if o and y==o[-1][1]+1:o[-1][1]=y
        else:o.append([y,y])
    return o
for x in range(43,52): print('axis',x,runs(x,red))
for x in range(428,437): print('raxis',x,runs(x,dark))
for x in (118,142,166,214,238,262,310,334,358): print(x,'red',runs(x,red),'dash',runs(x,dark))
E
python3 -I $TMPDIR/png.py f/fig4.png; file f/6h
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/7a"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/5a"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat >> png.py <<'E'
print('TOTAL')
for x in (205,214,223,230,238,246,254,262,270): 
    o=[];p=None
    for y in range(28,200):
        if R[y][x]!=p: o.append((y,R[y][x]));p=R[y][x]
    print(x,o[:9])
E
python3 -I png.py f/fig4.png | sed -n '/TOTAL/,$p'
B="https://media.springernature.com/full/springer-static/image/art%3A10.1186%2Fs12938-017-0400-5/MediaObjects/12938_2017_400_Fig"
for i in 2 3 6; do curl -sSL -m 20 -o f/g$i.png -w "$i %{http_code} %{content_type}\n" "$B${i}_HTML.gif" & done
curl -sS -m 20 -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds004348\"){latestSnapshot{description{Name DatasetDOI ReferencesAndLinks}}}}"}' https://openneuro.org/crn/graphql & wait; echo
python3 -I - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(o):
    if isinstance(o,dict):
        if any(v=='ds004348' for v in o.values() if isinstance(v,str)): print({k:v for k,v in o.items() if k in('id','title','name','description')})
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i '$d' png.py; sed -i '$d' png.py; sed -i '$d' png.py; sed -i '$d' png.py; sed -i '$d' png.py; printf 'for x in (232,238,244):\n    print(x,[(y,R[y][x]) for y in range(116,124)])\n' >> png.py; python3 -I png.py f/fig4.png | tail -3; tail -5 png.py
for i in 6 2; do curl -sSL -m 20 -o f/g$i.png -w "$i %{http_code}\n" "https://media.springernature.com/full/springer-static/image/art%3A10.1186%2Fs12938-017-0400-5/MediaObjects/12938_2017_400_Fig${i}_HTML.gif" & done; wait
```

Result: the fetched text is not kept.

**Agent**

I have what can be read now; Figures 2 and 6 stay unavailable (the publisher returns 503). I'll check the cited references that carry method definitions, then write the file.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - a/p.xml <<'E'
import re,sys
t=open(sys.argv[1]).read()
for i in (15,16,18,20,21,25,29,30,31,32,33,34,35):
    m=re.search(r'<ref id="CR%d".*?</ref>'%i,t,re.S)
    print(i,re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m.group(0)))[:330] if m else None)
print(re.findall(r'.{150}SleepData_2017.{120}',t)[:1])
E
```

```
15  15. Koley B, Dey D. An ensemble system for automatic sleep stage classification using single channel EEG signal. Comput Biol Med. 2012;42(12):1186–1195. doi: 10.1016/j.compbiomed.2012.09.012. 
16  16. Doroshenkov L, Konyshev V, Selishchev S. Classification of human sleep stages based on EEG processing using hidden Markov models. Biomed Eng. 2007;41(1):25–28. doi: 10.1007/s10527-007-0006-5. 
18  18. Mikkelsen KB, Kappel SL, Mandic DP, Kidmose P. EEG recorded from the ear: characterizing the ear-EEG method. Front Neurosci. 2015;9:438. doi: 10.3389/fnins.2015.00438. 
20  20. Breiman L. Random forests. Mach Learn. 2001;45(1):5–32. doi: 10.1023/A:1010933404324. 
21  21. Ceriani L, Verme P. The origins of the Gini index: extracts from variabilità e mutabilità (1912) by Corrado Gini. J Econ Inequal. 2012;10(3):421–443. doi: 10.1007/s10888-011-9188-x. 
25  25. McHugh ML. Interrater reliability: the kappa statistic. Biochem Med. 2012;22(3):276–282. doi: 10.11613/BM.2012.031. 
29  29. Figueroa R, Treitler QZ, Kandula S, Ngo L. Predicting sample size required for classification performance. BMC Med Inform Decis Mak. 2012;12(1):8. doi: 10.1186/1472-6947-12-8. 
30  30. Guyon I, Elisseeff A. An introduction to variable and feature selection. J Mach Learn Res Spec Issue Var Feature Sel. 2003;3:1157–1182. 
31  31. Zhang Y, Zhang X, Liu W, Luo Y, Yu E, Zou K, Liu X. Automatic sleep staging using multi-dimensional feature extraction and multi-kernel fuzzy support vector machine. J Healthc Eng. 2014;5(4):505–520. doi: 10.1260/2040-2295.5.4.505. 
32  32. Imtiaz S, Rodriguez-Villegas E. A low computational cost algorithm for REM sleep detection using single channel EEG. Ann Biomed Eng. 2014;42(11):2344–2359. doi: 10.1007/s10439-014-1085-6. 
33  33. Huupponen E, Gómez-Herrero G, Saastamoinen A, Värri A, Hasan J, Himanen S-LL. Development and comparison of four sleep spindle detection methods. Artif Intell Med. 2007;40(3):157–170. doi: 10.1016/j.artmed.2007.04.003. 
34  34. Lajnef T, 
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "missing figure\|image could not\|figure could not\|could not be read" claims/*.yaml | head -5; sed -n 45,60p claims/arsenault-2019.yaml
```

```
claims/adams-2017.yaml:438:  - Open. Eq 1 and Eq 2 were lost in extraction and no PDF was available; the exact form of the weighted mean (O2) could not be read.
claims/alasfour-2024.yaml:11:# could not be read; every claim rests on the text and the legends. Values shown only in the
claims/alasfour-2024.yaml:730:  - Open. No PDF was supplied, so the figures (finite chance level, per-feature accuracies and intervals, per-participant matrices and Figure 7 curves) could not be read; claims rest on text and legends.
claims/armstrong-2026.yaml:643:    integrator. Open details. Table S2's parameter list could not be read here, and the paper does
claims/atanas-2023.yaml:1610:    S4I, S7G) could not be read, since there is no PDF; the weakest level of each key stands in.
#   monkey reported the color by hand. L45 was paired with VTA-EM (onset 300 ms into the
#   grating) in mock scanner sessions (M1, 23 sessions, 10555 events; M2, 40 sessions, 16648
#   events). fMRI at 3 T, contrast agent, TR 2 s, 1.25 mm voxels, resampled to 1 mm. Runs per
#   phase: M1, 104; M2, 78 in the figure legends and 74 in the Methods. Localizer at 50%
#   contrast, M1 65 runs, M2 26 runs.
# - Experiment 2 (behavior, motion): random dots (4 degrees, 7.5 degrees left or right, 5
#   deg/s), up or down, coherence 0, 2, 6, 12, 25 or 50%, 500 ms, reported by saccade. Three
#   rounds per monkey; each round a pre-association test (4000 trials, 40 bins of 100), a
#   cue-VTA-EM association phase (color task with a 2% coherence stimulus in one field and 0%
#   in the other; one direction in one field paired), and a post-association test (2000 trials,
#   20 bins of 100). d-prime and c-criterion per bin, per visual field, per coherence. M1 had
#   downward LVF paired and M2 upward RVF paired (stated for Experiment 3; Supplementary Table 4
#   lists the Experiment 2 rounds, 3 per monkey). Color task during association, 334 runs.
# - Experiment 3 (fMRI, motion): the Experiment 2 association design without VT
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/mikkelsen-2017.yaml <<'E'
# Claims for Mikkelsen, Villadsen, Otto & Kidmose (2017), BioMedical Engineering OnLine 16:111,
# "Automatic sleep staging using ear-EEG", doi:10.1186/s12938-017-0400-5, on OpenNeuro ds004348
# ("Ear-EEG Sleep Monitoring 2017 (EESM17)").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: paper/10.1186-s12938-017-0400-5.txt, the open access article as served by Europe PMC
# (PMC5606130, JATS XML flattened to text), with its Methods, Results, legends and Appendices A and
# B. The paper has no separate supplement. No PDF was supplied. The flattened text drops the
# displayed equation of the three derivations, so it was read in the JATS XML from Europe PMC. The
# images of Figures 3, 4, 5, 7 and 8 were read from the publisher's site.
# Figures 2 (scheme of the cross validation) and 6 (confusion matrices) could not be fetched (the
# publisher's server returned errors) and were not seen. Their legends were read. Figure 6 holds
# per-stage sensitivities and specificities that the text does not print, so the claims on it rest
# on the text alone.
# Figure 4 prints no numbers. Its values below were measured from the pixels of the image: the kappa
# axis has 266 pixels from 0 to 1, so the reading is good to about 0.005 in kappa and 0.5 points in
# percent correct.
#
# Code: the paper links none. The scoring code is "available from the corresponding author (KM) upon
# request". Nothing below comes from code.
#
# The archive's title was read. No file, file list or data of the dataset was looked at.
#
# Data the paper used, as it reports them.
# - Nine healthy subjects, aged 26 to 44, three female, one night each at home, with a partial PSG
#   and ear-EEG recorded together on one amplifier (Natus xltek) at 200 Hz.
# - PSG: two EOG electrodes, two chin EMG electrodes, 8 scalp electrodes (O1, O2, C3, C4, A1, A2,
#   F3, F4).
# - Ear-EEG: ELA, ELB, ELE, ELI, ELG, ELK (left), ERA, ERB, ERE, ERI, ERG, ERK (right), referenced
#   to Cz in the recording. Bad channels are marked by NaN in the shared data (Availability of data
#   and materials). Subject 5 had removed the right ear plug.
# - Manual scoring by trained experts from the PSG, AASM guidelines, 30 s epochs without overlap,
#   labels W, REM, NREM1, NREM2, NREM3.
# - Scored epochs, subjects 1 to 9 (Table 2): 1040, 964, 932, 1150, 491, 926, 758, 293, 857.
#   Useable electrodes: 10, 10, 11, 12, 6, 12, 12, 11, 10.
#
# STAGING PIPELINE, used by every claim that names it. Section names are the paper's.
# P1. Electrodes marked bad are left out of all averages (Feature extraction). The marks in the
#     shared data are the paper's own; the rejection rule is tested in rejected-electrodes.
# P2. Three derivations (Feature extraction, displayed equation), where <> is the average:
#     L-R = <ELA, ELB, ELE, ELI, ELG, ELK> - <ERA, ERB, ERE, ERI, ERG, ERK>;
#     L = <ELA, ELB> - <ELE, ELI, ELG, ELK>; R = <ERA, ERB> - <ERE, ERI, ERG, ERK>.
#     A derivation that cannot be computed is replaced by a copy of another. This happened for
#     subject 5 only, whose three derivations are all identical (Results, Measurements), so all
#     three are L.
# P3. A 50 Hz notch filter; EEG time and frequency features from the 2 to 32 Hz band, EOG proxies
#     from 0.5 to 30 Hz, EMG proxies from 32 to 80 Hz. Spectra by Welch's method, 2 s segments, 1 s
#     overlap, Hanning window (Feature extraction).
# P4. The 33 features of Table 1 on each derivation, 99 per 30 s epoch, with no feature selection.
#     F7 to F12, F26 and F29 to F33 are described in Appendix B; the others are the features of
#     Koley & Dey 2012 (reference 15) by the number map at the end of Appendix B.
# P5. A bagged ensemble of 100 decision trees (Matlab 2015b fitensemble, 'Bag'), each trained on a
#     resample with replacement of the size of the training set, Gini splits, minimum leaf size 1
#     (Type of classifier). It is trained on the five manual labels.
# P6. Cross validation (Cross validation; Figure 2 legend). Leave-one-out: train on eight subjects,
#     test on the ninth, nine folds. Total: all epochs pooled, 20 subsets, train on 19, test on one.
#     Individual: each subject's epochs in ten subsets, train on nine, test on one, 90 test sets.
#     In Total and Individual each test set is a contiguous stretch of the data.
# P7. Three stages (W, REM, NREM) and two stages (W, Sleep) are relabelled five-stage results, with
#     no retraining (Classification results).
# P8. Agreement with the manual labels is Cohen's kappa and the percentage of epochs labelled
#     correctly. For Figure 4 all epochs are pooled before the calculation (legend). For Table 2
#     kappa is per subject and the average is the plain mean of the nine (table note).
#
# DETAILS THE PAPER LEAVES OPEN in the pipeline. Where readings are named, each is run and shown.
# O1. The definitions of F1 to F6, F13 to F25, F27 and F28 (band limits, spectral edge fraction and
#     so on) are not in the paper, which points to reference 15, and F26 is "Taken from" reference
#     32. They are to be taken from those references.
# O2. The filters' type and order are not given. A standard zero-phase filter is used, stated as a
#     choice.
# O3. F32 and F33. The order, bandwidth and centre frequency of the complex frequency B-spline
#     wavelet are not given (only its 0.5 s support), nor are the signal's units, on which the
#     thresholds F32 > 15 and TEO > 0.5 depend, nor the STFT window. Readings: (a) signal in
#     microvolts, wavelet centred in the 11 to 16 Hz band that the paper uses for spindles; (b) F32
#     and F33 left out, to show whether the outcome rests on them.
# O4. Features drawn at each split. The paper calls the ensemble a random forest (reference 20) but
#     names only the resampling of epochs. Readings: (a) a random subset at each split, of the
#     square root of the number of features, as is usual for a random forest; (b) all 99 features at
#     each split. The Matlab 2015b default for 'Bag', to be confirmed in its documentation, says
#     which is best supported, as the paper names no other setting.
# O5. The contiguous subsets of Total. Readings: (a) the pooled epochs, in subject and time order,
#     cut into 20 equal contiguous blocks (best supported: "the test sets each form contiguous
#     subsets of the data"); (b) each subject's night cut into 20 contiguous blocks, with one block
#     per subject in each subset. For Individual there is one reading, ten equal contiguous blocks.
# O6. The random seed and Matlab's tie rule are not given. A fixed seed is a standard choice; the
#     spread over a few seeds is shown.
# O7. Epochs without one of the five labels are not mentioned. They are left out, since Table 2
#     counts scored epochs.
#
# Not made into claims: comparisons with numbers from other papers (references 6, 15, 16, 26).
schema_version: 2
paper: doi:10.1186/s12938-017-0400-5
claims:
- id: recording-amount
  statement: Nine subjects slept, or tried to sleep, between 2.4 and 9.6 h with the PSG and ear-EEG
    on, 6.9 h on average, giving 61.8 h of scored recording in 7411 epochs of 30 s.
  source: Results, Measurements, paragraph 1; Table 2 (scored epochs)
  quote: The subjects slept (or attempted to sleep) between 2.4 and 9.6 h with the equipment on, an
    average of 6.9. This means that in total, 61.8 h of sleep were recorded and scored by the sleep
    scorer, resulting in 7411 30-s epochs.
  expected:
  - quantity: scored 30 s epochs, all subjects
    value: 7411
    tolerance: 741
    unit: epochs
  - quantity: scored recording, all subjects
    value: 61.8
    tolerance: 6.2
    unit: h
  - quantity: shortest night
    value: 2.4
    tolerance: 0.24
    unit: h
  - quantity: longest night
    value: 9.6
    tolerance: 0.96
    unit: h
  - quantity: mean night
    value: 6.9
    tolerance: 0.69
    unit: h
  criterion: Durations are counts of scored epochs times 30 s, which is how the paper's numbers fit
    together (7411 epochs are 61.8 h, and Table 2's 293 and 1150 epochs are 2.4 and 9.6 h).
    Reproduced when all five values are within tolerance. The count per subject is shown beside
    Table 2's.
- id: sleep-quality-reports
  statement: All nine subjects fell asleep with the equipment on; one judged their sleep unchanged,
    five worse and three much worse than usual.
  source: Results, Measurements, paragraph 1
  quote: When asked to judge their quality of sleep between the categories ... 1 subject reported
    “unchanged”, 5 reported “worse” and 3 felt they slept much worse than usual.
  expected:
  - quantity: subjects reporting unchanged sleep
    value: 1
    tolerance: 0
    unit: subjects
  - quantity: subjects reporting worse sleep
    value: 5
    tolerance: 0
    unit: subjects
  - quantity: subjects reporting much worse sleep
    value: 3
    tolerance: 0
    unit: subjects
  criterion: Counted from the subjects' answers. The tolerance is zero because these are counts of
    nine people. It needs the questionnaire answers, which the signals and sleep scores do not give.
- id: rejected-electrodes
  statement: A threshold on each electrode's median high-frequency power over its within-ear
    derivations rejects 14 ear electrodes.
  source: Methods, Channel rejection, paragraph 2; Appendix A, Figure 7; Table 2 (useable electrodes)
  quote: In total, 14 electrodes were rejected out of a possible 72, resulting in a rejection rate of
    19%.
  expected:
    quantity: electrodes rejected, all subjects
    value: 14
    tolerance: 1.4
    unit: electrodes
  criterion: From Methods, Channel rejection. For every pair of electrodes i and j in the same ear,
    p_ij is the power of the derivation in the 10 to 35 Hz band; m_i is the median of p_ij over j;
    electrode i is rejected when m_i > 5e-12 V^2/Hz. The unit is a power density, so p_ij is a mean
    density over the band. Open, how the density is estimated and how it is summarised over the
    night. The readings are (a) Welch's method with the settings the paper gives for its features
    (2 s segments, 1 s overlap, Hanning window), averaged over the whole recording; (b) the same,
    over scored epochs only. Reproduced when the count is within tolerance under one reading. If
    electrodes marked bad by NaN in the shared data have no signal left, the rule cannot be rerun on
    them; then the marked electrodes are counted, plus any other electrode above the threshold, and
    the notes say that the count rests on the marks. The denominator is a discrepancy in the paper,
    to be recorded and not judged. Twelve electrodes in nine subjects are 108, not 72, and Table 2's
    useable electrodes add to 94, which is 108 less 14, a rate of 13%. The useable electrodes per
    subject are shown beside Table 2's.
- id: fig7-known-bad-electrodes
  statement: The power threshold finds almost all the electrodes that were expected to be bad from
    lost connections or poor results in the initial auditory steady state test.
  source: Appendix A, paragraph 1; Figure 7
  quote: We see that the simple rejection criteria employed finds almost all these electrodes
  depends_on:
  - rejected-electrodes
  criterion: The share of the electrodes known to be bad (red in Figure 7, from the ASSR measurements
    or visual inspection) that have m_i above 5e-12 V^2/Hz. The image shows about 11 such electrodes,
    one of them below the threshold. Reproduced when at most one known bad electrode is missed. It
    needs the list of known bad electrodes, which the paper does not print; the NaN marks cannot
    stand in for it.
- id: fig3a-stage-spectra
  statement: In two scalp derivations and in the left-right ear derivation the power spectra are
    similar, and REM is clearly separated from NREM2 and NREM3 in all three.
  source: Results, A first comparison, paragraph 1; Figure 3a
  quote: A large degree of similarity is observed for the scalp and ear derivatives, in particular REM
    and NREM spectra are clearly separated for all three derivatives.
  criterion: Power spectra per stage (REM, NREM2, NREM3) for C4-A1, C3-A2 and the left-right ear
    derivation (P2), each "Normalized to have similar power for top half of spectrum" (Figure 3
    legend); the plot runs to about 45 Hz, so each spectrum is divided by its mean over the upper
    half of that range. In the image NREM2 and NREM3 lie above REM at low frequencies up to about
    15 Hz and the curves meet above about 25 Hz. The paper gives no measure of separation, so that
    order is the test. Reproduced when, in each of the three derivations, the mean normalized power
    from 1 to 15 Hz of NREM2 and of NREM3 is above that of REM; partially reproduced when it holds
    in the ear derivation and one scalp derivation, or in both scalp derivations only. Open, the
    spectral estimator (Welch with the paper's feature settings, P3, is used as the standard
    choice) and which subjects the figure shows. The readings are (a) all epochs of all subjects
    pooled; (b) the mean of the subjects' spectra; (c) single subjects, with the number for which
    the order holds.
- id: fig3b-sleep-events
  statement: A sleep spindle and a K-complex recorded at the same time in two scalp derivations and
    the left-right ear derivation have clearly similar waveforms.
  source: Results, A first comparison, paragraph 1; Figure 3b
  quote: Figure 3 b shows characteristic sleep events (sleep spindle and K-complex) for the same two
    scalp derivatives and the left-right ear-EEG derivative. Clear similarities in the waveforms are
    observed across all three derivatives.
  criterion: An illustration of one spindle and one K-complex, after a 1 to 99 Hz band-pass and a
    50 Hz notch filter (Figure 3 legend). The paper names neither the subject nor the time of the
    events, and gives no measure of similarity or rule for choosing them. It also says that not all
    events are as clear in ear-EEG as those shown. No test is taken from the paper, so the claim can
    be judged only if the two events shown can be found.
- id: fig4-leave-one-out
  statement: With leave-one-subject-out cross validation, staging from ear-EEG agrees with the manual
    scoring with a pooled kappa of about 0.45 for five stages, 0.46 for three and 0.52 for two, with
    about 60%, 70% and 84% of epochs correct.
  source: Figure 4, Leave One Out bars; Results, Classification results, paragraph 1
  quote: Figure 4 shows kappa values ( κ ) for the three modes of cross validation and for 5, 3 and
    2-stage classification (the stages in the last two being W-REM-NREM and W-Sleep, respectively).
  expected:
  - quantity: pooled kappa, 5 stages (read from Figure 4)
    value: 0.45
    tolerance: 0.045
  - quantity: pooled kappa, 3 stages (read from Figure 4)
    value: 0.46
    tolerance: 0.046
  - quantity: pooled kappa, 2 stages (read from Figure 4)
    value: 0.52
    tolerance: 0.052
  - quantity: epochs correct, 5 stages (read from Figure 4)
    value: 60
    tolerance: 6
    unit: "%"
  - quantity: epochs correct, 3 stages (read from Figure 4)
    value: 70
    tolerance: 7
    unit: "%"
  - quantity: epochs correct, 2 stages (read from Figure 4)
    value: 84
    tolerance: 8.4
    unit: "%"
  criterion: The staging pipeline of the opening comment (P1 to P8) with Leave-one-out, all epochs
    pooled. Reproduced when all six values are within tolerance; partially reproduced when the
    five-stage kappa is and another value is not. Open details O1 to O4, O6 and O7, with their
    readings.
- id: fig4-total
  statement: With all subjects' epochs pooled in 20-fold cross validation, the pooled kappa is about
    0.61 for five stages, 0.65 for three and 0.73 for two, with about 72%, 82% and 92% of epochs
    correct.
  source: Figure 4, Total bars; Results, Classification results, paragraph 1
  quote: Figure 4 shows kappa values ( κ ) for the three modes of cross validation and for 5, 3 and
    2-stage classification (the stages in the last two being W-REM-NREM and W-Sleep, respectively).
  expected:
  - quantity: pooled kappa, 5 stages (read from Figure 4)
    value: 0.61
    tolerance: 0.061
  - quantity: pooled kappa, 3 stages (read from Figure 4)
    value: 0.65
    tolerance: 0.065
  - quantity: pooled kappa, 2 stages (read from Figure 4)
    value: 0.73
    tolerance: 0.073
  - quantity: epochs correct, 5 stages (read from Figure 4)
    value: 72
    tolerance: 7.2
    unit: "%"
  - quantity: epochs correct, 3 stages (read from Figure 4)
    value: 82
    tolerance: 8.2
    unit: "%"
  - quantity: epochs correct, 2 stages (read from Figure 4)
    value: 92
    tolerance: 9.2
    unit: "%"
  criterion: The staging pipeline of the opening comment (P1 to P8) with Total, all epochs pooled.
    Reproduced when all six values are within tolerance; partially reproduced when the five-stage
    kappa is and another value is not. Open details O1 to O7, with their readings; O5 (how the 20
    contiguous subsets are formed) bears on this claim most.
- id: fig4-individual
  statement: With a classifier trained and tested within each subject, the pooled kappa is about 0.67
    for five stages, 0.75 for three and 0.79 for two, with about 76%, 87% and 94% of epochs correct.
  source: Figure 4, Individual bars; Results, Classification results, paragraph 1
  quote: Figure 4 shows kappa values ( κ ) for the three modes of cross validation and for 5, 3 and
    2-stage classification (the stages in the last two being W-REM-NREM and W-Sleep, respectively).
  expected:
  - quantity: pooled kappa, 5 stages (read from Figure 4)
    value: 0.67
    tolerance: 0.067
  - quantity: pooled kappa, 3 stages (read from Figure 4)
    value: 0.75
    tolerance: 0.075
  - quantity: pooled kappa, 2 stages (read from Figure 4)
    value: 0.79
    tolerance: 0.079
  - quantity: epochs correct, 5 stages (read from Figure 4)
    value: 76
    tolerance: 7.6
    unit: "%"
  - quantity: epochs correct, 3 stages (read from Figure 4)
    value: 87
    tolerance: 8.7
    unit: "%"
  - quantity: epochs correct, 2 stages (read from Figure 4)
    value: 94
    tolerance: 9.4
    unit: "%"
  criterion: The staging pipeline of the opening comment (P1 to P8) with Individual, all epochs of all
    subjects pooled. Reproduced when all six values are within tolerance; partially reproduced when
    the five-stage kappa is and another value is not. Open details O1 to O4, O6 and O7, with their
    readings.
- id: fig4-kappa-ordering
  statement: Kappa rises as the number of stages falls, and as the classifier has more prior
    information about the subjects.
  source: Figure 4 legend
  quote: Not surprisingly, we see that κ increases when the number of stages decrease, and when the
    classifier has more prior information about the subject(s).
  depends_on:
  - fig4-leave-one-out
  - fig4-total
  - fig4-individual
  criterion: On the nine pooled kappas of Figure 4, by order alone, as the paper reports no test.
    First part, kappa for 2 stages above 3 stages above 5 stages in each of the three schemes. Second
    part, Individual above Total above Leave-one-out for each number of stages. Reproduced when both
    parts hold throughout; partially reproduced when only one does; not reproduced when neither
    does. The three-stage and five-stage values under Leave-one-out are close in the figure (0.46
    and 0.45), so the spread over seeds (O6) is shown for that pair.
- id: table2-leave-one-out
  statement: Per subject, five-stage kappa with leave-one-out cross validation averages 0.45, and runs
    from 0.03 (subject 5) to 0.75 (subject 7).
  source: Table 2, row "Leave-one-out"
  inferred: The numbers are in Table 2 only; no sentence of the paper states them.
  expected:
    quantity: mean over nine subjects of five-stage kappa
    value: 0.45
    tolerance: 0.045
  criterion: The staging pipeline of the opening comment (P1 to P8) with Leave-one-out, kappa per
    subject, plain mean of the nine (table note). Judged on the mean. The nine values are shown
    beside the paper's (subjects 1 to 9 0.05, 0.36, 0.57, 0.60, 0.03, 0.59, 0.75, 0.65, 0.44) and do
    not decide it, as the paper gives no spread for them. Table 2 does not say how many stages it
    uses. Its means fit the five-stage bars of Figure 4, and its value for subject 7 under
    Individual (0.76) is that of the five-stage trace in Figure 5. Open details O1 to O4, O6 and O7.
- id: table2-total
  statement: Per subject, five-stage kappa with the pooled 20-fold cross validation averages 0.62, and
    runs from 0.49 to 0.78.
  source: Table 2, row "Total"
  inferred: The numbers are in Table 2 only; no sentence of the paper states them.
  expected:
    quantity: mean over nine subjects of five-stage kappa
    value: 0.62
    tolerance: 0.062
  criterion: The staging pipeline of the opening comment (P1 to P8) with Total. The held-out labels of
    all 20 folds are split by subject, kappa is taken per subject, and the plain mean of the nine is
    judged (table note). The nine values are shown beside the paper's (0.50, 0.49, 0.63, 0.65, 0.57,
    0.64, 0.78, 0.65, 0.70) and do not decide it. Five stages, as in table2-leave-one-out. Open
    details O1 to O7, O5 above all.
- id: table2-individual
  statement: Per subject, five-stage kappa with a classifier trained within the subject averages 0.65,
    and runs from 0.52 to 0.76.
  source: Table 2, row "Individual"
  inferred: The numbers are in Table 2 only; no sentence of the paper states them.
  expected:
    quantity: mean over nine subjects of five-stage kappa
    value: 0.65
    tolerance: 0.065
  criterion: The staging pipeline of the opening comment (P1 to P8) with Individual. The held-out
    labels of a subject's ten folds are put together, kappa is taken per subject, and the plain mean
    of the nine is judged (table note). The nine values are shown beside the paper's (0.52, 0.52,
    0.67, 0.72, 0.55, 0.65, 0.76, 0.70, 0.76) and do not decide it. Five stages, as in
    table2-leave-one-out. Open details O1 to O4, O6 and O7.
- id: table2-one-eared-subject
  statement: Subject 5, with data from one ear only, was not always the worst performing subject.
  source: Results, Classification results, last paragraph; Table 2
  quote: It is interesting to note that subject 5 was not always the worst performing subject, despite
    the fact that only data from one ear piece was available from this subject.
  depends_on:
  - table2-leave-one-out
  - table2-total
  - table2-individual
  criterion: On the per-subject five-stage kappas of the three schemes. Reproduced when, in at least
    one scheme, some other subject has a lower kappa than subject 5. In the paper that is so for
    Total and Individual (subjects 1 and 2 are lower) and not for Leave-one-out; whether the same
    schemes show it is reported. The subject is identified as the one with no useable electrode in
    the right ear.
- id: fig5-subject-7
  statement: For subject 7, a classifier trained on the same subject's data predicts the transitions
    between stable stages accurately, with a kappa of 0.765.
  source: Results, Classification results, paragraph 4; Figure 5 (kappa printed above the lower trace)
  quote: Figure 5 shows sleep staging traces for subject 7, using the ‘Individual’ cross-validation
    method. We see that generally the transitions between stable stages are accurately predicted.
  depends_on:
  - table2-individual
  expected:
    quantity: five-stage kappa, subject 7, Individual
    value: 0.765
    tolerance: 0.0765
  criterion: Judged on the kappa (P1 to P8, Individual, five stages, as the figure plots five). The
    paper gives no measure of how well transitions are predicted, nor a definition of a stable
    stage, so that part is shown as the two traces, as in Figure 5, and does not decide the outcome.
- id: fig6-nrem1-hardest
  statement: NREM1 is the most difficult stage to identify, and makes up only 7% of epochs.
  source: Results, Classification results, paragraph 5; Figure 6
  quote: The most difficult state to identify is NREM 1, likely stemming from the fact that there are
    very few examples of this (only 7 % of epochs).
  depends_on:
  - fig4-leave-one-out
  - fig4-total
  - fig4-individual
  expected:
    quantity: share of scored epochs labelled NREM1 by the manual scoring
    value: 7
    tolerance: 0.7
    unit: "%"
  criterion: From the five-stage confusion matrices of the three schemes, rows manual and columns
    automatic (Figure 6 legend). The difficulty of a stage is read from the sensitivity that Figure 6
    gives beside each matrix, the share of manually scored epochs of the stage given that label.
    Reproduced when the share of NREM1 epochs is within tolerance and NREM1 has the lowest
    sensitivity of the five stages in all three schemes; partially reproduced when one of the two
    holds, or the sensitivity is lowest in one or two schemes only. The cause the paper suggests is
    not tested. Figure 6 was not seen when this was written, so its values are not given here.
- id: fig6-nrem2-nrem3-well-identified
  statement: NREM2 and NREM3 are identified very well, even with leave-one-out cross validation.
  source: Results, Classification results, paragraph 5; Figure 6
  quote: However, NREM 2 and NREM 3 are identified very well, even for ‘Leave-one-out’ cross
    validation.
  depends_on:
  - fig4-leave-one-out
  - fig4-total
  - fig4-individual
  criterion: From the same matrices and sensitivities as fig6-nrem1-hardest. The paper sets no
    threshold for "very well", which is open. As the sentence contrasts these stages with the hard
    one, the test is by rank. The readings are (a) NREM2 and NREM3 have the two highest
    sensitivities of the five stages; (b) both have a higher sensitivity than NREM1 and are given
    the right label more often than any one wrong label. Judged under Leave-one-out, which the
    sentence stresses, and shown for the other two schemes. Reproduced when both stages meet a
    reading, partially reproduced when one stage does. The sensitivities and specificities are
    reported. Figure 6 was not seen when this was written, so its values are not given here.
- id: fig6-sleep-wake
  statement: The sleep-wake classifier with leave-one-out cross validation has a specificity of 0.94
    and a sensitivity of 0.52, which the paper gives as being for the sleep stage.
  source: Abstract, Results; Figure 6 (two stages, Leave-one-out), which holds the matrix behind it
  quote: Furthermore, a sleep-wake classifier with leave-one-out cross validation yielded specificity
    of 0.94 and sensitivity of 0.52 for the sleep stage.
  depends_on:
  - fig4-leave-one-out
  expected:
  - quantity: specificity, two stages, Leave-one-out
    value: 0.94
    tolerance: 0.094
  - quantity: sensitivity, two stages, Leave-one-out
    value: 0.52
    tolerance: 0.052
  criterion: The staging pipeline of the opening comment (P1 to P8) with Leave-one-out, relabelled to
    W and Sleep, all epochs pooled. The readings are (a) sleep is the positive class, as printed;
    (b) wake is the positive class, so that 0.52 of wake epochs and 0.94 of sleep epochs are labelled
    correctly. Figure 4 supports (b). With 84% of epochs correct, (b) needs about 24% of epochs to be
    wake and gives a kappa of 0.51, the value in the figure, while (a) needs about 76% of epochs to
    be wake. Reproduced when both values are within tolerance under one reading, and the reading is
    recorded as a deviation. Open details O1 to O4, O6 and O7. Figure 6 was not seen when this was
    written.
- id: neighbour-effect
  statement: Choosing test epochs scattered at random, and not in contiguous blocks, raises the
    percentage agreement between manual and automatic labels by 6 points on average across Total and
    Individual.
  source: Results, Classification results, paragraph 3; Methods, Cross validation, last but one
    paragraph
  quote: In our case, using scattered test data increased the percentagewise agreement between manual
    and automatic labels by an average 6% points across ‘Total’ and ‘Individual’.
  depends_on:
  - fig4-total
  - fig4-individual
  expected:
    quantity: rise in percentage agreement with scattered test epochs, mean of Total and Individual
    value: 6
    tolerance: 0.6
    unit: percentage points
  criterion: The staging pipeline of the opening comment (P1 to P8) run twice for Total (20 subsets)
    and for Individual (ten subsets per subject), once with contiguous subsets and once with "each
    subset ... selected at random" (Methods, Cross validation). The rise is the difference in the
    percentage of epochs correct, averaged over the two schemes. Open, what the average runs over.
    The readings are (a) five stages, epochs pooled as in Figure 4; (b) the mean over the 5, 3 and
    2-stage results of Figure 4, epochs pooled; (c) five stages, percentages per subject and then
    averaged. Reproduced when the rise is within tolerance under one reading; partially reproduced
    when it is above zero in both schemes under all readings but outside tolerance. Open details O1
    to O7.
- id: cohort-of-30
  statement: Extrapolating by resampling the cohort, 30 subjects would likely have raised the
    five-stage leave-one-out kappa to 0.5.
  source: Discussion, paragraph 1
  quote: following the procedure outlined in [ 29 ] we find that a cohort size of 30 would likely have
    increased the 5-stage ‘Leave-one-out’- κ to 0.5.
  depends_on:
  - fig4-leave-one-out
  expected:
    quantity: extrapolated five-stage leave-one-out kappa, 30 subjects
    value: 0.5
    tolerance: 0.05
  criterion: Leave-one-out kappa of the staging pipeline (P1 to P8) for smaller cohorts resampled from
    the nine subjects, extrapolated to 30 by the procedure of reference 29 (Figueroa et al. 2012,
    doi:10.1186/1472-6947-12-8), which is to be read there, as the paper does not describe it. Open,
    the cohort sizes, the number of resamples per size, and whether kappa is pooled over epochs or
    averaged over subjects. The readings are (a) kappa pooled over epochs, as in Figure 4; (b) the
    mean of the subjects' kappas, as in Table 2; each with all cohort sizes the nine subjects allow.
    Also open is whether a cohort of 30 means 30 or 29 training subjects; both are shown.
    Reproduced when the value is within tolerance under one reading.
- id: fig8-feature-elimination
  statement: When features are removed one at a time, the best kappa is reached with roughly 20 to 60
    features, and kappa varies very little with their number.
  source: Appendix B, Feature elimination, paragraph 3; Figure 8 and its legend
  quote: We see a general trend that best performance is achieved somewhere between 20 and 60 features.
    ... Note the overall very low variation in κ
  criterion: Backward elimination as in Appendix B. All subjects are pooled and cut into 20 equal
    parts, with training on 95% and testing on 5% in turn, and kappa from the combined results; in
    each loop every remaining feature is left out in turn, and the one whose absence harms kappa
    least is removed. The classifier is that of P5. Reproduced when the highest kappa occurs at 20 to
    60 features, widened by 10% of each bound (18 to 66), and kappa between about 10 and 98
    features, the range plotted, varies by no more than 0.02, the span in the image being about 0.646
    to 0.663 (0.018, widened by 10%). Partially reproduced when one of the two holds. Open, whether
    the 20 parts are contiguous. The appendix calls the pooling 'Total', which has contiguous
    subsets, but its kappa with nearly all features (about 0.65) is above the five-stage Total bar
    of Figure 4 (0.61). The readings are (a) contiguous parts, as in Total; (b) parts drawn at
    random. The paper says that the features chosen and their number depend on the subjects and the
    partition, so the set itself is not judged. Open details O1 to O7.
E
python tools/claims_check.py claims/mikkelsen-2017.yaml paper/10.1186-s12938-017-0400-5.txt
grep -nE "—|–|\brather\b" claims/mikkelsen-2017.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. I'll confirm the citation details I wrote in the header against the XML.

**Agent calls Bash**

```bash
python3 -I - $TMPDIR/a/p.xml claims/mikkelsen-2017.yaml <<'E'
import re,sys
t=open(sys.argv[1]).read()
print(re.findall(r'<journal-title>.*?</journal-title>|<volume>.*?</volume>|<elocation-id.*?</elocation-id>',t)[:4])
E
python -c "
import yaml;c=yaml.safe_load(open('claims/mikkelsen-2017.yaml'))['claims']
for k in('quote','inferred','statistics','expected','criterion'):print(k,sum(k in x for x in c))"
```

```
['<journal-title>BioMedical Engineering OnLine</journal-title>', '<volume>16</volume>']
quote 18
inferred 3
statistics 0
expected 14
criterion 21
```

**Agent calls Bash**

```bash
grep -oE '<(fpage|elocation-id|pub-id|article-id)[^>]*>[^<]*' $TMPDIR/a/p.xml | head -8; sed -i '1s/ 16:111,/ 16,/' claims/mikkelsen-2017.yaml; head -2 claims/mikkelsen-2017.yaml; python tools/claims_check.py claims/mikkelsen-2017.yaml paper/10.1186-s12938-017-0400-5.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mikkelsen-2017.yaml` with 21 claims, and `tools/claims_check.py` reports 0 problems. **Figure 6, the confusion matrices, could not be fetched**, so the three claims that rest on it need a check against the image.

## Text read
- **Main text:** the open access article from Europe PMC (PMC5606130), with Methods, legends and Appendices A and B. There is no separate supplement, and no PDF was supplied.
- **Fetched from outside `paper/`:** the article's XML from Europe PMC, because the text file had lost the equation for the three derivations. I also fetched the images of Figures 3, 4, 5, 7 and 8 from the publisher.
- **Not seen:** Figures 2 and 6, because the publisher's server returned errors.
- **Code:** the paper links none; it is available "upon request".
- **Dataset:** I looked only at its archive title.

## Claims
| Field | Claims |
|---|---|
| Quotes | 18 |
| `inferred` notes (Table 2 numbers only) | 3 |
| Statistics (the paper reports no tests or intervals for its findings) | 0 |
| Expected values | 14 |
| Criteria | 21 |

Figure 4 prints no numbers, so I measured its values from the image, to about 0.005 in kappa.

## Details the paper leaves open
- **Contiguous test sets in Total:** either 20 blocks cut from the pooled sequence (best supported), or one block per subject in each set.
- **Features drawn at each tree split:** the square root of the number of features, or all 99.
- **Spindle and wavelet features (F32, F33):** wavelet settings and signal units are missing. The readings are microvolts with a wavelet centred at 11 to 16 Hz, or both features left out.
- **Electrode rejection:** power averaged over the whole recording, or over scored epochs only.
- **Figure 3a:** all epochs pooled, the mean over subjects, or single subjects.
- **Sleep-wake result (0.94 and 0.52):** sleep or wake as the positive class. The abstract says sleep, but Figure 4's numbers fit wake.
- **"Identified very well" (NREM2 and NREM3):** no threshold is given, so I set two rank-based readings.
- **Neighbour effect:** the 6-point average could be over five-stage results pooled, over all stage counts, or per subject.
- **Extrapolation to 30 subjects:** kappa pooled or averaged per subject, and 30 or 29 training subjects.
- **Feature elimination:** the 20 parts contiguous or random.
- **Standard choices:** filter design, random seed and leaving out unscored epochs.

Some partial-outcome rules, and the order tests for Figures 3a and 6, are my own because the paper gives no measure. The second reader should look at these closely.

## Missing from the paper
- **Feature definitions:** 21 of the 33 are only in reference 15, and F26 is only in reference 32.
- **Extrapolation procedure:** it is only in reference 29.
- **Other gaps:** the list of known bad electrodes, the sleep questionnaire answers, and the subject and time of the events in Figure 3b.
- **Inconsistent rejection rate:** the paper says 14 of 72 electrodes (19%), but its own Table 2 implies 14 of 108 (13%). The claim is judged on the count of 14.

## End of run

28 turns, 7 minutes, $1.39 at API prices, result: success.
