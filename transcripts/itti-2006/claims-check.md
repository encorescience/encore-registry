# itti-2006 · claims-check · run 51128467762

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; cat docs/protocol.md; for f in paper/*.txt; do python tools/claims_check.py claims/itti-2006.yaml "$f"; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/itti-2006.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Itti (2006), Visual Cognition 14(4-8):959-984, on CRCNS eye-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
4	# only its description on crcns.org (paper/eye-1.data-description.txt) was read.
5	#
6	# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF). The
7	# extraction garbles "<" (as "B/"), ">=" (as "]/"), minus, degree and multiplication signs, so
8	# Tables 1 and 2 and Figures 1, 3, 4 and 5 were read from the rendered PDF pages. The paper has
9	# and cites no supplement.
10	#
11	# Code read: none. The paper links no code. It describes the model in outline and refers to Itti
12	# et al. (1998, 2003), Itti & Koch (2000, 2001a, 2001b) for the implementation; those papers were
13	# not supplied and were not read.
14	#
15	# Data the paper used (Methods, Human eye movement experiments).
16	# - A subset of a larger set of 50 clips and eight subjects, each watching some of the clips, with
17	#   four to six valid traces per clip. The subset is 15 clips (309 to 2083 frames each, 13,770
18	#   frames in all, 7 min 37.0 s) and three traces per clip, 45 traces, 324,036 valid samples.
19	# - Clips: outdoor scenes, video games, television news, commercials, sports and other content.
20	#   Two clips were drawn at random from each category with at least two clips, except the last (14
[... 536 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/itti-2006.yaml paper/10.1080-13506280500195672.txt; awk '/^### 3. Write the claims file/{p=1} /^## Author/{p=0} p' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,420p paper/10.1080-13506280500195672.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 421,800p paper/10.1080-13506280500195672.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 801,960p paper/10.1080-13506280500195672.txt; grep -n -i 'appendix\|supplement\|http' paper/10.1080-13506280500195672.txt; which pdftoppm; python -c "import fitz; print(fitz.__doc__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 960,1010p paper/10.1080-13506280500195672.txt; grep -n "with_inputs\|with_labels" -A6 docs/protocol.md | head -80; grep -n "p_relation\|relation" -A3 tools/claims_check.py | head -30; grep -n '^checks' -A12 claims/*.yaml | head -40; cat paper/eye-1.data-description.txt | head -330
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1080-13506280500195672.pdf",
 "pages": "12-21"
}
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 330,679p paper/eye-1.data-description.txt | grep -n -i "trash\|sample\|revision\|version\|onset\|delay\|loss\|blink\|status\|saccade" | head -50; which mutool gs convert magick inkscape chromium google-chrome pdfimages firefox; pip list 2>/dev/null | grep -i "pdf\|pypdfium\|pillow\|numpy\|mupdf"; which uv pip; pip download pypdfium2 -d $TMPDIR/pp 2>&1 | tail -2
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && uv pip install -q --python v/bin/python pp/*.whl pillow numpy && cat > r.py <<'E'
import pypdfium2 as p,sys
d=p.PdfDocument(sys.argv[1])
print(len(d))
for i in [7,11,13,16,19,20]:
    d[i].render(scale=2.2).to_pil().save(f"{sys.argv[2]}/p{i+1}.png")
E
v/bin/python r.py paper/10.1080-13506280500195672.pdf $TMPDIR; echo $TMPDIR; ls; sed -n 330,440p paper/eye-1.data-description.txt; cd  git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The text and tables match so far. Next I'm checking the figures (rendered from the PDF) for the parts the text garbles.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p12.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p14.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p17.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p20.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p21.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 450,560p paper/eye-1.data-description.txt; grep -n -i "rather\|—" claims/itti-2006.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The tables are right, but Figure 2 contradicts both `[K]` readings, and there are a few smaller problems. Applying the corrections now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/itti-2006.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("""#   traces of each clip were taken. The paper does not name them.
""","""#   traces of each clip were taken. The paper does not name them. Its counts of observers differ by
#   place. Methods, paragraph 1, has eight observers watching the 15 clips and, two sentences on,
#   stimuli presented to four subjects; the abstract has three observers, the number per clip.
""")
r("""#   centre-surround differences 3, 4, so six maps per feature and 72 in all; within-feature spatial
#   competition by one iteration of the method of Itti & Koch (2001b); maps summed into a saliency
#   map at scale 4 (40 x 30 for 640 x 480 input) of leaky integrators, time constant 500 ms.
""","""#   centre-surround differences 3, 4, so six maps per feature and 72 in all; spatial competition
#   within each feature and scale, then within each feature across scales, by one iteration of the
#   method of Itti & Koch (2001b); maps summed into a saliency map at scale 4 (40 x 30 for 640 x 480
#   input) of leaky integrators, time constant 500 ms, simulated in steps of 0.1 ms.
""")
r("""#   per-trace means may be shown as a variant, never as the outcome.
""","""#   per-trace means may be shown as a variant, never as the outcome.
# - Direction of the sign tests. Table 1 prints only p. A sign test supports a difference in a claim
#   only when most untied samples lie on the side of the difference in the means. When p is below the
#   bound and most samples lie on the other side, the claim is at most partially reproduced. The
#   share of samples on each side is always given.
""")
r("""#   that the paper leaves to its references. The reading is the model as those references and the
#   author's own toolkit implement it. The paper names no software version, and says the absolute
#   numbers are highly dependent on implementation details.
""","""#   that the paper leaves to its references (Itti et al., 1998, 2003; Itti & Koch, 2000, 2001a,
#   2001b). The reading is the model as those references describe it. The paper names no software and
#   no version, and says the absolute numbers are highly dependent on implementation details. The
#   toolkit named in the dataset's description (iNVT) is by the same laboratory but is not cited by
#   the paper; what is taken from it where the references are silent is an assumption. The legend of
#   Figure 1 also speaks of "across-feature competition", which the Methods do not describe; the
#   Methods are followed.
""")
a=s.index("# - [K] The foveation"); b=s.index("# - [refresh]"); c=s.index("# - [photograph]")
s=s[:a]+"""# - [K] The foveation constant, not given. It is one constant. In Figure 2 the place b is
#   interpolated from the two coarsest levels of the pyramid. Measured on the rendered page, b lies
#   about 400 pixels (of a frame 640 wide) from the edge of the 2 degree disc, so the coarsest level
#   is reached no nearer than that and, with four levels, no farther than about 600 pixels. The
#   readings are (a) the coarsest level is reached at 400 pixels from the disc; (b) it is reached at
#   530 pixels, the farthest that Figure 2 allows if the pyramid has the five levels it draws.
#   Beyond that distance the coarsest level is used.
# - [levels] The number of pyramid levels. The Methods say interpolation is "across four levels";
#   Figure 2 draws five images, the input included. The Methods are followed (levels 0 to 3); five
#   (levels 0 to 4) are shown as a variant.
# - [refresh] How often the foveation and shift follow the eye. (a) At every 240 Hz sample, as
#   measurements are taken for every eye position recorded (Methods, Comparing model predictions);
#   (b) once per video frame, as the filter is applied "before processing each frame" (Figure 4
#   legend).
"""+s[c:]
r("""# description they come from a later software revision and are sampled at saccade starts, not at
# every eye sample, so they are not this paper's measure.
""","""# description they come from one software revision (9830), which this paper does not name, and the
# results have one line per saccade, not one per eye sample, so they are not this paper's measure.
""")
r("""observers of the same clip; (b) each of the four selected observers in turn is predicted by the
    other three, on clips all four watched. How""","""observers of the same clip, as the text says the values of Table 1 are averaged over 45 traces;
    (b) each of the four selected observers in turn is predicted by the other three, on clips all
    four watched; (c) the three selected traces of each clip make the map and a fourth trace of the
    same clip is tested, as each clip had four to six traces. Where a clip has more traces than a
    reading needs, the paper does not say which are used. How""")
r("statement: Salience at uniformly random locations equals the average over the sampling area, so\n    the random score","statement: Salience at uniformly random locations equals, on average over frames, the average over\n    the sampling area, so the random score")
r("[implementation], [K], [refresh] and [photograph].\n- id: table1-nsnf","[implementation], [K], [levels], [refresh] and [photograph].\n- id: table1-nsnf")
r("[implementation], [K] and [refresh].\n","[implementation], [K], [levels]\n    and [refresh].\n")
r("[implementation], [K], [refresh] and [photograph].\n- id: foveation","[implementation], [K], [levels], [refresh] and [photograph].\n- id: foveation")
r("p < 1e-10; partially reproduced when S.F is significantly lower than NS.NF but not than NS.F.","p < 1e-10 with most samples lower for S.F; partially reproduced when S.F is significantly lower\n    than NS.NF but not than NS.F, or when the order and both tests hold but most samples are not\n    lower.")
r("""very little effect on the random scores, with no significant effect for
    any feature and a slight one for salience (F = 3.82)""","""very little effect on the random scores, with p at or above .12 for each
    of the five features and a slight effect for salience (F = 3.82)""")
r("""analysis" and treats .12 as not significant, so""","""analysis" and names salience alone as slightly affected, which leaves the features, at .12 and
    above, as not significant, so""")
r("least affected by model variant, with colour\n    second.","least affected by model variant, with colour a\n    far second.")
s=s.rstrip()+"""
checks:
- date: 2026-12-22
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, [K]. Both readings contradicted Figure 2, where place b, about 400 pixels from the disc, is interpolated from the two coarsest levels. Level 3 at the 800 pixel diagonal puts b between levels 1 and 2, and level 3 at 320 pixels puts it past the coarsest level. Replaced by 400 and 530 pixels, measured on the rendered figure.
  - Header, [levels]. Added. The Methods say four pyramid levels and Figure 2 draws five; the Methods are followed and five is a variant. The criteria that cite [K] now cite [levels].
  - Header, [refresh]. Reading (b) rested on a loose reading of Figure 3; both readings now cite the passage that supports them (Methods, Comparing model predictions; Figure 4 legend).
  - Header, [implementation]. The author's toolkit was given as part of the paper's method, but the paper does not cite it; it is now an assumption for what the references leave out. The across-feature competition of the Figure 1 legend, absent from the Methods, is noted.
  - Header, common method, model. Added the competition across scales within each feature and the 0.1 ms integration step, both in Methods, Baseline model.
  - Header, common method, tests. Added a rule on the direction of the sign tests, since a significant test in the opposite direction would have counted as support. The paper prints only p, so the rule is the reader's, from what the test means.
  - Header, data. Noted that the paper gives eight, four and three observers in different places.
  - Header, dataset's own results. "A later software revision" is not in the dataset's description, which gives only the number 9830; corrected.
  - table1-three-humans-predict-one, criterion. Added reading (c), the three selected traces predict a fourth trace of the clip, which "derived from eye movement traces of three humans and tested against a fourth one" allows, and cited the text behind reading (a).
  - table1-random-at-chance, statement. Added "on average over frames", as the paper says.
  - shifting-improves-salience, criterion. It did not ask that most samples be lower for S.F, while foveation-improves-salience asked this of its own test; made the same.
  - table2-variant-barely-affects-random, statement and criterion. The paper does not say in words that no feature is significant; the statement now gives the p-values of Table 2, and the criterion says that the text names salience alone as affected.
  - intensity-least-affected, statement. "Second" is now "a far second", as in the paper.
  - Checked without change. The checker does not find p < 1e-10 because the extraction garbles the exponent; all such values, and every number of Tables 1 and 2, were confirmed on the rendered pages, as were the bins of Figure 5 and the 0.7 degree blobs.
  - Open. The 15 clips, the 45 traces and the clip categories are not listed in the paper, so the paper's own selection may not be recoverable.
  - Open. K, the filters and the strength of the competition are not given, and the cited papers that describe the model were not supplied, so absolute scores rest on assumptions.
  - Open. The border is three map pixels in the text and measures about four in Figure 4a to 4c, and three in Figure 4d; the text is followed.
  - Open. The photograph used in S.F is only printed in Figure 3, so claims that use S.F may be blocked.
  - Open. Table 2 prints p at or above .02 for random salience and the text also reads it as p < .02; F = 3.82 gives p = 0.022, which fits the table.
  - Open. The tail measure of fig5-human-tail-towards-zero is the reader's, from the figure's bins, and saccade-transients-seldom-in-saliency-map has no method in the paper.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/itti-2006.yaml paper/10.1080-13506280500195672.txt | grep -v "1e-10"
grep -n "K\]" claims/itti-2006.yaml; awk 'length>101 && !/^  - /' claims/itti-2006.yaml; grep -n -w -i "rather" claims/itti-2006.yaml
python -c "
import math,yaml;print(math.exp(-3.82));d=yaml.safe_load(open('claims/itti-2006.yaml'));print(all(isinstance(x,str) for x in d['checks'][0]['changes']),type(d['checks'][0]['date']))"; git diff --stat
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > m.py <<'E'
from PIL import Image
im=Image.open("p12.png").crop((170,290,545,580)); im.resize((1500,1160)).save("c.png")
E
v/bin/python m.py
```

Result: not kept, because it reads the paper's text.

```
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
git status --short claims; git diff claims | grep '^[-+]' | head -150 | tail -90
```

```
M claims/itti-2006.yaml
-#   numbers are highly dependent on implementation details.
+#   that the paper leaves to its references (Itti et al., 1998, 2003; Itti & Koch, 2000, 2001a,
+#   2001b). The reading is the model as those references describe it. The paper names no software and
+#   no version, and says the absolute numbers are highly dependent on implementation details. The
+#   toolkit named in the dataset's description (iNVT) is by the same laboratory but is not cited by
+#   the paper; what is taken from it where the references are silent is an assumption. The legend of
+#   Figure 1 also speaks of "across-feature competition", which the Methods do not describe; the
+#   Methods are followed.
-# - [K] The foveation constant, not given. It is one constant, and Figure 2 has eccentric places in
-#   the frame drawn from the two coarsest of the four levels. (a) Level 3 is reached at the full
-#   diagonal of the 640 x 480 frame; (b) level 3 is reached at half the frame's width.
-# - [refresh] How often the foveation and shift follow the eye. (a) At every 240 Hz sample;
-#   (b) once per video frame, as the frames of Figure 3 suggest.
+# - [K] The foveation constant, not given. It is one constant. In Figure 2 the place b is
+#   interpolated from the two coarsest levels of the pyramid. Measured on the rendered page, b lies
+#   about 400 pixels (of a frame 640 wide) from the edge of the 2 degree disc, so the coarsest level
+#   is reached no nearer than that and, with four levels, no farther than about 600 pixels. The
+#   readings are (a) the coarsest level is reached at 400 pixels from the disc; (b) it is reached at
+#   530 pixels, the farthest that Figure 2 allows if the pyramid has the five levels it draws.
[... 71 more lines not kept]
```

**Agent**

I corrected `claims/itti-2006.yaml` and added the check entry with `ready: true`. Nothing was committed.

**Checker:** `21 claims, 20 quotes, 23 statistical values, 16 problems`

The result is the same before and after my edits. All 16 problems are "VALUE NOT FOUND" for p < 1e-10, because the text extraction garbles the exponent. I confirmed those p-values, and every number in Tables 1 and 2, on the rendered PDF pages. All quotes match.

**Changes to the opening comment, used by many criteria**
- **[K]:** both readings of the foveation constant contradicted Figure 2. They are replaced by two that fit it: the coarsest level is reached at 400 or at 530 pixels.
- **[levels], new:** the Methods say four pyramid levels, but Figure 2 draws five. Four is followed and five is a variant.
- **[refresh]:** both readings now cite the passages that support them.
- **[implementation]:** the paper does not cite the author's toolkit, so using it is now marked as an assumption.
- **Model:** added the across-scale competition and the 0.1 ms integration step.
- **Sign tests:** added a direction rule, so a significant result the wrong way no longer counts as support. The paper prints only p, so this rule is mine.
- **Data and dataset notes:** noted the paper's inconsistent observer counts, and corrected an unsupported "later software revision".

**Changes by claim**
- `table1-three-humans-predict-one`: added the reading where three selected traces predict a fourth trace of the same clip.
- `table1-random-at-chance`: the statement now says "on average over frames".
- `shifting-improves-salience`: most samples must now be lower, as `foveation-improves-salience` already required.
- `table2-variant-barely-affects-random`: the statement gives the printed p-values, not a "not significant" verdict the text never states.
- `intensity-least-affected`: "second" is now "a far second".

Every main finding has a claim, and none comes from outside the paper.

**Still open**
- The paper does not list its 15 clips, 45 traces or clip categories.
- K, the filters and the competition strength are not given, and the cited model papers were not supplied. Absolute scores therefore rest on assumptions.
- The sampling border is three map pixels in the text but about four in Figure 4a to 4c. The text is followed.
- The room photograph for the shifted variant (S.F) appears only in Figure 3, so claims that need it may be blocked.
- For random salience, Table 2 prints p ≥ .02 while the text also says p < .02. F = 3.82 gives 0.022, which fits the table.
- The Figure 5 tail measure is the reader's own, and `saccade-transients-seldom-in-saliency-map` has no method in the paper.

**Ready for an attempt:** yes.

## End of run

22 turns, 2 minutes, $1.17 at API prices, result: success.
