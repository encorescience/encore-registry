# peng-2018 · claims-check · run 52773742479

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*; python tools/claims_check.py claims/peng-2018.yaml paper/*.txt; cat claims/peng-2018.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/48d2cb0a-9f0b-4d58-a50b-976922729199/tool-results/b4kevplyt.txt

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
ls -la paper; wc paper/*; python tools/claims_check.py claims/peng-2018.yaml paper/*.txt; wc claims/peng-2018.yaml; grep -n "^## \|^### \|step 5\|^[0-9]*\. " docs/protocol.md | head -80
```

**Agent calls Read**

```json
{
 "file_path": "claims/peng-2018.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Peng et al. (2018), "Morphine Attenuates fNIRS Signal Associated With Painful Stimuli
2	# in the Medial Frontopolar Cortex (medial BA 10)", Frontiers in Human Neuroscience 12:394,
3	# doi:10.3389/fnhum.2018.00394, tested on OPENNEURO:ds005777.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record as served by PubMed Central (PMC6186992, open access JATS,
8	# flattened), main text with Methods and legends, and the supplement (Data_Sheet_1.docx,
9	# Supplementary Figures 1 to 21 and Supplementary Table 1). The stored text holds no main figures
10	# and no PDF was stored, so Figures 1 to 9 were read from the publisher's open PDF of the same
11	# article (frontiersin.org). The dataset's data and file list were not looked at. No analysis had
12	# been run when these criteria were written.
13	#
14	# Code. The paper links no analysis code. It names toolboxes only: HOMER2 (Huppert et al., 2009) for
15	# pre-processing and the HRF, nirs10 (Peng et al., 2014; built on SPM8 and NIRS-SPM) for the GLM, and
16	# G*Power 3.1 for power. No repository or commit was read. The Methods refer to Peng et al. (2018b)
17	# for details of the HRF and short separation regression; that paper was not supplied or read.
18	#
19	# Data the paper used. 14 healthy right-handed men (22 to 37 years) in a double blind, randomized
20	# crossover of oral morphine (15 mg) and placebo, two visits 3 weeks to 2 months apart. 11 subjects
[... 564 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnhum.2018.00394.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s && cd $TMPDIR/s && unzip -oq paper/*.docx && ls -la word/media | head -80; python3 -I - <<'E'
import re
d=open('word/document.xml',encoding='utf8').read()
rel=dict(re.findall(r'Id="(\w+)"[^>]*?Target="(media[^"]+)"',open('word/_rels/document.xml.rels').read())) 
rel.update({b:a for a,b in re.findall(r'Target="(media[^"]+)"[^>]*?Id="(\w+)"',open('word/_rels/document.xml.rels').read())})
d=re.sub(r'<a:blip[^>]*r:embed="(\w+)"[^>]*>',lambda m:'<w:t>[[%s]]</w:t>'%rel.get(m[1],m[1]),d)
for p in re.findall(r'<w:p[ >].*?</w:p>',d,re.S):
    t=''.join(re.findall(r'<w:t(?: [^>]*)?>([^<]*)',p))
    if t.strip():print(t)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=$PWD/paper/10.3389-fnhum.2018.00394.txt; python3 - "$P" <<'E'
import sys
L=[l.strip() for l in open(sys.argv[1]).read().split('\n')]
i=L.index('Subtotal'); j=L.index('1')
v=[int(x) for x in L[j:i] if x]; R=[v[k:k+17] for k in range(0,len(v),17)]
for r in R:print(r)
print([sum(c) for c in zip(*R)][1:])
try:
    from scipy import stats
    import math
    for t in (1,2):
        for p,name in((.006,'within'),(.03,'between')):
            for pt in (1,2):
                tv=stats.t.isf(p/pt,10); c=stats.t.isf(.05/t,10)
                print('alpha tail',t,name,'p tail',pt,round(1-stats.nct.cdf(c,10,tv),3))
except Exception as e: print(e)
E
cd $TMPDIR/s/word/media; python3 -c "
from PIL import Image
for i,e in [(1,'tiff'),(2,'tiff'),(3,'tiff'),(4,'tiff'),(5,'png'),(8,'png'),(9,'png'),(10,'png'),(11,'png'),(15,'png'),(22,'jpeg')]:
    im=Image.open(f'image{i}.{e}').convert('RGB'); print(i,im.size); im.thumbnail((1600,1600)); im.save(f'v{i}.png')
" || which convert ffmpeg; pwd; grep -n "checks:" -A25 claims/a*.yaml | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; pip install -q --target $TMPDIR/py pillow scipy pymupdf 2>&1 | tail -3; ls py | head; mkdir -p fig; curl -sSL -m 60 -o fig/p.pdf "https://www.frontiersin.org/articles/10.3389/fnhum.2018.00394/pdf"; file fig/p.pdf; ls -la fig
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/image5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/image10.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/image11.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/image15.png"
}
```

Result: the fetched text is not kept.

Result: no output.

## Prompt

[Image: original 2125x941, displayed at 2000x886. Multiply coordinates by 1.06 to map to original image.]

Result: no output.

**Message**

[Image: original 2125x1275, displayed at 2000x1200. Multiply coordinates by 1.06 to map to original image.]

Result: no output.

**Message**

[Image: original 2125x1275, displayed at 2000x1200. Multiply coordinates by 1.06 to map to original image.]

Result: no output.

**Message**

[Image: original 2125x1379, displayed at 2000x1298. Multiply coordinates by 1.06 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR; cat > r.py <<'E'
import sys,os
T=os.environ['TMPDIR'];sys.path.insert(0,T+'/py')
import fitz
from PIL import Image
from scipy import stats
for t in (1,2):
  for p,n in((.006,'within'),(.03,'between')):
    for pt in (1,2):
      tv=stats.t.isf(p/pt,10);c=stats.t.isf(.05/t,10)
      print('power test tails',t,n,'printed p tails',pt,round(float(1-stats.nct.cdf(c,10,tv)),3))
for i in (1,2,3,4):
  im=Image.open(f'{T}/s/word/media/image{i}.tiff').convert('RGB');im.thumbnail((1500,1500));im.save(f'{T}/fig/s{i}.png')
d=fitz.open(T+'/fig/p.pdf')
for i,p in enumerate(d):
  t=p.get_text()
  h=[l for l in t.split('\n') if l.startswith(('FIGURE','TABLE'))]
  if h: print(i+1,h); p.get_pixmap(dpi=130).save(f'{T}/fig/p{i+1}.png')
E
python3 -I r.py; ls fig
```

```
/tmp/claude-1001/py/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
power test tails 1 within printed p tails 1 0.885
power test tails 1 within printed p tails 2 0.943
power test tails 1 between printed p tails 1 0.629
power test tails 1 between printed p tails 2 0.76
power test tails 2 within printed p tails 1 0.788
power test tails 2 within printed p tails 2 0.878
power test tails 2 between printed p tails 1 0.482
power test tails 2 between printed p tails 2 0.626
4 ['FIGURE 1 | Experimental design. At each visit, four functional near infrared spectroscopy (fNIRS) sessions were performed, each of which contained a randomized', 'FIGURE 2 | Optode arrangement over frontal lobe (medial brodmann area 10 (BA 10), left lateral prefrontal cortex (PFC)) and right somatosensory cortex. Optode']
6 ['TABLE 1 | Number of electrical stimulation trials included in the analysis.']
7 ['FIGURE 3 | Estimated hemodynamic response functions (HRFs) in the pre-treatment scans across 11 subjects. Oxygenated hemoglobin (HbO) concentration']
8 ['FIGURE 4 | Morphine and Placebo effects on noxious stimuli in medial BA 10. Top panel: the normalized HRFs to noxious stimuli (VAS7) over the medial BA']
9 ['FIGURE 5 | HbO contrast maps in the medial BA 10 associated with noxious stimuli (VAS7) generated from the general linear model (GLM) analysis. (A) Group-level']
10 ['FIGURE 6 | Morphine and placebo responses to innocuous stimuli in medial BA 10. Top panel: the HRFs to innocuous stimuli (VAS3) over the S1 during visits in']
11 ['FIGURE 7 | Estimated HRFs in the pre-treatment scans in the contralateral']
12 ['FIGURE 8 | Morphine and placebo effects on the fNIRS-measured S1 responses to noxious stimuli. Top panel: the HRFs to noxious stimuli (VAS7) over the right S1']
13 ['FIGURE 9 | HbO contrast maps in the right S1 associated with noxious stimuli (VAS7) generated from the GLM analysis. (A) Group-lev
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p4.png"
}
```

Result: no output.

**Agent**

The claims hold up well against the paper. The figures do show a few errors and gaps, for example the axis of Figure 7 and an unlisted Supplementary Figure 11. I'm applying those corrections now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
f='claims/peng-2018.yaml'; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#      t-test, as named for the within-visit comparison; (b) a two-tailed paired t-test.
""","""#      t-test, as named for the within-visit comparison; (b) a two-tailed paired t-test. (a) is the
#      better supported. The Figure 4 legend marks "significant attenuation", which has a direction,
#      and by the reader's arithmetic a one-tailed p of 0.03 with 11 subjects gives a one-tailed power
#      of about 63%, near the 62% printed, where the 89% printed for the within-visit test also fits one
#      tail only. A two-tailed p with a two-tailed power gives 63% too, so this is support, not proof.
""")
r("""# reliable than HbR and the inconsistent GLM maps for innocuous stimuli (neither is shown), and
""","""# reliable than HbR and the inconsistent GLM maps for innocuous stimuli (neither is shown), the match
# of the attenuation to the plasma concentration of morphine (Abstract, Discussion; a comparison with
# published pharmacokinetics, no concentration was measured, and the time course itself is claim
# fig4a-inverted-u), and
""")
r("""    reproduced when the noxious response is more negative in most channels but one of the highlighted
    channels fails. "Generally\"""","""    reproduced when the noxious response is more negative in most channels but one or more of the
    highlighted channels fail, or no channel has a negative innocuous response; not reproduced otherwise.
    "Generally\"""")
r("""    normalized, magnitude as the mean from 7 to 10 s. The""","""    normalized, magnitude as the mean from 7 to 10 s. The paper gives no window for the lateral PFC, so
    its BA 10 window (Figure 4 legend) is used, as an assumption. The""")
r("""    also apply. Under O2 (b) with O3 (b) the pre-scan value is -1 in every channel by construction, which
    the notebook says.""","""    also apply. Under O3 (b) the pre-scan nadir of each single channel is -1 by construction wherever it is
    below zero; the nadir of the four-channel average is not, as the channels reach theirs at different
    times. The notebook says so when it shows O2 (b).""")
r("""  statement: At 60 min, the subjects' negative t-scores in medial BA 10 were weaker after""","""  statement: At 60 min, the subjects' negative t-scores in medial BA 10 were significantly weaker after""")
r("""  statement: Neither morphine nor placebo changed the medial BA 10 response to innocuous stimuli; no pair of
    scans differed significantly.""","""  statement: No clear modulation of the medial BA 10 response to innocuous stimuli by morphine or placebo was
    seen; no pair of scans differed significantly.""")
r("""Each HRF is normalized to the pre-scan HRF to
    innocuous stimuli, the reading that fits the Methods, as the paper does not say so.""","""The axes of Figure 6
    say the HRFs are normalized, not to what; the pre-scan HRF to innocuous stimuli is used, the reading
    that fits the Methods.""")
r("""    cluster in right S1 in the pre-scans; (b)""","""    cluster in right S1 in the pre-scans, which the paper does not say must hold in both visits, so (a1)
    in both and (a2) in at least one; (b)""")
r("""    order; partially reproduced when one of them is in the top two. O1 also applies.
""","""    order; partially reproduced when one of them is in the top two; not reproduced otherwise. The axis of
    Figure 7 is labelled normalized, while that of Figure 3 is in micromolar, and the text does not say
    how two combined pre-scans were normalized. Readings (i) each visit's pre-scan HRF divided by its own
    peak or nadir magnitude (Methods; O3), then averaged over the two visits; (ii) HRFs not normalized, as
    in Figure 3. O1 also applies. If the paper's subject numbers cannot be matched, the subjects come from
    s1-responders.
  depends_on:
  - s1-responders
""")
r("""value after morphine. Reproduced when both comparisons""","""value after morphine; the test is named for 30 min and taken to be the same for 60 min. Reproduced when both comparisons""")
r("""    post-scans are shown as variants. Reproduced when the test is not significant; not reproduced when it
    is. The mean""","""    post-scans are shown as variants. Reproduced when the test is not significant and the mean decrease is
    larger after morphine; partially reproduced when the test is not significant but the mean decrease is
    not larger after morphine; not reproduced when the test is significant. The mean""")
r("""    reproduced when only one group shows it. The size of the attenuation in each group is reported. A test between the groups is shown as a variant. Which
""","""    reproduced otherwise. The size of the attenuation in each group is reported. A test between
    the groups is shown as a variant, and so are the placebo visits, which the Discussion sentence includes
    and the Supplementary Figure 15 legend, on the morphine effect alone, does not. Which
""")
s=s.rstrip('\n')+"""
- id: figs11-hbt-s1
  statement: In right S1, HbT rose in response to noxious stimuli with a cluster at 90 min only in morphine
    visits, and with a cluster in all four scans in placebo visits.
  source: Supplementary Figure 11; cited in Results, Response to Electrical Stimuli Over the Primary
    Somatosensory Cortex, paragraph 1
  inferred: No sentence says which scans have clusters. It is read from the circles in Supplementary Figure
    11, whose legend says identified HbT activation clusters are circled.
  criterion: Group HbT t-maps (HbT is HbO + HbR, Methods) for noxious stimuli of the five S1 subjects, right
    view, GLM and group method of the Methods, peak-FDR corrected at p < 0.05, or |t| > 3 where peak-FDR finds
    no threshold (Supplementary Figure 11 legend). For each of the eight scans, whether right S1 (O5) has a
    significant positive cluster. Reproduced when the five circled scans have one and the other three
    (morphine pre-scan, 30 and 60 min) do not; partially reproduced when six or seven of the eight scans
    agree with the figure, the rule of figs4-hbr-ba10; not reproduced otherwise. O1 and O8 also apply.
  depends_on:
  - s1-responders
checks:
- date: 2026-12-30
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, the supplement with its figures, and Figures 1 to 9 in the publisher's open
    PDF. Table 1 and Supplementary Table 1 were summed again and agree with the file.
  - Header, O6. Added what in the paper favours a one-tailed between-visit test (the Figure 4 legend and
    the printed powers), since the author must adopt the best supported reading if the two differ.
  - Header, findings not made into claims. Added the match to the plasma concentration of morphine, which the
    Abstract stresses and the file did not mention, with the reason.
  - fig3a-innocuous-weaker, criterion. Several results had no outcome (two or more highlighted channels
    failing, no negative innocuous response, all else); each now has one.
  - fig3b-lateral-pfc-no-response, criterion. The 7 to 10 s window is the paper's for BA 10 only; its use here
    is now marked as an assumption.
  - fig4c-morphine-60min-attenuation, criterion. It said the pre-scan value is -1 by construction under O2 (b)
    with O3 (b). That holds for a single channel, not for the nadir of the four-channel average that is
    tested; corrected.
  - fig5c-min-t-morphine-vs-placebo, statement. Added "significantly", as the paper says "statistically
    lower".
  - fig6-innocuous-no-modulation, statement. It said neither drug changed the response; the paper says only
    that no clear modulation pattern was observed. Reworded.
  - fig6-innocuous-no-modulation, criterion. It said the paper does not state the normalization; the axes of
    Figure 6 do. Only what the HRFs are normalized to is open.
  - s1-responders, criterion. Reading (a) did not say whether the cluster must be in one or both pre-scans;
    both are now named.
  - fig7-s1-channels, criterion. The axis of Figure 7 is labelled normalized, which the file missed; two
    readings added. An outcome for all other results and the dependence on s1-responders were added.
  - fig8c-s1-morphine-attenuation, criterion. The paper names the test for 30 min only; now said.
  - figs1-vas-not-significant, criterion. The statement says the fall was larger after morphine, but the
    criterion did not judge it; a partial outcome was added.
  - figs15-rating-no-effect, criterion. The Discussion sentence covers morphine and placebo; the placebo visits
    are now shown as a variant. Neither group showing the effect had no outcome; now not reproduced.
  - figs11-hbt-s1. Added. Supplementary Figure 11 was neither a claim nor in the list of figures left out,
    while the like Supplementary Figures 4, 5 and 10 have claims.
  - Not settled, fig3a-noxious-ba10-decrease. The p < 0.05 also selects the channels used later. It is kept under
    statistics because the significance of the four named channels is itself the finding.
  - Not settled, s1-responders. The paper does not define a "clear" increase, and reading (b), any positive
    mean, is a low bar.
  - Not settled, O1, O5 and O7. The artifact thresholds, the extent of the BA 10 and S1 areas and the
    three discarded subjects are not given in the paper or its supplement; the readings stand.
  - Not settled, figs15-rating-no-effect. The panel titles (Morphine, Placebo) contradict the legend (rated,
    unrated); the legend is followed.
"""
open(f,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/peng-2018.yaml paper/*.txt; grep -nP "\x{2014}|\brather\b" claims/peng-2018.yaml; git status --short; awk 'length>125{print FILENAME":"FNR}' claims/peng-2018.yaml; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/peng-2018.yaml: 31 claims, 27 quotes, 9 statistical values, 0 problems` (30 claims and 0 problems before my edits).

**The file is ready for an attempt** (`ready: true`). I checked it against the full text, the supplement and Figures 1 to 9. The stored text has no main figures, so I read those in the publisher's open PDF. Quotes, statistics, expected values and both trial tables agree with the paper. I didn't look at the dataset, and nothing is committed.

**Changes to statements**
- **fig6-innocuous-no-modulation:** it said neither drug changed the response. The paper says only that no clear modulation was seen. The criterion now also notes that the Figure 6 axes say "normalized".
- **fig5c-min-t-morphine-vs-placebo:** added "significantly", as in the paper.

**Changes to criteria**
- **fig4c-morphine-60min-attenuation:** corrected a false claim that the pre-scan value is -1 by construction. That holds for single channels, not for the four-channel average that is tested.
- **fig7-s1-channels:** the Figure 7 axis is labelled normalized, which the file had missed. I added two readings, the missing outcome and the dependence on `s1-responders`.
- **fig3a-innocuous-weaker, figs15-rating-no-effect, figs1-vas-not-significant:** filled in results that had no outcome or were not judged. figs15 also shows the placebo visits as a variant.
- **fig3b-lateral-pfc-no-response:** the 7 to 10 s window is now marked as an assumption.
- **s1-responders:** the cluster may be required in one or both pre-scans; both readings are named.
- **fig8c-s1-morphine-attenuation:** now says the paper names the test for 30 min only.

**Additions**
- **figs11-hbt-s1 (new claim):** Supplementary Figure 11 was neither claimed nor listed as left out.
- **Header:** added the evidence favouring a one-tailed between-visit test, and the reason the match to plasma concentration is not a claim.

**Still open**
- **Not given in the paper:** the artifact thresholds, the extent of the BA 10 and S1 areas, and which three subjects were discarded. The file names readings for each.
- **s1-responders:** a "clear" S1 increase is undefined, and reading (b), any positive mean, is a low bar.
- **fig3a-noxious-ba10-decrease:** its p < 0.05 is both the finding and the channel selection rule. I kept it under `statistics`.
- **Supplementary Figure 15:** the panel titles contradict the legend. The file follows the legend.

## End of run

31 turns, 3 minutes, $1.31 at API prices, result: success.
