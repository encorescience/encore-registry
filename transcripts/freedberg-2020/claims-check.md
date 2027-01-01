# freedberg-2020 · claims-check · run 52887502153

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims; wc paper/*.txt; python tools/claims_check.py claims/freedberg-2020.yaml paper/*.txt; cat docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/freedberg-2020.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Freedberg et al. (2020), PLoS ONE, "Identifying site- and stimulation-specific
2	# TMS-evoked EEG potentials using a quantitative cosine similarity metric",
3	# doi:10.1371/journal.pone.0216185. Dataset OPENNEURO:ds001849.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-31, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC6957143, JATS), in
8	# paper/10.1371-journal.pone.0216185.txt, main text, Methods and figure legends. The publisher's
9	# JATS file was searched for a supplement, a code link and a correction notice, and has none. No
10	# PDF was supplied. Figures 1, 4, 5 and 6 were viewed as images from the publisher's site. Values
11	# read off a figure are marked as such. The shaded bands of Figures 5 and 6 were measured in
12	# pixels, good to about 2 ms in Figure 6 and 3 ms in Figure 5.
13	#
14	# Code read. None. The paper links no code of its own. It names the TESA extension for EEGLAB.
15	#
16	# Data the paper used. Twenty healthy volunteers (11 F, mean age 24.3 +/- 3.1 years). Monophasic
17	# single-pulse TMS (Magstim 200, 70 mm figure-of-eight coil) at resting motor threshold over left
18	# M1, left posterior parietal cortex (PPC, also "Parietal") and right dorsolateral prefrontal
19	# cortex (DLPFC). Six conditions per participant, 150 active and 50 sham pulses per site, one pulse
20	# every 5 s with 15% jitter, active before sham at each site, site order counterbalanced. Sham used
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; python tools/claims_check.py claims/freedberg-2020.yaml paper/10.1371-journal.pone.0216185.txt; echo EXIT $?; wc docs/protocol.md; grep -n -i "reader" docs/protocol.md | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/10.1371-journal.pone.0216185.txt | cut -c1-6000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/10.1371-journal.pone.0216185.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,210p docs/protocol.md; ls tools; grep -ln "kind: agent" claims/*.yaml | head -3
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(grep -l "^checks:" claims/*.yaml | head -3); echo "$f"; for x in $f; do sed -n '/^checks:/,$p' $x | head -40; done; ls figures* paper 2>/dev/null | head; git status --short | head
```

```
claims/abadchi-2020.yaml
claims/abramson-2023.yaml
claims/adams-2017.yaml
checks:
- date: 2026-12-27
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the figure images on the publisher's site (version 3). The six
    p-values the checker does not find were in the file before and are in the text as powers of ten.
  - Opening comment, M8, the length of the peri-SWR trace and whether later ripples of a bundle count as
    events of their own are open in the Methods and were not named; added, with readings.
  - fig1c-voltage-tracks-lfp, Pearson at zero lag was not marked as a choice; the paper names no
    coefficient.
  - fig1s2-emg-pupil, the 50 ms limit on zero lag was the only reading and is not in the paper; the panel
    spans 100 s, so 1 s is added as a reading. The maximum must be positive, as drawn, in place of
    the largest absolute value.
  - fig2s5-unrestrained-lfp, the criterion put M2 in the somatomotor subnetwork, but Figure 2C i does not,
    and the legend counts four regions of the five plotted; both sets are now readings.
[... 69 more lines not kept]
```

**Agent**

The text is read. The claims file relies on values read off Figures 1, 4, 5 and 6, so I'll try to view those.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/figs && cd $TMPDIR/figs && for n in 001 003 004 005 006; do curl -sSL -m 60 -o g$n.png -w "%{http_code} %{content_type} %{size_download}\n" "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0216185.g$n"; done; file *; pwd
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g001.png"
}
```

Result: no output.

## Prompt

[Image: original 3650x2084, displayed at 2000x1142. Multiply coordinates by 1.82 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g004.png"
}
```

Result: no output.

**Message**

[Image: original 3942x2094, displayed at 2000x1062. Multiply coordinates by 1.97 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g005.png"
}
```

Result: no output.

**Message**

[Image: original 2400x1610, displayed at 2000x1342. Multiply coordinates by 1.20 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g006.png"
}
```

Result: no output.

**Message**

[Image: original 3296x1696, displayed at 2000x1029. Multiply coordinates by 1.65 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g003.png"
}
```

Result: no output.

**Message**

[Image: original 3222x2172, displayed at 2000x1348. Multiply coordinates by 1.61 to map to original image.]

**Agent**

I'll measure the shaded bands independently of the file's values.

**Agent calls Bash**

```bash
cat > $TMPDIR/m.py <<'E'
import sys
from PIL import Image
import numpy as np
d=sys.argv[1]
def runs(m):
    r=[];s=None
    for i,v in enumerate(list(m)+[False]):
        if v and s is None:s=i
        if not v and s is not None:r.append((s,i));s=None
    return r
def go(f,panels,t0,t1,W):
    a=np.asarray(Image.open(d+f).convert('RGB')).astype(int);k=a.shape[1]/W
    out=[]
    for name,x0,x1,y in panels:
        ys=slice(int((y)*k),int((y+12)*k)); xs=int((x0-15)*k),int((x1+15)*k)
        s=a[ys,xs[0]:xs[1]].mean(0)
        blue=(s[:,2]-s[:,0]>25); dark=s.sum(1)<300
        # axis line: refine from bottom tick row using rough coordinates
        f2=lambda p:t0+((p+xs[0])/k-x0)/(x1-x0)*(t1-t0)
        L=[(round(f2(p)),round(f2(q))) for p,q in runs(blue)]
        D=[(round(f2(p)),round(f2(q))) for p,q in runs(dark)]
        print(name,'dark',D,'shade',L); out.append(L)
    return out
S=go('/g006.png',[('M1-PPC',98,542.5,75),('M1-DLPFC',789,1233,75),('PPC-DLPFC',1531,1975,75),('M1as',98,542.5,612),('PPCas',789,1233,612),('DLPFCas',1531,1975,612)],-100,500,2000)
go('/g005.png',[('M1',99,527,75),('PPC',758,1186,75),('DLPFC',1475,1903,75)],-200,1000,2000)
c=np.array([[any(p<=t<q for p,q in L) for t in range(0,500)] for L in S]);n=c.sum(0)
print('common',runs(n==6),'five+',runs(n>=5))
for lo in(15,16):
  w=n[lo:80];print('mean',w.mean(),'mean>0',w[w>0].mean(),'max',w.max())
f=[L[0][0] for L in S];e=[L[-1][1] for L in S];print('first',f,np.mean(f[:3]),np.mean(f[3:]),'end',e,np.mean(e),np.std(e),np.std(e,ddof=1))
E
python -I $TMPDIR/m.py $TMPDIR/figs
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/m.py", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
```

**Agent calls Bash**

```bash
python - <<'E'
import importlib.util as u
print({m:bool(u.find_spec(m)) for m in ['numpy','cv2','matplotlib','imageio']})
E
which convert magick ffmpeg pip uv
```

```
Exit code 1
{'numpy': False, 'cv2': False, 'matplotlib': False, 'imageio': False}
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
```

**Agent calls Bash**

```bash
cat > $TMPDIR/m.py <<'E'
import sys,zlib,struct,statistics as st
d=sys.argv[1]
def load(f,want,maxrow):
    b=open(f,'rb').read();p=8;z=b''
    while p<len(b):
        n,=struct.unpack('>I',b[p:p+4]);t=b[p+4:p+8]
        if t==b'IHDR':w,h=struct.unpack('>II',b[p+8:p+16])
        if t==b'IDAT':z+=b[p+8:p+8+n]
        p+=12+n
    raw=zlib.decompress(z);S=w*3;prev=bytearray(S);o={}
    for y in range(maxrow):
        q=y*(S+1);ft=raw[q];c=bytearray(raw[q+1:q+1+S])
        if ft==1:
            for i in range(3,S):c[i]=(c[i]+c[i-3])&255
        elif ft==2:
            for i in range(S):c[i]=(c[i]+prev[i])&255
        elif ft==3:
            for i in range(S):c[i]=(c[i]+(((c[i-3] if i>2 else 0)+prev[i])>>1))&255
        elif ft==4:
            for i in range(S):
                a=c[i-3] if i>2 else 0;e=prev[i];g=prev[i-3] if i>2 else 0
                r=a+e-g;pa=abs(r-a);pb=abs(r-e);pc=abs(r-g)
                c[i]=(c[i]+(a if pa<=pb and pa<=pc else e if pb<=pc else g))&255
        if y in want:o[y]=c
        prev=c
    return w,o
def runs(m):
    r=[];s=None
    for i,v in enumerate(list(m)+[False]):
        if v and s is None:s=i
        if not v and s is not None:r.append((s,i));s=None
    return r
def go(f,panels,t0,t1,k):
    want={int(P[3]*k) for P in panels};w,o=load(d+f,want,max(want)+1);out=[]
    for name,x0,x1,y in panels:
        c=o[int(y*k)];a=int((x0-15)*k);z=int((x1+15)*k)
        px=[c[3*x:3*x+3] for x in range(a,z)]
        g=lambda p:t0+((p+a)/k-x0)/(x1-x0)*(t1-t0)
        L=[(round(g(p),1),round(g(q),1)) for p,q in runs([v[2]-v[0]>25 for v in px]) if q-p>1]
        D=[(round(g(p)),round(g(q))) for p,q in runs([sum(v)<300 for v in px])]
        print(name,'dark',D,'shade',L);out.append(L)
    return out
S=go('/g006.png',[('M1-PPC',98,542.5,80),('M1-DLPFC',789,1233,80),('PPC-DLPFC',1531,1975,80),('M1as',98,542.5,617),('PPCas',789,1233,617),('DLPFCas',1531,1975,617)],-100,500,1.648)
go('/g005.png',[('M1',99,527,80),('PPC',758,1186,80),('DLPFC',1475,1903,80)],-200,1000,1.2)
n=[sum(any(p<=t<=q for p,q in L) for L in S) for t in range(500)]
print('all6',runs([v==6 for v in n]),'5+',runs([v>=5 for v in n]))
w=n[15:81];print('mean',st.mean(w),'mean>0',st.mean([v for v in w if v]),'max',max(w),'max after80',max(n[81:]))
f=[L[0][0] for L in S];e=[L[-1][1] for L in S]
print('first',f,st.mean(f[:3]),st.mean(f[3:]),'end',e,st.mean(e),st.pstdev(e),st.stdev(e))
for lo,b in((80,0),(152,0)):
    v=[min(p for p,q in L if p>lo) for L in S];print('onset after',lo,v,st.mean(v),st.pstdev(v))
E
python -I $TMPDIR/m.py $TMPDIR/figs
python - <<'E'
import statistics as s
print(s.mean([381,318,339]),s.pstdev([381,318,339]),s.stdev([381,318,339]))
E
```

```
M1-PPC dark [(-100, -100), (-1, 14)] shade [(32.3, 53.6), (88.0, 97.8), (115.8, 157.6), (207.6, 219.8), (229.7, 261.6)]
M1-DLPFC dark [(-1, 15)] shade [(122.8, 151.5), (227.0, 245.0)]
PPC-DLPFC dark [(-1, 15)] shade [(111.5, 121.3), (125.4, 135.3), (137.7, 161.5), (214.0, 232.8), (254.2, 260.7)]
M1as dark [(-100, -100), (-1, 14)] shade [(53.6, 66.7), (88.0, 102.7), (107.6, 156.8), (197.7, 216.6), (228.9, 261.6), (276.4, 285.4)]
PPCas dark [(-1, 15)] shade [(18.7, 30.2), (35.9, 72.8), (77.7, 91.7), (106.4, 161.4), (190.9, 199.9), (202.4, 217.1), (222.0, 242.5), (249.9, 263.0), (265.5, 286.8)]
DLPFCas dark [(-1, 15)] shade [(14.7, 26.2), (43.4, 74.6), (90.2, 110.7), (115.6, 156.6), (182.8, 243.5)]
M1 dark [(-1, 13)] shade [(15.4, 356.5), (358.9, 379.9)]
PPC dark [(0, 14)] shade [(15.9, 317.3)]
DLPFC dark [(-1, 13)] shade [(15.0, 288.3), (309.3, 337.4)]
all6 [(126, 136), (138, 152), (230, 233)] 5+ [(116, 122), (123, 157), (214, 217), (229, 243)]
mean 1.9545454545454546 mean>0 2.1147540983606556 max 3 max after80 6
first [32.3, 122.8, 111.5, 53.6, 18.7, 14.7] 88.86666666666666 29.0 end [261.6, 245.0, 260.7, 285.4, 286.8, 243.5] 263.8333333333333 17.20239001482707 18.844274108244832
onset after 80 [88.0, 122.8, 111.5, 88.0, 106.4, 90.2] 101.15 13.348876357206999
onset after 152 [207.6, 227.0, 214.0, 197.7, 190.9, 182.8] 203.33333333333334 14.719790155509084
346 26.19160170741759 32.07802986469088
```

**Agent**

The shading matches the file's recorded epochs. Next: the publisher's XML, for the data statement, reference 34 and any supplement, and the checker's rules on `p`.

**Agent calls Bash**

```bash
cd $TMPDIR/figs && curl -sSL -m 60 "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0216185&type=manuscript" -o a.xml -w "%{http_code}\n"; python -I - <<'E'
import re
s=open('a.xml',encoding='utf8').read()
print(len(s),'suppl',s.count('<supplementary-material'),'related',re.findall('<related-article[^>]*>',s),set(re.findall('https?://[^"<> ]+(?:github|openneuro|osf)[^"<> ]*',s)))
i=s.find('Data Availability');print(re.sub('<[^>]+>',' ',s[i:i+500]))
for n in (23,33,34):
  m=re.search(r'<ref id="pone.0216185.ref0%d">.*?</ref>'%n,s,re.S);print(n,re.sub('<[^>]+>',' ',m.group(0))[:300] if m else None)
E
cd - >/dev/null; grep -n "p_relation\|'p'\|\"p\"\|test\b\|statistics\|changes\|ready\|rather\|\.\.\." tools/claims_check.py | head -50; grep -n -A6 "statistics:" claims/a*.yaml | grep -c "p:"; ls schema* docs | head -30
```

Result: the fetched text is not kept.

**Agent**

The figure readings, data statement and references all check out. Now I'll apply the corrections.

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/claims.schema.json'));t=json.dumps(s)
i=t.find('"statistics"');print(t[i:i+1500]);i=t.find('"checks"');print(t[i:i+900])
E
cat > $TMPDIR/e.py <<'E'
p='claims/freedberg-2020.yaml';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
r('''    p: 0.05
    p_relation: "<"
''','',4)
r('''    corrected: cluster-based, 1000 permutations
''','''    corrected: cluster size above 95% of 1000 permutations; no p-value is printed for any cluster
''',4)
r('''#    the largest cluster; clusters larger than 95% of these are kept.
''','''#    the largest cluster; clusters larger than 95% of these are kept. The Methods say twice that the
#    summed quantity is the p-value, so that is the test. A sum of p-values is small when the effect
#    is strong, and the article cited for the method (reference 34, Maris and Oostenveld 2007) sums
#    the test statistic. The same test with the summed statistic is shown as a variant and does not
#    decide an outcome.
''')
r('''#    peaks near 125 to 140 ms and 230 ms.
#
# Not claimed. Figure 2 (maps from two sets of 75 trials) is a display of consistency with no
# finding stated in the Results.
''','''#    peaks near 125 to 140 ms and 230 ms.
#  - The Results say the maps stay highly similar until approximately 300 ms. In Figure 4 the six
#    maps at 300 ms differ visibly. See fig4-topographies-converge.
#  - The Conclusions say later responses become progressively more similar between conditions. The
#    Results say similarity returns to baseline by 263 ms, and Figure 6 shows it. See
#    fig6-similarity-decay and early-components-site-specific.
#  - The Results give a maximum of four comparisons overlapping before 80 ms. In Figure 6 three
#    overlap, and four only if the bands of active M1-PPC and M1 active-sham, which meet near 54 ms,
#    share a time point. See fig6-no-common-early-epoch.
#
# Not claimed. Figure 2 (maps from two sets of 75 trials) and the bottom of Figure 5 (maps from two
# sets of 50 trials of one participant) are displays of consistency with no finding stated in the
# Results.
''')
r('''    partially reproduced when only the first part holds. The value at 300 ms, where the paper says
    "approximately", is reported and not judged. The maps are shown.
''','''    partially reproduced when only the first part holds. The value at 300 ms is reported and not
    judged, because the paper says "approximately" and the maps of Figure 4 at 300 ms differ
    visibly. The maps are shown.
''')
r('''The window and the slope span are not
    in the paper and are standard choices made to hold the drop drawn in Figure 5 (peaks at
    about 125 to 140 ms, troughs at about 170 to 190 ms).''','''The window and the slope span are not
    in the paper. They are this file's choices, made to hold the drop drawn in Figure 5 (peaks at
    about 125 to 140 ms, troughs at about 170 to 190 ms), and the outcome is marked as resting on
    them.''')
r('''    comparisons have none but one of the other four has none as well. Not reproduced when either
    named comparison has one.''','''    comparisons have none but one of the other four has none as well. Not reproduced when either
    named comparison has one, or when two or more of the other four have none.''')
r('''Figure 6 gives about 1.9 and
    2.2.''','''Figure 6 gives about 1.9 and
    2.2, and a maximum of three, or four if two bands that meet near 54 ms share a time point.''')
r('''    types is that of (a) but a mean is outside its tolerance. The result''','''    types is that of (a) but a mean is outside its tolerance; not reproduced otherwise. The result''')
r('''  source: Abstract; Conclusions, paragraph 1; Figure 6
  quote: our results show that early components best reflect site and condition-specific responses to
    cortical stimulation. In contrast, later responses become progressively more similar between
    stimulation conditions
''','''  source: Abstract; Conclusions, paragraph 1; Figure 6
  quote: Only TEP components occurring before approximately 80 ms differed across stimulation sites and
    between active and sham, indicating site and condition-specific responses. ... later responses
    become progressively more similar between stimulation conditions
''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-31
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the publisher's images of Figures 1, 3, 4, 5 and 6. The shaded bands
    of Figures 5 and 6 were measured again in pixels and agree with the epochs in the opening comment
    to about 2 ms. The publisher's XML has no supplement, code link or correction.
  - fig5-repeatability-duration, fig6-common-epochs, fig6-early-similarity-by-comparison and
    fig6-m1-ppc-early-similarity, statistics. Removed p < 0.05. The 0.05 in the Methods is the threshold
    that forms clusters, and the paper prints no p-value for any result. The 95% cluster criterion
    is now given under corrected.
  - Opening comment, M5. Added that the Methods sum p-values although the article they cite sums the
    test statistic. The test stays as written, with the summed statistic as a variant that does not
    decide.
  - Opening comment, disagreements. Added three the list lacked, the maps at 300 ms in Figure 4, the
    later responses said to grow more similar although similarity ends by 263 ms, and the maximum
    of four overlapping comparisons.
  - Opening comment, not claimed. Added the maps at the bottom of Figure 5, which were not mentioned.
  - fig4-topographies-converge, criterion. The reason for not judging 300 ms now includes that the maps
    of Figure 4 differ there.
  - fig5-repeatability-drop, criterion. The search window and slope span were called standard choices.
    They are this file's own and can change the outcome, so it is now marked as resting on them.
  - fig6-early-similarity-by-comparison, criterion. Two or more of the four comparisons lacking early
    similarity had no outcome; now not reproduced.
  - fig6-no-common-early-epoch, criterion. Added the maximum that Figure 6 shows, three or four.
  - fig6-first-onset-by-comparison-type, criterion. Added the missing outcome, not reproduced otherwise.
  - early-components-site-specific, quote. The quote did not contain the 80 ms bound or the word "only"
    of the statement; the sentence of the Abstract that states both was added.
  - Not settled. Whether the authors summed p-values, as written, or the test statistic (M5).
  - Not settled. The pointwise test, the baseline value it uses, the Hjorth neighbours and the treatment
    of removed channels (O1 to O4) are not in the paper, and no code is linked. The readings are this
    file's.
  - Not settled. The components rejected by eye in the second ICA round (O5) are not reported, so the
    preprocessing cannot be repeated exactly.
  - Not settled. Which type of comparison has the 30 ms onset. The text and Figure 6 disagree, and both
    readings are kept.
  - Not settled. The 112 ms of the Discussion for active M1-DLPFC, where Figure 6 shows about 123 ms.
  - Not settled. How the latencies of 136 ms (drop) and of 90 and 196 ms (rises) were taken. The readings
    in the criteria are this file's.
'''
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/freedberg-2020.yaml paper/10.1371-journal.pone.0216185.txt; echo EXIT $?
python -c "
import yaml;d=yaml.safe_load(open('claims/freedberg-2020.yaml'));print(len(d['claims']),[type(x).__name__ for x in d['checks'][0]['changes']],d['checks'][0]['date'])"
grep -nP "—|–|\brather\b" claims/freedberg-2020.yaml; git status --short | grep -v '^??'; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
import re
p='claims/freedberg-2020.yaml';s=open(p).read()
s,n=re.subn(r'  statistics:\n  - about: (?:.*\n)+?    n: 20 participants\n','',s);assert n==4,n
a='''    fig6-m1-ppc-early-similarity, statistics. Removed p < 0.05. The 0.05 in the Methods is the threshold
    that forms clusters, and the paper prints no p-value for any result. The 95% cluster criterion
    is now given under corrected.
'''
b='''    fig6-m1-ppc-early-similarity, statistics. Removed. Each held only p < 0.05, but the 0.05 in the
    Methods is the pointwise threshold that forms clusters, and the paper prints no p-value or
    interval for any result. The test and its 95% cluster criterion stay in M5, which the criteria cite.
'''
assert s.count(a)==1;s=s.replace(a,b);open(p,'w').write(s)
E
python $TMPDIR/e2.py; python tools/claims_check.py claims/freedberg-2020.yaml paper/10.1371-journal.pone.0216185.txt; echo EXIT $?; git diff
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/freedberg-2020.yaml` is ready for an attempt (`ready: true`). I read it against the full text and the publisher's images of Figures 1, 3, 4, 5 and 6. I measured the shaded bands of Figures 5 and 6 again, and they match the file's values to about 2 ms. I did not look at the dataset.

**Checker:** `claims/freedberg-2020.yaml: 16 claims, 16 quotes, 0 statistical values, 0 problems`

No claim was added or removed, and no id, statement, expected value or tolerance changed. All the main findings have a claim, and all claims come from this paper.

**Changes by claim**
- **`fig5-repeatability-duration`, `fig6-common-epochs`, `fig6-early-similarity-by-comparison`, `fig6-m1-ppc-early-similarity`:** I removed the `statistics` entries. Each held only p < 0.05, which in the Methods is the threshold that forms clusters. The paper prints no p-value or interval for any result. The test is still described in M5.
- **`fig4-topographies-converge`:** the reason for not judging 300 ms now also says that the Figure 4 maps visibly differ there.
- **`fig5-repeatability-drop`:** the search window and slope span are now called the file's own choices, and the outcome is marked as resting on them.
- **`fig6-early-similarity-by-comparison`, `fig6-first-onset-by-comparison-type`:** I added outcomes for cases that had none.
- **`fig6-no-common-early-epoch`:** I noted that Figure 6 shows a maximum overlap of three, or four at most near 54 ms.
- **`early-components-site-specific`:** the quote now includes the Abstract sentence that states "only" and the 80 ms bound.
- **Opening comment:**
  - It now notes that the Methods sum p-values, while the method article they cite sums the test statistic. The test stays as written, and the other version is a variant that does not decide.
  - I added three places where the paper disagrees with itself, and the Figure 5 maps to the "not claimed" list.

**Still open**
- Whether the authors really summed p-values. This matters because such a sum is small when the effect is strong.
- The pointwise test, baseline value, Hjorth neighbours and handling of removed channels. The paper does not give them and links no code, so the file lists readings.
- Which components were rejected by eye in the second ICA round, so the preprocessing cannot be repeated exactly.
- Which comparison type has the 30 ms onset, since the text and Figure 6 disagree. Both readings are kept.
- The 112 ms onset for active M1-DLPFC, which Figure 6 puts near 123 ms.
- How the 136, 90 and 196 ms latencies were taken.

## End of run

25 turns, 3 minutes, $1.08 at API prices, result: success.
