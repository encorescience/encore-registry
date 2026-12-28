# cano-astorga-2023 · claims-check · run 52163340955

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*.txt; grep -n -A60 'Reader' docs/protocol.md | head -200; for f in paper/*.txt; do python tools/claims_check.py claims/cano-astorga-2023.yaml "$f"; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/cano-astorga-2023.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Cano-Astorga, Plaza-Alonso, DeFelipe & Alonso-Nanclares (2023), Cerebral Cortex,
2	# "3D synaptic organization of layer III of the human anterior cingulate and temporopolar
3	# cortex", doi:10.1093/cercor/bhad232, on EBRAINS dataset b3v0-4d8 (doi:10.25493/B3V0-4D8).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the full text as served by PubMed Central (PMC10472499, open access JATS flattened
8	# to text), in paper/10.1093-cercor-bhad232.txt, with its Methods, Results and legends, and the
9	# supplement: Supplementary Tables 1 to 6 (docx) and the legends of Supplementary Figures 1 to 6,
10	# with the pages of Supplementary Figures 2, 3 and 5 read as images. The images of the main
11	# figures were not available, so the percentages and counts printed only inside Figure 9 (spines by
12	# number and type of synapses) were not read. The percentages of Figure 8 were recomputed from
13	# the counts of Supplementary Table 5 and agree with the ranges in the text. The paper links no
14	# analysis code. Software named: EspINA 2.9.12 (reconstruction, SAS, counting frame), GraphPad
15	# Prism 9.00, R with Spatstat, VassarStats (online).
16	#
17	# The dataset's archive title is "3D ultrastructural study of synapses using FIB/SEM in the Human
18	# Cortex (Brodmann's areas 24 and 38)"; its description speaks of 27 image stacks from 3
19	# autopsies. The Data Availability statement cites its DOI. Nothing else of the dataset was seen,
20	# apart from the first entries of its file list, met while looking up that description.
[... 880 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 100,330p docs/protocol.md; ls -la paper; git log -3 --stat | head -30
```

**Agent calls Bash**

```bash
cut -c1-9000 paper/10.1093-cercor-bhad232.txt | sed -n 1,230p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 231,436p paper/10.1093-cercor-bhad232.txt
```

Result: not kept, because it reads the paper's text.

```
numbers the attempt must match, with tolerances, stay in `expected`.
     Record only tests whose result is the finding. A significance threshold
     used to select or count units, cells or pairs ("238 of 288 neurons were
     better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
     interval, or the stated spread); otherwise 10% of the reported value.
     For a reported range ("2 to 13%"), the claim holds inside the range
     widened by 10% of each bound. Give the reason for any other tolerance.
   - `criterion`: how the claim will be judged, for any claim that is not
     settled by its expected values alone ("similar", "many", "tended to").
     It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
     form the denominator, which subset is meant), list in the criterion the
     readings the paper's text plausibly allows, before the analysis. The
     claim is reproduced if the result matches under any of them. The
     notebook shows every reading, the notes say which ones match, and the
     ambiguity is recorded as a deviation.
[... 258 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhad232.txt",
 "offset": 14,
 "limit": 216
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhad232.txt",
 "offset": 231,
 "limit": 90
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import zipfile,re,sys
import xml.etree.ElementTree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def tx(e): return ''.join(t.text or '' for t in e.iter(W+'t'))
for f in sys.argv[1:]:
    print('=====',f[-45:])
    b=E.fromstring(zipfile.ZipFile(f).read('word/document.xml'))[0]
    for c in b:
        if c.tag==W+'tbl':
            for r in c.iter(W+'tr'): print(' | '.join(tx(x) for x in r.findall(W+'tc')))
        else:
            if tx(c): print(tx(c))
E
python -I $TMPDIR/d.py paper/*table_[123]*.docx
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -I $TMPDIR/d.py paper/*table_[456]*.docx paper/*data_bhad232.docx; which pdftotext pdftoppm; for i in 1 2 3 4 5 6; do echo "== $i"; pdftotext -layout paper/*figure_${i}_*.pdf - | head -40; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/df33e13b-b870-4260-9322-1c6758aac7e1/tool-results/b5gdy89pw.txt",
 "offset": 36
}
```

```
36	===== orga_et_al_supplementary_table_5_bhad232.docx
37	Cortical area | Case | Type of synapse | Synapses on complete spines | Synapses on incomplete spines | Synapses on spine necks | Synapses on dendritic shafts with spines | Synapses on dendritic shafts without spines | Total synapses
38	BA24 | AB2 | AS | 28.66%  | 43.65% | 0.98% | 15.31% | 11.40% | 100%
39	 |  |  | (88) | (134) | (3) | (47) | (35) | (307)
40	 |  | SS | 7.69% | 7.69% | 3.85% | 42.31% | 38.46% | 100%
41	 |  |  | (2) | (2) | (1) | (11) | (10) | (26)
42	 | AB3 | AS | 50.77% | 24.74% | 1.02% | 13.78% | 9.69% | 100%
43	 |  |  | (199) | (97) | (4) | (54) | (38) | (392)
44	 |  | SS | 25.71% | 8.57% | 5.71% | 37.14% | 22.86% | 100%
45	 |  |  | (9) | (3) | (2) | (13) | (8) | (35)
46	 | AB7 | AS | 51.46% | 20.63% | 1.04% | 13.75% | 13.13% | 100%
47	 |  |  | (247) | (99) | (5) | (66) | (63) | (480)
48	 |  | SS | 4.55% | 0.00% | 18.18% | 18.18% | 59.09% | 100%
49	 |  |  | (1) | (0) | (4) | (4) | (13) | (22)
50	 | All | AS | 45.29%(534) | 27.99(330) | 1.02%(12) | 14.16%(167) | 11.5 4%(136) | 100%(1,179)
51	 |  | SS | 14.46%(12) | 6.02%(5) | 8.43%(7) | 33.73%(28) | 37.35%(31) | 100%(83)
52	vBA38 | AB2 | AS | 36.00% | 41.83% | 0.17% | 9.83% | 12.17% | 100%
53	 |  |  | (216) | (251) | (1) | (59) | (73) | (600)
54	 |  | SS | 7.69% | 7.69% | 3.85% | 53.85% | 26.92% | 100%
55	 |  |  | (2) | (2) | (1) | (14) | (7) | (26)
[... 330 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhad232.txt",
 "offset": 320,
 "limit": 60
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A25 '^checks:' claims/a[b-n]*.yaml | head -60; python -c "import scipy;print(scipy.__version__)"
```

```
Exit code 1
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
claims/abadchi-2020.yaml-924-  - fig2s5-unrestrained-lfp, the criterion put M2 in the somatomotor subnetwork, but Figure 2C i does not,
claims/abadchi-2020.yaml-925-    and the legend counts four regions of the five plotted; both sets are now readings.
claims/abadchi-2020.yaml-926-  - fig2s2e-intervals-not-poisson, the detection joins SWRs under 50 ms apart, so the first bin is empty by
claims/abadchi-2020.yaml-927-    construction; residuals are now taken from 50 to 250 ms.
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E 'mann|MW|EBRAINS|13140|25493|bhab120|abbrev' paper/*.txt | cut -c1-600; sed -n 380,400p paper/*.txt | cut -c1-900
python -c "import fitz" ; python -c "import pypdf"; python -c "import PIL"; which mutool gs convert uv pip Rscript; python -c "import numpy;print('np')"
cat > $TMPDIR/s.py <<'E'
import math
def gammq(a,x):
    if x<a+1:
        s=t=1/a;n=a
        while abs(t)>1e-15*abs(s): n+=1;t*=x/n;s+=t
        return 1-s*math.exp(-x+a*math.log(x)-math.lgamma(a))
    b=x+1-a;c=1e300;d=1/b;h=d
    for i in range(1,500):
        an=-i*(i-a);b+=2;d=1/(an*d+b);c=b+an/c;h*=d*c
    return h*math.exp(-x+a*math.log(x)-math.lgamma(a))
def chi(t):
    R=[sum(r) for r in t];C=[sum(c) for c in zip(*t)];N=sum(R)
    x=sum((t[i][j]-R[i]*C[j]/N)**2/(R[i]*C[j]/N) for i in range(len(R)) for j in range(len(C)))
    d=(len(R)-1)*(len(C)-1);return round(x,2),d,gammq(d/2,x/2)
def p(n,t):print(n,chi(t))
p('asss',[(95,1335),(85,1544),(145,2279),(83,1129)])
h=[864,1155,1675,793];n=[12,9,18,13];s=[303,328,516,259]
p('target3',list(zip(h,n,s)));p('target3 noBA21',list(zip(h,n,s))[:3])
p('spine/shaft',[(a+b,c) for a,b,c in zip(h,n,s)])
p('head/shaft',list(zip(h,s)))
five=[(534,330,12,167,136),(592,563,9,167,161),(809,866,18,279,237),(586,207,13,135,124)]
p('five',five);p('noincomplete',[(a,c,d,e) for a,b,c,d,e in five])
sh=[(1083,252),(1269,274),(1917,360),(869,260)]
p('shape4',sh)
for i,k in enumerate(['BA24','vBA38','dBA38']):p('BA21 v '+k,[sh[3],sh[i]])
p('BA21 v pooled',[sh[3],tuple(map(sum,zip(*sh[:3])))]);p('shape no21',sh[:3])
p('allshapes',[(1083,156,78,18),(1269,175,68,31),(1917,229,95,36),(869,195,49,16)])
v=[(8584,1208,408),(8241,628,321),(11103,1010,387),(7667,778,255)]
p('cell',[(b,a+c) for a,b,c in v])
for i in (1,2,3):p('cell24v',[(b,a+c) for a,b,c in (v[0],v[i])])
def kw(g):
    al=sorted(x for q in g for x in q);r=lambda x:(al.index(x)+1+len(al)-al[::-1].index(x))/2
    N=len(al);H=12/(N*(N+1))*sum(sum(map(r,q))**2/len(q) for q in g)-3*(N+1);return H,gammq((len(g)-1)/2,H/2)
print('kw corr',kw([(814,856,864),(789,834,842),(753,778,685),(760,857,839)]),'unc',kw([(757,796,802),(733,775,782),(700,723,637),(737,831,814)]))
for k,c in dict(BA24=(757,796,802),v=(733,775,782)).items():pass
for a in [(82.76,86.72,83.63),(85.19,92.71,91.23),(85.89,90.14,90.65),(88.31,90.26,86.71),(11.32,11.41,12.91),(10.32,3.61,6.45),(10.69,7.43,6.47),(9.85,6.87,9.58)]:print(round(sum(a)/3,2))
print('pooled',[[round(100*x/sum(r),2) for x in r] for r in v])
for r in five: print([round(100*x/sum(r),2) for x in r])
for c,u in [(134358,126632),(4109,3960),(131073,121898),(89839,83551),(133931,124556),(119498,111133),(845,785),(821,797)]:print(c,u,round(u/c,4))
ss=[(12,5,7,28,31),(8,11,4,41,18),(14,12,8,62,45),(6,3,4,37,28)]
for a,b in zip(five,ss):
    N=sum(a)+sum(b);print(N,'ASneck',round(100*a[2]/N,2),'SShead',round(100*(b[0]+b[1])/N,2),'SSneck',round(100*b[2]/N,2),'SSshaft',round(100*(b[3]+b[4])/N,2))
E
python $TMPDIR/s.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhad232.supp-supplementary_figure_4_bhad232.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhad232.supp-supplementary_figure_2_bhad232.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhad232.supp-supplementary_figure_5_bhad232.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/cano-astorga-2023.yaml'
s=open(p,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r('''# corrected value = uncorrected x factor for areas and densities, and frame volume = uncorrected
# / 0.90. Table 1 prints''','''# corrected value = uncorrected / factor for volumes, areas and distances, and corrected density =
# uncorrected x 0.90, as the printed pairs of Table 1 show. Table 1 prints''')
r('''# - SAS by target. The main text gives KW P < 0.01 in all regions; the legend''','''# - SAS by target. The main text gives KW P < 0.01, "depending on the region"; the legend''')
r('''# The Discussion also says that the SAS area of SS''','''# - SAS area of AS on complete spine heads in BA24. Supplementary Table 6 has 134,358 corrected and
#   126,632 uncorrected, a factor of 0.94; the other three regions follow 0.93.
# - SAS area of AS in BA21. Table 1 has 113,178; the case means of Supplementary Table 2 weighted by
#   their AS counts give 116,253, and the shape means of Supplementary Table 4 give 111,857. For BA24
#   and dBA38 the weighted case means give the value of Table 1 (119,498, and 77,280 against 77,265).
# - Rare targets. The text puts AS on spine necks (0.6 to 1.1%) before SS on spine heads (0.8 to
#   1.3%), but in Supplementary Table 5 SS on heads are the more frequent in BA24, vBA38 and dBA38.
# - Similar regions. The Abstract says that BA24, BA21 and vBA38 have similar synaptic size and that
#   shapes are similar in all regions; the Results find AS smaller in vBA38 than in BA24 and more
#   complex shapes in BA21. The claims follow the Results.
# - Macular share. The Discussion has 81 to 85%, which leaves out BA21 (77.0%).
# The Discussion also says that the SAS area of SS''')
r('''cell bodies exceed blood vessels. The paper does not say
    whether the regional value pools the points or averages the cases; both readings are run. It
    needs''','''cell bodies exceed blood vessels. The regional
    value is the mean of the three cases, since the neuropil means of the case rows of
    Supplementary Table 1 give its "All" rows (84.37, 89.71, 88.89 and 88.43%), while the pooled
    points give 84.16% in BA24; the pooled value is shown as a variant. It needs''')
r('''(c) neuropil, cell bodies and blood vessels over the four regions.
''','''(c) neuropil, cell bodies and blood vessels over the four regions.
    Fractions are means over cases, as in fig2c-neuropil-main-component.
''')
r('''(b) over the stacks of the region. Reproduced''','''(b) over the stacks of the region. The case
    values of Supplementary Table 2 give the SD of dBA38 under (a) and that of BA21 only under
    (b), so the table does not settle it. Reproduced''')
r('''- id: as-ss-proportion
''','''- id: ba24-ba21-vba38-similar-density
  statement: Synaptic density is similar in BA24, BA21 and vBA38.
  source: Abstract; Discussion, Synaptic density, paragraphs 1 and 3; Table 1; Figure 6
  quote: Brodmann areas 24, 21 and ventral area 38 showed similar synaptic density and synaptic size
  data: with_inputs
  depends_on:
  - table1-density-values
  criterion: A claim of absence, judged on the paper's test for density between regions, the one-way
    ANOVA with Holm-Sidak post-hoc comparisons of fig6-dba38-highest-density (Methods, Statistical
    analysis), over the four regions and all six pairs. The paper prints no p-value for these three
    pairs; the threshold of 0.05 is the one it uses for density. The unit is one mean per case, as
    the dots of Figure 6 show, and one value per stack is shown as a variant. Reproduced when the
    pairs BA24 and BA21, BA24 and vBA38, and BA21 and vBA38 all have p > 0.05; not reproduced when
    any has p < 0.05. The differences are given either way. When the BA21 recordings cannot be had,
    its per-case densities in Supplementary Table 2 (0.50, 0.44 and 0.51 per um3) stand in, and the
    notes say so. The similar synaptic size of the same sentence is not claimed here, because the
    Results report a difference between vBA38 and BA24 (table1-vba38-as-smaller-than-ba24).
- id: as-ss-proportion
''')
r('''of Supplementary Figure 2 (6 of 27 and 21 of 27); it''','''of Supplementary Figure 2 (6 of 27 and 21 of 27), which with 28 of 34 means that all seven BA21
    stacks fit; it''')
r('''tolerances are the SDs of Table 1. The uncorrected values are 785''','''tolerances are the SDs of Table 1, which are the SDs of the three case means of
    Supplementary Table 2. The uncorrected values are 785''')
r('''give p of about 0.11
    under (e), so''','''give p of about 0.11
    under (e), and 0.06 uncorrected, so''')
r('''have p > 0.05, under (c) or (d); partially''','''have p > 0.05, under (c) or (d). "The remaining
    cortical areas" may also take in dBA38 against vBA38 and BA21, which the paper does not call
    significant; those two p-values are given and do not decide. Partially''')
r('''two-sample Kolmogorov-Smirnov test of the two distributions (Methods, Statistical
    analysis;''','''two-sample Kolmogorov-Smirnov test of the two distributions. The text speaks of
    each junction "identified and 3D reconstructed in all FIB/SEM stacks", but the case means of
    Supplementary Table 2 weighted by the counts in the counting frame give the BA24 mean of Table
    1 exactly, so the synapses in the frame, pooled over cases, are used here and in the other
    claims on SAS area (Methods, Statistical analysis;''')
r('''The test behind "statistically larger" is
    not named; a Mann-Whitney test, which the abbreviation list has but the Methods do not, is
    shown as a variant.''','''The test behind "statistically larger" is
    not named at that sentence; the Methods give Kruskal-Wallis for SAS area, and the abbreviation
    list has Mann-Whitney, its equivalent for two groups. It is shown as a variant.''')
r('''    tolerance: 0.1242
''','''    tolerance: 0.1278
''')
r('''    tolerance: 0.1533
''','''    tolerance: 0.1605
''')
r('''sigma are widened by 10% of each bound. The paper''','''sigma are widened by 10% of each bound, the wider side setting the tolerance. The paper''')
r('''    Reproduced when dBA38 is lower than each of the three others with adjusted p < 0.0001;
    partially reproduced when it is lower than all with p < 0.05 for some.''','''    Whether P < 0.0001 belongs to the overall test or to each pair is not said. The readings are
    (a) overall p < 0.0001 and each pair with dBA38 at adjusted p < 0.05; (b) each pair with dBA38
    at adjusted p < 0.0001. Reproduced when dBA38 is lower than each of the three others under (a)
    or (b); partially reproduced when it is lower than all but only one or two pairs have p < 0.05.''')
r('''both are run. Reproduced when
    BA21 has the highest share, p < 0.0001 and the values are within tolerance; partially''','''both are run. The counts of Supplementary Table 3 give p of
    about 0.000006 under (c), and under (d) 0.011 against BA24, 0.0008 against vBA38 and below
    0.0001 against dBA38, so the printed bound fits (c), which decides, and (d) is shown.
    Reproduced when BA21 has the highest share, p < 0.0001 and the values are within tolerance; partially''')
r('''The three rarest classes are given beside the paper's ranges.
''','''The three rarest classes are given beside the paper's ranges and
    their order does not decide, because the paper's own counts put SS on spine heads above AS on
    spine necks in three regions.
''')
r('''which split complete from incomplete spines; the paper's own counts give p > 0.05 for the
    first and p far below 0.05 for the second, so''','''which split complete from incomplete spines. The paper's own counts give p of about 0.18
    for the three classes, 0.14 for spines against shafts and far below 0.05 for the five, so''')
r('''126,632, 121,898, 83,551 and 124,556. The legend''','''126,632, 121,898, 83,551 and 124,556, and for BA24 the two printed means do not
    differ by the area factor, so a match with either, like against like, is enough. The legend''')
r('''than
    in the other regions, and is most alike in BA21 (0.44 to 0.51 per um3).''','''than
    in the other regions, and is remarkably similar across cases in BA21 (0.44 to 0.51 per um3).''')
r('''range (highest minus lowest case) is largest in dBA38 and the two''','''range (highest minus lowest case) is largest in dBA38, with that of BA21 given beside it, and the two''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-27
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Header, shrinkage. It said corrected areas are the uncorrected ones times the factor. Table 1 shows division by the factor for areas and distances (111,133 / 0.93 = 119,498); only densities are multiplied.
  - Header, contradictions. "KW P < 0.01 in all regions" for SAS by target was not what the text says ("depending on the region"). Added five more places where the paper disagrees with itself (BA24 in Supplementary Table 6, the BA21 mean SAS area, the order of rare targets, the Abstract on similar size and shape, the Discussion's macular share).
  - fig2c-neuropil-main-component and fig2c-ba24-more-cell-bodies, criterion. Pooling or averaging was called open. The case rows of Supplementary Table 1 average to its regional neuropil values and the pooled points do not, so the mean over cases is used.
  - table1-density-values, criterion. Added that the case values fit the printed SD of dBA38 and not that of BA21, which is why the unit stays open.
  - ba24-ba21-vba38-similar-density. Added. The Abstract and Discussion give the similar density of these three regions as a main result and it had no claim.
  - suppfig2-random-distribution, criterion. Added that 21 of 27 and 28 of 34 together mean that all seven BA21 stacks fit.
  - table1-nearest-neighbour-distance, criterion. "The remaining cortical areas" has a second reading (dBA38 against vBA38 and BA21) that was not named; it is now shown and does not decide. Added the p-value from the uncorrected case means and the origin of the SDs.
  - suppfig3-as-larger-than-ss, criterion. The Results can be read as measuring every reconstructed junction; the selection by counting frame was not justified. The weighted case means of Supplementary Table 2 support it, and this is now said. The Methods do name a test for SAS area (Kruskal-Wallis), which the criterion had missed.
  - sas-lognormal, expected. The tolerances of sigma did not cover the ranges widened by 10% of each bound (0.7085 to 0.9559 for AS, 0.5849 to 0.8900 for SS); now 0.1278 and 0.1605.
  - table1-dba38-smallest-as, criterion. The paper does not say whether P < 0.0001 is the overall test or each pair; only the second was used. Both are now readings, as in supptable4-macular-as-smaller.
  - fig5d-ba21-more-complex-shapes, criterion. It did not say which test decides. The paper's own counts give p < 0.0001 over four regions and not for BA21 against BA24 or vBA38, so the test over four regions decides.
  - fig8-target-distribution, criterion. The order of the three rarest classes in the text does not hold in Supplementary Table 5; the criterion now says that it does not decide.
  - fig8-as-targets-similar, criterion. Added the p-value the paper's counts give for the three classes that decide (about 0.18), which was missing.
  - supptable6-as-on-spines-larger, criterion. Added that the two printed BA24 means do not differ by the area factor and that a match with either is enough.
  - density-varies-most-in-dba38, statement. "Most alike in BA21" was more than the paper says; now "remarkably similar", its words. The criterion gives the BA21 range.
  - Not settled, fig9-spines-single-as and fig9-ba24-more-multi-as-spines. The percentages and counts are printed only inside Figure 9, whose image is not under paper/, so neither the denominator nor the counts could be checked.
  - Not settled, table1-density-values and fig6-dba38-highest-density. Whether cases or stacks are the unit of the mean, SD and ANOVA.
  - Not settled, table1-nearest-neighbour-distance. The unit of the Kruskal-Wallis test, and which centroids count as neighbours.
  - Not settled, suppfig2-random-distribution. What counts as leaving the envelope, the edge correction and the distances tested.
  - Not settled, sas-lognormal. The fitting method, the distributions compared and the measure of fit are not given, so the outcome rests on an assumption.
  - Not settled, BA21 mean SAS area of AS. Table 1 and Supplementary Tables 2 and 4 imply three values (113,178, 116,253 and 111,857 nm2); the expected value stays that of Table 1.
'''
open(p,'w',encoding='utf8').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/cano-astorga-2023.yaml paper/10.1093-cercor-bhad232.txt; git status --short; grep -n -E '—|\brather\b' claims/cano-astorga-2023.yaml; awk 'length>101' claims/cano-astorga-2023.yaml | grep -v '^  - ' 
python - <<'E'
import yaml;d=yaml.safe_load(open('claims/cano-astorga-2023.yaml'));print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes'] if not isinstance(c,str)])
E
python - <<'E'
print((399*109290+420*151803+516*101096)/1335,(688*95178+590*79510+1001*63663)/2279,(372*116131+307*132104+450*105541)/1129,(869*79659+195*218035+49*214517+16*252169)/1129,(632*111306+477*125118+435*96187)/1544)
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I corrected `claims/cano-astorga-2023.yaml` and it is ready for an attempt (`ready: true`). I did not commit anything or look at the dataset's data.

**Checker:** `claims/cano-astorga-2023.yaml: 29 claims, 28 quotes, 16 statistical values, 0 problems`

## Changes
- **Header:**
  - The shrinkage rule was backwards for areas. Corrected areas and distances are the uncorrected ones divided by the factor; only densities are multiplied.
  - One misreading of the paper's test on area by target is fixed.
  - Five more places where the paper contradicts itself are listed.
- **`ba24-ba21-vba38-similar-density` (new):** this is a main result in the Abstract and Discussion and had no claim.
- **`fig2c-neuropil-main-component`, `fig2c-ba24-more-cell-bodies`:** regional values are means over cases, as Supplementary Table 1 shows. The file had called this open.
- **`sas-lognormal`:** the sigma tolerances did not cover the ranges widened by 10%. They are now 0.1278 and 0.1605.
- **`table1-dba38-smallest-as`:** P < 0.0001 could be the overall test or each pair. Both are now readings.
- **`fig5d-ba21-more-complex-shapes`:** the test over four regions decides, because the paper's own counts do not give P < 0.0001 for BA21 against BA24 or vBA38.
- **`table1-nearest-neighbour-distance`:** a second reading of "remaining cortical areas" is named and does not decide.
- **`suppfig3-as-larger-than-ss`:** the counting-frame selection is now justified from the tables, and the test named in the Methods is cited.
- **`density-varies-most-in-dba38`:** "most alike" is now the paper's "remarkably similar".
- **`fig8-target-distribution`:** the order of the three rarest classes does not decide, because Supplementary Table 5 contradicts the text.
- **`supptable6-as-on-spines-larger`:** the two printed BA24 means are inconsistent, so a match with either is enough.
- **Smaller notes:** I added supporting detail to `table1-density-values`, `suppfig2-random-distribution` and `fig8-as-targets-similar`.

## Still open
- **Figure 9:** its counts and percentages are printed only in the image, which is not under `paper/`. The two `fig9` claims could be checked only against the text and legend.
- **Density:** whether cases or stacks are the unit for the mean, SD and ANOVA.
- **Nearest-neighbour distance:** the unit of the test and which centroids count.
- **Spatial randomness:** what counts as leaving the envelope, the edge correction and the distances tested.
- **Log-normal fit:** the fitting method, the alternatives compared and the measure of fit are not given, so the outcome rests on an assumption.
- **BA21 mean AS area:** the tables imply three values (113,178, 116,253 and 111,857 nm²). I kept Table 1's 113,178, so a miss there may come from the paper.

## End of run

18 turns, 3 minutes, $1.57 at API prices, result: success.
