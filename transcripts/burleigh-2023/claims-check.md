# burleigh-2023 · claims-check · run 53155914263

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims docs; wc paper/*.txt; python tools/claims_check.py claims/burleigh-2023.yaml paper/*.txt; cat claims/burleigh-2023.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d54ffe30-43c1-466d-801f-380a8c5a37b5/tool-results/bbxrlxokt.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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
ls -la paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/burleigh-2023.yaml $f; done; wc claims/burleigh-2023.yaml; grep -n -i 'reader\|^#' docs/protocol.md | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/burleigh-2023.yaml"
}
```

```
1	# Claims for burleigh-2023, "Fear in the mind's eye: the neural correlates of differential fear
2	# acquisition to imagined conditioned stimuli", Social Cognitive and Affective Neuroscience,
3	# doi:10.1093/scan/nsac063, on OpenNeuro ds004393.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The article as served by PubMed Central (PMC10036874, JATS flattened to text), in full,
8	# with Tables 1 to 3 and the figure legends, and its supplement (scan-22-022-File013.docx), in full,
9	# including the tables and the map it holds as images. No PDF was supplied and the main figures were
10	# not seen, so nothing below is read from Figures 1 to 8. The text mentions two supplementary files;
11	# one was supplied, and it holds every supplementary section the text cites. Every quote is from the
12	# article. The p-values of the order, vividness, full-sample and "other pairs" claims are from the
13	# supplement, mostly from tables that are images, so the checker cannot find them in the text; they
14	# were read from the images.
15	#
16	# Code read. None. The paper links no analysis code. The dataset, its page and its files were not opened.
17	#
18	# Data the paper used, as it reports them. 31 healthy adults (17 females, 18 to 33 years). All 31 are
19	# in the imaging analyses. 27 are in the self-report and SCR analyses: two non-responders (no
20	# detectable response after a shock) and two with excessive noise in the SCR are left out. Each person
[... 784 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-scan-nsac063.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,198p docs/protocol.md; grep -l '^checks:' claims/*.yaml | head -3; f=$(grep -l '^checks:' claims/*.yaml | head -1); grep -A25 '^checks:' $f
```

```
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/supp && cd $TMPDIR/supp && unzip -o -q paper/*.docx; ls -la word/media; echo $TMPDIR; python3 -I - <<'E'
import re
x=open('word/document.xml',encoding='utf8').read()
x=re.sub(r'<w:tab/>','\t',x); x=re.sub(r'<a:blip[^>]*r:embed="(\w+)"',r'>[[IMG \1]]<',x)
x=re.sub(r'</w:p>','\n',x); print(re.sub(r'\n\s*\n+','\n',re.sub(r'<[^>]*>','',x)))
E
grep -o 'Id="[^"]*"[^>]*media[^"]*' word/_rels/document.xml.rels
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/supp; python3 -c "
from PIL import Image
for i in range(1,15):
  im=Image.open(f'word/media/image{i}.png');print(i,im.size)"; git -C  status --short | head
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image14.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
import math
# JZS paired BF10 via numerical integration over g, r=.707; two-sided t p by integration
def bf(t,n,r=math.sqrt(2)/2):
    v=n-1; h0=(1+t*t/v)**(-(v+1)/2)
    s=0;N=200000;a,b=-12,25;dx=(b-a)/N
    for i in range(N):
        g=math.exp(a+(i+.5)*dx)
        s+=(1+n*g)**-.5*(1+t*t/((1+n*g)*v))**(-(v+1)/2)*r/math.sqrt(2*math.pi)*g**-1.5*math.exp(-r*r/(2*g))*g*dx
    return s/h0
for t,e in [(6.11,9968.59),(4.79,429.75),(3.54,23.59),(3.51,22.02),(3.26,12.56),(3.07,8.54)]: print(t,bf(t,27),e)
for t,e in [(1.17,2.65),(1.23,2.49)]: print(t,1/bf(t,27),e)
def p(t,v):
    c=math.gamma((v+1)/2)/math.gamma(v/2)/math.sqrt(v*math.pi);N=100000;d=t/N
    return 1-2*sum(c*(1+((i+.5)*d)**2/v)**(-(v+1)/2)*d for i in range(N))
for t,v,e in [(3.54,26,.002),(3.51,26,.002),(2.03,26,.052),(2.37,26,.025),(2.11,26,.045),(2.48,26,.02),(3.16,26,.004),(2.30,26,.03),(1.44,26,.16),(.93,26,.36),(.44,26,.66),(.34,26,.74),(2,26,.056),(1.86,26,.075),(3.26,26,.003),(3.07,26,.005),(1.17,26,.252),(1.23,26,.23),(2.38,26,.025),(3.3,26,.003),(2.56,26,.017),(.42,26,.68),(1,26,.32),(1.84,26,.08),(.66,26,.51),(.26,26,.8),(1.36,26,.18),(.71,26,.49),(2.47,30,.019)]: print(t,round(p(t,v),4),e)
E
grep -n 'Supplementary 2.5.6)' claims/burleigh-2023.yaml; grep -rn -i "300\b.*amygdala\|standard space" docs/protocol.md | head
```

```
6.11 10059.007224592659 9968.59
4.79 429.8372966001276 429.75
3.54 23.424021148028718 23.59
3.51 21.911660960957597 22.02
3.26 12.674963363539977 12.56
3.07 8.461128363373293 8.54
1.17 2.651114849732525 2.65
1.23 2.4891507075439643 2.49
3.54 0.0015 0.002
3.51 0.0017 0.002
2.03 0.0527 0.052
2.37 0.0255 0.025
2.11 0.0446 0.045
2.48 0.0199 0.02
3.16 0.004 0.004
2.3 0.0297 0.03
1.44 0.1618 0.16
0.93 0.3609 0.36
0.44 0.6636 0.66
0.34 0.7366 0.74
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/burleigh-2023.yaml'; s=open(p,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""(5) Supplementary 2.5.6 labels
# as BF01 two values that are BF10.""","""(5) Supplementary 2.5.6 labels
# as BF01 the values for viewing in the imagery phase (0.38 at prior scale 0.707), which are BF10; the
# main text's BF01 of 2.65 is their inverse.""")
r("""#       outcome is marked as resting on an assumption. Means may match under either reading.
""","""#       outcome is marked as resting on an assumption. Means may match under either reading.
#       Where a claim says "(R1 a)", the 27 decide alone and (b) is shown. If the four cannot be
#       identified, (b) is used in their place and the outcome is marked as resting on an assumption.
""")
r("""(c) estimates resampled to standard
#       space, with no scaling.""","""(c) "normalized" in the sense
#       of registered to standard space, with no scaling of the values.""")
r("""#   The univariate options F1 to F3 apply here""","""#   M5. The space the voxels are taken from. Not stated. Standard space on the 2 mm grid is used for both
#       ROIs, as the masks are in that space and a bilateral amygdala mask on the 3.5 mm acquired grid
#       would hold too few voxels to choose 300 from. For the right aIn, the map moved to each person's
#       functional space is shown as a variant.
#   The univariate options F1 to F3 apply here""")
r("""  - {about: "conditioned CS-, visual against imagery phase", test: paired t-test, statistic: "t(26) = 0.34", p: 0.74, n: 27 participants}
  criterion: A claim of absence, judged on the paper's paired t-tests (Method R) at 0.05 in the 27 people
    (R1 a), for the four pairs whose values Supplementary 2.2.5 prints. Reproduced when none has p < 0.05,
    partially reproduced when one or two do, not reproduced otherwise. The mean differences are
    reported either way.
""","""  - {about: "conditioned CS-, visual against imagery phase", test: paired t-test, statistic: "t(26) = 0.34", p: 0.74, n: 27 participants}
  criterion: A claim of absence, judged on the paper's paired t-tests (Method R) at 0.05 in the 27 people
    (R1 a), for the four pairs whose values Supplementary 2.2.5 prints and for the imagined CS- between
    phases, which "All other comparisons" covers but for which no value is printed (means 1.81 and 1.85 in
    Table S2). Reproduced when none of the five has p < 0.05, partially reproduced when one or two do, not
    reproduced otherwise. The mean differences are reported either way.
""")
r("""Partially reproduced when both exceed 100, the usual bound for decisive
    evidence, and one is outside tolerance.""","""Partially reproduced when both exceed 100, the usual bound for decisive
    evidence, and no reading puts both within tolerance.""")
r("""(at least strong evidence on the usual scale) and one is outside
    tolerance.""","""(at least strong evidence on the usual scale) and no
    reading puts both within tolerance.""")
r("""Reproduced when a significant right-hemisphere cluster matches
    the printed peak or has voxels in all three regions (Harvard-Oxford insular cortex, frontal operculum cortex and
    inferior frontal gyrus). Partially reproduced when a significant cluster reaches only the right insula.""","""Reproduced when a significant right-hemisphere cluster has
    voxels in all three regions (Harvard-Oxford insular cortex, frontal operculum cortex and inferior frontal gyrus), as
    the finding is a cluster that includes them. Partially reproduced when a significant cluster matches the printed peak
    or has voxels in the right insula, but none has voxels in all three.""")
r("""  statement: Imagery before conditioning activates, in both phases, a frontoparietal network""","""  statement: Imagery in the habituation/practice runs activates, in both phases, a frontoparietal network""")
r("""Partially reproduced when the occipital pole or the
    lateral occipital cortex is found but a frontoparietal region is missing on a side.""","""Partially reproduced when the occipital pole or the
    lateral occipital cortex is found but the other, or a frontoparietal region on a side, is missing.""")
s=s.rstrip('\n')+"""
checks:
- date: 2027-01-01
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the supplement, including its tables held as images. The 22 p-values the
    checker does not find are in the supplement as recorded (Tables S3 to S10 and sections 2.2.5 and 2.5.5).
    The printed p-values and Bayes factors were recomputed from the printed t values and agree to rounding,
    two-sided, with the default prior scale of 0.707.
  - Opening comment, slip 5 said two values are mislabeled as BF01; only the comparison of viewing in the imagery
    phase is (at its three prior scales). The one for imagining in the visual phase is labeled BF10 correctly.
  - Opening comment, R1, claims marked "(R1 a)" had no rule for the case where the four people left out cannot be
    identified; added, as the paper also presents the self-report data of all 31.
  - Opening comment, M5 added. The Methods do not say in which space the classifier's voxels are taken, and the file did
    not name this as open. M2 (c) reworded, as it mixed the space with the scaling.
  - fear-other-pairs-not-different, the imagined CS- between phases is one of the "other comparisons" and was left
    out of the criterion; added, with a note that the paper prints no value for it.
  - fear-bayes-acquisition and fear-bayes-generalization, both values outside tolerance but above the bound had no
    clear outcome; now partially reproduced.
  - wholebrain-imagery-acquisition, a match to the peak alone counted as reproduced, though the finding is a cluster that
    includes three regions; now partial. A cluster in the insula and one other region had no outcome; now partial.
  - habituation-imagery-conjunction, the statement said "before conditioning", but the habituation runs of the second phase
    follow the conditioning of the first; now "in the habituation/practice runs". Finding only one of the two visual
    regions had no outcome when the frontoparietal regions are all found; now partial.
  - Not settled, the right aIn map of Greening et al. (2022) is not printed or linked in the paper. Without it the
    claims marked with_inputs cannot be judged as the paper tested them.
  - Not settled, the Harvard-Oxford atlas has no label for the anterior insula, so the whole-brain criteria use the whole
    insular cortex. The peak coordinates are shown so that a posterior cluster can be seen.
  - Not settled, the text and Table S2 disagree on the direction of the effort difference between the CS- of the two
    phases (effort-pairs-not-different). It stays reported and not judged.
  - Not settled, the M5 note on the size of the amygdala mask rests on the usual size of the amygdala, not on a number
    in the paper.
  - Not claimed, the Discussion mentions a lack of univariate effects in the amygdala. The Results report no such test, so
    no claim was added.
"""
open(p,'w',encoding='utf8').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/burleigh-2023.yaml paper/10.1093-scan-nsac063.txt | grep -v 'VALUE NOT FOUND'; grep -n -i '\brather\b\|—' claims/burleigh-2023.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/burleigh-2023.yaml'));print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes']])"; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/(Tables S3 to S10 and sections 2.2.5 and 2.5.5)/(Tables S4, S5, S9 and S10, the vividness table of 2.3, and sections 2.2.5 and 2.5.5)/' claims/burleigh-2023.yaml; tail -42 claims/burleigh-2023.yaml | head -12; python tools/claims_check.py claims/burleigh-2023.yaml paper/10.1093-scan-nsac063.txt | tail -1
```

Result: not kept, because it reads the paper's text.

**Agent**

**The claims file for `burleigh-2023` is ready for an attempt** (`ready: true`), after corrections to the criteria and opening comment. No claim id, quote, statistic or expected value changed.

**Checker:** `claims/burleigh-2023.yaml: 55 claims, 53 quotes, 80 statistical values, 22 problems`

All 22 problems are p-values that are not in the article text. I found each one in the supplement, as recorded, in tables held as images or in sections 2.2.5 and 2.5.5. The printed Bayes factors, and the t-test p-values I recomputed, follow from the printed t values, allowing for rounding.

**Changes**
- **Opening comment, slip 5:** only one SCR comparison is mislabeled as BF01 in the supplement, not two.
- **Opening comment, R1:** I added a rule for claims marked "(R1 a)" when the four excluded people cannot be identified.
- **Opening comment, M5 (new) and M2 (c):** the paper does not say which space the classifier's voxels come from. This is now named as open, with a main choice and a variant. M2 (c) is reworded to match.
- **`fear-other-pairs-not-different`:** the criterion left out the imagined CS- between phases. It is added, noting that the paper prints no value for it.
- **`fear-bayes-acquisition`, `fear-bayes-generalization`:** it was unclear what to conclude when both values are outside tolerance but above the evidence bound. This is now partially reproduced.
- **`wholebrain-imagery-acquisition`:** matching the peak alone no longer counts as reproduced, because the finding is a cluster spanning three regions. Partial matches now have an outcome.
- **`habituation-imagery-conjunction`:** "before conditioning" is now "in the habituation/practice runs", since the second phase's habituation follows the first phase's conditioning. Finding only one visual region now counts as partial.

**Still open**
- The right anterior insula map from Greening et al. (2022) is not printed or linked in the paper. Without it, the claims marked `with_inputs` cannot be judged as the paper tested them.
- The Harvard-Oxford atlas has no anterior insula label, so the whole-brain criteria use the whole insular cortex.
- The text and Table S2 disagree on the direction of one effort difference. It is reported, not judged.
- The main choice in M5 rests on the usual size of the amygdala, not on a number in the paper.
- The Discussion mentions no univariate amygdala effect, but the Results report no such test, so I added no claim.

The paper's main findings each have a claim, and no claim comes from another source. I did not see the main figures, as no PDF was supplied. I did not open the dataset, and nothing was committed.

## End of run

24 turns, 2 minutes, $1.19 at API prices, result: success.
