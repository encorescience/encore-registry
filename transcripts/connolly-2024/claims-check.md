# connolly-2024 · claims-check · run 52193911000

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper claims | head -50; wc paper/*.txt claims/connolly-2024.yaml; for t in paper/*.txt; do python tools/claims_check.py claims/connolly-2024.yaml $t; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/connolly-2024.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Connolly, Piallat, Sendi, Mahmoudi, Higgins, Gutekunst, Devergnas & Gross (2024),
2	# "Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal
3	# lobe seizures", Heliyon, doi:10.1016/j.heliyon.2024.e34257, tested on DANDI:001054.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record as flattened from Europe PMC JATS (PMC11296028), in full, and
8	# the supplement mmc1.docx: Supplementary Figure 1 and Tables S1 to S5. The docx is the authors'
9	# manuscript with tracked changes; it was read with insertions kept and deletions left out, and its
10	# Methods and Results match the article. Figures 3 and 4 were read from the images in the docx.
11	# Each is there twice: the image under a tracked deletion has other significance marks and was
12	# not used. No PDF was supplied. Of the dataset, only the archive's title and description were read.
13	#
14	# Code. The paper links none. It says only that all analyses were run in SPSS v.27. Where the
15	# Methods name a procedure and no option, SPSS 27's documented default is the first reading
16	# (IBM, GENLIN, MODEL and REPEATED subcommands: normal distribution, identity link, independent
17	# working correlation, robust covariance). That the authors kept the defaults is not stated.
18	#
19	# Data the paper used. Four adult rhesus macaques.
20	#   GIN cohort: 2 males (GIN-1, GIN-2), 3 hemispheres (GIN1-R, GIN1-L, GIN2-R); two 4-contact ring
[... 795 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "^#+ |Reader",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
15:  it against the paper. Readers never see the dataset's data.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
[... 3 more lines not kept]
```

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
cd  ls -laR paper | head -40; cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); [ -n "$f" ] && sed -n '/^checks:/,$p' $f; git status --short | head
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and p
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,150p paper/*.txt | cut -c1-6000 | head -c 27000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  tail -c +26000 paper/*.txt | head -c 18500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/docx $TMPDIR/s; python3 -I - <<'E'
import zipfile,os,re
import xml.etree.ElementTree as ET
z=zipfile.ZipFile('paper/10.1016-j.heliyon.2024.e34257.supp-mmc1.docx')
T=os.environ['TMPDIR']
for n in z.namelist():
    if 'media' in n:
        open(T+'/docx/'+os.path.basename(n),'wb').write(z.read(n)); print(n,z.getinfo(n).file_size)
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
r=ET.fromstring(z.read('word/document.xml'))
rel=dict(re.findall(r'Id="(\w+)"[^>]*?Target="([^"]+)"',z.read('word/_rels/document.xml.rels').decode()))
rel.update({b:a for a,b in re.findall(r'Target="([^"]+)"[^>]*?Id="(\w+)"',z.read('word/_rels/document.xml.rels').decode())})
def txt(p,d=False):
    o=''
    for c in p:
        if c.tag==W+'del': o+='[[DEL:'+txt(c,True)+']]' if any(x.tag.endswith('}blip') for x in c.iter()) else ''
        elif c.tag==W+'t': o+=c.text or ''
        elif c.tag==W+'tab': o+='\t'
        elif c.tag.endswith('}blip'): o+='<IMG %s>'%rel.get(c.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed'))
        else: o+=txt(c,d)
    return o
b=r.find(W+'body')
L=[]
for e in b.iter():
    pass
def walk(b):
    for e in b:
        if e.tag==W+'p': L.append(txt(e))
        elif e.tag==W+'tbl':
            for row in e.iter(W+'tr'): L.append(' | '.join(' '.join(txt(p) for p in c.iter(W+'p')) for c in row.iter(W+'tc')))
        elif e.tag in(W+'sdt',W+'sdtContent',W+'ins'): walk(e)
walk(b)
t='\n'.join(L); open(T+'/s/supp.txt','w').write(t); print(len(t))
i=[m.start() for m in re.finditer(r'<IMG|Table S|Supplementary',t)]; print(i)
E
grep -n "IMG\|Table S\|Supplementary" $TMPDIR/s/supp.txt | cut -c1-300; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '266,420p' $TMPDIR/s/supp.txt; ls $TMPDIR/docx; sed -n '136,152p;178,181p' $TMPDIR/s/supp.txt | cut -c1-2500
```

```
45.	Van Nieuwenhuyse B, Raedt R, Delbeke J, Wadman WJ, Boon P, Vonck K. In search of optimal DBS paradigms to treat epilepsy: bilateral versus unilateral hippocampal stimulation in a rat model for temporal lobe epilepsy. Brain Stimul. Mar-Apr 2015;8(2):192-9. doi:10.1016/j.brs.2014.11.016



Supplement:
We noticed small fluctuation in the amplitude of the stimulation specific to the 7Hz Ring ADMES setting which might be due to some misplacement in the setting of this specific programming. The amplitude of the fluctuation was small, and it is unlikely that it might have affected the results. 

<IMG media/image7.jpeg>
Supplementary Figure 1: A. Example of stimulation artifact obtained from the GIN cohort during the 7Hz Ring ADMES stimulation (B) and during the 125 Hz Dual Ring stimulation (C). 



Table S1: Stimulation intensities used during PCN induced seizures. All numbers are in µA.

 | 7 Hz Ring ADMES | 20 Hz Dual Ring | 125 Hz Dual Ring  | 
GIN 1 - R | 400 | N.A. | 400 | 
GIN 1 - L | 300 | 800-1500 | 300 | 
GIN 2 | 100 | 800-1500 | 100 | 
 |  |  |  | 
 | 7 Hz Full ADMES | 7 Hz Ring ADMES | 31 Hz Wide Ring | 31 Hz Dual Ring
[... 153 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image6.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image7.jpeg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/s/chk.py <<'E'
import re,os,yaml,itertools
T=os.environ['TMPDIR'];main=open([f'paper/{f}' for f in os.listdir('paper') if f.endswith('.txt')][0]).read()
d=yaml.safe_load(open('claims/connolly-2024.yaml'))
C={c['id']:c for c in d['claims']}
def tab(k,sets):
    seg=main[main.index(f'Changes in seizure metrics in pre, stim, and post period for each stimulation condition in the {k} cohort. Table'):][:1500]
    out={}
    for m,nxt in(('Seizure frequency','Time spent'),('Time spent in seizure','Mean seizure'),('Mean seizure duration','Changes')):
        s=seg[seg.index(m)+len(m):]; s=s[:s.index(nxt)]
        for st in sets:
            v=re.findall(r'([\d.]+) ± [\d.]+',s[s.index(st):])[:3]
            for p,x in zip(('pre','stim','post'),v): out[m,st,p]=float(x)
    return out
G=['7 Hz Ring ADMES','20 Hz Dual Ring','125 Hz Dual Ring'];E=['7 Hz Full ADMES','7 Hz Ring ADMES','31 Hz Wide Ring','31 Hz Dual Ring']
P={}
for k,s,i in(('GIN',G,'table1-gin-seizure-metrics'),('EPC',E,'table2-epc-seizure-metrics')):
    t=P[k]=tab(k,s)
    e={}
    for x in C[i]['expected']:
        q=x['quantity'].split(', '); e[q[0][0].upper()+q[0][1:],q[1],q[2]]=x['value']; assert abs(x['tolerance']-.1*x['value'])<1e-6,x
    print(k,len(t),len(e),'mismatch',{a:(t[a],e.get(a)) for a in t if t[a]!=e.get(a)})
L=open(T+'/s/supp.txt').read().split('\n')
def sup(a,b,sw):
    m=None;st=None;o={}
    for l in L[a:b]:
        if 'frequency / min' in l:m='Seizure frequency'
        elif l.startswith('Time spent'):m='Mean seizure duration' if sw else 'Time spent in seizure'
        elif l.startswith('Mean seizure'):m='Time spent in seizure' if sw else 'Mean seizure duration'
        c=[x.strip() for x in l.split('|')]
        if len(c)>=5 and '±' in l:
            st=c[0] or st
            for p,x in zip(('pre','stim','post'),c[2:5]):o.setdefault((m,st,p),[]).append(float(x.split('±')[0]))
        elif len(c)>=5 and c[0]: st=c[0]
    return o
for k,o in(('GIN',sup(311,355,False)),('EPC',sup(370,430,True))):
    for st in dict.fromkeys(a[1] for a in P[k]):
        ks=[a for a in P[k] if a[1]==st and a in o]
        n=len(o[ks[0]])
        un=[a for a in ks if abs(sum(o[a])/n-P[k][a])>.1*P[k][a]]
        best=None
        for w in itertools.product(range(3,15),repeat=n):
            r=[abs(sum(x*y for x,y in zip(w,o[a]))/sum(w)/P[k][a]-1) for a in ks]
            s=sorted(r)[len(r)//2]*10+sum(min(x,.05) for x in r)
            if best is None or s<best[0]:best=(s,w,{'%s %s'%(a[0][:4],a[2]):round(x,3) for a,x in zip(ks,r) if x>.03})
        print(k,st,'unweighted outside 10%:',[(a[0][:4],a[2],round(sum(o[a])/n,3),P[k][a]) for a in un],'\n   best weights',best[1],'residual>3%',best[2])
E
python $TMPDIR/s/chk.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image3.jpeg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image5.jpeg"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/s/ed.py <<'E'
p='claims/connolly-2024.yaml'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# header
r("""The value of a cell in Tables 1 and
#   2 is mean and std; the paper does not say over what, and the readings are given in the table
#   claims.
""","""The value of a cell in Tables 1 and
#   2 is mean and std; the paper does not say over what. Tables S3 and S5 show that it is the
#   blocks of a setting pooled (see the table claims).
""")
r("""#   significant at p < 0.05.
#   Setting test (Methods, Statistics; Table S4). One between-groups ANOVA per cohort, metric and
#   period, with stimulation setting as the factor and the block as the unit, p < 0.05.
""","""#   significant at p < 0.05. A claim of a difference is not reproduced when its comparison is not
#   significant in the stated direction.
#   Setting test (Methods, Statistics; Table S4). One between-groups ANOVA per cohort, metric and
#   period, with stimulation setting as the factor, p < 0.05. The paper does not state the unit;
#   the block is used (see the setting claims).
""")
r("""# Tolerances. The std the paper prints are spreads over blocks, wider than the effects claimed, and
# would let any result pass; 10% of the reported mean is used in their place. Counts are exact.
""","""# Tolerances. The std the paper prints are wider than the effects claimed and would let nearly any
# result pass; 10% of the reported mean is used in their place. Counts are exact.
""")
# counts
r("""  criterion: Reproduced when the four counts match exactly and each setting has at least 3 blocks
    in each hemisphere it was used in (GIN1-R has no 20 Hz blocks, Table S1). Partially reproduced
    when animals and hemispheres match and sessions or blocks do not. The number of blocks per
    setting and hemisphere is reported, as the paper does not print it.
""","""  criterion: Reproduced when the four counts match exactly, 7 Hz Ring ADMES and 125 Hz Dual Ring
    have at least 3 blocks in each of the three hemispheres, and 20 Hz Dual Ring has blocks in one
    hemisphere of each animal only (GIN1-L and GIN2-R, Table S1). The sentence can be read as
    setting the minimum of 3 for 20 Hz Dual Ring too, or as exempting it; its number is reported
    and does not decide the outcome. Partially reproduced when animals and hemispheres match and
    any of the rest does not; not reproduced otherwise. The number of blocks per setting and
    hemisphere is reported, as the paper does not print it.
""")
r("""least 3 blocks in each animal. Partially reproduced when the animals match and sessions or
    blocks do not. The number""","""least 3 blocks in each animal. Partially reproduced when the animals match and any of the rest
    does not; not reproduced otherwise. The number""")
# histology
r("""  statement: Histology confirmed that the electrodes were in the hippocampus in both cohorts; in
    the EPC animals the tracts ended between 14 and 8 mm rostral to the ear bar zone, with
    substantial mechanical damage to the tissue dorsal to the hippocampus.
""","""  statement: Histology confirmed that the electrode and injection cannula were within the
    hippocampus area in the GIN cohort, and that the electrode tracts ended in the hippocampus,
    between 14 and 8 mm rostral to the ear bar zone, in both EPC animals, with substantial
    mechanical damage to the column of tissue dorsal to the hippocampus.
""")
# supp fig
i=s.index("    measure or test, and does not name the session. Open, with two"); j=s.index("- id: table1-gin-seizure-metrics")
s=s[:i]+"""    measure or test, and does not name the session. Open, with three readings of the amplitude of
    a train that the figure allows, (a) its positive peak, (b) its peak to peak range, and (c) the
    upper edge of the dense band of pulses, below the sparse larger peaks, which the dashed line
    in panels B and C marks. For each GIN session with both settings, the variation of that
    amplitude across the trains of a stim period (standard deviation over mean) is compared
    between the settings. Reproduced when, under one reading, it is larger for 7 Hz Ring ADMES in
    more than half of such sessions; not reproduced otherwise. The measure and the cut are
    conventions of this file that stand in for the visual comparison, and are recorded as a
    deviation. The note calls the fluctuation specific to 7 Hz Ring ADMES but the figure shows
    only 125 Hz Dual Ring beside it; 20 Hz Dual Ring is shown as a variant.
"""+s[j:]
# tables
r("""O4. The paper does not say what the mean and std are taken over. The readings are (a) all
    blocks of a setting pooled, as the phrase combined data and the per-hemisphere std of Table S3
    suggest; (b) the hemisphere means. Reproduced when, under one combination of readings, all 27
""","""O4. The paper does not say what the mean and std are taken over. All blocks of a setting are
    pooled, as "Combining the data from all three hemispheres" (Results, first section, paragraph
    2) says and Table S3 supports. The plain average of its hemisphere means for 125 Hz Dual Ring
    is 10.12, 9.46 and 10.05 s/min in seizure, against 9.08, 8.54 and 9.08 in Table 1, while one
    set of weights per hemisphere gives all three. The mean of hemisphere means is shown as a
    variant and does not decide the outcome. Reproduced when, under one combination of O3 and O4,
    all 27
""")
r("""O4. The paper does not say what the mean and std are taken over. The readings are (a) all
    blocks of a setting pooled, as the phrase combined data and the per-animal std of Table S5
    suggest; (b) the animal means. Reproduced when, under one combination of readings, all 36
""","""O4. The paper does not say what the mean and std are taken over. All blocks of a setting are
    pooled, as "With the combined data" (Results, second section, paragraph 2) says and Table S5
    supports. The plain average of its two animal means for 31 Hz Dual Ring is 0.245, 0.23 and
    0.245 seizures/min, against 0.20, 0.19 and 0.21 in Table 2, while weights near 7 to 3 give
    all nine cells of that setting. The mean of animal means is shown as a variant and does not
    decide the outcome. Reproduced when, under one combination of O3 and O4, all 36
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-28
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, seizure metrics, and table1-gin-seizure-metrics, table2-epc-seizure-metrics. The criteria allowed the mean of hemisphere or animal means as a reading of Tables 1 and 2. Tables S3 and S5 rule it out (125 Hz Dual Ring time in seizure, 31 Hz Dual Ring frequency) and fit block pooling, so pooling now decides and the other is a variant. The phrase "combined data" is in the EPC section only; the GIN criterion now quotes its own sentence.
  - Header, setting test. It cited the block as the unit of the ANOVA to the Methods, which do not state a unit; it now says so, as the two setting criteria already did.
  - Header, phase test. Added that a claim of a difference is not reproduced when its comparison is not significant in the stated direction; the five criteria named only the other two outcomes.
  - Header, tolerances. It said the printed std are spreads over blocks, which the paper does not state; reworded.
  - gin-sessions-blocks. The criterion required 3 blocks per hemisphere of 20 Hz Dual Ring as well, but the sentence of the Results makes that setting an exception. Its number is now reported without deciding, and its limit to one hemisphere of each animal, which the statement gives, is tested.
  - gin-sessions-blocks, epc-sessions-blocks. The criteria gave no outcome when the counts match and the minimum of 3 blocks does not; it is now partially reproduced.
  - fig3c-fig4c-electrode-placement. The statement left out the injection cannula and gave the GIN finding as in the hippocampus, where the paper says within the hippocampus area; corrected from the Results.
  - suppfig1-ring-admes-artifact-fluctuation. Added a third reading of the train amplitude, the upper edge of the dense band that the dashed line marks in panels B and C of Supplementary Figure 1. Named the measure of variation, the cut and the not reproduced outcome as conventions of this file, and added 20 Hz Dual Ring as a variant, as the note calls the fluctuation specific to 7 Hz Ring ADMES.
  - No change to expected values or statistics. The 63 means were compared with Tables 1 and 2 by script. The 34 p-values the checker does not find are in Tables S2 and S4 of the supplement (docx), which is not in the text file, and were read there.
  - Open. The cluster and working correlation of the GEE (O1, O2) are not stated, and with the animal as cluster the overall phase test rests on two clusters; the p-values of Table S2 do not settle which was used.
  - Open. Seizures that cross a period boundary and periods with no seizure (O3, O4) are not described in the paper.
  - Open. Table 1 gives 33.96 s for the mean duration of 7 Hz Ring ADMES, stim, below all three hemisphere means of Table S3 (40.38 to 42.85). Both cannot be right; Table 1 is kept, so this cell may fail for a reason in the paper.
  - Open. The Limitations say no change in seizure pattern and no spontaneous seizures were seen between penicillin sessions. It is a remark without numbers or method, and no claim was added.
"""
open(p,'w').write(s)
E
python $TMPDIR/s/ed.py && python tools/claims_check.py claims/connolly-2024.yaml paper/*.txt | tail -1
python - <<'E'
import yaml,re,os
s=open('claims/connolly-2024.yaml').read();d=yaml.safe_load(s)
print(d['checks'][0]['ready'],[type(x).__name__ for x in d['checks'][0]['changes'] if not isinstance(x,str)],'—' in s,re.findall(r'\brather\b',s))
L=open(os.environ['TMPDIR']+'/s/supp.txt').read().split('\n')
print(sorted({x['p'] for c in d['claims'] for x in c.get('statistics',[]) if not any(re.search(r'\b%.3f\b'%x['p'],l) for l in L)}))
E
git diff --stat; git diff claims | grep '^[-+]' | sed -n 1,140p | cut -c1-140
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file is ready for an attempt (`ready: true`). I changed only `claims/connolly-2024.yaml` and did not commit.

**Checker result:** `claims/connolly-2024.yaml: 20 claims, 16 quotes, 44 statistical values, 34 problems`

All 16 quotes match word for word. The 34 problems are all p-values from supplementary Tables S2 and S4, which are not in the text file. I read them in the supplement (docx), and all 34 match. A script also confirmed that the 63 expected means and their tolerances agree with Tables 1 and 2.

**Changes, by claim**
- **`table1-gin-seizure-metrics`, `table2-epc-seizure-metrics`:** the mean of hemisphere or animal means is now only a variant. Tables S3 and S5 rule it out and fit pooling over blocks. The GIN criterion also cited a phrase that appears only in the EPC section.
- **`gin-sessions-blocks`:** the minimum of 3 blocks no longer decides for 20 Hz Dual Ring, which the paper makes an exception. The criterion now tests that this setting was used in only one hemisphere of each animal.
- **`gin-sessions-blocks`, `epc-sessions-blocks`:** the criteria now give an outcome when the counts match but the block minimum fails.
- **`fig3c-fig4c-electrode-placement`:** the statement now includes the injection cannula and uses the paper's "within the hippocampus area" for GIN.
- **`suppfig1-ring-admes-artifact-fluctuation`:**
  - Added the amplitude reading that the figure's dashed line marks.
  - Labelled the variation measure and cut as this file's conventions.
  - Added a not-reproduced outcome and a 20 Hz variant.
- **Opening comment:**
  - The ANOVA unit is no longer attributed to the Methods, which do not state one.
  - The printed standard deviations are no longer described as spreads over blocks.
  - Claims of a difference now have an explicit not-reproduced outcome.

Each main finding has a claim, and every claim comes from this paper.

**What remains open**
- The paper does not state the cluster or working correlation of its phase test (GEE). With the animal as cluster, the overall test rests on only two clusters.
- The paper does not say how it treats seizures that cross a period boundary, or periods with no seizure.
- Table 1 gives a mean duration of 33.96 s for 7 Hz Ring ADMES during stimulation, below all three hemisphere means in Table S3 (40.38 to 42.85 s). Table 1 is kept, so that cell may fail because of an error in the paper.
- The Limitations remark that seizure patterns did not change between sessions has no numbers or method, so I added no claim for it.

## End of run

18 turns, 2 minutes, $1.10 at API prices, result: success.
