# velasquez-2024 · claims-check · run 52082929281

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims docs tools; wc paper/*.txt; python tools/claims_check.py claims/velasquez-2024.yaml paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/velasquez-2024.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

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
[... 800 more lines not kept]
```

```
1	# Claims for Velasquez et al. (2024), Frontiers in Human Neuroscience, "Music training is related to
2	# late ERP modulation and enhanced performance during Simon task but not Stroop task",
3	# doi:10.3389/fnhum.2024.1384179. Its data are in Zenodo record 22553919.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record, as the open access JATS text from Europe PMC (PMC11070544;
8	# main text, Methods, figure legends, Table 1), with both supplementary files flattened into the
9	# same text: Table_1.xlsx (Supplementary Table 1: mean and SD of every ERP measure by group, site,
10	# component and task, sheets "Comparison Waves" and "Difference waves") and Table_2.docx (tables
11	# captioned Table 2 and Table 3: hemispheric analyses at F7 and F8). No PDF was supplied, so the
12	# figures were not seen and nothing below is read from a figure.
13	#
14	# Code read. None. The paper links no code. It names BrainVision Analyzer 2.2.0 and R 4.2.1.
15	#
16	# Dataset. Only the title and description on the archive were read ("Stroop and Simon tasks in
17	# Musicians and Non-Musicians EEG dataset"; "Dataset used in Velasquez et al., 2024 recording EEG
18	# activity in musicians and non-musicians during Stroop and Simon tasks."). No data or file was
19	# looked at.
20	#
[... 668 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 420,1027p paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -ln "^checks:" claims/*.yaml | tail -3; f=$(grep -ln "^checks:" claims/*.yaml | tail -1); sed -n '/^checks:/,$p' $f; python -c "import openpyxl"
```

```
Exit code 1
claims/zhu-2026.yaml
claims/zhuang-2025.yaml
claims/zynudheen-2026.yaml
checks:
- date: 2026-12-09
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig3c-response-categories. Reading (b) of the bimodal count (18 units) was still judged against 11%, which 18 of 140 (12.9%) can never meet, so the reading could not pass. Under (b) the bimodal count is now judged against 18 units (tolerance 1.8) and the non-responsive share against about 28%.
  - fig4b-bimodal-latency. The criterion gave Tukey-Kramer on Friedman mean ranks as the paper's method; Methods 2.9.3 names only the Tukey-Kramer post hoc test. It is now the adopted reading, with Tukey-Kramer on the raw latencies as a variant.
  - fig5a-unimodal-contrast-counts. Reading (c), both sets of each of the 57 units, gives 114 contrasts and cannot give the 70 the paper reports. It is replaced by the reading the Methods allow and the file lacked, a unit and set where the unit responded to the element of that set.
  - methods-compound-responders. Added that Results 3.1 (last sentence, "a compound stimulus that included that stimulus element") favours the reading that counts only the compound containing the unit's element.
  - Open. The paper is inconsistent on the bimodal count (11% of 140 gives about 15, while Methods 2.9.4 gives 15 used plus 3 excluded) and on the unimodal contrasts (70 in Figure 5A against 57 units in Methods 2.9.4); both are carried as readings.
  - Open. The alpha kernel width, the response test (mean over 0 to 0.4 s or any crossing), the AUC window, and how the two stimulus sets enter the latency tests are not fixed by the paper; the criteria name readings.
  - Open. The thresholds for "rarely" (fig4a), phasic against tonic (fig3a), the shape comparison (fig8) and the model step amplitude and padding are this file's choices, each said so in its criterion.
  - Open. No figure was read (no renderer); Figure 4A, 5A and 5B to 5C values could not be checked against the text.
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls paper/*.txt); wc -l $f; sed -n 14,120p $f | fold -s -w 220 | head -c 27000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=$(ls paper/*.txt); sed -n 120,425p $f | fold -s -w 220 | head -c 27000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/a.py <<'E'
import csv,sys,math,re
L=open(sys.argv[1]).read().split('\n')
try:
    from scipy.stats import f as fd; sf=lambda F,a,b:fd.sf(F,a,b)
except ImportError:
    def sf(F,a,b,N=200000):
        # t tail by integration, a==1
        t=math.sqrt(F);c=math.exp(math.lgamma((b+1)/2)-math.lgamma(b/2))/math.sqrt(b*math.pi)
        n=2000;h=t/n;s=sum((1 if i in(0,n) else 4 if i%2 else 2)*(1+(i*h)**2/b)**(-(b+1)/2) for i in range(n+1))
        return 1-2*c*s*h/3
def F(m1,s1,n1,m2,s2,n2):
    g=(m1*n1+m2*n2)/(n1+n2)
    return (n1*(m1-g)**2+n2*(m2-g)**2)/(((n1-1)*s1**2+(n2-1)*s2**2)/(n1+n2-2))
print("RT Simon eff",F(44.89,16.98,11,61,17.7,12),"Stroop",F(159,53.96,11,163.1,58.5,12))
for n,(a,b,c,d) in dict(SiC=(.004,.005,.008,.007),SiI=(.005,.006,.013,.0094),StC=(.03,.02,.026,.02),StI=(.08,.05,.05,.03)).items():
    x=F(a,b,11,c,d,12);print('err',n,round(x,2),round(sf(x,1,21),4))
for n,(a,b,c,d) in dict(SiC=(390.9,43.2,391.66,56.8),SiI=(436.55,64.08,452,58.1),StC=(633.95,60.36,657.3,82.6),StI=(793.55,83.53,820.4,127.4)).items():
    x=F(a,b,11,c,d,12);print('rt',n,round(x,2),round(sf(x,1,21),4))
sheet=None;comp=None;cond='diff';D={}
for l in L:
    if l.startswith('### Sheet'): sheet=l[10:14];cond='diff'
    if not sheet: continue
    r=next(csv.reader([l])) if l else []
    if not r: continue
    if r[0] in('N1','P2','P3','N450'): comp=r[0]
    if len(r)>1 and r[1] in('Congruent','Incongruent'): cond=r[1]
    if len(r)>2 and r[1] in('mus','nm'):
        for task,o in(('Simon',1),('Stroop',20)):
            if r[o] not in('mus','nm'): o=[i for i,x in enumerate(r) if x in('mus','nm')][1]
            v=[]
            for k in range(5):
                v.append((float(r[o+2+3*k]),float(r[o+3+3*k])))
            names=['MA','PA','LAT','SL','AUC'] if sheet=='Comp' else ['PA','MA','LAT','SL','AUC']
            for nm,x in zip(names,v): D[sheet,cond,task,comp,r[o+1],nm,r[o]]=x
print(len(D))
W={'N1':(90,120),'P2':(170,240),'P3':(320,380),'N450':(450,530)}
for k in D:
    if k[-1]!='mus':continue
    a=D[k];b=D[k[:-1]+('nm',)]
    n2=12
    x=F(*a,11,*b,12);p=sf(x,1,21)
    if p<.05 or (k[0]=='Diff' and k[5]=='MA'): print(k[1:6],a,b,'F',round(x,2),'p',round(p,4), 'F11/11',round(F(*a,11,*b,11),2))
for k,(m,s) in D.items():
    if k[5]=='LAT':
        lo,hi=W[k[3]];n=11 if k[-1]=='mus' else 12
        mx=math.sqrt(max(0,(hi-m)*(m-lo))*n/(n-1))
        if s>mx+.05: print('LAT impossible in window',k[1:],m,s,'max',round(mx,1))
        for n in(11,12):
            pass
        if k[0]=='Diff' and k[-1]=='nm': print('   n fit',k[2:5],[ (n,round(m*n,3)) for n in(11,12)])
print('additivity')
for k,(m,s) in D.items():
    if k[0]=='Diff' and k[5]in('MA','PA'):
        d=D[('Comp','Incongruent')+k[2:]][0]-D[('Comp','Congruent')+k[2:]][0]
        print(k[2:],round(m,3),round(d,3),'' if abs(m-d)<.0101 else 'X')
for f_,dfs in((12.23,(21,84)),(9.14,(21,84)),(4.35,(21,84)),(4.85,(21,42)),(5.99,(21,42)),(5.92,(21,42)),(3.99,(21,42)),(6.91,(21,84)),(1.10,(21,84)),(3.05,(21,42)),(6.92,(21,)),(6.8,(21,)),(6.913,(21,)),(7.43,(21,)),(6.55,(21,)),(4.89,(21,)),(5.0,(21,)),(7.41,(21,)),(4.539,(21,)),(5.897,(21,)),(3.55,(21,)),(4.825,(21,))):
    print(f_,[(d,round(sf(f_,1,d),5)) for d in dfs])
E
python -I $TMPDIR/a.py paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/velasquez-2024.yaml';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# W
i=s.index('#   W. Peak window');j=s.index('#   S. Slope.')
s=s[:i]+'''#   W. Peak window. The Methods take peaks "within the time windows defined above", but the latencies
#      in Supplementary Table 1 cannot all come from those windows. For single-condition waves the
#      mean N450 latencies (about 419 to 474 ms) lie mostly before 450 ms, and the SDs of N100 and
#      P300 latencies are larger than any set of values inside the window can have. The same holds
#      for most N450 latencies of the difference waves (SD 46.3 and 53.3 ms at Pz in the Simon task,
#      where values from 450 to 530 ms allow at most about 42). Wider windows must have been used, and
#      none is stated. The stated windows are the test for every peak, latency and slope; a wider
#      window may be shown as a variant, with its width an assumption, and does not decide.
'''+s[j:]
r('''in the stated sense is taken (a standard choice).
''','''in the stated sense is taken (a standard choice). The supplement may have entered 0 there (the
#      low group's N100 latency at Cz, Simon, 93.8 +/- 31.8 ms, is below what the window allows on
#      the SD and fits one zero among values near 103 ms); that is shown as a variant.
''')
r("is below what the window allows on\n#      the SD and fits","has an SD the window\n#      cannot give and fits")
# M
i=s.index("#      The supplement's corrected values at midline");j=s.index('#   N. Sample of')
s=s[:i]+'''#      The supplement's corrected values for single-condition waves at midline sites are three times
#      p in two of four cases (0.045 and 0.135, 0.024 and 0.072), and at F7 and F8 in difference
#      waves four times p. So a claim that a difference exists is judged on the printed test's
#      p < 0.05, with Benjamini-Hochberg and Holm values over three sites shown beside it. A claim of
#      absence for the mean amplitude of difference waves is judged after Benjamini-Hochberg
#      correction over the three sites, which gives the printed q values, with Holm shown. Other
#      claims of absence at midline sites are judged after Holm correction over the three sites, an
#      assumption (the paper names Holm for other tests, and three times p is its first step), with
#      Benjamini-Hochberg shown. Uncorrected p are shown throughout.
'''+s[j:]
# N
i=s.index('#   N. Sample of');j=s.index('# Inconsistencies in the paper')
s=s[:i]+'''#   N. Sample of the Simon difference-wave peaks. The paper gives n = 12 and 11, F(1,21). The low
#      group's mean latencies in the Simon difference-wave table are all multiples of 1/11 ms
#      (93.8181..., 485.0909...), as if one low-training participant were missing there; in the
#      Stroop table they fit 12. Readings for peak, latency, slope and area: (N1) all 23; (N2) 22,
#      only if one low-training participant has no usable Simon peak. Which one is not said. Mean
#      amplitude is not open: at every site and component the group mean of the Simon difference wave
#      equals the incongruent mean minus the congruent mean within rounding, and the condition
#      latencies fit 12, so all 23 are used.
#
'''+s[j:]
r('''table; Cz: 4.89 printed, about 6.0 from the table.
''','''table; Cz: 4.89 printed, about 6.0 from the table. N100 mean amplitude, Simon: 6.8, 6.913 and
#     0.83 printed at Cz, Pz and Fz, about 8.0, 5.9 and 1.3 from the table; no p crosses 0.05.
#   - Simon effect over all participants: t = -3.38 is printed with p < 0.001, but gives a two-sided
#     p of about 0.003 with 22 degrees of freedom and 0.0015 with 44.
#   - Single-condition waves, Stroop. N100 latency at Fz, incongruent: "3.55, .014, .055" is printed,
#     but F = 3.55 gives p = 0.07, and the printed means and SDs (120 +/- 13.74 and 97.33 +/- 15.62)
#     give F = 13.55, p = 0.0014, which stays below 0.05 after correction. P200 area at Fz,
#     incongruent, is unmarked but its means and SDs give F of about 8.2, p = 0.009, 0.028 after Holm
#     over three sites. Both go against the paper's statement of no difference. The mark "4.825, .04"
#     for N450 latency stands at Pz, congruent, but fits the means and SDs of Cz.
#   - Section 2.3 gives mean incorrect trials of 1.82 (Simon) and 10.34 (Stroop); the error rates of
#     Table 1 over 480 congruent and 120 incongruent trials give about 4 and 21.
#   - Section 4.3 says no training-related difference in peak amplitude was observed; the Results
#     report one for the Stroop N100, which is followed here.
''')
# claims
r("    few uncorrected p below 0.05 with corrected values above it. Reproduced","""    few uncorrected p below 0.05 with corrected values above it. Section 2.4.2 speaks of analyses
    "across musical training level and congruence condition"; the supplement's F values are those of
    the one-way test within a condition (4.539 for the Stroop congruent P200 area at Fz follows from
    its means and SDs), so that is the test, and a group by condition ANOVA is a variant. Reproduced""")
r("    variants. The group means are shown beside the supplement's.","""    variants. The group means are shown beside the supplement's. The supplement's own means and SDs
    give two Stroop differences at Fz on incongruent trials that survive this correction (N100
    latency, P200 area; see the opening comment), so a significant result there is to be reported as
    agreeing with the supplement and not with the Results.""")
r('''group at each site. Details G, E, M and N apply. Reproduced when, under one reading of N, p < 0.05
''','''group at each site, all 23 participants. Details G, E and M apply. Reproduced when p < 0.05
''')
r("Details G, E and N apply. Reproduced when the\n","Details G and E apply. Reproduced when the\n")
r("Details G, E, M and N apply.\n    Reproduced when, under one reading of N, p < 0.05","Details G, E and M apply,\n    with all 23 participants. Reproduced when p < 0.05")
r("at 0.05 after Holm correction over the three sites\n    (detail M). Details G and E apply.","at 0.05 after Benjamini-Hochberg correction over the\n    three sites (detail M), with Holm shown. Details G and E apply.")
r("""    0.05 after Holm correction over the three sites of one component and task (detail M). Details G, E
    and N apply, with all 23 participants (N1) as the test. Reproduced""","""    0.05 after Benjamini-Hochberg correction over the three sites of one component and task (detail M),
    with Holm shown. Details G and E apply, with all 23 participants. Reproduced""")
r('''Readings P1 and P2 of the peak are both run, and a third (P3), the
    difference between each participant's incongruent and congruent N100 peaks, which the words peak
    amplitude difference also allow. Details G, E and M apply.''','''Readings P1 and P2 of the peak are both run. The difference between
    each participant's incongruent and congruent N100 peaks is a variant that does not decide, since
    section 2.4.2 takes peaks on the difference waveform and the supplement's condition peaks do not
    give its difference-wave peaks (high group, Cz, -3.66 minus -3.36 against 0.361). Details G, E, M
    and W apply.''')
r("(detail M). Details G, E and N apply, with all 23 participants (N1) as\n    the test. The peak","(detail M). Details G, E, W and N apply, with all 23 participants (N1)\n    as the test. The peak")
r("the sample are run; details G, E and M apply.","the sample are run; details G, E, M and W apply.")
r("not with the Results.\n- id: other-lat","""not with the Results. The printed SDs are also too large for the stated window (detail W), so a
    mean outside tolerance may come from the window and is to be reported with that.
- id: other-lat""")
r("(detail M). Details G, E and N apply, with all 23 participants (N1) as the test. The verdict uses","(detail M). Details G, E, W and N apply, with all 23 participants (N1) as the test. The verdict uses")
r("the Stroop N450 peak. Details G, E and W apply.","the Stroop N450 peak and mean amplitude. Details G, E and W apply.")
r("uses P2, S1 and A1, and P1, S2 and A2 are variants. Details G, E and N apply,","uses P2, S1 and A1, and P1, S2 and A2 are variants. Details G, E, W and N apply,")
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - n100-mean-amplitude-simon, n450-mean-amplitude-simon, n100-difference-direction, p200-p300-mean-amplitude. The reading with 22 participants (N2) is removed. In Supplementary Table 1 every Simon difference-wave mean amplitude equals the incongruent minus the congruent mean within rounding, and the condition latencies fit 12 low-training participants, so nobody is missing from mean amplitude. Detail N now covers peak, latency, slope and area only.
  - n450-mean-amplitude-stroop, p200-p300-mean-amplitude. Judged after Benjamini-Hochberg in place of Holm correction, because the q values printed for difference-wave mean amplitudes are Benjamini-Hochberg values over three sites. Holm is shown. Detail M is reworded to match.
  - n100-peak-amplitude-stroop. The third reading (difference between the two condition peaks) no longer decides. Section 2.4.2 takes peaks on the difference waveform, and the supplement's condition peaks do not give its difference-wave peaks. It is kept as a variant.
  - Detail W, and the peak, latency and slope claims that now name it. The file said only single-condition waves disagree with the stated windows. The SDs of most N450 latencies in the difference waves are also too large for 450 to 530 ms, those of n450-latency-simon-pz included.
  - Detail P. Added that the supplement may have entered 0 where no peak was found, as the SD of the low group's Simon N100 latency at Cz suggests.
  - Detail M. "Mostly three times p" at midline sites is corrected to two of four cases, and Holm for the remaining claims of absence there is now called an assumption.
  - condition-waves-no-group-difference. Added the sentence of section 2.4.2 on training level and congruence condition, with the two-way ANOVA as a variant, and why the one-way test is the supplement's. Added that the supplement's own means and SDs give two differences that survive correction.
  - f7-f8-no-interactions. The supplement prints an uncorrected p of 0.01 for group by channel in the Stroop N450 mean amplitude as well as the peak; the criterion named only the peak.
  - Opening comment, inconsistencies. Added the Simon t of -3.38 against p < 0.001, the N100 Simon mean amplitude F values against the supplement, the Stroop single-condition marks, the incorrect trial counts of section 2.3 against Table 1, and section 4.3 against the Results on peak amplitude.
  - Open. The windows used for the peaks in Supplementary Table 1 are not stated and differ from those of the Methods; the stated windows are the test.
  - Open. The correction and family behind the q values of peak amplitude and latency could not be recovered. For other-peak-amplitudes the choice can matter, since the supplement's means and SDs put the Simon N100 at Cz and Pz just below 0.05 after Benjamini-Hochberg and above it after Holm.
  - Open. The start of the slope, the sign of the area, the peak rule for difference waves, the preprocessing details, the placement of participants at exactly 2 years and the Gold-MSI test are not fixed by the paper; the criteria name readings or state an assumption.
  - Open. Section 4.4 reports an association of years of training with the Simon effect and gives no test; it is read as simon-effect-group and has no claim of its own.
  - Open. No PDF was supplied, so no figure was checked.
'''
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/velasquez-2024.yaml paper/*.txt; git diff | grep '^[+-]' | head -170; grep -nE '—|–|\brather\b' claims/velasquez-2024.yaml; awk 'length>104 && !/^  - /' claims/velasquez-2024.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/velasquez-2024.yaml'));print(len(d['claims']),[type(x).__name__ for x in d['checks'][0]['changes']])"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker still passes after my edits, with 0 problems. I'm rewrapping a few over-long lines, then checking once more.

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import re,textwrap,yaml
p='claims/velasquez-2024.yaml';s=open(p).read();old=yaml.safe_load(s)
h,t=s.split('\nchecks:\n')
def f(m):
    b=m.group(0)
    if max(map(len,b.split('\n')))<=104: return b
    return textwrap.fill(' '.join(b.split()),103,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
h=re.sub(r'^  criterion: .*(?:\n    .*)*',f,h,flags=re.M)
s=h+'\nchecks:\n'+t
assert yaml.safe_load(s)==old
open(p,'w').write(s)
E
python $TMPDIR/w.py && python tools/claims_check.py claims/velasquez-2024.yaml paper/*.txt && git diff --stat -- claims
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/velasquez-2024.yaml: 21 claims, 21 quotes, 24 statistical values, 0 problems`

**Ready:** yes. The file is marked `ready: true`, and nothing was committed. The statements, sources, quotes, statistics, expected values and tolerances match the paper, and every main finding has a claim. My changes are to criteria and the opening comment.

## Changes, by claim
- **`n100-mean-amplitude-simon`, `n450-mean-amplitude-simon`, `n100-difference-direction`, `p200-p300-mean-amplitude`:** I removed the reading with 22 participants. The supplement's group means show that nobody is missing from the Simon mean amplitudes. That reading stays for peak, latency, slope and area.
- **`n450-mean-amplitude-stroop`, `p200-p300-mean-amplitude`:** these are now judged after Benjamini-Hochberg correction, which gives the q values the paper prints for mean amplitude. Holm is shown beside it.
- **`n100-peak-amplitude-stroop`:** the difference between the two condition peaks no longer decides the outcome. The Methods take peaks on the difference wave, and the supplement's numbers disagree with that reading.
- **`n450-latency-simon-pz` and the other claims on difference-wave peaks:** these now warn that the printed latency SDs are too large for the stated windows. The file had said this only of single-condition waves.
- **`condition-waves-no-group-difference`:**
  - I added the Methods sentence on congruence, with a two-way ANOVA as a variant.
  - The supplement's own means and SDs give two Stroop differences at Fz that survive correction (N100 latency and P200 area). This contradicts the paper's claim of no difference.
- **`f7-f8-no-interactions`:** I added a second uncorrected p of 0.01 in the supplement, for Stroop N450 mean amplitude.
- **Opening comment:**
  - More inconsistencies in the paper are recorded, including a Simon t of -3.38 that does not give the printed p < 0.001.
  - The notes on correction and on missing peaks are also revised.

## Still open
- The peak windows actually used are not stated. The Methods' windows are the test.
- The correction behind the q values for peak amplitude and latency could not be recovered. It could decide `other-peak-amplitudes`: from the supplement's figures, the Simon N100 at Cz and Pz passes 0.05 under Benjamini-Hochberg but not under Holm.
- The paper does not fix the slope start, area sign, peak rule, preprocessing details, placement of participants at exactly 2 years, or the Gold-MSI test. The criteria give readings or state assumptions.
- Section 4.4 reports an association between years of training and the Simon effect without a test. It is read as `simon-effect-group`.
- No PDF was supplied, so no figure was checked.

## End of run

12 turns, 3 minutes, $1.37 at API prices, result: success.
