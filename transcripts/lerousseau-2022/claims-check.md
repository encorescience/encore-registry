# lerousseau-2022 · claims-check · run 53057005328

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools; wc paper/*.txt; cat claims/lerousseau-2022.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/lerousseau-2022.yaml $f; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17cb96f6-9f35-413f-a0a9-081498e9675a/tool-results/btr1486qm.txt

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
ls -la paper; wc paper/*.txt; wc claims/lerousseau-2022.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/lerousseau-2022.yaml $f; done; grep -n -i "^#\|claims" docs/protocol.md | cut -c1-200 | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/lerousseau-2022.yaml"
}
```

```
1	# Claims for Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022), "Multisensory correlation
2	# computations in the human brain identified by a time-resolved encoding model", Nature
3	# Communications, doi:10.1038/s41467-022-29687-6, on OPENNEURO:ds003922.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md (version pilot-20).
6	#
7	# TEXT READ. The version of record as served by PubMed Central (PMC9072402, JATS), in
8	# paper/10.1038-s41467-022-29687-6.txt (main text, legends, Methods, Table 1), and three PDFs, the
9	# Supplementary Information (14 pages, Supplementary Figures 1 to 9, Supplementary Tables 1 and 2),
10	# the Peer Review File (29 pages) and the Reporting Summary. No PDF of the article was supplied, so
11	# main Figures 2 to 4 were read from their legends only; the authors' replies in the Peer Review
12	# File show Figure 3A and the bar plots of Figure 4B. "Peer Review File" below cites those replies.
13	# Not in the supplement: Supplementary Table 3, which the Results cite for individual values of the
14	# clusters. No claim rests on it.
15	#
16	# CODE. The paper says its custom codes are deposited in the OpenNeuro dataset itself (Data
17	# availability) and names no other repository. They are among the dataset's files, which a reader
18	# does not open, so NO CODE WAS READ. They may settle details called open below. The author should
19	# read them first and say what they fix; where they disagree with the Methods, the Methods come
20	# first and the code's choice is a variant (protocol, reader step 2).
[... 862 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,130p paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 130,342p paper/*.txt | grep -n "" | head -130
```

**Agent calls Bash**

```bash
sed -n 59,185p docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
variant. When more sources disagree (the Methods, the analysis code, the
stimulus software), the Methods come first, then the paper's analysis code,
then other software.

### 3. Write the claims file

Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
says which text was read (the version of record or a preprint version, and the
supplement), and describes the data the paper used: the subjects, sessions,
conditions and measured variables, as the paper reports them, so that the
author can find them in the dataset.

   - One claim per finding, at the level of a figure panel or a reported
     number when the full text is available. Cover the paper's main findings,
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; which pdftotext pdftoppm; python -c "import fitz" ; pdftotext -layout *MOESM1*.pdf - | head -400; cd ..
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
/bin/bash: line 1: pdftotext: command not found
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-022-29687-6.txt",
 "limit": 150,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "## MEG\|## Model\|## Report\|## Data\|^## " paper/*.txt; python - <<'E'
import re
L=open([__import__('glob').glob('paper/*.txt')][0][0]).read().split('\n')
i=max(k for k,l in enumerate(L) if l.startswith('## MEG x') or 'spatio-temporal clusters' in l and l.startswith('##'))
print('\n'.join(l for l in L[i-3:] if len(l)>40)[:16000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i pdf; which mutool qpdf gs convert
```

```
Exit code 1
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM1_ESM.pdf",
 "pages": "1-14"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/pk; pip install --target $TMPDIR/pk pymupdf 2>&1 | tail -2; ls $TMPDIR/pk; echo $TMPDIR
```

```
Successfully installed flatbuffers-26.12.11 networkx-3.7 numpy-2.6.0 onnxruntime-1.32.0 packaging-26.4 protobuf-7.37.1 psutil-7.2.2 pymupdf-2.3 pymupdf-layout-2.3 pymupdf4llm-2.3 pyyaml-6.0.5 tabulate-0.10.0
_yaml
bin
fitz
flatbuffers
flatbuffers-26.12.11.dist-info
google
networkx
networkx-3.7.dist-info
numpy
numpy-2.6.0.dist-info
numpy.libs
onnxruntime
onnxruntime-1.32.0.dist-info
packaging
packaging-26.4.dist-info
protobuf-7.37.1.dist-info
psutil
psutil-7.2.2.dist-info
pymupdf
[... 9 more lines not kept]
```

**Agent**

The quote checker passes (0 problems). I've read the article text, and I'm now extracting the supplement and Peer Review PDFs, which many of the claims rely on.

**Agent calls Bash**

```bash
cat > $TMPDIR/ex.py <<'E'
import sys,os,glob
sys.path.insert(0,os.environ['TMPDIR']+'/pk')
import pymupdf
for k in '123':
    f=glob.glob(f'paper/*MOESM{k}_ESM.pdf')[0]; d=pymupdf.open(f)
    open(f"{os.environ['TMPDIR']}/m{k}.txt",'w').write('\n'.join(f'=== p{i+1}\n'+p.get_text() for i,p in enumerate(d)))
    for i,p in enumerate(d):
        if k=='1' or p.get_images(): p.get_pixmap(dpi=110).save(f"{os.environ['TMPDIR']}/m{k}-{i+1}.png")
E
python $TMPDIR/ex.py; ls $TMPDIR; cat $TMPDIR/m1.txt
```

**Agent calls Bash**

```bash
head -c 30000 $TMPDIR/m2.txt
```

**Agent calls Bash**

```bash
tail -c +30001 $TMPDIR/m2.txt | head -c 30000
```

**Agent calls Bash**

```bash
tail -c +60001 $TMPDIR/m2.txt | head -c 30000
```

Result: not kept, because it reads the paper's text.

```
=== p1
Open Access This file is licensed under a Creative Commons Attribution 4.0 
International License, which permits use, sharing, adaptation, distribution and 
reproduction in any medium or format, as long as you give appropriate credit to 
the original author(s) and the source, provide a link to the Creative Commons license, and indicate if 
changes were made. In the cases where the authors are anonymous, such as is the case for the reports of 
anonymous peer reviewers, author attribution should be to 'Anonymous Referee' followed by a clear 
attribution to the source work.  The images or other third party material in this file are included in the 
article’s Creative Commons license, unless indicated otherwise in a credit line to the material. If material is 
not included in the article’s Creative Commons license and your intended use is not permitted by statutory 
regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright 
holder. To view a copy of this license, visit http://creativecommons.org/licenses/by/4.0/. 
Peer Review File
Multisensory correlation computations in the human brain 
identified by a time-resolved encoding model

=== p2
REVIEWER COMMENTS</B> 
Reviewer #1 (Remarks to the Author): 
Capitalizing upon an elegant computational model (Parise & Ernst, 2016), the authors of this manuscript 
[... 389 more lines not kept]
```

```
and that the values are on average close
to those reported in Parise & Ernst (2016), with 𝜏AV = 746 ms, 𝜏V = 126 ms and 𝜏A = 69 ms.
We also confirm that this has not impacted our results and conclusions because the values
used for the analysis were correct (it is only the table in the manuscript that was wrongly
reported). We have corrected this mistake:
ID
1
2
3
4
5
6
7
8
9
10
11
12
13
𝜏V (ms)
[... 568 more lines not kept]
```

```
y conflict resolution (Noppeney et al. 2010; Romanski
2012; Cléry et al. 2017; Coen et al. 2021). It is also a region suggested to play a key
role in reverse hierarchical learning following multisensory training (Zilber et al. 2014;
La Rocca et al. 2020). One discrepancy between previous results could be explained
by differences in the method of analysis as most previous studies reporting strong
frontal effects relied on multivariate analyses. For instance, one recent study (Mihalik
and Noppeney 2020) found the implication of the lateral prefrontal cortex in encoding
causal decision in a causal inference task but only when relying on a multivariate
decoding approach. Alternatively, as seen in the Multisensory Correlation Detector,
cause and order result in two distinct signals, which may follow separate paths: as a
result, while the output serving causal judgment (MCDCORR) is readily captured by the
model, the output serving temporal order (MCDLAG) may require additional steps to
yield behavioral decision. This observation is consistent with the fact that temporal
order and simultaneity judgments do not readily correlate intra-individually (Recio et
al. 2019). It is also consistent with previous MEG work which, using both univariate
and multivariate analyses, showed the implication of prefrontal cortices in the
temporal aspects of multisensory integration (Zilber et al. 2014; La Rocca et al.

=== p29
2020). Further, the implication of prefrontal cortices in temporal order judgements is
[... 3 more lines not kept]
```

**Agent**

Now the supplementary figures the claims describe.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m1-9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m1-11.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m1-12.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m1-5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m2-21.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m1-3.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m1-7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m1-8.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/mcd.py <<'E'
import numpy as np
T=[([53,194,372,511,800],[288,494,601,731,834]),([118,214,693,752,807],[163,364,524,614,940]),([338,397,534,734,844],[104,188,262,442,807]),([65,184,238,646,883],[117,184,322,413,469]),([108,298,489,739,900],[128,278,505,783,879]),([64,165,491,587,645],[58,130,363,624,788])]
V=[130,137,120,152,142,141,122,123,114,109,103,119,122];A=[84,80,58,110,92,73,50,53,52,52,54,64,74];AV=[519,490,562,1147,882,1087,748,372,764,779,799,779,770]
t=np.arange(0,3000.)
f=lambda tau:t*np.exp(-t/tau)
cv=lambda a,b:np.fft.irfft(np.fft.rfft(a,6000)*np.fft.rfft(b,6000),6000)[:3000]
z=lambda x:(x-x.mean())/x.std()
for swap in (0,1):
    C=[];L=[]
    for v,a,av in list(zip(V,A,AV)):
        c=[];l=[]
        for s in T:
            sa,sv=(s[1],s[0]) if swap else s
            def sig(on):
                x=np.zeros(3000)
                for o in on:x[o:o+10]=1
                return x
            ma=cv(sig(sa),f(a));mv=cv(sig(sv),f(v))
            s1=cv(ma,f(av))*mv;s2=cv(mv,f(av))*ma
            c.append((s1*s2).mean());l.append((s2-s1).mean())
        C.append(z(np.array(c)));L.append(z(np.array(l)))
        if v==130: print('raw lag',np.round(np.array(l)/abs(np.array(l)).max(),2))
    print('swap',swap,'corr',np.round(np.mean(C,0),2),'lag',np.round(np.mean(L,0),2))
E
python -I $TMPDIR/mcd.py || PYTHONPATH=$TMPDIR/pk python $TMPDIR/mcd.py
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/mcd.py", line 1, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
raw lag [-1.   -0.23  0.51 -0.05 -0.29 -0.27]
swap 0 corr [-1.06  0.32  0.39 -1.18  1.65 -0.12] lag [-1.76 -0.04  1.63  0.45 -0.15 -0.12]
raw lag [ 0.44 -0.29 -1.   -0.52 -0.23 -0.29]
swap 1 corr [ 0.44  0.18 -0.64 -1.85  0.85  1.04] lag [ 1.76  0.09 -1.59 -0.55  0.21  0.07]
```

**Agent calls Bash**

```bash
cat $TMPDIR/m3.txt | grep -v '^$' | head -330; grep -n "checks:" -A14 claims/*.yaml | grep -v lerousseau | head -40; git status --short
```

```
=== p1
=== p2
=== p3
claims/abadchi-2020.yaml:909:checks:
claims/abadchi-2020.yaml-910-- date: 2026-12-27
claims/abadchi-2020.yaml-911-  kind: agent
claims/abadchi-2020.yaml-912-  model: "claude-opus-5-6"
claims/abadchi-2020.yaml-913-  ready: true
claims/abadchi-2020.yaml-914-  changes:
claims/abadchi-2020.yaml-915-  - Read against the full text and the figure images on the publisher's site (version 3). The six
claims/abadchi-2020.yaml-916-    p-values the checker does not find were in the file before and are in the text as powers of ten.
claims/abadchi-2020.yaml-917-  - Opening comment, M8, the length of the peri-SWR trace and whether later ripples of a bundle count as
claims/abadchi-2020.yaml-918-    events of their own are open in the Methods and were not named; added, with readings.
claims/abadchi-2020.yaml-919-  - fig1c-voltage-tracks-lfp, Pearson at zero lag was not marked as a choice; the paper names no
claims/abadchi-2020.yaml-920-    coefficient.
claims/abadchi-2020.yaml-921-  - fig1s2-emg-pupil, the 50 ms limit on zero lag was the only reading and is not in the paper; the panel
claims/abadchi-2020.yaml-922-    spans 100 s, so 1 s is added as a reading. The maximum must be positive, as drawn, in place of
claims/abadchi-2020.yaml-923-    the largest absolute value.
--
claims/abramson-2023.yaml:492:checks:
[... 34 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m2-10.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -i "s/if k=='1' or p.get_images()/if k=='3'/" $TMPDIR/ex.py; python $TMPDIR/ex.py; ls $TMPDIR/m3*
```

```
/tmp/claude-1001/m3-1.png
/tmp/claude-1001/m3-2.png
/tmp/claude-1001/m3-3.png
/tmp/claude-1001/m3.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m3-1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m3-2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m3-3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/lerousseau-2022.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""# clusters. No claim rests on it.
""","""# clusters, and the source data file that the Data availability statement says comes with the paper.
# No claim rests on either.
""")
r("""# T cm^-2). Sensors""","""# T cm^-2). Sensors""")
r("""The gradiometer unit (9e-9 T/m, MNE's own unit, is the reading that
# makes a usable limit; T/cm as printed would reject nothing).""","""The gradiometer unit (as printed, T cm^-2, it is not the unit of a
# gradiometer; 9e-9 T/m, MNE's own unit, is the stricter reading and 9e-9 T/cm a hundred times laxer).""")
r("""(P2) task labels shuffled over single trials before averaging,
# the words of the Methods.""","""and the "one sample" t-test of the Figure 3A legend; (P2) task labels
# shuffled over single trials before averaging, the words of the Methods. Both are run.""")
r("""#   (R6) Test: over the 78 folds (best supported, as 2.6 is the threshold given for 77 degrees of
#        freedom), or over 13 participant means.
""","""#   (R6) Test: over the 78 folds (2.6 is the threshold given elsewhere for 77 degrees of freedom), or
#        over 13 participant means (the Methods say the scores "were averaged across all folds and
#        tested against 0", and the dots and error bars of Figure 4B are participants). The Methods
#        sentence cannot be followed as written, since one average leaves nothing to test.
""")
r("""#        102 sensors, or the best sensor. The paper does not say.
""","""#        102 sensors, or the best sensor. The paper does not say. The bars of Figure 4B, as shown in
#        the Peer Review File (reply to Reviewer 2, point 3), do not all agree with the values in the
#        text. Read by eye, MCD_A is near 0.26 in auditory, 0.23 in CJ and 0.26 in TOJ blocks (text
#        0.15, 0.14, 0.13) and MCD_V near 0.14 in visual blocks (text 0.11); the other bars are within
#        about 0.02 of the text. The text's values are the targets, and the notes report the bars.
""")
r("In R1, R2, R7 and R8 no reading is best supported","In R1, R2, R6, R7 and R8 no reading is best supported")
r("""The Methods count 7 parameters
    and call the regression parameters both task dependent and task independent; 3 plus 2 per task gives
    7 and is used.""","""The Methods count 7 parameters,
    2 of them for each task, yet call the regression parameters task independent, while the Results call them
    task dependent; 3 plus 2 per task gives 7 and is used.""")
r("""    tau_V > tau_A in at least 10 of 13 but a mean is outside tolerance.""","""    tau_V > tau_A in at least 10 of 13 (a share chosen by the reader) but not all of the above is met.""")
r("""partially when two or three are. The outcome rests on that assumption, and the
    result at the top 1% and 10% is shown.""","""partially when two or three are. The outcome rests on that assumption, and the
    result at the top 1% and 10% is shown. The Discussion (paragraph 1) lists other regions for the same figure
    (posterior superior temporal sulcus, superior temporal gyrus and left superior parietal gyrus); the Results
    and the legend agree with each other and are followed.""")
r("""Partially reproduced when
    MCD_CORR is significant in both halves in one task only.""","""Partially reproduced when
    MCD_CORR is significant in both halves in one task only, or in both tasks while MCD_V is not.""")
r("""  statistics:
  - test: one sample two-sided t-test on the average in the cluster
    p: 0.05
    p_relation: "<"
    corrected: for multiple comparisons (method not named)
""","")
r("""and the correction (none, base, as the cluster is
    already chosen).""","""and the correction (the legend says corrected for multiple comparisons
    and names no method; none, base, as the cluster is already chosen).""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-31
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, the Supplementary Information with its figures, the Peer Review File and the
    Reporting Summary. The reading of Supplementary Table 1 (upper row sound) and the colours of the sequences
    were recomputed from equations 1 to 7 and Table 1 and hold.
  - Opening comment, TEXT READ. Added the source data file, which the Data availability statement names and
    which was not supplied.
  - Opening comment, PREPROCESSING. Removed the statements that one gradiometer unit makes a usable limit and
    the other would reject nothing. The paper does not say so, and it is a prediction about the data.
  - Opening comment, CLUSTER TEST. Added the "one sample" t-test of the Figure 3A legend as support for sign
    flips, and said that both permutation schemes are run.
  - Opening comment, TRF, R6. The test over 78 folds was called best supported without the Methods sentence
    that points the other way (scores "averaged across all folds and tested against 0") or the participant
    dots of Figure 4B. Both are now cited and neither reading is called best supported.
  - Opening comment, TRF, R7. Added that the MCD_A bars of Figure 4B in the Peer Review File are well above
    the values printed in the text. The targets are unchanged.
  - table1-time-constants, criterion. "Task dependent" is in the Results, not the Methods; corrected. The
    partial rule left out the case of 10 to 12 participants with all means in tolerance, and its share is now
    marked as the reader's.
  - fig3d-cluster-sources, criterion. Added that the Discussion names other regions for the same figure.
  - suppfig7-stable-across-halves, criterion. The partial rule did not cover MCD_CORR holding in both tasks
    without MCD_V; added.
  - suppfig9-sensitivity, statistics. Removed, as p < 0.05 there is the threshold that marks combinations in
    the figure, not a result. The correction named in the legend is now in the criterion.
  - Not settled, all TRF claims. Lags, ridge penalty, unit of the test and the sensors behind each printed rho
    are not in the paper. The deposited code, which a reader does not open, may fix them.
  - Not settled, fig4b-audio-localizer-mcda, fig4b-causality-mcda and fig4b-order-mcda. Why the bars of Figure 4B
    differ from the text. The final Figure 4 was not available to check.
  - Not settled, fig3a-task-cluster and suppfig4-late-cluster. The Methods report clusters at corrected p <=
    0.01 and the legends say p < 0.05; the exact p-values are not printed.
  - Not settled, fig3c-activity-predicts-causal-report and fig3c-activity-not-predict-order-report. The printed
    coefficients, uncertainties and p-values do not agree with each other, so only direction and significance
    are judged.
  - Not settled, suppfig7-stable-across-halves and suppfig8-stable-ambiguous-stimuli. The paper's figures do
    not fully show the stability its text states, so an outcome depends on how "stable" is read.
  - Not claimed. The post-hoc power of the two behavioral models (Methods, Participant details) supports the
    sample size and is not a main finding. The asymmetry named in the abstract is covered by
    corr-better-predictor-than-lag, fig4b-causality-no-mcdlag and fig4b-order-mcdlag.
"""
open(p,'w').write(s)
E
python $TMPDIR/ed.py && python tools/claims_check.py claims/lerousseau-2022.yaml paper/*.txt; git diff claims | grep -n -- "—\|rather"; git diff | sed -n 1,90p; python -c "
import yaml;d=yaml.safe_load(open('claims/lerousseau-2022.yaml'));print(len(d['claims']),[type(c) for c in d['checks'][0]['changes'] if not isinstance(c,str)])"; git status --short | grep -v '^??'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
p='claims/lerousseau-2022.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''# test and its 77 degrees of freedom; and the "one sample" t-test of the Figure 3A legend; (P2) task labels
# shuffled over single trials before averaging, the words of the Methods. Both are run. Sensor neighbours: "covariance matrix" is not explained; MNE's
''','''# test, its 77 degrees of freedom and the "one sample" t-test of the Figure 3A legend; (P2) task
# labels shuffled over single trials before averaging, the words of the Methods. Both are run.
# Sensor neighbours: "covariance matrix" is not explained; MNE's
''')
r('''# gradiometer; 9e-9 T/m, MNE's own unit, is the stricter reading and 9e-9 T/cm a hundred times laxer). The number and choice of ICA
''','''# gradiometer; 9e-9 T/m, MNE's own unit, is the stricter reading and 9e-9 T/cm a hundred times
# laxer). The number and choice of ICA
''')
open(p,'w').write(s)
E
python $TMPDIR/e2.py && python tools/claims_check.py claims/lerousseau-2022.yaml paper/*.txt; rm -rf $TMPDIR/pk $TMPDIR/m[123]* $TMPDIR/*.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The cleanup part of that command was blocked, so I'll skip it and make the two wording fixes with the edit tool.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lerousseau-2022.yaml",
 "old_string": "# test and its 77 degrees of freedom; and the \"one sample\" t-test of the Figure 3A legend; (P2) task labels\n# shuffled over single trials before averaging, the words of the Methods. Both are run. Sensor neighbours: \"covariance matrix\" is not explained; MNE's\n",
 "new_string": "# test, its 77 degrees of freedom and the \"one sample\" t-test of the Figure 3A legend; (P2) task\n# labels shuffled over single trials before averaging, the words of the Methods. Both are run.\n# Sensor neighbours: \"covariance matrix\" is not explained; MNE's\n"
}
```

```
The file claims/lerousseau-2022.yaml has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lerousseau-2022.yaml",
 "old_string": "the stricter reading and 9e-9 T/cm a hundred times laxer). The number and choice of ICA\n",
 "new_string": "the stricter reading and 9e-9 T/cm a hundred times\n# laxer). The number and choice of ICA\n"
}
```

```
The file claims/lerousseau-2022.yaml has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	# Claims for Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022), "Multisensory correlation
2	# computations in the human brain identified by a time-resolved encoding model", Nature
3	# Communications, doi:10.1038/s41467-022-29687-6, on OPENNEURO:ds003922.
...
65	# per participant, task (or localizer) and sequence.
66	# Open. Whether a baseline was subtracted (B1 none, as none is described, the reading the text best
67	# supports; B2 -200 to 0 ms). The gradiometer unit (as printed, T cm^-2, it is not the unit of a
68	# gradiometer; 9e-9 T/m, MNE's own unit, is the stricter reading and 9e-9 T/cm a hundred times
[your edit]
70	# components (a standard automatic choice from EOG and ECG). If the files are already Maxwell
71	# filtered, that step is not repeated.
72	#
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/lerousseau-2022.yaml paper/10.1038-s41467-022-29687-6.txt; git status --short | grep -v '^??'; tail -5 claims/lerousseau-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/lerousseau-2022.yaml: 36 claims, 32 quotes, 29 statistical values, 0 problems`

**The file is ready for an attempt (`ready: true`).** I checked it against the article text, the Supplementary Information with its figures, the Peer Review File and the Reporting Summary. I did not open the dataset. Every main finding has a claim, and none comes from outside this paper. I recomputed the sound/flash row assignment and the sequence colours from the model equations and Table 1, and both hold. No claim id, statement or expected value changed.

**Changes to the opening comment (shared methods)**
- **Text read:** the source data file named in the Data availability statement was not supplied, and the file now says so.
- **Preprocessing:** I removed an unsupported prediction about which gradiometer unit would reject epochs.
- **Cluster test:** I added the legend's "one sample" t-test as support for sign flips. Both permutation schemes are to be run.
- **TRF, unit of the test (R6):** testing over 78 folds was called best supported, leaving out a Methods sentence and the Figure 4B participant dots that point the other way. Neither reading is now preferred.
- **TRF, reported rho (R7):** the MCD_A bars in the Peer Review File's Figure 4B are about 0.23 to 0.26, against 0.13 to 0.15 in the text. The text values remain the targets.

**Changes by claim**
- **`table1-time-constants`:** "task dependent" is now attributed to the Results, not the Methods. I also closed a gap in the partial rule.
- **`fig3d-cluster-sources`:** the criterion now notes that the Discussion lists different regions for the same figure.
- **`suppfig7-stable-across-halves`:** the partial rule now covers MCD_CORR holding in both tasks without MCD_V.
- **`suppfig9-sensitivity`:** I removed the statistics entry, because its p < 0.05 is a marking threshold and not a result.

**Still open (recorded under `checks`)**
- The TRF lags, ridge penalty, unit of the test and sensors behind each rho are not in the paper. The code deposited with the dataset may settle them.
- The reason the MCD_A bars differ from the text is unknown, and the final Figure 4 was not available.
- The Methods report clusters at p ≤ 0.01, while the legends say p < 0.05.
- The printed single-trial coefficients, uncertainties and p-values in the two `fig3c` claims do not agree with each other.
- Supplementary Figures 7 and 8 do not fully show the stability the text claims.

Nothing was committed or pushed. A final cleanup command was blocked, so my temporary files (extracted PDF pages, scripts and a PDF library) remain in `/tmp/claude-1001`, outside the repository.

## End of run

38 turns, 3 minutes, $1.64 at API prices, result: success.
