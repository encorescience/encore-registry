# perronnet-2017 · claims-check · run 52887643158

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; python tools/claims_check.py claims/perronnet-2017.yaml paper/*.txt; cat claims/perronnet-2017.yaml
```

**Agent calls Bash**

```bash
grep -n -i -A60 "reader" docs/protocol.md | head -300
```

Result: not kept, because it reads the paper's text.

```
13:- The **reader** reads the paper and writes the claims file: every finding,
14:  and how each is to be tested, taken from the paper. A second reader checks
15:  it against the paper. Readers never see the dataset's data.
16-- The **author** tests the claims on the dataset. It reads the paper to
17-  understand the claims, but the claims file binds it: it cannot change a
18-  claim's statement, expected values or criterion. A method detail the file
19:  lacks it takes from the paper, citing the passage, and it asks a reader
20-  only when it believes the file misreads the paper.
21-- The **verifier** checks the author's work and must not be the author.
22-
23-So every claim, the values it must match and how it is judged are fixed from
24-the paper before anyone analyses the data, and every method the analysis uses
25-comes from the paper. Where the paper leaves a method open, the choice made is
26-stated as an assumption, and the outcome is marked as resting on it.
27-
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29-workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30-write the claims file. The other runs are made with the
31-[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32:`author`, `author-answers` when a reader answered a question on the claims
[... 280 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/perronnet-2017.yaml"
}
```

```
1	# Claims for Perronnet, Lecuyer, Mano, Bannier, Lotte, Clerc & Barillot (2017), "Unimodal Versus
2	# Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task", Frontiers in Human Neuroscience 11:193.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, from PubMed Central (PMC5397479), as the flattened
7	# text under paper/, in full. That text drops the four display equations of "Real-time data
8	# processing" and all figure content, so these were read from the publisher's own copies: the
9	# equations from the article's JATS XML at PubMed Central, and Figures 4 to 9 from the images on the
10	# journal's page. Figure 9 is a table of every t-test and is the only place some results are given.
11	# The eight p-values tools/claims_check.py does not find in the text (in the four claims whose ids start
12	# with "fig9") are printed
13	# there and were confirmed by reading it.
14	# The article's XML lists no supplementary material, and the paper links no code and no data
15	# deposit, so there was no code to read. The papers it cites for methods (Chiew et al. 2012, Neuper et al. 2006,
16	# Blankertz et al. 2008, Ramoser et al. 2000, Maumet 2013) were not read. The dataset's data and
17	# files were not looked at.
18	#
19	# Data the paper used. Ten right-handed healthy volunteers new to neurofeedback (NF), mean age 28 (SD
20	# 5.7), two female. One session each of simultaneous 64-channel EEG (5 kHz, reference FCz, ground
[... 888 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnhum.2017.00193.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 143,186p docs/protocol.md; ls claims papers | head -60; git log --stat -3 | head -40
```

```
not belong (show the cleaner test as a variant).
   - If a criterion turns out unable to decide (two candidates tied), break
     the tie as the paper's methods or code imply, record it as a deviation,
     and show the other result.
   - `data`: what the paper's test of the finding uses, from the paper:
     `dataset` (the default: the data the paper describes recording),
     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
     4). Whether the dataset holds those data is the author's to find.
   - `depends_on`: the claims whose result this one uses, such as the cells
     another claim selects.
   - `datasets`: only when the paper is tested on more than one dataset (its
     `papers/datasets/<paper>.yaml` lists several): the folder names of the
     ones the claim rests on. With one dataset, leave it out; every claim
     rests on it. A claim on data in none of them is `data: elsewhere`, or
     rests on a dataset listed as not available.
   - A paper that reuses its datasets (`relation: reuses` in
     `papers/datasets/<paper>.yaml`) is read like any other: its claims are
     its own findings, from its analysis of those data. Its findings on
     recordings of its own, or on other data, are `data: elsewhere` when they
     are public and blocked as `data_missing` when not; the claims the
[... 124 more lines not kept]
```

**Agent**

I'll verify the parts the text drops (equations, Figures 5 to 9) against the publisher's copies, and recompute the p-values.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/p && cd $TMPDIR/p && python3 -c "
from scipy import stats as s
for d,t in [(8,4.4832),(8,4.1067),(8,3.3351),(7,3.0138),(8,3.845),(7,4.0439),(7,4.232),(7,2.8855),(7,3.453),(7,3.8277),(8,6.7503),(8,4.6955),(8,5.5974),(8,2.3389),(8,6.8726),(8,7.1497),(8,6.8361),(6,3.7907),(6,2.5392),(6,6.5824),(6,2.5195),(6,3.7269),(6,3.1184),(6,4.8018),(6,6.1116),(6,3.2035),(7,5.4097),(7,5.986)]: print(d,t,round(2*s.t.sf(t,d),4))
print(s.f.sf(5.4,2,16),s.f.sf(5.4,2,8))"
curl -sL -m 60 -o x.xml "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5397479"; ls -l x.xml; head -c 300 x.xml
for i in 5 6 7 8 9; do curl -sL -m 60 -o g$i.jpg -w "%{http_code} %{content_type} %{size_download}\n" "https://www.frontiersin.org/files/Articles/249514/fnhum-11-00193-HTML/image_m/fnhum-11-00193-g00$i.jpg"; done
grep -o 'graphic[^>]*' x.xml | head -20
```

**Agent calls Bash**

```bash
ls paper -la; ls tools | head -80; grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -40; cat papers/datasets/perronnet-2017.yaml
```

Result: the fetched text is not kept.

```
total 72
drwxr-xr-x  2 runner runner  4096 Dec 31 02:57 .
drwxr-xr-x 20 runner runner  4096 Dec 31 02:58 ..
-rw-r--r--  1 runner runner 63588 Dec 31 02:57 10.3389-fnhum.2017.00193.txt
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/p; curl -sL -m 60 -A "Mozilla/5.0" "https://www.frontiersin.org/articles/10.3389/fnhum.2017.00193/full" -o a.html; ls -l a.html; grep -oE 'https?://[^" ]*(g00[0-9]|fnhum-11-00193)[^" ]*' a.html | sort -u | head -40
curl -sL -m 60 "https://pmc.ncbi.nlm.nih.gov/articles/PMC5397479/" -o b.html; ls -l b.html; grep -oE 'https?://[^" ]*g000[0-9][^" ]*' b.html | sort -u | head
python3 - <<'E'
import re
x=open('x.xml').read()
for m in re.finditer(r'<disp-formula.*?</disp-formula>',x,re.S): print(re.sub(r'\s+',' ',re.sub(r'<annotation.*?</annotation>','',m.group(0),flags=re.S))[:1800],'\n')
print(re.findall(r'<supplementary.*?>',x), re.findall(r'(?i)[^.]{0,80}(?:github|openneuro|zenodo|shanoir)[^.]{0,80}',x)[:5])
import math
def p(t,d,n=200000):
    c=math.gamma((d+1)/2)/math.sqrt(d*math.pi)/math.gamma(d/2);h=t/n
    f=lambda u:c*(1+u*u/d)**(-(d+1)/2)
    return 1-2*(sum(f(i*h) for i in range(1,n))+(f(0)+f(t))/2)*h
for d,t in [(8,4.4832),(8,4.1067),(8,3.3351),(7,3.0138),(8,3.845),(7,4.0439),(7,4.232),(7,2.8855),(7,3.453),(7,3.8277),(8,6.7503),(8,4.6955),(8,5.5974),(8,2.3389),(8,6.8726),(8,7.1497),(8,6.8361),(6,3.7907),(6,2.5392),(6,6.5824),(6,2.5195),(6,3.7269),(6,3.1184),(6,4.8018),(6,6.1116),(6,3.2035),(7,5.4097),(7,5.986)]: print(d,t,round(p(t,d,5000),5))
for d in (8,16): print('F',d,(1+2*5.4/d)**(-d/2))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/p; for u in $(grep -oE 'https://cdn[^" ]*g000[4-9].jpg' b.html | sort -u); do curl -sL -m 60 -o $(basename $u) $u; done; ls -l *.jpg; file *g0009.jpg; pwd; python3 -c "import PIL"
```

```
Exit code 1
-rw-r--r-- 1 runner runner  97836 Dec 31 02:58 fnhum-11-00193-g0004.jpg
-rw-r--r-- 1 runner runner  61449 Dec 31 02:58 fnhum-11-00193-g0005.jpg
-rw-r--r-- 1 runner runner  72397 Dec 31 02:58 fnhum-11-00193-g0006.jpg
-rw-r--r-- 1 runner runner  63408 Dec 31 02:58 fnhum-11-00193-g0007.jpg
-rw-r--r-- 1 runner runner  77133 Dec 31 02:58 fnhum-11-00193-g0008.jpg
-rw-r--r-- 1 runner runner 131227 Dec 31 02:58 fnhum-11-00193-g0009.jpg
-rw-r--r-- 1 runner runner   1245 Dec 31 02:58 g5.jpg
-rw-r--r-- 1 runner runner   1245 Dec 31 02:58 g6.jpg
-rw-r--r-- 1 runner runner   1245 Dec 31 02:58 g7.jpg
-rw-r--r-- 1 runner runner   1245 Dec 31 02:58 g8.jpg
-rw-r--r-- 1 runner runner   1245 Dec 31 02:58 g9.jpg
fnhum-11-00193-g0009.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 300x300, segment length 16, baseline, precision 8, 708x387, components 3
/tmp/claude-1001/p
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL
ModuleNotFoundError: No module named 'PIL'
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fnhum-11-00193-g0009.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fnhum-11-00193-g0005.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fnhum-11-00193-g0006.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fnhum-11-00193-g0007.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fnhum-11-00193-g0008.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fnhum-11-00193-g0004.jpg"
}
```

Result: no output.

**Agent**

Figure 9 matches every recorded t and p, and the equations match too. Before editing, I'll check the schema and how other files write `corrected`.

**Agent calls Bash**

```bash
grep -rhn "corrected:" claims/*.yaml | sed 's/^[0-9]*://' | sort | uniq -c | sort -rn | head -8; grep -n "corrected" tools/claims_check.py schema* -r | head; grep -n -i "\brather\b\|—" claims/perronnet-2017.yaml
```

```
753     corrected: Bonferroni
    226     corrected: Benjamini-Hochberg
    216     corrected: Tukey
    209     corrected: FDR
    153     corrected: Holm
     84     corrected: FDR (Benjamini-Hochberg)
     72     corrected: Holm-Bonferroni
     49     corrected: Sidak
schemas/claims.schema.json:317:        "corrected": {
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
f='claims/perronnet-2017.yaml'; s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''    p: 0.05
    p_relation: "<"
''','''    p: 0.05
    p_relation: "<"
    corrected: family-wise error (FWE)
''',3)
r('''# - Figure 9 labels the laterality''','''# - The Discussion (paragraph 3) says the change of the NF features between consecutive NF runs was not
#   significant, but the Results and Figure 9 give fMRI laterality in NF1 against NF3 as p = 0.0103.
# - Figure 9 labels the laterality''')
r('''- id: fig4-all-nf-premotor-sma
''','''- id: fig4-execution-imagery-similar
  statement: >-
    Motor execution and motor imagery in the three NF conditions activate similar networks at group
    level.
  source: >-
    Results, fMRI data analysis, paragraph 1
  quote: >-
    Whole brain analysis of the contrast TASK revealed similar networks of activations during motor
    execution and motor imagery with the unimodal and bimodal NF conditions.
  criterion: >-
    Group maps, participants, threshold, open details and their readings as in fig4-motor-execution,
    for the MLOC run and each NF condition (Methods, fMRI data analysis). The paper gives no measure
    of similarity and no test. The only evidence it prints is its lists of activated regions
    (Results, fMRI data analysis, paragraph 2), in which the premotor cortex is the one region named
    for motor execution and for all three NF conditions. Reproduced when the premotor cortex holds
    suprathreshold voxels in all four maps; partially reproduced when it does in the MLOC map and in
    one or two of the NF maps; not reproduced otherwise. This rule is a reading of the word
    "similar", and an outcome under it is marked as resting on an assumption. The overlap of the
    MLOC map with each NF map, and the activation of M1, SMA and cerebellum in each map, are
    reported and do not decide the outcome.
  data: dataset
- id: fig4-all-nf-premotor-sma
''')
r('''    Group activations are larger and more widespread during EEG-fMRI-NF than during EEG-NF or
    fMRI-NF.
''','''    Judged by eye on the group maps, activations are larger and more widespread during EEG-fMRI-NF
    than during EEG-NF or fMRI-NF.
''')
sd='''    The mean differences, the standard deviation of each condition and the repeated measures ANOVA
    the Methods name are reported.
'''
r(sd,sd+'''    The paper gives no measure or limit for "high variability". In Figure 5 the standard deviation
    is larger than the mean in each condition, so whether that holds is reported, and it does not
    decide the outcome.
''')
sd='''    Reproduced when none is significant, not reproduced when any is. The mean differences, the
    standard deviation of each condition and the repeated measures ANOVA the Methods name are
    reported.
'''
r(sd,sd+'''    The paper gives no measure or limit for "high variability". In Figure 7 the standard deviation
    is larger than the mean in each condition, so whether that holds is reported, and it does not
    decide the outcome.
''')
r('''without MI_pre), and the ROI is a 3 x 3 x 3 voxel box around the maximum of the T-map (TASK >
    REST, p < 0.05 FWE corrected, k > 10), constrained to the left motor area.''','''without MI_pre), and the ROI is a 3 x 3 x 3 box around the maximum of the T-map (TASK > REST, p <
    0.05 FWE corrected, k > 10), constrained to the left motor area. The paper prints no unit for
    the box; it is read as voxels, the unit of the M1 ROI in Methods, Protocol.''')
r('''    printed (2, 8). Open details.''','''    printed (2, 8). It is also the p without a sphericity correction, and the paper mentions none, so
    none is applied. Open details.''')
r('''    first-level GLM, is a standard choice. A participant with no voxel above the threshold takes the
    unthresholded maximum in the same area, and is reported.
''','''    first-level GLM, is a standard choice. (6) A participant with no voxel above the threshold. The
    paper does not mention the case. If it occurs, the unthresholded maximum in the same area is
    used, which is a choice the paper does not make, and the participant is reported.
''')
r('''significantly; partially reproduced when NF3 is significantly above NF1; not reproduced
    otherwise.''','''significantly; partially reproduced when NF3 is above NF1 and any pair of runs differs
    significantly; not reproduced otherwise.''')
r('''    (only the NF runs for a participant without MI_pre), on 18 channels''','''    (only the NF runs for a participant without MI_pre, and so also for the one whose MI_pre and
    MI_post EEG was lost, a case the paper does not describe), on 18 channels''')
r('''    leaves out; the unnormalized average is used as a standard choice and the other is shown.
''','''    leaves out; the unnormalized average is used as a standard choice and the other is shown. (5)
    The length of data each periodogram is taken on. Readings are (a) each 1 s segment of the
    cleaned data, the only length the offline Methods give, (b) the 2 s window of the online index.
''')
r('''    and the other two looked more at the one that was harder for them to control.
''','''    and the other two looked more at the one that was harder for them to control (EEG for one, fMRI
    for the other).
''')
r('''    Reproduced when both counts match; partially reproduced when one does. Counted''','''    Reproduced when both counts match; partially reproduced when one does. Which dimension each of
    the two looked at more (EEG for one, fMRI for the other in the paper) is reported and does not
    decide the outcome. Counted''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-31
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, the equations in the article's XML at PubMed Central and the images of
    Figures 4 to 9 there. Every t and p in Figure 9 that the file records was confirmed, including the
    eight the checker does not find in the text, and so were the bar heights the criteria quote.
  - Opening comment, added a slip that was not listed. The Discussion says no change of the NF features
    between runs was significant, against p = 0.0103 for fMRI laterality in NF1 against NF3.
  - fig4-execution-imagery-similar, new claim. The first finding of the Results (similar networks for
    execution and imagery) had none.
  - fig4-motor-execution, fig4-all-nf-premotor-sma and fig4-fmri-feedback-right-network, the FWE
    correction the paper prints with p < 0.05 was missing from the statistics; added.
  - fig4-bimodal-more-widespread, the statement left out that the paper judges this by eye ("visually");
    added.
  - fig5-fmri-laterality-no-condition-difference and fig7-eeg-laterality-no-condition-difference, the
    statement includes high variability but the criterion did not say how it counts. It now says the
    paper gives no measure and that it does not decide the outcome.
  - fig6-anova-condition, the box was given in voxels as if printed, but the paper gives no unit; said so.
    The fallback for a participant with no voxel above the threshold is not in the paper; now marked as
    a choice. Noted that no sphericity correction is mentioned and that the printed p fits none.
  - fig7-eeg-laterality-improves-ns, a rise from NF1 to NF3 with another pair of runs differing
    significantly counted as not reproduced although the direction holds; now partially reproduced.
  - fig9-posthoc-eeg-nf-above-zero, the length of data for the periodogram is open in the Methods and was
    not named; added with readings. Also said which runs the CSP uses for the participant whose MI_pre
    and MI_post EEG was lost, which the paper does not describe.
  - questionnaire-equal-attention, added that the harder dimension was EEG for one participant and fMRI
    for the other, as the Results say.
  - Not settled, fig4-execution-imagery-similar, the paper gives no measure of similarity, so the decision
    rule is a reading of its region lists.
  - Not settled, fig5-fmri-laterality-nf1, the Results and Figure 9 give t(8) = 4.4832 and the Figure 5
    legend t(8) = 4.1067. Both are recorded, and both are significant.
  - Not settled, fig7-eeg-laterality-nf2, the printed p = 0.0441 does not belong to t(8) = 2.3389, whose
    two-sided p is 0.048. Both are below 0.05.
  - Not settled, the bipolar derivation, the rule for removing motion segments, the scope of the
    z-scoring, the left motor area and the group model are open in the paper. The criteria name the
    readings.
  - Not claimed, Figure 9 also gives the post-hoc EEG and fMRI values of NF1, NF2 and NF3 as each above
    zero. The text does not state it, and these are the same runs as in the two claims by condition.
'''
open(f,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/perronnet-2017.yaml paper/*.txt | grep -v '^ ' | cut -c1-200; git status --short; grep -nw rather claims/perronnet-2017.yaml; awk 'length>112' claims/perronnet-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
f='claims/perronnet-2017.yaml'; s=open(f).read()
a='''    significantly; not reproduced otherwise. Figure 9 gives NF1 against NF2 as a tendency (p < 0.1), which is reported.'''
assert s.count(a)==1
s=s.replace(a,'''    significantly; not reproduced otherwise. Figure 9 gives NF1 against NF2 as a tendency (p < 0.1),
    which is reported.''')
open(f,'w').write(s)
E
python tools/claims_check.py claims/perronnet-2017.yaml paper/*.txt | grep 'yaml:'; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

**The claims file is ready for an attempt**, marked `ready: true` in the new `checks` entry.

**Checker:** `claims/perronnet-2017.yaml: 35 claims, 33 quotes, 32 statistical values, 8 problems`

All eight problems are "VALUE NOT FOUND" for p-values printed only in the image of Figure 9. I read that image at PubMed Central, and all eight match. The other recorded t and p values from Figure 9, the bar heights quoted in the criteria and the equations (from the article's XML) also match.

**Changes, by claim**
- **`fig4-execution-imagery-similar` (new):** the first finding of the Results, similar networks for execution and imagery, had no claim.
- **`fig4-motor-execution`, `fig4-all-nf-premotor-sma`, `fig4-fmri-feedback-right-network`:** the family-wise error correction was missing from the statistics; added.
- **`fig4-bimodal-more-widespread`:** the statement now says the paper judges this by eye.
- **`fig5-fmri-laterality-no-condition-difference`, `fig7-eeg-laterality-no-condition-difference`:** the criteria now say that "high variability" is reported but does not decide the outcome, since the paper gives no measure.
- **`fig6-anova-condition`:**
  - The paper prints no unit for the 3 x 3 x 3 box, so voxels are now marked as a reading.
  - The fallback for a participant with no voxel above threshold is marked as a choice the paper does not make.
  - The absence of a sphericity correction is noted.
- **`fig7-eeg-laterality-improves-ns`:** a rise from NF1 to NF3 with any pair of runs differing significantly now counts as partially reproduced.
- **`fig9-posthoc-eeg-nf-above-zero`:** the periodogram length is named as open, with readings. The criterion now covers the participant whose MI_pre and MI_post EEG was lost.
- **`questionnaire-equal-attention`:** the harder dimension was EEG for one participant and fMRI for the other; added.
- **Opening comment:** added that the Discussion says no change between runs was significant, while the Results give p = 0.0103 for fMRI laterality in NF1 against NF3.

**What remains open**
- **Similarity rule:** the paper does not define "similar networks", so the new claim's rule is my reading of its region lists, and its outcome is to be marked as resting on an assumption.
- **NF1 fMRI laterality:** the paper prints two t values, 4.4832 and 4.1067. Both are recorded, and both are significant.
- **NF2 EEG laterality:** the printed p = 0.0441 does not fit t(8) = 2.3389, which gives 0.048. Both are below 0.05.
- **Methods the paper leaves open:** the EEG bipolar derivation, motion segment removal, z-scoring scope, left motor area and group model. The criteria list the readings.
- **Not claimed:** Figure 9 also shows post-hoc activation above zero for each NF run by order. The text does not state it, and the claims by condition use the same runs.

Nothing was committed or pushed.

## End of run

19 turns, 2 minutes, $1.15 at API prices, result: success.
