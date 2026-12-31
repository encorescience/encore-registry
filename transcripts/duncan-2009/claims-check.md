# duncan-2009 · claims-check · run 52797698513

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims docs; wc paper/*.txt claims/duncan-2009.yaml; grep -n -i -A60 "reader" docs/protocol.md | head -200
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/duncan-2009.yaml"
}
```

```
1	# Claims for Duncan et al. (2009), "Consistency and variability in
2	# functional localisers", NeuroImage, doi:10.1016/j.neuroimage.2009.03.014.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC2686646, JATS flattened), with the
8	# Methods, Tables 1 to 3 and all figure legends. The text cites no supplement. No PDF was
9	# supplied and the figure images could not be fetched, so what only the images show was not
10	# read: the bar heights of Figure 2D and which pairs carry its asterisk, and in Figure 3 the
11	# mean ratios at Z > 2.3 and Z > 3.09 and the white numbers of included subjects. No claim
12	# gives a value for these. The dataset was not looked at beyond its title on OpenNeuro, "Word
13	# and object processing".
14	#
15	# Code: the paper links no analysis code. It names FSL 4.0 and Freesurfer, third-party tools.
16	# None was read, so nothing below is settled by code.
17	#
18	# Data the paper used
19	# - 45 healthy, right-handed, monolingual English speakers (23 M, 22 F; 19 to 38 years, mean 25).
20	#   The paper reports no exclusions from the imaging analyses. If the dataset holds another
[... 691 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/duncan-2009.yaml paper/*.txt; sed -n 145,184p docs/protocol.md; grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2009.03.014.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/b.py <<'E'
from scipy.stats import norm
from scipy.optimize import linprog
import numpy as np
# largest possible mean d' given the mean hit and false alarm rates of Table 1
def bound(kind,nt=12,nf=84,H=.866,F=.006):
    def tab(n,s):
        k=np.arange(n+1); r=k/n
        q=np.clip(r,1/(2*n),1-1/(2*n)) if kind=='a' else (k+.5)/(n+1)
        return r,s*norm.ppf(q)
    t=0
    for n,m,s in((nt,H,1),(nf,F,-1)):
        r,z=tab(n,s)
        o=linprog(-z,A_eq=[np.ones(n+1),r],b_eq=[1,m]); t-=o.fun
    return t
for name,H,F,p in(('words',.866,.006,4.095),('cons',.842,.006,3.895),('objects',.854,.002,4.10),('scr',.602,.03,2.535)):
    print(name,p,[round(bound(k,a,b,H,F),2) for k in 'ab' for a,b in((12,84),(8,56),(24,168))])
E
python3 $TMPDIR/b.py
grep -n -i "statist\|checks\|expected\|inferred" tools/claims_check.py | head -60
mkdir -p $TMPDIR/fig; curl -sL -m 40 -o $TMPDIR/fig/p.html -w '%{http_code} %{size_download}\n' https://pmc.ncbi.nlm.nih.gov/articles/PMC2686646/; grep -o 'https://cdn[^"]*jpg' $TMPDIR/fig/p.html | sort -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/b.py <<'E'
from statistics import NormalDist
ppf=NormalDist().inv_cdf
def mx(n,m,s,kind):
    pts=[]
    for k in range(n+1):
        r=k/n; q=min(max(r,1/(2*n)),1-1/(2*n)) if kind=='a' else (k+.5)/(n+1)
        pts.append((r,s*ppf(q)))
    b=-9
    for r1,z1 in pts:
        for r2,z2 in pts:
            if r1<=m<r2: b=max(b,z1+(z2-z1)*(m-r1)/(r2-r1))
    return b
for name,H,F,p in(('words',.866,.006,4.095),('cons',.842,.006,3.895),('objects',.854,.002,4.10),('scr',.602,.03,2.535)):
    print(name,p,[(k,a,round(mx(a,H,1,k)+mx(b,F,-1,k),2)) for k in 'ab' for a,b in((12,84),(8,56),(24,168))])
E
python3 $TMPDIR/b.py
grep -n -A30 '"statistics"' schemas/claims.schema.json | head -60; grep -n -A25 '"checks"' schemas/claims.schema.json
head -c 600 $TMPDIR/fig/p.html; echo
curl -sL -m 60 -o $TMPDIR/fig/f.zip -w '%{http_code} %{content_type} %{size_download}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2686646/supplementaryFiles?includeInlineImage=true"; python3 -I -m zipfile -l $TMPDIR/fig/f.zip
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/duncan-2009.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''its interaction 176, where 45 subjects and 5 levels give 176 for both.
''','''its interaction 176, where 45 subjects and 5 levels give 176 for both; 192 stimuli per category
# in blocks of 16, each followed by 16 s of fixation, would take 25.6 min over the two runs, where
# the paper gives 16.4 min, so either there was not fixation after every block or there were fewer
# stimuli. Block onsets and trial counts are to be taken from the recorded timing, not from the text.
''')
r('''the number of trials; (b) the log-linear correction (0.5 added to counts, 1 to N). The part on
    words against objects is a claim of absence and is judged under (a), with (b) as a variant.
''','''the number of trials; (b) the log-linear correction (0.5 added to counts, 1 to N); (c) replaced by
    a fixed small constant and 1 minus it, the constant being the one that brings the mean of the
    eight d' values nearest that of Table 1 (3.66). With 12 targets and 84 other trials per
    category and run (192 stimuli over two runs, 12.5% targets), neither (a) nor (b) can give the d'
    of Table 1 for words, consonants or objects from its hit and false alarm rates (at most about
    3.8 for words, printed 4.03 and 4.16), so the paper probably used something else. The part on
    words against objects is a claim of absence and is judged under (a), a standard choice that does not
    depend on the printed values, with (b) and (c) as variants. It rests on an assumption.
    The paper does not name the t-test; its 38 degrees of freedom are those of a paired test.
''')
r('''(the paper does not give its treatment; the log-linear
    correction is a variant). Reproduced''','''(the paper does not give its treatment, so this is an
    assumption; readings (b) and (c) of behav-dprime-category are variants). Reproduced''')
r('''  statement: At the group level, words also activate the lateral occipito-temporal region, with a
    peak at MNI (-37, -84, -11), Z = 6.9.
''','''  statement: At the group level, words also activate the lateral occipito-temporal region, comparably
    to objects, with a peak at MNI (-37, -84, -11), Z = 6.9.
''')
r('''[words > fixation] in the lateral mask.
- id: group-lateral''','''[words > fixation] in the lateral mask.
    "Comparable" has no test in the paper; the Z-score here and that of group-objects-lateral-peak
    are given side by side, and the direct contrast is judged in group-lateral-objects-over-words.
- id: group-lateral''')
r('''of a much larger cluster over most of the occipital lobe and the inferior temporal lobe
    on both sides.
''','''of a much larger cluster over almost the entire occipital lobe and large parts of the inferior
    temporal lobe on both sides.
''')
r('''  quote: on average, the Euclidean distance from an individual subject's peak to the group peak was 9
    mm (± 3 mm)
''','''  quote: There was slightly less variability in the peak coordinates for objects within lateral OTC. ...
    on average, the Euclidean distance from an individual subject's peak to the group peak was 9
    mm (± 3 mm)
''')
r('''both runs drops sharply, and the active clusters of the two runs separate in space.
''','''both runs drops sharply, and the active clusters of the two runs tend to separate in space.
''')
a=s.index('    over all subjects, on Vi, Vj and Vij of M6. First part'); b=s.index('- id: fig3b-contiguous-lowest-threshold')
s=s[:a]+'''    over all subjects, on Vi, Vj and Vij of M6. First part, the number of active voxels per run. It
    cannot rise with the threshold, by construction, so its fall decides nothing alone; the mean
    number at each threshold, and its share of that at Z > 1.64, are given in both regions. Second
    part, the separation, which decides the claim. The paper gives no measure of it. Readings are (a) the
    share of the smaller run's active voxels that are common to both, Vij / min(Vi, Vj), is lower at
    Z > 5.0 than at Z > 1.64, in subjects with active voxels in both runs at both thresholds (the
    paper's footnote on Kung et al. describes an overlap value that ignores the difference in voxel
    numbers); (b) the distance between the centers of the two runs' active voxels is larger at Z > 5.0 than
    at Z > 1.64 in the same subjects. Neither is the paper's own analysis. Reproduced when the
    second part holds in both regions, partially when it holds in one, not reproduced when in neither.
'''+s[b:]
r('''- id: active-voxels-threshold-effect
''','''- id: fig3b-similar-to-fig3a
  statement: Combining the peak with the contiguous active voxels around it gives consistency
    qualitatively and quantitatively similar to that of all active voxels in the region.
  source: Discussion, paragraph 1, point 3 (Peak plus spatial extent); Figure 3A and 3B
  quote: In practice, the results were qualitatively and quantitatively similar to the previous method
    because of the small numbers of active voxels common to both runs
  criterion: The mean consistency ratios of M6 and M7 side by side at the five thresholds, per
    region. The paper gives no test and no measure of "similar". Qualitatively is read as both
    methods having their highest mean at Z > 1.64 and a lower one at Z > 5.0, in both regions
    (Results, Intra-subject variability, paragraphs 2 and 3). Quantitatively is read as the
    two methods differing by no more than the paper's own printed values do. The largest printed
    difference is 0.15 (objects at Z > 1.64, 0.60 against 0.45), with 10% added 0.165, applied at
    Z > 1.64 and Z > 5.0 in both regions. Reproduced when both hold, partially when one does.
  depends_on:
  - fig3a-overlap-lowest-threshold
  - fig3b-contiguous-lowest-threshold
  - fig3b-contiguous-highest-threshold
- id: active-voxels-threshold-effect
''')
r('''threshold, so task learning does not explain the low overlap.
''','''threshold, so task learning does not appear to contribute significantly to the low overlap.
''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-30
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text. The figure images could not be read here either (PubMed Central
    answered with a challenge page), so nothing that only they show was checked.
  - Opening comment, the printed stimulus counts and block timing do not fit the printed run length;
    added to the places where the paper disagrees with itself, with where to take the timing from.
  - behav-dprime-category, neither named treatment of rates of 0 and 1 can give the d' of Table 1 from its
    hit and false alarm rates at 12 targets per run; said so, and a third reading added. The
    paired t-test is now marked as inferred from its degrees of freedom.
  - behav-dprime-no-run-effect, the same readings are now variants, and the treatment is marked as an
    assumption.
  - group-words-lateral-peak, the statement left out that the activation was comparable to that for
    objects; added, with how it is reported.
  - group-lateral-objects-over-words, the statement said most of the occipital lobe and the inferior temporal
    lobe; the paper says almost the entire occipital lobe and large parts of the inferior temporal lobe.
  - inter-objects-distance-to-group, the quote did not support "less than for words"; the sentence that
    does was added.
  - fig4-fewer-and-separate-voxels, the paper says the clusters tended to separate; "tend to" added. The
    number of active voxels cannot rise with the threshold, so the first part always held and the claim
    could not fail; the second part now decides it.
  - fig3b-similar-to-fig3a, new claim; the Discussion gives this as the third of its three main results
    and no claim covered it.
  - active-voxels-no-run-effect, the statement said task learning does not explain the low overlap; the
    paper says it did not appear to contribute significantly.
  - Not settled, behav-dprime-category and behav-dprime-no-run-effect, how the paper treated rates of
    0 and 1. The two claims of absence rest on an assumption.
  - Not settled, group-ventral-objects-words-equal, the paper names neither the test nor the place in the
    region; the criterion infers them from the lateral counterpart and the Figure 2D legend.
  - Not settled, fig3a-overlap-highest-thresholds, the region the two values are for; the bars of
    Figure 3A would show it.
  - Not settled, froi-missing-at-highest-threshold and M6, whether a subject is excluded when one run
    or both lack active voxels.
  - Not settled, fig4-fewer-and-separate-voxels and fig3b-similar-to-fig3a, the paper gives no
    measure of separation or of similarity; the criteria give readings and say so.
  - Not settled, M1 to M4, the high-pass filter, voxel size, FLAME stage, group map threshold, drawn mask
    outline and segmented image are not in the paper; the readings stand as named.
'''
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/duncan-2009.yaml paper/*.txt; git status --short; git diff | grep '^+' | grep -in "rather\|—"; python -c "
import yaml;d=yaml.safe_load(open('claims/duncan-2009.yaml'));print(all(isinstance(x,str) for x in d['checks'][0]['changes']),len(d['claims']))"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/duncan-2009.yaml: 32 claims, 32 quotes, 13 statistical values, 0 problems`

**Ready:** yes. `ready: true` is recorded in a new `checks` entry dated 2026-12-30. All quotes, statistics and expected values agree with the paper, and nothing was committed.

## Changes by claim
- **Opening comment:** the printed stimulus counts and block timing would take 25.6 min, but the paper gives 16.4 min. This is now listed with the paper's other inconsistencies, and timing is to be taken from the recorded data.
- **`behav-dprime-category`, `behav-dprime-no-run-effect`:** I calculated that neither listed treatment of hit rates of 0 and 1 can give the d' values in Table 1.
  - This assumes 12 targets per category and run. For words the most they allow is about 3.8, against 4.03 and 4.16 printed.
  - I added a third reading, and marked the no-difference results as resting on an assumption.
- **`group-words-lateral-peak`:** added that the activation was "comparable" to that for objects.
- **`group-lateral-objects-over-words`:** the extent now matches the paper, "almost the entire" occipital lobe and "large parts" of the inferior temporal lobe.
- **`inter-objects-distance-to-group`:** extended the quote so that it supports "less than for words".
- **`fig4-fewer-and-separate-voxels`:** the statement now says the clusters "tend to" separate. The old criterion could never fail, because voxel counts cannot rise with the threshold. Spatial separation now decides it.
- **`active-voxels-no-run-effect`:** softened to the paper's wording, that learning "did not appear to significantly contribute".
- **`fig3b-similar-to-fig3a` (new):** covers the Discussion's third main result, which had no claim. The paper gives no measure of "similar", so I set a limit of 0.165 from its largest printed difference (0.15, plus 10%).

## Still open
- **Figures:** I could not read the images, because PubMed Central returned a CAPTCHA page. Figure 3 might show which region the 0.30 and 0.21 overlap values describe, and how subjects were excluded.
- **d' treatment:** how the paper handled rates of 0 and 1 is not stated.
- **Objects against words in the ventral region:** the paper names neither the test nor the location, so the criterion infers both.
- **Separation and similarity:** the paper gives no measure for either, so those criteria are named readings.
- **Imaging methods:** the paper does not give the high-pass filter, voxel size, FLAME stage, group map threshold, exact mask outline or image used for grey matter. The file lists readings for these, except the group threshold, where it uses the only level printed (p < 0.001).

## End of run

8 turns, 2 minutes, $0.92 at API prices, result: success.
