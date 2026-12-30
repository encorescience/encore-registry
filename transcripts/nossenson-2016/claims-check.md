# nossenson-2016 · claims-check · run 51149155711

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt; cat claims/nossenson-2016.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/nossenson-2016.yaml $f; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/40a246e0-72d1-4102-9373-d5d800e4f305/tool-results/bae6z015d.txt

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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/nossenson-2016.yaml $f; done; wc claims/nossenson-2016.yaml; sed -n 1,230p claims/nossenson-2016.yaml
```

**Agent calls Grep**

```json
{
 "pattern": "^#+ .*|claims file|criterion",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

Result: not kept, because it reads the paper's text.

```
1:# Protocol for an attempt
13:- The **reader** reads the paper and writes the claims file: every finding,
17:  understand the claims, but the claims file binds it: it cannot change a
18:  claim's statement, expected values or criterion. A method detail the file
30:write the claims file. The other runs are made with the
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
111:   - `criterion`: how the claim will be judged, for any claim that is not
115:     form the denominator, which subset is meant), list in the criterion the
121:     criterion's method (the selection, the measure, the test, windows,
124:     links, and the criterion says which. Search all of them before
130:     is chosen), the criterion names the readings the paper's text allows,
138:     criterion names the test and threshold the paper used. The claim is
144:   - If a criterion turns out unable to decide (two candidates tied), break
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
175:A second reader, in a separate run, checks the claims file against the paper:
180:criterion's method is taken from the paper or its code, as cited; and that the
[... 52 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 228,446p claims/nossenson-2016.yaml
```

```
energy statistics under one reading.
- id: fig6b-shapes-after-onset
  statement: All four statistics rise sharply at stimulus onset; the likelihood ratio then stays
    elevated, while the energy statistic with the shortest memory follows the variance, with an
    emphasized onset, and its transient becomes longer and smoother as the memory grows.
  source: Results 3.1.3, paragraph 2; Figure 6b (file 15)
  quote: The energy test statistic of the energy detector with the shortest memory is similar to the
    empiri ... cal variance and it exhibits an emphasized response to stimuli edges ... (Tmemory)
    grows, the transient response of the energy statistic due to stimuli edges ... becomes longer and
    smother
  criterion: On file 15, the average of each statistic over the 60 stimulus-aligned responses, as in Figure
    6b. The paper describes shapes and gives no measure. By its description and figure, reproduced when
    (i) all four averages rise after onset and stay above baseline until the delayed offset, (ii) the
    Ts/32 energy statistic peaks near onset and falls to a lower steady level, and (iii) the
    time from onset to maximum increases with Tmemory over Ts/32, Ts/8 and Ts/2 (in Figure 6b the
    Ts/2 statistic is still rising at offset). Partially reproduced when only the energy statistics,
    or only some of the three parts, agree.
- id: fig6b-likelihood-ratio-drops-at-offset
  statement: When the stimulus stops, the likelihood ratio falls sharply below its baseline, whereas the
    energy statistics fall more slowly, and less steeply the longer the integration time.
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,480p paper/10.1016-j.neucom.2015.10.007.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 480,900p paper/10.1016-j.neucom.2015.10.007.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 900,1330p paper/10.1016-j.neucom.2015.10.007.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "supplement\|figure [0-9]\|table 1\|^.*Fig\. \|outlier\|appendix" paper/bst-1.data-description.txt | cut -c1-200 | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/bst-1.data-description.txt; sed -n 1,215p $f; echo =======; sed -n 1693,1835p $f; for r in 2495,2510 2645,2660 2865,2885 2985,3000 3108,3116 3250,3258 3410,3420 3735,3743 3790,3800 3955,3970 4118,4130 4280,4475; do echo "== $r"; sed -n ${r}p $f; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftoppm; python -c "import fitz; print(fitz.__doc__)"; cd paper; P=10.1016-j.neucom.2015.10.007.pdf; python - <<'E'
import fitz,os
d=fitz.open('10.1016-j.neucom.2015.10.007.pdf')
print(len(d))
for i in (19,20,22,24,26,27):
    d[i].get_pixmap(dpi=170).save(os.environ['TMPDIR']+f'/p{i+1}.png')
E
echo $TMPDIR; ls $TMPDIR
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz; print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'fitz'
/tmp/claude-1001
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
plugin-tool-staging
```

**Agent calls Bash**

```bash
git log --stat -2 | head -20; grep -rn "kind: agent" -B3 -A14 claims/adams-2017.yaml | head -50; sed -n 1,80p tools/claims_check.py
```

```
Exit code 2
commit dd9d62a13ebee2bf11763f835e85359b8b16b9a2
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Tue Dec 22 19:27:44 2026 +0000

    Agent run on nossenson-2016: claims (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/51146726486
    
    Account: unverified

 .github/ISSUE_TEMPLATE/author-response.yml         |    88 +
 .github/ISSUE_TEMPLATE/outside-attempt.yml         |    39 +
 .github/ISSUE_TEMPLATE/outside-run.yml             |    22 +
 .github/ISSUE_TEMPLATE/run-request.yml             |    54 +
 .github/workflows/attempt-sequence.yml             |   149 +
 .github/workflows/attempt.yml                      |    63 +
 .github/workflows/check.yml                        |   242 +
 .github/workflows/colab.yml                        |    80 +
 .github/workflows/intake.yml                       |   117 +
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neucom.2015.10.007.pdf",
 "pages": "23-28"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'E'
import re
L=open('paper/bst-1.data-description.txt').read().split('\n')
s=[l.strip() for l in L[3799:4342]]
for i,l in enumerate(s):
    if 'Detector' in l or 'Detetor' in l or l.startswith('x 10') or 'Figure' in l or (re.fullmatch(r'\d+',l) and i and 'Detetor' in s[i-1]): print(3800+i,l)
E
sed -n 3800,3835p paper/bst-1.data-description.txt | tr '\n' '|'
echo; grep -rln "kind: agent" claims | head -5; f=$(grep -rl "kind: agent" claims/*.yaml | head -1); grep -n "^checks" -A25 $f; sed -n 1,60p tools/claims_check.py; pip list 2>/dev/null | grep -i -E "pdf|mupdf"; which mutool gs convert pdfimages
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes with the main text. Next I need to see the figures, because several criteria rest on values read from them, so I'm looking for a way to render the PDF.

**Agent calls Bash**

```bash
cd  sed -n 4058,4084p paper/bst-1.data-description.txt | tr '\n' '|'; echo; grep -rn -i "pymupdf\|fitz\|poppler" --include=*.py --include=*.txt --include=*.toml --include=*.yml . | head; python -c "import sys;print(sys.version)"; python -m pip install --target "$TMPDIR/pm" pymupdf 2>&1 | tail -2; ls claims/nossenson-2016.yaml; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig $TMPDIR/scr; cat > $TMPDIR/scr/r.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pymupdf as fitz
d=fitz.open(sys.argv[2])
for i in (20,22,24,26,27):
    p=d[i]; print(i+1,len(p.get_drawings()),len(p.get_images()))
    p.get_pixmap(dpi=200).save(f'{sys.argv[3]}/p{i+1}.png')
E
python -I $TMPDIR/scr/r.py $TMPDIR/pm paper/10.1016-j.neucom.2015.10.007.pdf $TMPDIR/fig; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p21.png"
}
```

Result: no output.

## Prompt

[Image: original 1700x2200, displayed at 1545x2000. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p23.png"
}
```

Result: no output.

**Message**

[Image: original 1700x2200, displayed at 1545x2000. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p25.png"
}
```

Result: no output.

**Message**

[Image: original 1700x2200, displayed at 1545x2000. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p27.png"
}
```

Result: no output.

**Message**

[Image: original 1700x2200, displayed at 1545x2000. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p28.png"
}
```

Result: no output.

**Message**

[Image: original 1700x2200, displayed at 1545x2000. Multiply coordinates by 1.10 to map to original image.]

**Agent**

The figures match most of the values read from them. I have found a few real problems, and I'm checking three last details before editing.

**Agent calls Bash**

```bash
grep -n -i "optimal sequential\|NECO\|10.1162" -B2 -A3 paper/10.1016-j.neucom.2015.10.007.txt; sed -n 3838,3872p paper/bst-1.data-description.txt | tr '\n' '|'; echo; for n in $(grep -n '^x 10' paper/bst-1.data-description.txt | cut -d: -f1 | awk '$1>3830&&$1<4345'); do sed -n "$((n-4)),$((n+1))p" paper/bst-1.data-description.txt | tr '\n' ' '; echo; done; grep -n -i "rather\|—" claims/nossenson-2016.yaml; python -c "
import json;print(json.dumps(json.load(open('schemas/claims.schema.json'))['properties'].get('checks'),indent=1))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 3836,3862p paper/bst-1.data-description.txt | tr '\n' '|'; cat > $TMPDIR/scr/e.py <<'E'
import re
p='claims/nossenson-2016.yaml'; t=open(p).read()
def r(a,b):
    global t
    pat=r'(?:\s+(?:# +)?)'.join(re.escape(w) for w in a.split())
    m=list(re.finditer(pat,t)); assert len(m)==1,(len(m),a)
    t=t[:m[0].start()]+b+t[m[0].end():]
# header
r("Open in this paper: the state dimension of the filters, the number of filters and the offset range each covers, the prior weights of the registers and the stopping rule of the gradient search.",
"""Footnote 3
#    gives the size: N chained Kalman filters and N exponentials, N being the target signal duration
#    (section 4.2: the number of operations is linear in stimulus length). Read in samples, as the
#    footnote's "target signal lasting for only 4 samples" suggests, that is one filter per sample of
#    Ts. Open in this paper: the state dimension of the filters, the offset range each register
#    covers, the prior weights of the registers and the stopping rule of the gradient search.""")
r("Figure 8b shows it applied to the signal both detectors receive.",
"""Figure 8b shows it applied
#    to the signal both detectors receive, and Figure 9b confirms it for the energy detectors: their
#    curves start at PFA 0, whereas in Figure 9a, on the raw signal, they start at about 0.0006 (Ts/32)
#    and 0.0015 (Ts/8). So "after outlier removal" means that all detectors run on the cleaned signal.""")
# fig6b
r("with an emphasized onset, and its transient","with emphasized\n    stimulus edges, and its transient")
r("average energy statistics after it becomes slower from Ts/32 to Ts/8 to Ts/2. The paper gives no measure of steepness.",
"""average energy statistics after it becomes slower from Ts/32 to Ts/8 to Ts/2, and is slower than that
    of the likelihood ratio for at least two of the three (the paper says "generally slower"). Partially
    reproduced when only some of these parts hold. The paper gives no measure of steepness.""")
r("The same measure for the likelihood ratio is reported.","The same measure, with its own\n    level before onset as baseline, is used for the likelihood ratio.")
# fig8
r("Reproduced when the outlier turns both flags on and the model based flag stays on longer. The two durations are reported.",
"""Section 3.2.2 gives 77.73 s for the same moment and Figure 8a shows the
    pulse at about 77.4 s, so the outlier is the pulse above the threshold of M2 between 77 and 78 s.
    Reproduced when the outlier drives the likelihood ratio above its maximum during any stimulus (in
    Figure 8a it leaves the plot), turns both flags on, and the model based flag stays on longer. The
    two durations are reported.""")
# fig9b
r("Two choices are open. The energy detectors run on (a) the cleaned signal, as Figure 8b and the change of their curves from Figure 9a to 9b show, or (b) the raw signal, as the sentence names removal for the optimal detector only. The range of PFA is",
"""The energy detectors run on the
    cleaned signal too, as Figures 8b and 9b show (M2); the sentence names removal for the optimal
    detector only, so the comparison with energy detectors on the raw signal is shown as a variant
    that does not decide the outcome. One choice is open. The range of PFA is""")
r("with its open choices (the signal given to the energy detectors, and the range of PFA) and those of M2, M3 and M6.",
"with its\n    open choice (the range of PFA) and those of M2, M3 and M6.")
r('as the text says "every" and the exception of section 3.2.3 lies above 0.5.',
'''as the
    text says "every" and the exception of section 3.2.3 lies above 0.5. The axes of supplement Figure 5
    support the other, as they end at PFA 0.015 for files 3 to 20 (0.002 for file 12).''')
r("is above below the crossing and under it beyond, with the","has the higher PD at PFA below the\n    crossing and the lower PD above it, with the")
# new claim
r("- id: fig9b-model-better-after-removal","""- id: energy-detector-less-affected-by-outliers
  statement: Unless removed, outliers strongly degrade the performance of the model based detector, whereas
    they have a milder effect on the energy detector.
  source: Introduction, last paragraph but one; Abstract; Discussion 4.2, paragraph 3; Figure 9 (file 5)
  quote: strong negative effect on its performance, whereas the same disturbances have a milder effect on
    the energy detector
  criterion: The ROC curves (M3) of the four detectors without and with outlier removal (M2), as in Figure
    9a and 9b. The paper gives no measure of the effect. By Figure 9 it is the PD lost to the outliers at
    equal PFA, so the measure is the largest such loss over the PFA range of that figure (0 to 0.015).
    Reproduced when the loss is larger for the model based detector than for each of the three energy
    detectors. The recordings meant are open. The readings are (a) file 5, the only one whose curves the
    main text prints both ways, and (b) the recordings found to have outliers in
    outliers-in-13-of-20-files, by the median loss over them. The loss of every detector in every such
    recording is reported.
  depends_on:
  - outliers-in-13-of-20-files
- id: fig9b-model-better-after-removal""")
t=t.rstrip('\n')+"""
checks:
- date: 2026-12-22
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header M6. The number of Kalman filters was called open; footnote 3 gives N chained filters and N exponentials, N being the target signal duration, and section 4.2 says the count is linear in stimulus length. Now stated; the rest stays open.
  - Header M2, fig9b-model-better-after-removal, model-better-in-19-of-20. Removed the reading in which the energy detectors run on the raw signal. Figure 9b contradicts it, since their curves start at PFA 0 there and at about 0.0006 or more in Figure 9a. It is kept as a variant that does not decide. The claims that cite these curves follow.
  - energy-detector-less-affected-by-outliers. Added. The abstract, the Introduction and section 4.2 give the energy detector's resilience to outliers as a main result, and no claim compared the size of the effect on the two detectors.
  - fig6b-shapes-after-onset. The statement said "emphasized onset"; the paper says "emphasized response to stimuli edges".
  - fig6b-likelihood-ratio-drops-at-offset. The criterion did not test the stated part that the energy statistics decline more slowly than the likelihood ratio; added, with "generally" read as at least two of three.
  - fig8-outlier-saturates-model-detector. The criterion did not test the stated extreme likelihood ratio; added from Figure 8a. The outlier's time is now a window, as the paper gives about 77.5 s, 77.73 s and, in Figure 8a, about 77.4 s.
  - model-better-in-19-of-20. Added that supplement Figure 5 plots files 3 to 20 only up to PFA 0.015 (0.002 for file 12), which bears on the open PFA range.
  - recording-1-mixed-result. Reworded an unclear sentence of the criterion; no change of meaning.
  - Open. The detector's state dimension, register offset ranges, priors and stopping rule are not in this paper; they need the cited 2011 article or the code distributed with the data, neither of which was read.
  - Open. The supplement's figures were not available as images, so what the claims say of all 20 files rests on the text and legends.
  - Open. The PFA of 0.035 for Figure 8a does not fit Figure 9a; 0.0035 is this file's guess at a misprint and is kept as a second reading.
  - Open. Several measures are this file's readings of figures or words the paper does not quantify (closeness in fig7-energy-near-optimal-from-one-percent and fig7-long-memory-lags, steepness in fig6b-likelihood-ratio-drops-at-offset, loss in energy-detector-less-affected-by-outliers, comparison in recording-1-lower-performance); each criterion says so.
  - Open. The conjecture of section 4.4 has no claim; it is offered as a conjecture resting on the published results of others.
"""
open(p,'w').write(t)
E
python $TMPDIR/scr/e.py && python tools/claims_check.py claims/nossenson-2016.yaml paper/10.1016-j.neucom.2015.10.007.txt; git diff claims/nossenson-2016.yaml; git status --short | grep -v '^??'; awk 'length>112' claims/nossenson-2016.yaml | grep -v '^  - ' ; grep -n -i "rather\|—" claims/nossenson-2016.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/scr/w.py <<'E'
import textwrap,yaml
p='claims/nossenson-2016.yaml'; s=open(p).read(); a=yaml.safe_load(s)
out=[]; inchk=False
for l in s.split('\n'):
    if l=='checks:': inchk=True
    if len(l)>108 and not inchk:
        ind='#    ' if l.startswith('#') else '    '
        out+=textwrap.wrap(l[len(ind):],100,initial_indent=ind,subsequent_indent=ind,break_on_hyphens=False,break_long_words=False)
    else: out.append(l)
open(p,'w').write('\n'.join(out))
assert yaml.safe_load(open(p))==a
E
python $TMPDIR/scr/w.py && python tools/claims_check.py claims/nossenson-2016.yaml paper/10.1016-j.neucom.2015.10.007.txt; sed -n 36,48p claims/nossenson-2016.yaml; git status --short | grep -v '^??'
```

Result: not kept, because it reads the paper's text.

**Agent**

The rewrap clipped two characters from lines that start with a key; I'm repairing those.

**Agent calls Bash**

```bash
grep -nE '^    (iterion|atement|ote|urce):' claims/nossenson-2016.yaml
sed -i -E 's/^    iterion:/  criterion:/; s/^    atement:/  statement:/; s/^    ote:/  quote:/; s/^    urce:/  source:/' claims/nossenson-2016.yaml
git show HEAD:claims/nossenson-2016.yaml > $TMPDIR/scr/orig.yaml
python tools/claims_check.py claims/nossenson-2016.yaml paper/10.1016-j.neucom.2015.10.007.txt
cp claims/nossenson-2016.yaml $TMPDIR/scr/now.yaml
cp $TMPDIR/scr/orig.yaml claims/nossenson-2016.yaml && python $TMPDIR/scr/e.py
python - <<'E'
import yaml,os
a=yaml.safe_load(open('claims/nossenson-2016.yaml')); b=yaml.safe_load(open(os.environ['TMPDIR']+'/scr/now.yaml'))
print('identical content:',a==b)
E
cp $TMPDIR/scr/now.yaml claims/nossenson-2016.yaml
tail -c 1 claims/nossenson-2016.yaml | xxd; awk 'length>112' claims/nossenson-2016.yaml | grep -vc '^  - '; git status --short | grep -v '^??'
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/nossenson-2016.yaml: 25 claims, 25 quotes, 0 statistical values, 0 problems`

**Ready:** yes, the file is fit for an attempt (`ready: true`). The claims that need the model based detector depend on the cited 2011 article or the dataset's code. Without either, they become `methods_underspecified`, as the file says.

I checked the statements, sources and numbers against the text, and Figures 5 to 9 on the PDF pages. No expected value or tolerance needed changing.

## Changes, by claim
- **Header M6 (model based detector):** the number of Kalman filters was called open. Footnote 3 gives N chained filters, N being the target signal duration, so this is now stated.
- **Header M2, `fig9b-model-better-after-removal`, `model-better-in-19-of-20`:** I removed the reading in which the energy detectors run on the raw signal, because Figures 8b and 9b contradict it. It stays as a variant that does not decide the outcome.
- **`energy-detector-less-affected-by-outliers` (new):** the energy detector's resilience to outliers is a main finding in the abstract, Introduction and section 4.2. No claim compared the size of the effect on the two detectors.
- **`fig6b-shapes-after-onset`:** "emphasized onset" is now "emphasized stimulus edges", as the paper says.
- **`fig6b-likelihood-ratio-drops-at-offset`:** the criterion now tests that the energy statistics fall more slowly than the likelihood ratio.
- **`fig8-outlier-saturates-model-detector`:** the criterion now tests the extreme likelihood ratio. The outlier's time is a window of 77 to 78 s, since the paper's own times disagree.
- **`model-better-in-19-of-20`:** I added that supplement Figure 5 shows files 3 to 20 only up to a false alarm probability of 0.015 (0.002 for file 12).
- **`recording-1-mixed-result`:** one unclear sentence is reworded, with the same meaning.

## What remains open
- **Detector details:** the filters' state dimension, register offset ranges, prior weights and stopping rule are not in this paper.
- **Supplement figures:** they were not available as images, so what the claims say about all 20 files rests on the text and legends.
- **Figure 8a:** its stated false alarm probability of 0.035 does not fit Figure 9a. The file keeps 0.0035 as a second reading, which is a guess at a misprint.
- **Unquantified words:** "very close", "joins", "less steep", "milder" and "lower" have no measure in the paper. Each criterion says that its measure is a reading.
- **Section 4.4:** the conjecture about neural tissue has no claim, because it rests on other authors' published results.

Nothing was committed. To view the figures I installed a PDF reader in the temporary directory, outside the repository.

## End of run

32 turns, 3 minutes, $1.45 at API prices, result: success.
