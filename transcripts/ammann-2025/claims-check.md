# ammann-2025 · claims-check · run 52073977081

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*.txt; cat claims/ammann-2025.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/ammann-2025.yaml $f; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md; ls docs
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000
```

```
<persisted-output>
Output too large (49.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/641d0cd8-7e28-4343-8746-87c57e31e331/tool-results/b7wpeqg2q.txt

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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/ammann-2025.yaml",
 "limit": 420
}
```

```
1	# Claims for Ammann et al. (2025), "Motor Cortex Disinhibition Correlates with Olfactory
2	# Dysfunction in Parkinson's Disease", Movement Disorders, doi:10.1002/mds.30171.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the open access full text of the published article from Europe PMC (PMC12160977, JATS
8	# flattened to paper/10.1002-mds.30171.txt), with its supplement: Data S1 (Supplementary Methods and
9	# Results, s002.docx) and Tables S1 and S2 (s003.docx). Table S2 is a picture inside s003.docx, so
10	# its text is not in the .txt; it was read by eye from the picture. The main text's figures were not
11	# available as images; only their legends were read. The dataset's title and description on Zenodo
12	# were read; none of its files was opened or listed.
13	#
14	# Code: the paper links none. It says only that the MEP analysis was automated in MATLAB and the
15	# statistics were run in JASP 0.18.
16	#
17	# Data the paper used: 45 patients with early to mid-stage Parkinson's disease (PD; 17 women, 58.0
18	# +/- 10.3 years), of whom 20 were levodopa-naive, and 35 healthy controls (15 women, 57.4 +/- 12.0
19	# years). Patients were tested levodopa-naive or OFF medication for at least 12 h. For each hemisphere, EMG of
20	# the contralateral first dorsal interosseous (FDI) muscle at 5 kHz during TMS: test stimulus alone
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/ammann-2025.yaml",
 "offset": 421
}
```

```
421	    p: 0.54
422	    ci:
423	      level: 0.95
424	      low: -0.28
425	      high: 0.14
426	    n: 45 patients
427	  expected:
428	  - quantity: Pearson r, SST-12 and MDS-UPDRS-III
429	    value: -0.16
430	    tolerance: 0.28
431	  - quantity: Kendall tau, SST-12 and MDS-UPDRS-III
432	    value: -0.07
433	    tolerance: 0.21
434	  criterion: A claim of absence. SST-12 against total MDS-UPDRS-III in the 45 patients, one-tailed
435	    negative [C]. Reproduced when both BF-0 are at most 3; not reproduced when either is above 3,
436	    as in fig2d-sici-updrs-no-correlation. Whether each is below 1, as printed, is reported.
437	- id: fig4a-sici-sst12-all
438	  statement: Across all subjects, greater cortical disinhibition went with lower olfactory scores (r =
439	    -0.50 without one outlier, tau = -0.34 with it), with extreme evidence.
440	  source: Results, Correlation between Cortical Disinhibition and Olfactory Dysfunction, paragraph 1;
[... 604 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-mds.30171.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for f in paper/*.txt; do python tools/claims_check.py claims/ammann-2025.yaml $f | tail -c 3000; done; ls -la paper; grep -n '^#' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "Reader|claims file|checks:|tolerance|step 5",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
13:- The **reader** reads the paper and writes the claims file: every finding,
15:  it against the paper. Readers never see the dataset's data.
17:  understand the claims, but the claims file binds it: it cannot change a
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
30:write the claims file. The other runs are made with the
43:## Reader
69:### 3. Write the claims file
100:     numbers the attempt must match, with tolerances, stay in `expected`.
106:   - `expected`: each reported number the claim rests on, with a tolerance.
110:     widened by 10% of each bound. Give the reason for any other tolerance.
175:A second reader, in a separate run, checks the claims file against the paper:
183:the end of the file. A claims file is ready for an attempt when its last check
188:A reader is asked only when the author or a verifier believes the claims file
191:verification"). A method detail the claims file lacks is not asked: the author
193:question against the paper and decides whether the claims file is to change.
202:understand the claims, their data and their figures. The claims file still
204:criterion. A method detail the claims file lacks is taken from the paper
222:   variables that the claims file describes are in the dataset. A dataset
230:   unless an earlier one matches the claims file's description better. Say
234:   version too, and record which versions have it (step 5, `findings`): a
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 155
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
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s3 $TMPDIR/s2; echo $TMPDIR; unzip -o -q paper/*s003.docx -d $TMPDIR/s3; unzip -o -q paper/*s002.docx -d $TMPDIR/s2; find $TMPDIR/s3 $TMPDIR/s2 -path '*media*' -type f | xargs file; grep -ln '^checks:' claims/*.yaml | head -3; grep -h -A14 '^checks:' $(grep -ln '^checks:' claims/*.yaml | head -2); python -c "import PIL;print(PIL.__version__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s3/word/media/image1.png"
}
```

Result: no output.

## Prompt

[Image: original 2284x918, displayed at 2000x804. Multiply coordinates by 1.14 to map to original image.]

**Agent calls Bash**

```bash
which convert magick ffmpeg pngtopnm node; python -c "import numpy, cv2" ; python tools/claims_check.py claims/ammann-2025.yaml paper/10.1002-mds.30171.txt | grep -v 'VALUE NOT'; ls papers/datasets/ammann-2025.yaml; find $TMPDIR/s2/word $TMPDIR/s3/word -type f
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/bf.py <<'E'
from math import *
def integ(f,a,b,n=1200):
    h=(b-a)/n; return h/3*sum((1 if i in(0,n) else 4 if i%2 else 2)*f(a+i*h) for i in range(n+1))
def nct(t,df,nc):  # unnormalised in common constant
    return integ(lambda y: exp(-.5*(t*y-nc)**2-.5*df*y*y+df*log(y)) if y>0 else 0,0,2.5,200)
def tbf(t,ne,df,sgn,s=.707):
    h0=nct(t,df,0)
    f=lambda u:(lambda d:nct(t,df,d*sqrt(ne))*(1/(pi*s*(1+(d/s)**2))))(sgn*u)
    return 2*integ(f,0,4,400)/h0
def two(t,ne,df): return (tbf(t,ne,df,1)+tbf(t,ne,df,-1))/2
u=45*35/80
print('SICI 3.33',tbf(2.16,u,78,1),'SST 7.98e4',tbf(-5.6,u,78,-1),'age .24',two(.27,u,78),'gender .26',two(.46,u,78),'RMT .26 (+.49)',tbf(.49,u,78,1),'(-.49)',tbf(-.49,u,78,1),'TS .54',tbf(.92,u,78,1))
for z,n,p in((-2.42,80,3.76),(-3.77,79,134.4),(-3.76,79,138.7),(-2.02,80,1.65),(-1.84,79,1.19),(-.52,80,.2),(.34,79,.1)): print('med',z,n,p,tbf(z,n,n-1,-1))
def h(r,n,rho):
    x=(1+r*rho)/2; s=t=1.
    for k in range(80):
        t*=(.5+k)**2/((n-.5+k)*(k+1))*x; s+=t
    return (1-rho*rho)**((n-1)/2)*(1-rho*r)**(1.5-n)*s
def pear(r,n,sg,one=True):
    f=lambda a:h(r,n,sg*a)/h(r,n,0)
    m=integ(f,0,.99999); o=integ(lambda a:f(-a),0,.99999)
    return m if one else (m+o)/2
def ken(tau,n,sg,flat,one=True):
    v=(4*n+10)/(9*n*(n-1)); T=tau/sqrt(v)
    pr=(lambda a:1) if flat else (lambda a:pi/2*cos(pi*a/2))
    g=lambda a,s:exp(-.5*(T-1.5*s*a*sqrt(n))**2+.5*T*T)*pr(a)
    m=integ(lambda a:g(a,sg),0,1); return m if one else (m+integ(lambda a:g(a,-sg),0,1))/2
P=[('updrs',.15,45,1,.49,1),('sst-up',-.16,45,-1,.55,1),('all',-.5,79,-1,1.18e4,1),('pd',-.45,44,-1,35.18,1),('hc',-.5,35,-1,34.92,1),('ln',-.52,20,-1,6.96,1),('agehc',-.68,35,-1,5690,1),('agepd',-.24,45,-1,1.15,1),('sagehc',.41,35,1,3.99,0),('sagepd',.15,45,1,.29,0),
('p all n-1',-.44,78,-1,727,1),('p all n',-.44,79,-1,727,1),('p pd n-1',-.41,43,-1,15.07,1),('p pd n',-.41,44,-1,15.07,1),('p hc n-1',-.32,34,-1,2.18,1),('icf all80',-.25,80,-1,2.9,1),('icf all79',-.25,79,-1,2.9,1),('icf pd45',-.39,45,-1,12,1),('icf pd44',-.39,44,-1,12,1),('icf hc',-.14,35,-1,.45,1),('sicf all',-.08,80,-1,.27,1),('sicf pd45',-.27,45,-1,1.7,1),('sicf pd44',-.27,44,-1,1.7,1),('sicf hc',-.01,35,-1,.22,1),('latMA',.06,45,1,.26,1),('latLA',.15,45,1,.48,1)]
for a,r,n,s,p,o in P: print('r',a,r,n,'printed',p,'got %.4g'%pear(r,n,s,o))
K=[('updrs',.13,45,1,.73,1),('sst-up',-.07,45,-1,.35,1),('all',-.34,80,-1,3920,1),('pd',-.32,45,-1,41.57,1),('hc',-.3,35,-1,9.86,1),('ln',-.42,20,-1,13.91,1),('agehc',-.52,35,-1,4740,1),('sagehc',.3,35,1,4.86,0),('sagepd',.23,45,1,1.95,0),('p all n-1',-.29,79,-1,307,1),('p all n',-.29,80,-1,307,1),('p pd n-1',-.29,44,-1,17.92,1),('p hc',-.17,34,-1,1.19,1),('icf all80',-.16,80,-1,2.2,1),('icf pd45',-.24,45,-1,5.5,1),('icf hc',-.1,35,-1,.47,1),('sicf all',-.05,80,-1,.28,1),('sicf pd',-.22,45,-1,3.5,1),('sicf hc',-.03,35,-1,.27,1)]
for a,r,n,s,p,o in K: print('tau',a,r,n,'printed',p,'flat %.4g cos %.4g'%(ken(r,n,s,1,o),ken(r,n,s,0,o)))
E
python $TMPDIR/bf.py; cat papers/datasets/ammann-2025.yaml
```

```
SICI 3.33 3.3575220471082696 SST 7.98e4 80477.26020974535 age .24 0.24146668750868863 gender .26 0.2564624959403809 RMT .26 (+.49) 0.35062893441435217 (-.49) 0.16868190792235296 TS .54 0.5421805886395069
med -2.42 80 3.76 3.7614966732171427
med -3.77 79 134.4 138.66845095053904
med -3.76 79 138.7 134.44303237071136
med -2.02 80 1.65 1.6480851735837343
med -1.84 79 1.19 1.1864913846673757
med -0.52 80 0.2 0.19510922041243126
med 0.34 79 0.1 0.09688835081017029
r updrs 0.15 45 printed 0.49 got 0.494
r sst-up -0.16 45 printed 0.55 got 0.5375
r all -0.5 79 printed 11800.0 got 1.381e+04
r pd -0.45 44 printed 35.18 got 35.35
r hc -0.5 35 printed 34.92 got 37.45
r ln -0.52 20 printed 6.96 got 7.213
r agehc -0.68 35 printed 5690 got 6722
r agepd -0.24 45 printed 1.15 got 1.185
r sagehc 0.41 35 printed 3.99 got 3.723
r sagepd 0.15 45 printed 0.29 got 0.2969
r p all n-1 -0.44 78 printed 727 got 820.4
r p all n -0.44 79 printed 727 got 907.7
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/ammann-2025.yaml'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""# SICF (1.2, 1.4 and 1.6 ms), in random order.""","""# SICF (1.2, 1.4 and 1.6 ms; here the conditioning stimulus follows the test stimulus), in random order.""")
r("""ICF and SICF are
#     measured the same way (Data S1), SICF pooled over its three intervals.
""","""ICF and SICF are
#     read as measured the same way, SICF pooled over its three intervals by the weighted rule for
#     "paired-pulse measures ... pooled across ISIs" (Methods, Data Analysis). Data S1 reports one ICF
#     and one SICF value per subject and does not itself say how they are pooled or averaged.
""")
r("""#     default flat priors (uniform from -1 to 1), one-tailed or two-tailed as each claim says.
""","""#     default flat priors, one-tailed or two-tailed as each claim says. For Pearson's r the prior is
#     uniform from -1 to 1. For Kendall's tau the JASP default is the prior that a uniform Pearson
#     correlation implies for tau, density (pi/4) cos(pi tau/2), not a uniform one on tau. The
#     printed values bear this out: from tau and n in Table S2 it gives 41.6 for patients (printed
#     41.57) and 9.7 for controls (printed 9.86), where a uniform prior on tau gives 30.3 and 7.0.
""")
r("""# Table S2 has SST-12 -> SICI. Table S2 is followed.
""","""# Table S2 has SST-12 -> SICI. Table S2 is followed; (6) the RMT row of Table S2 is marked one-tailed
# (+0), but its 0.26 is what [T] gives two-tailed for t = 0.49, and one-tailed it is 0.35; (7) in the
# direct effect without the outlier, Table S2 pairs z = -3.77 with 134.4 and z = -3.76 with 138.7, where
# [D] gives 138.7 and 134.4, so one pair is exchanged and the ratio is 0.97 or 1.03; (8) the evidence in
# levodopa-naive patients is "moderate-to-strong" in the Results, "moderate-to-extreme" in the Figure 4
# legend and "strong-to-extreme" in the Abstract. The printed 7.0 and 13.9 are moderate and strong.
""") if False else None
r("""#     Table S2 has SST-12 -> SICI.""","") if False else None
r("""# Table S2 has SST-12 -> SICI. Table S2 is followed.
#
""","""# Table S2 has SST-12 -> SICI. Table S2 is followed; (6) the RMT row of Table S2 is marked one-tailed
# (+0), but its 0.26 is what [T] gives two-tailed for t = 0.49, and one-tailed it is 0.35; (7) for the
# direct effect without the outlier, Table S2 pairs z = -3.77 with 134.4 and z = -3.76 with 138.7, where
# [D] gives 138.7 and 134.4, so the z-values or the Bayes factors are exchanged and the ratio is 0.97 or
# 1.03; (8) the evidence in levodopa-naive patients is "moderate-to-strong" in the Results,
# "moderate-to-extreme" in the Figure 4 legend and "strong-to-extreme" in the Abstract. The printed 7.0
# and 13.9 are moderate and strong.
#
""")
r("""    value: 57.4
    tolerance: 5.7
    unit: years
""","""    value: 57.4
    tolerance: 5.7
    unit: years
  - quantity: share of women, patients
    value: 37.8
    tolerance: 3.8
    unit: "%"
  - quantity: share of women, controls
    value: 42.9
    tolerance: 4.3
    unit: "%"
""")
r("""One-tailed unpaired tests [T], patients higher (BF+0). Reproduced when both Bayes
    factors are below 1;""","""One-tailed unpaired tests [T], patients higher (BF+0). For RMT the two-tailed
    BF10 is shown too, since the printed 0.26 matches it and the one-tailed value would be 0.35; both
    are below 1. Reproduced when both one-tailed Bayes
    factors are below 1;""")
r("""    FDI (Figure 1 legend). Reproduced when the three""","""    FDI (Figure 1 legend). The paper does not say how the dominant hemisphere of controls was
    determined; it is taken from the deposited label or handedness. Reproduced when the three""")
r("""tau = -0.32 with it), with very strong evidence.""","""tau = -0.32 with it), with strong evidence.""")
r("""partially reproduced when both are below 1
    but one is not below 1/3; not reproduced when either is above 1. If""","""partially reproduced when both are below 1
    but at least one is not below 1/3; not reproduced when either is above 1. If""")
r("""reproduced when both are below 1 but one is not below 1/3;""","""reproduced when both are below 1 but at least one is not below 1/3;""")
r("""but one is
    out of tolerance;""","""but at least
    one is out of tolerance;""")
r("""ratios are within tolerance; partially reproduced when both lie between 1/3 and 3; not
    reproduced otherwise.
""","""ratios are within tolerance; partially reproduced when both lie between 1/3 and 3; not
    reproduced otherwise. Without the outlier Table S2 seems to exchange the two z-values or the two
    Bayes factors, so the ratio may be 1.03; that is inside the tolerance.
""")
r("""with
    only anecdotal evidence across all subjects and none in controls.""","""with
    only anecdotal evidence across all subjects and anecdotal evidence of absence in controls.""")
r("""  criterion: Subject SICF [M] against""","""  expected:
  - quantity: Pearson r, SICF and SST-12, patients
    value: -0.27
    tolerance: 0.027
  - quantity: Kendall tau, SICF and SST-12, patients
    value: -0.22
    tolerance: 0.022
  criterion: Subject SICF [M] against""")
r("""and both are above 1 in patients with at least one above 3;
""","""both are above 1 in patients with at least one above 3, and the patients' two coefficients are
    within tolerance;
""")
r("""negative; not reproduced otherwise. The coefficients are shown beside the printed ones.""","""negative; not reproduced otherwise. All six coefficients are shown beside the printed ones.""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Table S2 was read again from its picture in s003.docx. Every p-value, interval and Bayes factor recorded from it agrees; the checker's "VALUE NOT FOUND" lines are these values. The printed Bayes factors were recomputed from the printed t, z, r, tau and n to test the recipes in the header.
  - Header [C]. It gave a uniform prior from -1 to 1 for Kendall's tau as well as for Pearson's r. Data S1 says only "default flat priors", and the printed Kendall values fit the JASP default (the prior a uniform Pearson correlation implies for tau) and not a uniform prior on tau. Corrected, since it moves values near a threshold, such as the controls' 9.86.
  - Header [M]. It cited Data S1 for measuring ICF and SICF as SICI is and for pooling SICF over three intervals. Data S1 does not say so; it is now marked as a reading that rests on the pooling rule in Methods, Data Analysis.
  - Header, data the paper used. Added that in SICF the conditioning stimulus follows the test stimulus (Data S1, Transcranial magnetic stimulation), because the MEP window is timed from the test stimulus.
  - Header, disagreements inside the paper. Added (6) the RMT Bayes factor marked one-tailed with a two-tailed value, (7) the exchanged pair in the direct effect without the outlier, (8) three wordings of the evidence in levodopa-naive patients.
  - tables1-groups-matched. The statement gives the numbers of women but expected lacked them; the shares were added (Table S1, 10%).
  - tables2-rmt-test-amplitude-similar. The criterion now shows the two-tailed Bayes factor for RMT beside the one-tailed one, for disagreement (6). The verdict rule is unchanged.
  - fig2-hemispheres-similar. Named as open how the dominant hemisphere was determined, which the paper does not say.
  - fig4b-sici-sst12-patients. The statement said "very strong evidence"; Table S2 labels it strong (SED) and the Results say strong-to-extreme for the set. Now "strong".
  - fig5a-pd-not-moderator-sici-predicts-sst12, supp-facilitation-not-increased, fig5cd-indirect-effect-favours-model-1. The partial outcome covered one value missing its bound but not both; now "at least one". fig5b takes its levels from fig5a.
  - fig5cd-direct-effect-equal. Added that the ratio without the outlier may be 1.03, for disagreement (7). It is inside the tolerance.
  - supp-icf-sst12-correlation. The statement said no evidence in controls; Data S1 says anecdotal evidence of absence. Corrected.
  - supp-sicf-sst12-correlation. The statement gives the patients' r and tau but expected lacked them; added (Data S1, 10%) and required for the full outcome, as in the ICF claim.
  - Not settled. The subject terms of the ANOVAs [A], the competing terms of the regressions [R] and the standard errors of the mediation [D] are not given by the paper; the readings stay as listed.
  - Not settled. Whether the outlier was left out of the ICF and SICF correlations and moderations is not stated; the readings stay.
  - Not settled. The 9.3% of controls with anosmia matches no whole number of 35, and the lateralized MDS-UPDRS-III score is not defined.
  - Not settled. The main figures were not available as images, so the claims on them rest on the text, legends and Table S2.
"""
open(p,'w',encoding='utf-8').write(s)
E
sed -i '/if False else None/d' $TMPDIR/ed.py; grep -n '^r("""# Table S2 has' $TMPDIR/ed.py; grep -n 'SST-12 -> SICI. Table' claims/ammann-2025.yaml
```

```
20:r("""# Table S2 has SST-12 -> SICI. Table S2 is followed.
27:r("""# Table S2 has SST-12 -> SICI. Table S2 is followed.
88:# Table S2 has SST-12 -> SICI. Table S2 is followed.
```

**Agent calls Bash**

```bash
sed -i 20,26d $TMPDIR/ed.py; sed -n 14,38p $TMPDIR/ed.py; python $TMPDIR/ed.py && python tools/claims_check.py claims/ammann-2025.yaml paper/10.1002-mds.30171.txt | grep -v 'VALUE NOT'; python -c "
import yaml;d=yaml.safe_load(open('claims/ammann-2025.yaml'));print(len(d['claims']),[type(x).__name__ for x in d['checks'][0]['changes']])"; grep -n '—\|rather' claims/ammann-2025.yaml; git status --short; git diff | grep '^[-+]' | head -120
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker's result line:** `claims/ammann-2025.yaml: 30 claims, 29 quotes, 101 statistical values, 64 problems`. The line was the same before and after my edits.

All 64 problems are "VALUE NOT FOUND" for p-values and interval bounds. Those values come from Table S2, which exists only as a picture in the supplement. I read the picture and the recorded values agree with it. Every quote was found word for word.

I also recomputed the printed Bayes factors for t-tests, correlations and mediation from the paper's own printed statistics, to test the methods in the header.

**Changes to the header**
- **Kendall's tau prior:** the file gave a uniform prior on tau. The printed values fit JASP's default instead: for patients it gives 41.6 (printed 41.57), while a uniform prior gives 30.3.
- **ICF and SICF:** how these are pooled was credited to Data S1, which doesn't say. It is now marked as a reading based on the main Methods. I also added that in SICF the conditioning stimulus comes after the test stimulus.
- **Disagreements inside the paper:** I added three:
  - The RMT Bayes factor is labelled one-tailed, but its value is two-tailed.
  - Two z-values or Bayes factors look swapped in the direct effect without the outlier.
  - The evidence in levodopa-naive patients is worded three different ways.

**Changes by claim**
- **`tables1-groups-matched`:** added the expected shares of women.
- **`tables2-rmt-test-amplitude-similar`:** the two-tailed RMT value is now shown as well; the verdict rule is unchanged.
- **`fig2-hemispheres-similar`:** how the dominant hemisphere was determined is now named as open.
- **`fig4b-sici-sst12-patients`:** "very strong" evidence is now "strong", as Table S2 labels it.
- **`fig5a-pd-not-moderator-sici-predicts-sst12`, `fig5cd-indirect-effect-favours-model-1`, `supp-facilitation-not-increased`:** closed a gap in the "partially reproduced" rule. The `fig5b` claim follows `fig5a`.
- **`fig5cd-direct-effect-equal`:** noted that the ratio may be 1.03, which is within tolerance.
- **`supp-icf-sst12-correlation`:** the statement now says "anecdotal evidence of absence" in controls.
- **`supp-sicf-sst12-correlation`:** added the patients' coefficients as expected values, now required for "reproduced".

The paper's main findings each have a claim, and none comes from another source.

**Still open**
- The paper doesn't give the ANOVA subject terms, the competing regression terms or the mediation standard errors. The file lists the possible readings.
- It doesn't say whether the outlier was left out of the ICF and SICF correlations and moderations.
- It doesn't define the lateralized MDS-UPDRS-III score.
- The 9.3% of controls with anosmia matches no whole number out of 35.
- The main figures weren't available as images, so those claims rest on the text, legends and Table S2.

**Ready:** yes, `ready: true` is recorded in the `checks` entry. Nothing was committed or pushed, and I did not look at the dataset.

## End of run

17 turns, 2 minutes, $1.17 at API prices, result: success.
