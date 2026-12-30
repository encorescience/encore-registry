# gregory-2021 · claims-check · run 52685329169

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; for f in paper/*.txt; do echo "== $f"; python tools/claims_check.py claims/gregory-2021.yaml "$f"; done; grep -n -i -A60 "reader" docs/protocol.md | head -200
```

**Agent calls Read**

```json
{
 "file_path": "claims/gregory-2021.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for the paper by Gregory and colleagues (2021), "EEG alpha and theta signatures of socially and
2	# non-socially cued working memory in virtual reality", doi:10.1093/scan/nsab123.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md.
5	#
6	# TEXT READ. The version of record as served by PubMed Central (PMC9164206, open access JATS,
7	# flattened to text), with Methods and figure legends, and the supplement
8	# (scan-21-182-File002.docx: text and its figures). The images of the main figures were not
9	# supplied, so Figures 2 to 4 were read from their legends. Quotes from the supplement were
10	# checked against text extracted from the docx; they are not in the main text file. The
11	# preregistration the paper links (https://osf.io/s4rm9) was read as well.
12	#
13	# CODE. The Methods say that "analysis scripts and data are available from OpenNeuro"
14	# (ds003702). Those scripts sit inside the dataset, which a reader may not open, so they were NOT
15	# read. Where a detail is called open below, it is open in the paper, supplement and
16	# preregistration. If the deposited scripts settle it, the author follows the scripts and cites
17	# them (protocol, Reader, step 2). The OSF project https://osf.io/s9xmu holds the Unity and
18	# PsychoPy experiments, example stimuli, ERP data and the Experiment 2 data; its file list
19	# and read-me files were read, and it lists no EEG analysis script.
20	#
[... 755 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-scan-nsab123.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 144,186p docs/protocol.md; mkdir -p $TMPDIR/d; cd $TMPDIR/d; unzip -qo "$OLDPWD"/paper/*.docx; ls -la word/media; python3 -I - <<'E'
import re,html
x=open('word/document.xml',encoding='utf8').read()
x=re.sub(r'<m:t[^>]*>|<w:t[^>]*>','\x01',x)
x=x.replace('</w:p>','\n').replace('<w:tab/>','\t')
x=re.sub(r'<w:drawing.*?</w:drawing>','[IMG]',x,flags=re.S)
x=re.sub(r'<[^>]+>','',x).replace('\x01','')
open('../supp.txt','w').write(html.unescape(x));print(html.unescape(x))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la $TMPDIR/d/word/media; wc $TMPDIR/supp.txt; head -c 24000 $TMPDIR/supp.txt
```

```
total 2444
drwxr-xr-x 2 runner runner   4096 Dec 30 05:40 .
drwxr-xr-x 5 runner runner   4096 Dec 30 05:40 ..
-rw-r--r-- 1 runner runner 175493 Jan  1  1980 image1.png
-rw-r--r-- 1 runner runner 781758 Jan  1  1980 image2.png
-rw-r--r-- 1 runner runner 245576 Jan  1  1980 image3.png
-rw-r--r-- 1 runner runner  34127 Jan  1  1980 image4.png
-rw-r--r-- 1 runner runner 122815 Jan  1  1980 image5.png
-rw-r--r-- 1 runner runner 100576 Jan  1  1980 image6.emf
-rw-r--r-- 1 runner runner 127769 Jan  1  1980 image7.png
-rw-r--r-- 1 runner runner 896997 Jan  1  1980 image8.png
   72  4878 40024 /tmp/claude-1001/supp.txt

Supplementary materials for: EEG alpha and theta signatures of socially and non-socially cued working memory in virtual reality
Creation of Avatars
Four male and four female identities were created using Adobe Fuse (discontinued software), showing neutral facial expressions and wearing plain grey clothing. The avatars were given a bone structure for movement and placed in a seated position using Adobe Mixamo (www.mixamo.com) and were then loaded into Unity where the inbuilt animator was used to add head movement animations, no other movements were used, and so the avatars were rigid except for the looking movement.
Avatar rating
A separate group of participants (n = 61) viewed the Avatar stimuli online and rated them using the Godspeed ADDIN CSL_CITATION {"citationItems":[{"id":"ITEM-1","itemData":{"DOI":"10.1007/s12369-008-0001-3","ISSN":"18754791","abstract":"This study emphasizes the need for standardized measurement tools for human robot interaction (HRI). If we are to make progress in this field then we must be able to compare the results from different studies. A literature review has been performed on the measurements of five key concepts in HRI: anthropomorphism, animacy, likeability, perceived intelligence, and perceived safety. The results have been distilled into five consistent questionnaires using semantic differential scales. We report reliabili
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 $TMPDIR/supp.txt
```

```
fc2-b537-6a6822b41aaa"]}],"mendeley":{"formattedCitation":"(Gregory & Jackson, 2017)","plainTextFormattedCitation":"(Gregory & Jackson, 2017)","previouslyFormattedCitation":"(Gregory & Jackson, 2017)"},"properties":{"noteIndex":0},"schema":"https://github.com/citation-style-language/schema/raw/master/csl-citation.json"}(Gregory & Jackson, 2017). This task was presented online, thus not in 3D VR, therefore this also allows investigation of whether the effects of the non-social stick cue were due to its virtual presence.
Method
Participants 
60 participants (30 females, 30 males, mean age 28 years (SD = 9), range 18 - 57 years) were recruited online through Prolific for payment. All participants reported having normal or corrected to normal vision. Ethical approval was obtained from the Aston University Research Ethics Committee.
Apparatus and stimuli 
Stimuli were presented using PsychoPy3 through Pavlovia, an online study platform that has high timing accuracy ADDIN CSL_CITATION {"citationItems":[{"id":"ITEM-1","itemData":{"DOI":"10.7717/peerj.9414","ISSN":"2167-8359","abstract":"Many researchers in the behavioral sciences depend on research software that presents stimuli, and records response times, with sub-millisecond precision. There are a large number of software packages with which to conduct these behavioral experiments and measure response times and performance of participants. Very little information is available, however, on what timing performance they achieve in practice. Here we report a wide-ranging study looking at the precision and accuracy of visual and auditory stimulus timing and response times, measured with a Black Box Toolkit. We compared a range of popular packages: PsychoPy, E-Prime®, NBS Presentation®, Psychophysics Toolbox, OpenSesame, Expyriment, Gorilla, jsPsych, Lab.js and Testable. Where possible, the packages were tested on Windows, macOS, and Ubuntu, and in a range of browsers for the online studies, to try to identify common patterns
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150; grep -ln "^checks" claims/*.yaml | head -3; f=$(grep -ln "^checks" claims/*.yaml | head -1); [ -n "$f" ] && sed -n '/^checks/,$p' $f; ls; ls papers papers/datasets | grep -i -A2 -B2 gregory
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/gregory-2021.yaml paper/10.1093-scan-nsab123.txt $TMPDIR/supp.txt; cat papers/datasets/gregory-2021.yaml; python3 -c "
from PIL import Image
import glob
for f in sorted(glob.glob('$TMPDIR/d/word/media/*')):
  try: print(f, Image.open(f).size)
  except Exception as e: print(f,e)"
python3 -c "
from scipy import stats as s
print(2*s.t.sf(1.102,48),2*s.t.sf(1.015,48),2*s.t.sf(2.251,48))
for f,d in [(.959,48),(.398,48),(8.958,48),(.058,48),(6.196,48),(.142,48),(.011,48),(.533,48),(.005,48),(1.069,48),(.001,48),(1.589,48),(2.612,59),(2.666,59),(2.025,46),(.078,46),(3.968,46),(10.817,46),(2.773,46)]: print(f,d,round(s.f.sf(f,1,d),3),round(f/(f+d),4))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/word/media/image2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/word/media/image4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/word/media/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/word/media/image5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/word/media/image7.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import zlib,struct,sys
b=open(sys.argv[1],'rb').read();p=8;idat=b''
while p<len(b):
    n=struct.unpack('>I',b[p:p+4])[0];t=b[p+4:p+8];d=b[p+8:p+8+n];p+=12+n
    if t==b'IHDR': w,h,bd,ct,_,_,il=struct.unpack('>IIBBBBB',d)
    if t==b'IDAT': idat+=d
print(w,h,bd,ct,il); assert bd==8 and ct==6 and il==0
r=zlib.decompress(idat);s=w*4;prev=bytearray(s);out=[]
for y in range(h):
    f=r[y*(s+1)];l=bytearray(r[y*(s+1)+1:(y+1)*(s+1)])
    for i in range(s):
        a=l[i-4] if i>3 else 0;u=prev[i];c=prev[i-4] if i>3 else 0
        if f==1:l[i]=(l[i]+a)&255
        elif f==2:l[i]=(l[i]+u)&255
        elif f==3:l[i]=(l[i]+(a+u)//2)&255
        elif f==4:
            q=a+u-c;pa,pb,pc=abs(q-a),abs(q-u),abs(q-c)
            l[i]=(l[i]+(a if pa<=pb and pa<=pc else u if pb<=pc else c))&255
    prev=l;o=bytearray(b'\0')
    for x in range(w):
        A=l[4*x+3]
        for k in range(3):o.append((l[4*x+k]*A+255*(255-A))//255)
    out.append(bytes(o))
def ch(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
open(sys.argv[2],'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+ch(b'IDAT',zlib.compress(b''.join(out)))+ch(b'IEND',b''))
E
python3 $TMPDIR/w.py $TMPDIR/d/word/media/image2.png $TMPDIR/fig2.png
```

```
1378 1813 8 6 0
```

**Agent calls Bash**

```bash
python3 - <<'E'
import math
def bt(x,a,b):
    # regularized incomplete beta by continued fraction
    if x<=0:return 0.
    if x>=1:return 1.
    if x>(a+1)/(a+b+2):return 1-bt(1-x,b,a)
    l=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log(1-x))/a
    c=1.;d=1-(a+b)*x/(a+1);d=1/d;h=d
    for m in range(1,300):
        n=m*(b-m)*x/((a+2*m-1)*(a+2*m));d=1/(1+n*d);c=1+n/c;h*=c*d
        n=-(a+m)*(a+b+m)*x/((a+2*m)*(a+2*m+1));d=1/(1+n*d);c=1+n/c;h*=c*d
    return l*h
p=lambda F,d:bt(d/(d+F),d/2,.5)
print('t',p(1.102**2,48),p(1.015**2,48),p(2.251**2,48))
for f,d in [(.959,48),(.398,48),(8.958,48),(.058,48),(6.196,48),(.142,48),(.066,48),(.011,48),(.533,48),(.005,48),(1.069,48),(.001,48),(1.589,48),(2.612,59),(2.666,59),(2.025,46),(.078,46),(3.968,46),(10.817,46),(2.773,46)]:print(f,d,round(p(f,d),3),round(f/(f+d),4))
for n,sd in [(49,.11),(49,.09),(49,.10),(49,.12),(49,.08),(49,.07),(60,.09),(60,.07),(49,.203),(49,.265),(49,.221),(49,.215),(49,.275),(49,.272),(49,.259),(49,.237)]:print(n,sd,round(sd/n**.5,4))
E
```

```
t 0.27595674656577884 0.3151949284779453 0.029001716941633997
0.959 48 0.332 0.0196
0.398 48 0.531 0.0082
8.958 48 0.004 0.1573
0.058 48 0.811 0.0012
6.196 48 0.016 0.1143
0.142 48 0.708 0.0029
0.066 48 0.798 0.0014
0.011 48 0.917 0.0002
0.533 48 0.469 0.011
0.005 48 0.944 0.0001
1.069 48 0.306 0.0218
0.001 48 0.975 0.0
1.589 48 0.214 0.032
2.612 59 0.111 0.0424
2.666 59 0.108 0.0432
2.025 46 0.161 0.0422
0.078 46 0.781 0.0017
3.968 46 0.052 0.0794
10.817 46 0.002 0.1904
[... 17 more lines not kept]
```

**Agent**

The numbers all recompute, and every quote is found once the supplement text is included. Next I'm checking Supplementary Figure 2 with its labels made visible, because several criteria lean on it.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
ls paper questions | head -30; ls schemas; python3 -c "
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['properties'].get('checks'),indent=1)); print(json.dumps(d.get('\$defs',{}),indent=1)[:3500])"; curl -sS -m 20 https://api.osf.io/v2/nodes/s4rm9/ | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for u in registrations/s4rm9/ nodes/s9xmu/files/osfstorage/ ; do echo "== $u"; curl -sS -L -m 30 https://api.osf.io/v2/$u > o.json; python3 -I - <<'E'
import json
d=json.load(open('o.json'))
x=d.get('data')
if isinstance(x,list):
    for i in x: print(i['attributes']['kind'],i['attributes']['name'],i['relationships'].get('files',{}).get('links',{}).get('related',{}).get('href'))
elif x:
    a=x['attributes'];print(a.get('title'),a.get('date_registered'));print(json.dumps(a.get('registration_responses') or a.get('registered_meta'),indent=0)[:14000])
else: print(d)
E
done
```

**Agent calls Bash**

```bash
grep -n -i "rather\|—\|–" claims/gregory-2021.yaml; grep -n "means are within" claims/gregory-2021.yaml
```

Result: the fetched text is not kept.

```
129:    when the main effect of cue type has P >= 0.05 and both means are within tolerance; not
152:    when the main effect of validity has P >= 0.05 and both means are within tolerance; not
187:    against invalid trials with the social cue. Reproduced when P >= 0.05 and both means are within
212:    Reproduced when P < 0.05 with lower accuracy on valid trials and both means are within
235:    the main effect of cue type has P >= 0.05 and both means are within tolerance; not reproduced
258:    higher accuracy on valid trials and both means are within tolerance; partially reproduced when
395:    means are within tolerance; partially reproduced when the test holds and a mean is outside
427:    effect of cue type and the interaction both have P >= 0.05 and both means are within tolerance;
691:    means are within tolerance; partially reproduced when the test holds and a mean is outside
719:    effect of laterality has P < 0.05 with contralateral more positive and both means are within
773:    when the means are within tolerance and, by rule R1, all three scales are higher for the
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > l.py <<'E'
import json,urllib.request as u
g=lambda x:json.load(u.urlopen(x,timeout=30))
def walk(h,ind):
    while h:
        d=g(h)
        for i in d['data']:
            print(' '*ind+i['attributes']['name'])
            if i['attributes']['kind']=='folder' and ind<4: walk(i['relationships']['files']['links']['related']['href'],ind+2)
        h=d['links'].get('next')
for c in [None]+g('https://api.osf.io/v2/nodes/s9xmu/children/')['data']:
    n=c['id'] if c else 's9xmu'; print('==',n,c and c['attributes']['title']); walk(f'https://api.osf.io/v2/nodes/{n}/files/osfstorage/',0)
E
python3 -I l.py | head -120
```

```
== s9xmu None
Experiment 1: Unity project virtual cuing social and non social
  VR-Avatar-Unity project
    TableStudyProgramme - VR - LSL -AvatarCondition.zip
  VR-Stick-Unity project
    TableStudyProgramme - VR - LSL -StickCondition.zip
  ReadMe_UnityProjectFiles.txt
  ADAN EDAN ERP Data
Experiment 2: ONLINE Study
  Experiment 2 PsychoPy files
    TableStudymemory500msSOAStudyMemory.zip
    README_OnlineStudy.txt
  Experiment 2 data
    Experiment2 Raw data_ Online Behavioural
    RawData_DataDictionary.txt
    ProcessedData_TablestudyOnline.csv
    ProcessedData_DataDictionary.txt
Stimuli examples
  FC02L.mp4
  FC01R.mp4
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/gregory-2021.yaml'; t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
r("""#    paired t-tests (t(48)). Threshold P < 0.05 (preregistration, two-sided as the printed P
#    values are). Bayes""","""#    paired t-tests (t(48)). Threshold P < 0.05 (preregistration). The preregistration planned
#    one-tailed t-tests; the printed P values are two-sided (t(48) = -2.251 gives the printed 0.029
#    only two-sided), so two-sided tests are used, as the paper reports. Bayes""")
r("""#    participants. OPEN: which""","""#    participants. The preregistration says EEG data may be unusable for some. OPEN: which""")
r("""#    only, as for all EEG analysis (E2); (b) all clean trials. OPEN: whose left and right name the
#    cue direction. Readings: (a) the participant's view; (b) the avatar's own side. This only
#    swaps ipsilateral and contralateral.
""","""#    only, as for all EEG analysis (E2); (b) all clean trials.
#    Cue direction is the side of the table cued, as the participant sees it: the supplement defines
#    the ADAN as contralateral "to the cued location", and the Methods place cues and items on the left
#    or right of the table. If the dataset's direction label may name the avatar's own side, the author
#    settles it from the item side and the validity of the trials, not from the ERP result.
""")
r("""# more strongly" for""","""# more strongly" for""")
r("""# for the non-social theta effect; the legend puts all theta effects in B and alpha in C.
""","""# for the non-social theta effect; the legend puts all theta effects in B and alpha in C. (5) Status,
# cue type: F(1,48) = 0.058 gives a partial eta squared of 0.0012, printed 0.0001. (6) The Results cite
# Figure 4 Panel A for the absent alpha difference in the cue shift; the legend says A shows theta only.
""")
M="partially reproduced when the test finds\n    no effect but a mean is outside tolerance; "
r("""both means are within tolerance; not
    reproduced when P < 0.05. The size""","""both means are within tolerance;
    """+M+"""not reproduced when P < 0.05. The size""")
r("""both means are within tolerance; not
    reproduced when P < 0.05.
""","""both means are within tolerance;
    """+M+"""not reproduced when P < 0.05.
""")
r("""both means are within
    tolerance; not reproduced when P < 0.05. The printed""","""both means are within
    tolerance; """+M+"""not reproduced when P < 0.05. The printed""")
r("""both means are within tolerance; not reproduced
    when P < 0.05.
""","""both means are within tolerance;
    """+M+"""not reproduced when P < 0.05.
""")
r("""both means are within tolerance;
    not reproduced when either has P < 0.05.
""","""both means are within tolerance;
    partially reproduced when neither test finds an effect but a mean is outside tolerance; not
    reproduced when either has P < 0.05.
""")
r("""Reproduced when all three effects have P >= 0.05 under (a), the reading
    the printed means best support, with the four means within tolerance; not reproduced when any has
    P < 0.05. Reading (b) is shown.
""","""Judged under (a), the plain reading of an ANOVA on reaction times, since the
    paper mentions no median. Reproduced when all three effects have P >= 0.05 with the four means
    within tolerance; partially reproduced when no effect is found but a mean is outside tolerance;
    not reproduced when any has P < 0.05. Reading (b) is shown, and the note says which reading gives
    the printed means.
""")
r("""under (a) with the four
    means within tolerance; not reproduced when any has P < 0.05.
""","""under (a) with the four
    means within tolerance; partially reproduced when no effect is found but a mean is outside
    tolerance; not reproduced when any has P < 0.05. Reading (b) is shown.
""")
r("""    more accurately (0.63) than invalidly cued items (0.58).
""","""    more accurately (0.63) than invalidly cued items (0.58), with both the social and the non-social
    cue.
""")
r("""has P < 0.05 with higher accuracy on valid trials and both
    means are within tolerance; partially reproduced when the test holds and a mean is outside
    tolerance.
- id: supp-exp2""","""has P < 0.05, mean accuracy is higher on valid trials for each
    cue type, and both means are within tolerance; partially reproduced when the test holds with
    higher accuracy on valid trials overall but a mean is outside tolerance or one cue type does not
    show the direction. The paper prints no test or mean per cue type.
- id: supp-exp2""")
r("""  statement: For both cue types, theta power increased and alpha power decreased, relative to baseline,
    when the items were presented for encoding.
""","""  statement: For both cue types, theta power increased at 3.5 s, when the items were presented for
    encoding, and alpha power decreased, both relative to baseline.
""")
r("""encoding period, 3.5 to 4 s (Results, Encoding window). Open""","""encoding period, 3.5 to 4 s (Results, Encoding window). The sentence gives no time for the alpha
    decrease; the same window is used, as the Encoding window section calls the alpha change there a
    decrease. Open""")
r("""  source: Results, Cue shift window, paragraph 2
""","""  source: Results, Cue shift window, paragraph 2 (it cites Figure 4A, whose legend says theta only)
""")
r("""  statement: The theta effect of validity during encoding was confined to occipital electrodes for the
    non-social cue and was""","""  statement: The theta effect of validity during encoding appeared over occipital electrodes for the
    non-social cue and was""")
r("""    Figure 3 legend; partially""","""    Figure 3 legend. That list stands in for "occipital", which the paper does not define; the
    Discussion says that for the stick cue "the differences occur posteriorly". Partially""")
r("""Reproduced when, under one reading
    of the electrodes and by rule R1 for the rest, a cluster with P < 0.05 has valid minus invalid theta higher for the non-social than for the
    social cue; not reproduced otherwise.""","""Reproduced when, under one reading
    of the electrodes and by rule R1 for the rest, a cluster with P < 0.05 has valid minus invalid
    theta higher for the non-social than for the social cue; not reproduced otherwise.""")
r("""ADAN electrodes and window. Whose left and right name the cue direction
    decides the sign here, so both readings of P1 are run, (a) the participant's view and (b) the
    avatar's own side, and the note says which one matches. Reproduced when, under one reading, the main
    effect""","""ADAN electrodes and window, with the readings of P1. The sign is
    the finding, and it depends on the cue direction, which P1 fixes as the cued side of the table in
    the participant's view. Reproduced when, by rule R1, the main
    effect""")
r("""when the test holds and a mean is outside tolerance.
- id: supp-adan-no""","""when the test holds in that direction and a mean is outside
    tolerance; not reproduced when ipsilateral is the more positive.
- id: supp-adan-no""")
t=t.rstrip('\n')+'''
checks:
- date: 2026-12-30
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the main text, the supplement (text and images) and the preregistration. With the main
    text alone the checker reports 19 problems, all in the seven claims quoted from the supplement; with
    the text of the supplement's docx added it reports none. The images of the main figures were not
    supplied and were not seen.
  - Opening comment, B1, the preregistration was cited for a two-sided threshold, but it planned
    one-tailed t-tests; now said, with the reason two-sided tests are used (the printed P values are
    two-sided).
  - Opening comment, E6, added that the preregistration foresees unusable EEG data for some participants.
  - Opening comment, inconsistencies, added two (the partial eta squared of the status cue type effect,
    and the citation of Figure 4A for alpha).
  - Opening comment, P1, and supp-adan-laterality-reversed, removed the reading that names cue direction
    by the avatar's own side. The supplement defines the component by the cued location, and with both
    readings allowed a significant effect of either sign would have passed, so the direction, which is
    the finding, was not tested. An outcome for the opposite sign is added.
  - fig2a-location-no-cue-type-effect, fig2a-location-no-validity-effect,
    fig2a-location-social-no-validity-effect, fig2b-status-no-cue-type-effect,
    supp-location-rt-no-effects, supp-status-rt-no-effects and supp-exp2-no-cue-type-or-interaction, no
    effect found with a mean outside tolerance had no outcome; now partially reproduced.
  - supp-location-rt-no-effects, the criterion said the printed means support the mean over the median as
    each participant's summary; the paper gives no such support. The reason is now that the paper
    mentions no median.
  - fig2c-exp2-better-valid, the statement left out that the effect is reported for both cues; added,
    with the direction per cue type in the criterion.
  - fig3-encoding-theta-up-alpha-down, the statement tied the alpha decrease to item onset, but the
    sentence gives a time for theta only; reworded, and the alpha window is named as a choice.
  - cue-shift-alpha-no-difference, the source now gives the figure the text cites.
  - encoding-theta-topography, "confined to" said more than the paper's "appear to be located over";
    reworded. The posterior list is now named as a stand-in for "occipital", which is not defined.
  - encoding-theta-interaction-occipital, one overlong line rewrapped; no change of content.
  - Not settled, the analysis scripts are in the dataset and were not read by either reader. They may
    settle the open details of E1, E4, E6 and P1 and the joining of valid and invalid trials.
  - Not settled, E4, the paper does not give the two-tailed correction, the neighbours, the minimum number
    of neighbours or the handling of CPz. The non-social theta effect (P = 0.044) and the occipital
    interaction (P = 0.046) are close enough to 0.05 to turn on them.
  - Not settled, supp-location-rt-no-effects and supp-status-rt-no-effects, how each participant's reaction
    times are summarised is not stated, and there was no response cut-off, so mean and median may differ.
  - Not settled, supp-adan-cue-type and supp-adan-laterality-reversed, the means are printed with no spread
    or unit, so the default 10% applies; it is narrow (0.008 for the gaze mean) for data whose cleaning
    was by inspection.
  - Not settled, table1-avatars-humanlike, the test behind P < 0.001 is not named.
'''
open(p,'w').write(t)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/gregory-2021.yaml paper/10.1093-scan-nsab123.txt $TMPDIR/supp.txt; python tools/claims_check.py claims/gregory-2021.yaml paper/10.1093-scan-nsab123.txt | tail -1; git status --short; git diff | grep '^[+]' | grep -n -i "rather\|—" ; git diff | head -330 | cut -c1-130 | grep '^[-+]' | head -170; awk 'length>112{print FILENAME": "FNR}' claims/gregory-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/f.py <<'E'
import textwrap,re,yaml
p='claims/gregory-2021.yaml'; t=open(p).read()
a='the supplement (text and images) and the preregistration.'
assert a in t
t=t.replace(a,"the supplement (text, and the images of its Figures 1, 2, 4, 5 and 7) and the\n    preregistration.")
before=yaml.safe_load(t)
L=t.split('\n')
def wrap(i,j,ind):
    s=' '.join(x.strip().lstrip('#').strip() for x in L[i:j])
    return textwrap.wrap(s,100,initial_indent=ind,subsequent_indent=ind,break_long_words=False,break_on_hyphens=False)
i=0;out=[]
# criterion scalars and changes items: rewrap only blocks holding a long or short stray line
while i<len(L):
    m=re.match(r'  criterion: ',L[i]) or re.match(r'  - Read against',L[i])
    if m:
        j=i+1
        while j<len(L) and L[j].startswith('    '): j+=1
        blk=L[i:j]
        if any(len(x)>108 for x in blk) or any(len(x)<75 for x in blk[:-1]):
            s=' '.join(x.strip() for x in blk)
            out+=textwrap.wrap(s,100,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
        else: out+=blk
        i=j;continue
    if L[i].startswith('#') and len(L[i])>108:
        j=i+1
        while re.match(r'#    \S',L[j]): j+=1
        out+=wrap(i,j,'#    ');i=j;continue
    out.append(L[i]);i+=1
t='\n'.join(out); assert yaml.safe_load(t)==before
open(p,'w').write(t)
E
python3 $TMPDIR/f.py; sed -n 34,100p claims/gregory-2021.yaml; awk 'length>108{print FNR}' claims/gregory-2021.yaml; python tools/claims_check.py claims/gregory-2021.yaml paper/10.1093-scan-nsab123.txt $TMPDIR/supp.txt; git diff --stat; grep -n -A14 "criterion: Methods E1, E6 and P1, ADAN electrodes and window, with the readings of P1. The" claims/gregory-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/gregory-2021.yaml` is ready for an attempt: I corrected it and added a `checks` entry with `ready: true`.

**Checker result**
- Main text plus text extracted from the supplement: `30 claims, 30 quotes, 33 statistical values, 0 problems`.
- Main text alone, as you specified it: the same counts with 19 problems. All 19 are in the seven claims quoted from the supplement docx.

The means, statistics and p-values match the paper. Each main finding has a claim, and every claim comes from this paper.

**Changes, by claim**
- **`supp-adan-laterality-reversed` and shared method P1:** I removed the "avatar's own side" reading of cue direction. The supplement defines the component by the cued location. With both readings allowed, an effect of either sign would have passed. The opposite sign now counts as not reproduced.
- **Seven absence claims** (four `fig2` accuracy claims, both reaction time claims, `supp-exp2-no-cue-type-or-interaction`): finding no effect but with a mean outside tolerance had no outcome. It is now partially reproduced.
- **`supp-location-rt-no-effects`:** I removed the statement that the printed means favour the mean over the median, which the paper does not support.
- **`fig2c-exp2-better-valid`:** the statement now says the effect holds for both cues, and the criterion checks the direction for each.
- **`fig3-encoding-theta-up-alpha-down`:** the paper gives a time only for theta. I reworded the statement and named the alpha window as a choice.
- **`encoding-theta-topography`:** "confined to" overstated the paper's "appear to be located over". The posterior electrode list is now named as a stand-in for "occipital".
- **`cue-shift-alpha-no-difference`:** the source now gives the figure the text cites.
- **Opening comment:** it now says the preregistration planned one-tailed t-tests while the printed values are two-sided. It also notes that some EEG data were expected to be unusable, and lists two more inconsistencies in the paper.
- **Line wrapping:** some long lines were rewrapped with no change of content.

**Still open**
- **Analysis scripts:** they sit inside the dataset, so neither reader has read them. They may settle the open EEG details.
- **Cluster test:** the two-tailed correction, electrode neighbours, minimum neighbours and handling of CPz are not given. The results at P = 0.044 and P = 0.046 could turn on them.
- **EEG participants:** the paper does not say which two of the 49 were left out.
- **Reaction times:** it is not stated whether each participant's value is a mean or a median.
- **ADAN means:** they are printed without a spread or unit, so the default 10% tolerance is narrow.
- **Avatar ratings:** the test behind P < 0.001 is not named.
- **Images not checked:** the main figures were not supplied, and I did not view Supplementary Figures 3, 6 and 8.

## End of run

23 turns, 3 minutes, $1.45 at API prices, result: success.
