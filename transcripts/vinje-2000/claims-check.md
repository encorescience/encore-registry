# vinje-2000 · claims-check · run 51797653650

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; cat docs/protocol.md; cat claims/vinje-2000.yaml; for t in paper/*.txt; do python tools/claims_check.py claims/vinje-2000.yaml $t; done
```

**Agent calls Bash**

```bash
wc paper/*.txt; cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1126-science.287.5456.1273.txt"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/vinje-2000.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Vinje & Gallant (2000), "Sparse Coding and Decorrelation in Primary Visual Cortex
2	# During Natural Vision", Science 287, 1273-1276.
3	# Source: the version of record (PDF, text extracted from it), read in full. The Methods are the
4	# paper's numbered "References and Notes" (notes 9 to 24). The paper has no supplement and links
5	# no code or data, so no code was read. Figures 1 to 4 were read from the PDF. The counts of
6	# significant neurons in Figure 2 were read from the heights of its bars in the PDF's vector
7	# drawing; the bars of each panel add up to the n printed in it.
8	#
9	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
10	# 2026-12-25, protocol as stated in docs/protocol.md. The reader had seen the description of the
11	# dataset on the archive (its readme), and none of its data.
12	#
13	# The data the paper used
14	# - Subjects: two awake, behaving macaques (Macaca mulatta); extracellular recordings of 61
15	#   well-isolated single V1 neurons (note 11). Fixation within 0.35 degrees. CRF diameters about
16	#   20 to 50 min of arc; manual estimates confirmed by reverse correlation in 38 of 61 (note 15).
17	# - Natural vision movies: gray-scale patches of a natural scene along a simulated scan path,
18	#   fixations drawn from a gaussian (mean 350 ms, SD 50 ms; note 9), 13.8-ms frames at 72 Hz,
19	#   5 to 10 s long, shown in 5-s segments on successive trials, sizes interleaved. Patches one,
20	#   two, three and four times the CRF diameter; Figure 2 prints n = 47, 39, 30 and 38 neurons.
[... 483 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/vinje-2000.yaml paper/10.1126-science.287.5456.1273.txt; cat paper/pvc-4.data-description.txt; ls -la paper; grep -n -i "reader" docs/protocol.md | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,200p docs/protocol.md; ls schema* docs; grep -rn -A25 '"checks"' schema* | head -60; grep -h -A25 "^checks:" claims/*.yaml | head -60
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
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
which pdftoppm mutool; python -c "import fitz; print(fitz.__doc__)"; python - <<'E'
import fitz,os
d=fitz.open('paper/10.1126-science.287.5456.1273.pdf')
t=os.environ['TMPDIR']
for i in (1,2):
    d[i].get_pixmap(dpi=170).save(f'{t}/p{i+1}.png'); print(d[i].rect, len(d[i].get_drawings()), d[i].get_images())
print(t)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1126-science.287.5456.1273.pdf",
 "pages": "1-3"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import importlib
for m in 'pypdf PyPDF2 pdfplumber pikepdf PIL numpy matplotlib pypdfium2'.split():
    try: importlib.import_module(m); print(m)
    except Exception as e: pass
"; which gs qpdf pdftocairo convert inkscape node
python - <<'E'
import re,zlib,os
b=open('paper/10.1126-science.287.5456.1273.pdf','rb').read()
t=os.environ['TMPDIR']
for i,m in enumerate(re.finditer(rb'(\d+) 0 obj(.{0,600}?)stream\r?\n',b,re.S)):
    e=b.find(b'endstream',m.end()); s=b[m.end():e]
    try: s=zlib.decompressobj().decompress(s)
    except Exception as x: pass
    open(f'{t}/s{m[1].decode()}','wb').write(s)
    print(m[1],len(s),m[2][:120].replace(b'\n',b' '),s.count(b' re'))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; tr '\r' '\n' < s16 > p2.txt; wc p2.txt; grep -n -E "n ?=|CRF|Tj|TJ" p2.txt | cut -c1-140 | head -150; grep -n " re" p2.txt | head -140
```

```
5109  17980 120144 p2.txt
7:[(any)-432.1(potential)-432.1(edge)-432.1(effects.)-432.1(Ring)-432.1(trials)-432.1(were)]TJ
9:[(randomly)-619.6(interleaved)-619.6(with)-619.6(non-ring)-619.6(trials.)]TJ
11:[(The)-482.3(addition)-482.3(of)-482.3(the)-482.3(CRF-diameter)-482.3(ring)-482.3(in-)]TJ
13:[(creases)-279(sparseness)-279(by)-279(an)-279(average)-279(of)-279(8%)-279(\()]TJ
17:(n)Tj
20:(5)Tj
23:[(12)-297.3(neurons\))-297.3(relative)-297.3(to)-297.3(that)-297.3(observed)-297.3(without)]TJ
25:[(the)-260.4(ring.)-260.4(Thus,)-260.4(sparseness)-260.4(estimates)-260.4(for)-260.4(CRF-)]TJ
27:[(diameter)-325.1(stimuli)-325.1(may)-325.1(be)-325.1(inflated)-325.1(slightly)-325.1(be-)]TJ
29:[(cause)-481.7(of)-481.7(the)-481.7(presence)-481.7(of)-481.7(the)-481.7(sharp)-481.7(border,)]TJ
31:[(which)-630.3(suggests)-630.4(that)-630.4(our)-630.4(estimates)-630.4(of)-630.4(the)]TJ
33:[(sparsening)-279(effects)-279(of)-279(nCRF)-279(stimulation)-279(prob-)]TJ
35:[(ably)-251.2(underestimate)-251.2(the)-251.2(true)-251.2(size)-251.2(of)-251.2(this)-251.2(effect.)]TJ
37:[(The)-413.2(data)-413.2(presented)-413.2(above)-413.2(were)-413.2(acquired)]TJ
39:[(with)-389.8(controlled)-389.8(stimuli)-389.8(that)-389.8(simulate)-389.8(natural)]TJ
41:[(vision.)-408.8(During)-408.8(natural)-408.8(free)-408.8(viewing,)-408.8(V1)-408.8(ac-)]TJ
43:[(tivity)-612(reflects)-612(both)-612(visual)-612(stimulation)-612(and)]TJ
45:[(modulation)-223.8(by)-223.8(extraretinal)-223.8(factors)-223.8(such)-223.8(as)-223.8(eye)]TJ
47:[(movements)-275.9(and)-275.9(attention)-275.9(\()]TJ
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '1560,1575p;1642,1650p;1795,1815p;1880,1900p;1938,1952p;1965,1982p;2495,2520p' p2.txt; echo ------; for r in 3270,3300 3301,3345 3380,3402 3430,3500 4900,5000; do sed -n ${r}p p2.txt | grep -vE " (l|m|c)$" ; echo ==; done | head -330
```

```
S
0.186 w 
246.777 432.603 m
382.363 432.603 l
S
0.501 w 
246.777 432.603 m
246.777 489.144 l
382.363 432.603 m
382.363 489.144 l
S
0 g
253.562 477.828 13.543 -45.224 re
f*
0.186 w 
253.562 432.603 m
375.579 432.603 l
362.035 432.603 l
S
0.75 g
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in s2 s16 s27; do echo "== $f"; tr '\r' '\n' <$f | grep -aE "Tj|TJ" | grep -a -B2 -A2 -nE '^\((#|,|5|\$|\\[0-9]{3}|.)\)Tj' | grep -a -A3 -E "P\)|\(n\)|\(r\)|\\\\\(P" | cut -c1-110 ; done | head -260; grep -a -A12 "Differences" s28 | strings | head -40
```

```
== s2
127:(r)Tj
128:(i)Tj
129:(/)Tj
130:(n)Tj
131-(\))Tj
132:(2)Tj
133:(/)Tj
--
136:(r)Tj
137:(i)Tj
138:(2)Tj
139:(/)Tj
140:(n)Tj
141-[(\)]}/)-60([1)]TJ
142:(2)Tj
143-(\(1/)Tj
144:(n)Tj
145-(\)],)Tj
146-(where)Tj
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > r.py <<'E'
import sys
def load(f):
    segs=[];cur=None;st=None
    for l in open(f,'rb').read().replace(b'\r',b'\n').split(b'\n'):
        p=l.split()
        if not p: continue
        o=p[-1]
        try: v=[float(x) for x in p[:-1]]
        except: continue
        if o==b'm' and len(v)==2: cur=st=v
        elif o==b'l' and len(v)==2 and cur: segs.append((cur,v));cur=v
        elif o in(b'c',b'v',b'y') and cur:
            if o==b'c' and len(v)==6: a,b,c=v[:2],v[2:4],v[4:]
            elif o==b'v' and len(v)==4: a,b,c=cur,v[:2],v[2:]
            elif len(v)==4: a,b,c=v[:2],v[2:],v[2:]
            else: continue
            q=cur
            for i in range(1,9):
                t=i/8;r=[(1-t)**3*cur[k]+3*(1-t)**2*t*a[k]+3*(1-t)*t*t*b[k]+t**3*c[k] for k in(0,1)]
                segs.append((q,r));q=r
            cur=c
        elif o==b'h' and cur: segs.append((cur,st));cur=st
        elif o==b're' and len(v)==4:
            x,y,w,h=v;P=[[x,y],[x+w,y],[x+w,y+h],[x,y+h]]
            segs+= [(P[i],P[(i+1)%4]) for i in range(4)]
    return segs
def draw(s,x0,y0,x1,y1,W=120):
    k=W/(x1-x0);H=int((y1-y0)*k*0.5)
    g=[[' ']*W for _ in range(H)]
    for a,b in s:
        n=int(max(abs(a[0]-b[0]),abs(a[1]-b[1]))*k*2)+1
        if n>5000: continue
        for i in range(n+1):
            x=a[0]+(b[0]-a[0])*i/n;y=a[1]+(b[1]-a[1])*i/n
            c=int((x-x0)*k);r=int((y1-y)*k*0.5)
            if 0<=c<W and 0<=r<H:g[r][c]='#'
    print('\n'.join(''.join(r).rstrip() for r in g));print('-'*60)
s=load('s16')
for b in [(355,479,384,488),(355,422,384,431),(355,366,384,375),(355,310,384,319),(530,421,566,431),(530,327,566,337)]: print(b);draw(s,*b,W=110)
E
python r.py; strings paper/*.pdf | grep -n "/Type /Page$\|/Contents\|/Type /Page " | head; for f in s*; do grep -alq "decorrelation" $f && echo $f; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A8 "p_relation" schemas/claims.schema.json; sed -n 205,260p schemas/claims.schema.json; cd $TMPDIR; python - <<'E'
import re,zlib
b=open('paper/10.1126-science.287.5456.1273.pdf','rb').read()
i=b.find(b'\r30 0 obj'); 
if i<0:i=re.search(rb'[\r\n]30 0 obj',b).start()
j=b.find(b'stream',i); k=j+6+(2 if b[j+6:j+8]==b'\r\n' else 1)
s=zlib.decompressobj().decompress(b[k:]).replace(b'\r',b'\n').decode('latin1')
L=[l for l in s.split('\n') if 'Tj' in l or 'TJ' in l]
for n,l in enumerate(L):
    if l=='(P)Tj': print(L[n:n+3])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/vinje-2000.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''  statement: Natural nCRF stimulation both suppresses and enhances the response, with suppressed
    frames outnumbering enhanced ones by about 4.5 to 1.
''','''  statement: Natural nCRF stimulation both suppresses and enhances the response, with a ratio of
    suppression to excitation of about 4.5 to 1.
''')
r('''    sparseness by 8% on average, so the patch border does not explain the nCRF effect and may
    inflate the sparseness of CRF-sized stimuli slightly.
''','''    sparseness by 8% on average, which suggests that the patch border may slightly inflate the
    sparseness of CRF-sized stimuli and that the sparsening effect of the nCRF is probably
    underestimated.
''')
r('''    slope of 1.2, so free viewing is slightly more sparse.
''','''    slope of 1.2, which suggests that free viewing gives slightly more sparse responses.
''')
r('''    spike train of the movie that re-created it (note 18). The movies were three or four times the
    CRF and are combined (note 17). The''','''    spike train of the movie that re-created it (note 18). The movies were four times the CRF in
    six cells and three times in 11, and are combined (note 17); these add up to the 17 episodes,
    not to the 11 neurons of page 1274, so note 17 seems to count episodes as cells. The''')
r('''    that obtained with natural vision movies, for stimuli one and two times the CRF, so the
    sparsening is not specific to natural stimuli.
''','''    that obtained with natural vision movies, for stimuli one and two times the CRF, which
    suggests that sparseness might be induced by oriented energy present in both.
''')
r('''    fixation and n the number of fixations (page 1273, "after averaging all responses within each
    fixation"). Fixations''','''    fixation (page 1273, "after averaging all responses within each fixation"). The paper does not
    restate n for this analysis. The readings are (1) n the number of fixations, each counted
    once, and (2) n the number of movie frames, as in the definition of S, each frame given the
    mean of its fixation. Fixations''')
r('''    saccade go, (i) left out or (ii) counted with the fixation they lead into. The test compares
    fixation-based with frame-based S at each size, permuting (a) labels across all values or (b)
    the two values within each neuron. Reproduced''','''    saccade go, (i) left out or (ii) counted with the fixation they lead into. The test compares
    fixation-based with frame-based S, permuting labels across all values or exchanging the two
    values within each neuron. The paper gives one P-value and does not say whether it holds for
    each size or for all sizes together; it is judged at each size, as note 14 lists the decline
    for each, and the test over all sizes together is shown as a variant. Reproduced''')
r('''    PSTH response vectors over the movie's frames (note 22), without subtracting the mean. The
    paper speaks''','''    PSTH response vectors over the movie's frames (note 22), without subtracting the mean. The
    legend of Figure 3 calls the plotted values "upper limits of the separation angles" and refers
    to the text and note 21 for details, but neither explains the term (note 21 is on kurtosis;
    the angle is in note 22). The angle of note 22 is the only measure the paper gives, so it is
    the one used, with no correction for noise in the PSTHs. The paper speaks''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - suppression-exceeds-excitation, statement. It said suppressed frames outnumber enhanced ones by 4.5 to 1, which is one reading of a ratio the paper does not define (page 1273). It now gives the ratio of suppression to excitation, as printed; the criterion already names both readings.
  - ring-control, statement. "So the patch border does not explain the nCRF effect" is not what the paper says. It now gives the paper's inference (page 1274), a slight inflation at the CRF size and a probable underestimate of the nCRF effect.
  - free-viewing-matches-movies, statement. "So free viewing is slightly more sparse" is now "which suggests", as on page 1274, where the paper also says the small difference is expected because the movies may not fully stimulate the nCRF.
  - free-viewing-matches-movies, criterion. Added that note 17 counts 6 and 11 cells, which add up to the 17 episodes and not to the 11 neurons of the main text.
  - gratings-as-sparse-as-movies, statement. "So the sparsening is not specific to natural stimuli" was stronger than the paper, which only suggests that sparseness might be induced by oriented energy present in both (page 1274).
  - fixation-average-lowers-sparseness, criterion. It fixed n as the number of fixations, which the paper does not say. The number of frames, the only n the paper defines, is added as a second reading.
  - fixation-average-lowers-sparseness, criterion. It now says that the paper gives one P-value without saying whether it holds per size, and shows the test over all sizes together as a variant.
  - fig3-separation-angle, criterion. The legend of Figure 3 calls the angles "upper limits", which the claim left out. The criterion now says so, that the paper does not explain the term, and that the angle of note 22 is used as it is.
  - Checked, no change. The PDF's drawing of Figure 2 gives n = 47, 39, 30 and 38 and, from the bars, 25, 22 and 33 significant neurons; Figure 3 prints n = 400 and 241. The PDF prints "less than or equal to 0.001" for the kurtosis, separation angle and note 23 tests, as the header says.
  - Open. What the randomization tests permute, and which comparisons their P-values cover, is not said in the paper (note 13). The criteria name readings.
  - Open. The measures in excitation-at-onset and the test of uniformity in fig4-diverse-ncrf-domains are not the paper's, which only describes these findings. The criteria say so, and outcomes on them rest on an assumption.
  - Open. The formula of Di Lorenzo's index (decorrelation-other-measures) is only in the cited paper, which is not under paper/.
  - Open. The neurons of Figures 1 and 4 are not named, so fig1-example-neuron and fig4-example-neurons need another way to identify them.
'''
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/vinje-2000.yaml paper/10.1126-science.287.5456.1273.txt; git status --short; grep -nE "—|–|rather" claims/vinje-2000.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/vinje-2000.yaml'));print([type(c) for c in d['checks'][0]['changes'] if not isinstance(c,str)],type(d['checks'][0]['date']))"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/vinje-2000.yaml: 20 claims, 20 quotes, 7 statistical values, 0 problems`, both before and after my edits.

The file is **ready** for an attempt (`ready: true`). I changed no ids, quotes, expected values or recorded statistics.

**Changes, by claim**
- **`suppression-exceeds-excitation`** (statement): it said suppressed frames outnumber enhanced ones 4.5 to 1. The paper gives only an undefined "ratio of suppression to excitation", so the statement now says that.
- **`ring-control`** (statement): removed "does not explain the nCRF effect". It now gives the paper's inference, a possible slight inflation at the CRF size and a probable underestimate of the nCRF effect.
- **`free-viewing-matches-movies`**:
  - Statement: the conclusion is softened to "suggests", as printed.
  - Criterion: it now notes that the "cells" of note 17 (6 + 11) match the 17 episodes, not the 11 neurons.
- **`gratings-as-sparse-as-movies`** (statement): "not specific to natural stimuli" was too strong. It now gives the paper's suggestion about oriented energy in both stimuli.
- **`fixation-average-lowers-sparseness`** (criterion):
  - It fixed n as the number of fixations, which the paper does not say. The number of frames is added as a second reading.
  - It now says that the scope of the single P-value is open.
- **`fig3-separation-angle`** (criterion): the legend calls the angles "upper limits" and never explains the term. The criterion now says so and uses the angle of note 22 as given.

**Checked without change**
- The neuron and pair counts printed in Figures 2 and 3, and the significant-neuron counts from the Figure 2 bars (25, 22, 33), match the PDF's drawing data. I had no PDF renderer, so I did not check Figure 4 or the images in Figure 1 by eye.
- The tests recorded as P < 0.001 are printed as "≤ 0.001". The schema has no "≤", and the file's header says so.
- Each main finding has a claim, and every claim comes from this paper.

**Still open** (recorded under `checks`)
- The paper does not say what its randomization tests permute, or which comparisons their P-values cover. The criteria name readings.
- The measure in `excitation-at-onset` and the uniformity test in `fig4-diverse-ncrf-domains` are not the paper's. The criteria say so, and outcomes on them rest on an assumption.
- The formula of Di Lorenzo's index is only in the cited paper, which is not under `paper/`.
- The example neurons of Figures 1 and 4 are not named, so those two claims need another way to identify them.

## End of run

16 turns, 2 minutes, $0.97 at API prices, result: success.
