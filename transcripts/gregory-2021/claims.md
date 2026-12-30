# gregory-2021 · claims · run 52681525493

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls -la paper claims | head -80; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1;print;next} /^#+ /{if(f&&!/^###/)f=0} f' docs/protocol.md
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 paper/10.1093-scan-nsab123.txt; ls paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/10.1093-scan-nsab123.txt; ls papers papers/datasets 2>/dev/null| grep -i gregory
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
find papers -name "gregory-2021*" | xargs tail -n +1; which pandoc libreoffice pdftotext; python - <<'E'
import zipfile,re,os
z=zipfile.ZipFile('paper/10.1093-scan-nsab123.supp-scan-21-182-File002.docx')
print([ (i.filename,i.file_size) for i in z.infolist()])
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:p>','\n',x);x=re.sub(r'<w:tab/>','\t',x)
import html
t=html.unescape(re.sub(r'<[^>]+>','',x))
open(os.environ['TMPDIR']+'/supp.txt','w').write(t);print(len(t));print(t)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 21000 $TMPDIR/supp.txt
```

```
Supplementary materials for: EEG alpha and theta signatures of socially and non-socially cued working memory in virtual reality
Creation of Avatars
Four male and four female identities were created using Adobe Fuse (discontinued software), showing neutral facial expressions and wearing plain grey clothing. The avatars were given a bone structure for movement and placed in a seated position using Adobe Mixamo (www.mixamo.com) and were then loaded into Unity where the inbuilt animator was used to add head movement animations, no other movements were used, and so the avatars were rigid except for the looking movement.
Avatar rating
A separate group of participants (n = 61) viewed the Avatar stimuli online and rated them using the Godspeed ADDIN CSL_CITATION {"citationItems":[{"id":"ITEM-1","itemData":{"DOI":"10.1007/s12369-008-0001-3","ISSN":"18754791","abstract":"This study emphasizes the need for standardized measurement tools for human robot interaction (HRI). If we are to make progress in this field then we must be able to compare the results from different studies. A literature review has been performed on the measurements of five key concepts in HRI: anthropomorphism, animacy, likeability, perceived intelligence, and perceived safety. The results have been distilled into five consistent questionnaires using semantic differential scales. We report reliability and validity indicators based on several empirical studies that used these questionnaires. It is our hope that these questionnaires can be used by robot developers to monitor their progress. Psychologists are invited to further develop the questionnaires by adding new concepts, and to conduct further validations where it appears necessary. © The Author(s) 2008.","author":[{"dropping-particle":"","family":"Bartneck","given":"Christoph","non-dropping-particle":"","parse-names":false,"suffix":""},{"dropping-particle":"","family":"Kulić","given":"Dana","non-dropping-particle":"","parse-names":false,"suffix":""},{
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +21001 $TMPDIR/supp.txt; mkdir $TMPDIR/im; cd $TMPDIR/im && unzip -qj $OLDPWD/paper/*.docx 'word/media/*'; ls; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sL -m 60 "https://api.osf.io/v2/nodes/s9xmu/files/osfstorage/" | head -c 6000; echo; curl -sL -m 60 "https://api.osf.io/v2/registrations/s4rm9/" | head -c 15000; echo; curl -sL -m 60 "https://api.osf.io/v2/nodes/s4rm9/" | head -c 1500
```

Result: the fetched text is not kept.

**Agent**

The full text, Methods and supplement are all there. Next I'm checking the supplement's cluster figures, and whether the paper's OSF project holds any analysis code or Experiment 2 data.

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'E'
import json,urllib.request
def g(u): return json.load(urllib.request.urlopen(u,timeout=60))
def walk(u,d=0):
    while u:
        r=g(u)
        for f in r['data']:
            a=f['attributes'];print('  '*d+a['kind'],a['name'],a['size'])
            if a['kind']=='folder' and d<2: walk(f['relationships']['files']['links']['related']['href'],d+1)
        u=r['links'].get('next')
walk("https://api.osf.io/v2/nodes/s9xmu/files/osfstorage/")
r=g("https://api.osf.io/v2/nodes/s9xmu/");a=r['data']['attributes'];print(a['title'],a['description'])
for k in ('children','linked_nodes'):
    print(k,[(n['id'],n['attributes']['title']) for n in g(f"https://api.osf.io/v2/nodes/s9xmu/{k}/")['data']])
r=g("https://api.osf.io/v2/registrations/s4rm9/");m=r['data']['attributes']['registered_meta']
for q in ('q20','q21','q22','q23','q24','q25','q26'): print(q,m.get(q))
E
file im/*; curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds003702\"){latestSnapshot{tag description{Name DatasetDOI License}}}}"}'
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/image2.png"
}
```

**Agent calls Bash**

```bash
ls claims | grep -v '^[a-f]' | head -200 | tr '\n' ' '; grep -lE "openneuro|cluster-based permutation" claims/*.yaml | head -40; grep -h -A12 "cluster-based" claims/*.yaml | head -80
```

Result: the fetched text is not kept.

Result: no output.

```
gable-2026.yaml gabriel-2025.yaml gado-2025.yaml gao-2018.yaml gao-2025 gao-2026.yaml garavaglia-2021.yaml garcia-2025.yaml garcia-dominguez-2024.yaml gardner-2022.yaml garud-2026.yaml gaston-2023.yaml gaucher-2020.yaml geiller-2020.yaml gerken-2025.yaml ghaderi-2026.yaml giancardo-2016.yaml gillespie-2021.yaml gillespie-2024.yaml gillon-2023 girardeau-2017 glassburn-2026.yaml goard-2016.yaml gomez-2023.yaml goncalves-2013.yaml gonzalez-2024.yaml gonzalez-2026.yaml gonzalez-cabrera-2026.yaml gonzalez-suarez-2022.yaml gou-2024.yaml gow-2017.yaml grootswagers-2024.yaml grosmark-2016 grosmark-2016.yaml gu-2011.yaml gu-2026.yaml guan-2022-finger.yaml guan-2022.yaml guo-2017.yaml guy-2023.yaml hadjas-2025.yaml hahn-2022.yaml haley-2018.yaml harris-2026.yaml hart-2023.yaml hart-2024.yaml hartoyo-2020.yaml hasnain-2025.yaml hassall-2022.yaml havton-2021.yaml hazon-2022.yaml heeringa-2024.yaml heiser-2025.yaml heller-2024.yaml henry-2022.yaml henze-2000.yaml herman-2020.yaml hernandez-perez-2020.yaml hickman-2026.yaml hiraoka-2025.yaml hires-2015.yaml hjortkjr-2018.yaml holdgraf-2016.yaml holtze-2021.yaml holtze-2022.yaml horiuchi-2020.yaml howard-2022.yaml hristova-2025.yaml huang-2017.yaml huang-2025.yaml hubner-2017.yaml hubscher-2026.yaml hulsey-2024.yaml hunt-2018.yaml huszar-2022.yaml huszar-2026.yaml ibl-2021.yaml ibl-2025.yaml ihlefeld-2019.yaml ihmig-2020.yaml inagaki-2022.yaml iram-2024.yaml ishii-2025.yaml ito-2009.yaml ito-2015.yaml itti-2006.yaml jackson-2019.yaml jacobsen-2022-mobile.yaml jacobsen-2022.yaml jadhav-2016.yaml jager-2018.yaml jamshidi-2025.yaml jankowski-2014.yaml jarzebowski-2026.yaml jelsma-2025.yaml jeong-2022.yaml jeong-2026.yaml jepma-2016.yaml jercog-2019.yaml jernigan-2026.yaml johnson-2017.yaml johnson-2018.yaml johnson-2019.yaml jones-2019.yaml jones-2021.yaml jones-2026.yaml joshi-2023.yaml joshi-2026.yaml kaku-2025.yaml kalogriopoulos-2024.yaml kalugin-2026.yaml kanitscheider-2015.yaml karlsson-2009.yaml kauvar-2025 kay-2008.yaml keith
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "
from PIL import Image
for n in (2,1):
  i=Image.open(f'im/image{n}.png').convert('RGBA');b=Image.new('RGBA',i.size,'white');b.alpha_composite(i);b.convert('RGB').save(f'w{n}.png')" || which convert
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.osf.io/v2/nodes/s9xmu/files/osfstorage/" >/dev/null; python - <<'E'
import json,urllib.request
def g(u): return json.load(urllib.request.urlopen(u,timeout=60))
def walk(u):
    while u:
        r=g(u)
        for f in r['data']:
            a=f['attributes']
            if a['kind']=='folder': walk(f['relationships']['files']['links']['related']['href'])
            else:
                if a['materialized_path'].find('ERP')>=0: print(a['materialized_path'],a['size'])
                if a['name']in('ReadMe_UnityProjectFiles.txt','ProcessedData_DataDictionary.txt','README_OnlineStudy.txt'):
                    print('==',a['name'],f['links'].get('download'));print(urllib.request.urlopen(f['links']['download'],timeout=60).read().decode(errors='replace'))
        u=r['links'].get('next')
walk("https://api.osf.io/v2/nodes/s9xmu/files/osfstorage/")
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > comp.py <<'E'
import zlib,struct,sys
def go(n):
    d=open(f'im/image{n}.png','rb').read();p=8;idat=b''
    while p<len(d):
        l,=struct.unpack('>I',d[p:p+4]);t=d[p+4:p+8];c=d[p+8:p+8+l];p+=12+l
        if t==b'IHDR': w,h=struct.unpack('>II',c[:8]);assert c[8:13]==b'\x08\x06\0\0\0'
        if t==b'IDAT': idat+=c
    r=zlib.decompress(idat);s=w*4;prev=bytearray(s);out=bytearray()
    for y in range(h):
        f=r[y*(s+1)];a=bytearray(r[y*(s+1)+1:(y+1)*(s+1)])
        if f==1:
            for i in range(4,s):a[i]=(a[i]+a[i-4])&255
        elif f==2:
            for i in range(s):a[i]=(a[i]+prev[i])&255
        elif f==3:
            for i in range(s):a[i]=(a[i]+(((a[i-4] if i>3 else 0)+prev[i])>>1))&255
        elif f==4:
            for i in range(s):
                A=a[i-4] if i>3 else 0;B=prev[i];C=prev[i-4] if i>3 else 0
                q=A+B-C;x=abs(q-A);v=abs(q-B);z=abs(q-C)
                a[i]=(a[i]+(A if x<=v and x<=z else B if v<=z else C))&255
        out.append(0)
        for i in range(0,s,4):
            al=a[i+3]
            for k in range(3): out.append((a[i+k]*al+255*(255-al))//255)
        prev=a
    ch=lambda t,c:struct.pack('>I',len(c))+t+c+struct.pack('>I',zlib.crc32(t+c))
    open(f'w{n}.png','wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+ch(b'IDAT',zlib.compress(bytes(out)))+ch(b'IEND',b''))
go(int(sys.argv[1]))
E
python comp.py 1 & python comp.py 2 & wait; ls -la w*.png
```

```
-rw-r--r-- 1 runner runner 132003 Dec 30 05:10 w1.png
-rw-r--r-- 1 runner runner 683861 Dec 30 05:10 w2.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python - <<'E'
try:
    from scipy.stats import f,t
except ImportError:
    print("no scipy")
    import math
    # t sf by numeric integration
    def tp(x,n):
        c=math.gamma((n+1)/2)/math.gamma(n/2)/math.sqrt(n*math.pi);h=.0005
        return 1-2*sum(c*(1+((i+.5)*h)**2/n)**(-(n+1)/2)*h for i in range(int(abs(x)/h)))
    class f: sf=staticmethod(lambda F,a,b: tp(F**.5,b))
for F,d,p in [(.959,48,.332),(.398,48,.531),(8.958,48,.004),(1.102**2,48,.315),(1.015**2,48,.315),(2.251**2,48,.029),(.058,48,.811),(6.196,48,.016),(.142,48,.798),(2.612,59,.111),(2.666,59,.108),(33.331,59,.001),(.011,48,.917),(.533,48,.469),(.005,48,.946),(1.069,48,.306),(.001,48,.972),(1.589,48,.214),(2.025,46,.162),(.078,46,.781),(3.968,46,.052),(10.817,46,.002),(63.688,46,.001),(2.773,46,.103)]:
    print(F,d,p,round(float(f.sf(F,1,d)),4),'eta',round(F/(F+d),4))
E
```

```
no scipy
0.959 48 0.332 0.3325 eta 0.0196
0.398 48 0.531 0.5314 eta 0.0082
8.958 48 0.004 0.0044 eta 0.1573
1.2144040000000003 48 0.315 0.276 eta 0.0247
1.0302249999999997 48 0.315 0.3154 eta 0.021
5.067000999999999 48 0.029 0.029 eta 0.0955
0.058 48 0.811 0.811 eta 0.0012
6.196 48 0.016 0.0163 eta 0.1143
0.142 48 0.798 0.7082 eta 0.0029
2.612 59 0.111 0.1114 eta 0.0424
2.666 59 0.108 0.1079 eta 0.0432
33.331 59 0.001 0.0 eta 0.361
0.011 48 0.917 0.9172 eta 0.0002
0.533 48 0.469 0.4689 eta 0.011
0.005 48 0.946 0.9441 eta 0.0001
1.069 48 0.306 0.3065 eta 0.0218
0.001 48 0.972 0.975 eta 0.0
1.589 48 0.214 0.2136 eta 0.032
2.025 46 0.162 0.1615 eta 0.0422
[... 5 more lines not kept]
```

**Agent**

The statistics hold together except for two misprints, which I'll record in the file. Writing the claims now.

**Agent calls Bash**

```bash
cat > claims/gregory-2021.yaml <<'E'
# Claims for Gregory, Wang & Kessler (2021), "EEG alpha and theta signatures of socially and
# non-socially cued working memory in virtual reality", doi:10.1093/scan/nsab123.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC9164206, open access JATS,
# flattened to text), with Methods and figure legends, and the supplement
# (scan-21-182-File002.docx: text and its figures). The images of the main figures were not
# supplied, so Figures 2 to 4 were read from their legends. Quotes from the supplement were
# checked against text extracted from the docx; they are not in the main text file. The
# preregistration the paper links (https://osf.io/s4rm9) was read as well.
#
# CODE. The Methods say that "analysis scripts and data are available from OpenNeuro"
# (ds003702). Those scripts sit inside the dataset, which a reader may not open, so they were NOT
# read. Where a detail is called open below, it is open in the paper, supplement and
# preregistration. If the deposited scripts settle it, the author follows the scripts and cites
# them (protocol, Reader, step 2). The OSF project https://osf.io/s9xmu holds the Unity and
# PsychoPy experiments, example stimuli, ERP data and the Experiment 2 data; its file list
# and read-me files were read, and it lists no EEG analysis script.
#
# DATA THE PAPER USED. Experiment 1 (the EEG study, the one the dataset is meant to hold): 49
# participants (33 female, 16 male, mean age 21, range 18 to 32). Within-subject factors are cue
# type (social avatar, non-social stick; blocked, order counterbalanced) and cue validity (valid,
# invalid; 50% each). 112 experimental trials per cue type (56 valid, 56 invalid) after 10
# practice trials. Two answers per trial: location (same or different place) and status (yes or
# no), each with accuracy and reaction time. EEG: 64-channel ANT Neuro eego sports, 500 Hz,
# reference CPz, ground AFz, no mastoid or EOG electrodes used. Experiment 2 (online, 60 other
# participants) and the avatar ratings (61 other participants) are separate data on OSF.
# Trial timeline in seconds, time 0 being the onset of the cue object (Methods, Procedure;
# Figure 3 legend): fixation -1 to 0; cue looks or points at the table 0 to 1.5; moves up 1.5 to 2;
# faces the participant 2 to 3; shifts left or right 3 to 3.5; four items shown 3.5 to 4; blank
# 4 to 5; location probe from 5; status question after the location answer.
#
# METHODS SHARED BY THE CRITERIA (each cited; the criteria refer to them by number).
# B1 Accuracy (Data analysis, Behavioural data): percent accuracy per participant, cue type and
#    validity, for location and status separately, over the experimental trials; repeated-measures
#    ANOVA, cue type by validity. The paper names no exclusion of trials or participants from the
#    accuracy data (the preregistration says all participants are included). Follow-up tests are
#    paired t-tests (t(48)). Threshold P < 0.05 (preregistration, two-sided as the printed P
#    values are). Bayes factors (JASP 0.12.2.0, default priors, matched models) are recorded under
#    `statistics` as the paper gives them; they support the tests and do not decide a claim.
# E1 Preprocessing (EEG acquisition and pre-processing): FieldTrip 20191028; detrend; bandpass 0.5
#    to 36 Hz; epochs from 1 s before cue onset to 1 s after the probe response; trials with large
#    artefacts removed (221 trials left per participant on average); bad electrodes interpolated
#    by the average method (5 in total); average reference after interpolation; ICA (fastica),
#    removing noise, blink, saccade, heartbeat and muscle components (11 on average, 2 to 23).
#    OPEN: artefact trials and components were chosen by inspection, and no list or
#    threshold is given. Readings: (a) the authors' own cleaned data or lists of removed trials
#    and components, if deposited; (b) a new cleaning that follows the listed steps and is held
#    against the printed averages. Reading (a) is the paper's own and is preferred.
#    The filter type is not given; the FieldTrip default is a standard choice.
# E2 Trials (Results, EEG): only trials whose location question was answered correctly.
# E3 Time-frequency (Time-frequency analysis): Morlet wavelets on each trial, 2 to 30 Hz in 1 Hz
#    steps, three cycles, 50 ms steps; power averaged over trials within each condition; then
#    decibel baseline correction with -500 to -100 ms before cue onset. Theta is the mean over 3 to
#    7 Hz, alpha the mean over 8 to 12 Hz.
# E4 Statistics (Time-frequency analysis; Figure 4 legend; Supplementary Figure 2): cluster-based
#    permutation test over all electrodes and all 50 ms time points of the window (no averaging over
#    time), dependent-samples t per point (the maps show the t-statistic), 5000 permutations,
#    cluster alpha 0.05, critical alpha 0.05, two-tailed. Participants are the unit.
#    OPEN, three details, each of which could change an outcome:
#    - The two-tailed correction. Readings: (a) P is two-sided, that is doubled or held against
#      0.025 per tail; (b) the P of one tail is held against 0.05 ("critical alpha = P < 0.05").
#    - The electrode neighbours and the minimum number of neighbouring electrodes in a cluster,
#      which the paper does not mention. Readings: (a) the FieldTrip default, no minimum; (b) a
#      minimum of 2, as in the FieldTrip tutorials whose approach the Methods say they follow.
#      The neighbour definition (template, distance or triangulation) is reported.
#    - Whether CPz, the online reference, is restored as a channel after average referencing.
#      Readings: (a) not restored, as the electrode lists of Figure 3 omit it; (b) restored.
#    The cluster statistic is not named; the FieldTrip default (sum of t) is a standard choice, as
#    is the random seed.
# E5 Interaction (Time-frequency analysis): for each participant, valid minus invalid for each cue
#    type, then the two differences compared with the test of E4.
# E6 Participants: the main text gives no number for the EEG tests. The ERP tests of the supplement,
#    on "the same pre-processed data as the time frequency analysis", have F(1, 46), so 47
#    participants. OPEN: which two of the 49 are left out, and why. Readings: (a) the 47 with
#    usable EEG, if the dataset or scripts identify them; (b) every participant with usable EEG.
# R1 Several readings: a claimed effect is reproduced when it holds under any reading named; a claim of
#    absence is judged on the paper's test, under the reading the paper best supports, listed
#    first in each case, with the other readings shown.
# P1 ERP (Supplement, ERP analysis): the preprocessed data of E1, baseline 200 to 0 ms before
#    the cue shift (the shift starts at 3 s); condition averages; 2 (cue type) by 2 (laterality)
#    repeated-measures ANOVA on mean amplitudes. Ipsilateral is the mean of left electrodes for
#    leftward cues and right electrodes for rightward cues; contralateral is the opposite pairing.
#    EDAN: P7, PO7 and P8, PO8, 200 to 300 ms after the shift. ADAN: F5, F7, FC5, FT7 and F6, F8, FC6,
#    FT8, 300 to 500 ms.
#    OPEN: whether trials with a wrong location answer are left out. Readings: (a) correct trials
#    only, as for all EEG analysis (E2); (b) all clean trials. OPEN: whose left and right name the
#    cue direction. Readings: (a) the participant's view; (b) the avatar's own side. This only
#    swaps ipsilateral and contralateral.
#
# TOLERANCES. For a mean printed with its s.d., the standard error, s.d. / sqrt(n), from the paper's
# own spread and n, since 10% of an accuracy near 0.9 would exceed every difference the paper
# discusses. For a mean printed without an s.d., 10% of the value, the protocol's default.
#
# INCONSISTENCIES IN THE PAPER, for the author. (1) Location, social cue: t(48) = 1.102 does not
# give the printed P = 0.315 (it gives 0.276); d = 0.145 gives t = 1.015, which does. (2) Status
# interaction: F(1,48) = 0.142 gives P = 0.708, printed 0.798. (3) The Abstract says theta "increased
# more strongly" for the non-social cue during cueing; the Results say theta decreased for both, more
# for the social cue. The sign of the difference is the same. (4) The Results cite Figure 4 Panel C
# for the non-social theta effect; the legend puts all theta effects in B and alpha in C.
# (5) Table 1 is not a finding on the EEG participants.
schema_version: 2
paper: doi:10.1093/scan/nsab123
claims:
- id: fig2a-location-no-cue-type-effect
  statement: Location accuracy did not differ between the social (0.89) and non-social (0.90) cue
    conditions.
  source: Results, Behavioural, paragraph 1; Figure 2A
  quote: Location accuracy was not statistically different for the social ( M = 0.89, s.d. = 0.11) and
    non-social ( M = 0.90, s.d. = 0.09) cueing conditions
  statistics:
  - test: repeated-measures ANOVA, main effect of cue type
    statistic: F(1,48) = 0.959, partial eta squared = 0.020, BFincl = 0.398
    p: 0.332
    n: 49 participants
  expected:
  - quantity: mean location accuracy, social cue
    value: 0.89
    tolerance: 0.016
    unit: proportion correct
  - quantity: mean location accuracy, non-social cue
    value: 0.90
    tolerance: 0.013
    unit: proportion correct
  criterion: A claim of absence, judged on the paper's test. Method B1, location answers. Reproduced
    when the main effect of cue type has P >= 0.05 and both means are within tolerance; not
    reproduced when P < 0.05. The size of the difference is given either way.
- id: fig2a-location-no-validity-effect
  statement: Location accuracy did not differ overall between validly and invalidly cued trials
    (0.90 in both).
  source: Results, Behavioural, paragraph 1; Figure 2A
  quote: There was also no difference in location accuracy between the valid ( M = 0.90, s.d. = 0.10) and
    invalid ( M = 0.90, s.d. = 0.09) conditions
  statistics:
  - test: repeated-measures ANOVA, main effect of validity
    statistic: F(1,48) = 0.398, partial eta squared = 0.008, BFincl = 0.175
    p: 0.531
    n: 49 participants
  expected:
  - quantity: mean location accuracy, valid trials
    value: 0.90
    tolerance: 0.014
    unit: proportion correct
  - quantity: mean location accuracy, invalid trials
    value: 0.90
    tolerance: 0.013
    unit: proportion correct
  criterion: A claim of absence, judged on the paper's test. Method B1, location answers. Reproduced
    when the main effect of validity has P >= 0.05 and both means are within tolerance; not
    reproduced when P < 0.05.
- id: fig2a-location-interaction
  statement: Cue type and validity interacted in location accuracy.
  source: Results, Behavioural, paragraph 1; Figure 2A
  quote: there was a significant interaction between cue type and validity, F (1,48) = 8.958, P = 0.004
  statistics:
  - test: repeated-measures ANOVA, cue type by validity interaction
    statistic: F(1,48) = 8.958, partial eta squared = 0.157, BFincl = 0.464
    p: 0.004
    n: 49 participants
  criterion: Method B1, location answers. Reproduced when the interaction has P < 0.05 and valid minus
    invalid accuracy is higher for the social than for the non-social cue, the direction of the
    printed means.
- id: fig2a-location-social-no-validity-effect
  statement: For the social cue, location accuracy did not differ between valid (0.90) and invalid
    (0.89) trials.
  source: Results, Behavioural, paragraph 1; Figure 2A
  quote: For the social cue, there was no significant difference in location accuracy between the valid (
    M = 0.90, s.d. = 0.10) and invalid ( M = 0.89, s.d. = 0.12) conditions
  statistics:
  - test: paired t-test
    statistic: t(48) = 1.102, Cohen's d = 0.145, BF10 = 0.68
    p: 0.315
    n: 49 participants
  expected:
  - quantity: mean location accuracy, social cue, valid trials
    value: 0.90
    tolerance: 0.014
    unit: proportion correct
  - quantity: mean location accuracy, social cue, invalid trials
    value: 0.89
    tolerance: 0.017
    unit: proportion correct
  criterion: A claim of absence, judged on the paper's test. Method B1, two-sided paired t-test of valid
    against invalid trials with the social cue. Reproduced when P >= 0.05 and both means are within
    tolerance; not reproduced when P < 0.05. The printed t and P do not agree with each other (see
    the opening comment), so neither is a value to match.
- id: fig2a-location-nonsocial-worse-valid
  statement: For the non-social cue, location accuracy was worse on valid (0.90) than on invalid (0.91)
    trials.
  source: Results, Behavioural, paragraph 1; Figure 2A
  quote: For the non-social cue, however, there was a significant difference with location accuracy being
    worse in the valid condition ( M = 0.90, s.d. = 0.10) compared to the invalid condition ( M =
    0.91, s.d. = 0.09)
  statistics:
  - test: paired t-test
    statistic: t(48) = -2.251, Cohen's d = -0.322, BF10 = 1.54
    p: 0.029
    n: 49 participants
  expected:
  - quantity: mean location accuracy, non-social cue, valid trials
    value: 0.90
    tolerance: 0.014
    unit: proportion correct
  - quantity: mean location accuracy, non-social cue, invalid trials
    value: 0.91
    tolerance: 0.013
    unit: proportion correct
  criterion: Method B1, two-sided paired t-test of valid against invalid trials with the non-social cue.
    Reproduced when P < 0.05 with lower accuracy on valid trials and both means are within
    tolerance; partially reproduced when the test holds and a mean is outside tolerance.
- id: fig2b-status-no-cue-type-effect
  statement: Status accuracy did not differ between the social (0.67) and non-social (0.68) cue
    conditions.
  source: Results, Behavioural, paragraph 2; Figure 2B
  quote: Status accuracy was not statistically different for the social ( M = 0.67, s.d. = 0.09) and
    non-social ( M = 0.68, s.d. = 0.08) cueing conditions
  statistics:
  - test: repeated-measures ANOVA, main effect of cue type
    statistic: F(1,48) = 0.058, partial eta squared = 0.0001, BFincl = 0.16
    p: 0.811
    n: 49 participants
  expected:
  - quantity: mean status accuracy, social cue
    value: 0.67
    tolerance: 0.013
    unit: proportion correct
  - quantity: mean status accuracy, non-social cue
    value: 0.68
    tolerance: 0.011
    unit: proportion correct
  criterion: A claim of absence, judged on the paper's test. Method B1, status answers. Reproduced when
    the main effect of cue type has P >= 0.05 and both means are within tolerance; not reproduced
    when P < 0.05.
- id: fig2b-status-better-valid
  statement: Status accuracy was better on validly cued (0.69) than on invalidly cued (0.66) trials.
  source: Results, Behavioural, paragraph 2; Figure 2B
  quote: There was a significant main effect of validity, F (1,48) = 6.196, P = 0.016 ... here status
    accuracy was better in the valid ( M = 0.69, s.d. = 0.07) compared to the invalid condition ( M =
    0.66, s.d. = 0.09)
  statistics:
  - test: repeated-measures ANOVA, main effect of validity
    statistic: F(1,48) = 6.196, partial eta squared = 0.114, BFincl = 1.99
    p: 0.016
    n: 49 participants
  expected:
  - quantity: mean status accuracy, valid trials
    value: 0.69
    tolerance: 0.01
    unit: proportion correct
  - quantity: mean status accuracy, invalid trials
    value: 0.66
    tolerance: 0.013
    unit: proportion correct
  criterion: Method B1, status answers. Reproduced when the main effect of validity has P < 0.05 with
    higher accuracy on valid trials and both means are within tolerance; partially reproduced when
    the test holds and a mean is outside tolerance.
- id: fig2b-status-no-interaction
  statement: The effect of cue validity on status accuracy was not modulated by cue type.
  source: Results, Behavioural, paragraph 2; Figure 2B
  quote: There was a non-significant interaction between cue type and validity ... indicating that the
    effect of cue validity on status accuracy was not modulated by cue type
  statistics:
  - test: repeated-measures ANOVA, cue type by validity interaction
    statistic: F(1,48) = 0.142, partial eta squared = 0.003, BFincl = 0.22
    p: 0.798
    n: 49 participants
  criterion: A claim of absence, judged on the paper's test. Method B1, status answers. Reproduced when
    the interaction has P >= 0.05; not reproduced when P < 0.05. The printed F and P do not agree
    with each other (see the opening comment), so neither is a value to match.
- id: supp-location-rt-no-effects
  statement: Reaction times to the location question did not differ by cue type (1.029 s social, 1.032 s
    non-social) or validity (1.028 s valid, 1.034 s invalid), and the two did not interact.
  source: Supplement, Supplementary analysis for behavioural data Experiment 1, paragraph 2
  quote: For the Location data, reaction times were not statistically different for the social (M =
    1.029s, SD = 0.203s) and non-social (M = 1.032s, SD = 0.265s) cuing conditions ... There was also
    no difference in reaction times between the valid (M = 1.028s, SD = 0.221s) and invalid (M =
    1.034s, SD = 0.215s) condition ... There was also no significant interaction between cue type and
    validity
  statistics:
  - about: main effect of cue type
    test: repeated-measures ANOVA
    statistic: F(1,48) = 0.011, partial eta squared < .001, BFincl = 0.155
    p: 0.917
    n: 49 participants
  - about: main effect of validity
    test: repeated-measures ANOVA
    statistic: F(1,48) = 0.533, partial eta squared = .011, BFincl = 0.158
    p: 0.469
    n: 49 participants
  - about: cue type by validity interaction
    test: repeated-measures ANOVA
    statistic: F(1,48) = 0.005, partial eta squared < .001, BFincl = 0.219
    p: 0.946
    n: 49 participants
  expected:
  - quantity: mean location reaction time, social cue
    value: 1.029
    tolerance: 0.029
    unit: s
  - quantity: mean location reaction time, non-social cue
    value: 1.032
    tolerance: 0.038
    unit: s
  - quantity: mean location reaction time, valid trials
    value: 1.028
    tolerance: 0.032
    unit: s
  - quantity: mean location reaction time, invalid trials
    value: 1.034
    tolerance: 0.031
    unit: s
  criterion: A claim of absence, judged on the paper's test. Reaction times of trials with a correct
    location answer (Supplement, "correct response trials only"), one value per participant, cue type
    and validity, in a repeated-measures ANOVA. Open is how each participant's trials are
    summarised, as no outlier rule or summary is named. Readings are (a) the mean of all correct
    trials; (b) their median. Reproduced when all three effects have P >= 0.05 under (a), the reading
    the printed means best support, with the four means within tolerance; not reproduced when any has
    P < 0.05. Reading (b) is shown.
- id: supp-status-rt-no-effects
  statement: Reaction times to the status question did not differ by cue type (1.495 s social, 1.456 s
    non-social) or validity (1.476 s valid, 1.475 s invalid), and the two did not interact.
  source: Supplement, Supplementary analysis for behavioural data Experiment 1, paragraph 3
  quote: For the Status data, reaction times were not statistically different for the social (M = 1.495s,
    SD = 0.275s) and non-social (M = 1.456s, SD = 0.272s) cuing conditions ... There was also no
    difference in reaction times between the valid (M = 1.476s, SD = 0.259s) and invalid (M = 1.475s,
    SD = 0.237s) condition ... There was also no significant interaction between cue type and validity
  statistics:
  - about: main effect of cue type
    test: repeated-measures ANOVA
    statistic: F(1,48) = 1.069, partial eta squared = .022, BFincl = 0.432
    p: 0.306
    n: 49 participants
  - about: main effect of validity
    test: repeated-measures ANOVA
    statistic: F(1,48) = 0.001, partial eta squared < .001, BFincl = 0.153
    p: 0.972
    n: 49 participants
  - about: cue type by validity interaction
    test: repeated-measures ANOVA
    statistic: F(1,48) = 1.589, partial eta squared = .032, BFincl = 0.274
    p: 0.214
    n: 49 participants
  expected:
  - quantity: mean status reaction time, social cue
    value: 1.495
    tolerance: 0.039
    unit: s
  - quantity: mean status reaction time, non-social cue
    value: 1.456
    tolerance: 0.039
    unit: s
  - quantity: mean status reaction time, valid trials
    value: 1.476
    tolerance: 0.037
    unit: s
  - quantity: mean status reaction time, invalid trials
    value: 1.475
    tolerance: 0.034
    unit: s
  criterion: As for supp-location-rt-no-effects, with trials whose status answer was correct and the
    reaction time to the status question. The same summary is open, with the same readings, (a) the
    mean and (b) the median. Reproduced when all three effects have P >= 0.05 under (a) with the four
    means within tolerance; not reproduced when any has P < 0.05.
- id: fig2c-exp2-better-valid
  statement: In the online follow-up (Experiment 2, 60 participants), validly cued items were recalled
    more accurately (0.63) than invalidly cued items (0.58).
  source: Results, Behavioural, paragraph 3; Figure 2C; Supplement, Experiment 2, Results
  quote: This 60-participant study replicated the status memory effects showing a significant main effect
    of validity, F (1,59) = 33.331, P < 0.001 ... with validly cued items ( M = 0.63, s.d. = 0.09)
    being recalled more accurately than invalidly cued items ( M = 0.58, s.d. = 0.07) items for both
    the social and non-social cues
  statistics:
  - test: repeated-measures ANOVA, main effect of validity
    statistic: F(1,59) = 33.331, partial eta squared = 0.361, BFincl > 100
    p: 0.001
    p_relation: "<"
    n: 60 participants
  data: elsewhere
  where: OSF https://osf.io/s9xmu/, folder "Experiment 2 data" (ProcessedData_TablestudyOnline.csv)
  expected:
  - quantity: mean accuracy, valid trials, Experiment 2
    value: 0.63
    tolerance: 0.012
    unit: proportion correct
  - quantity: mean accuracy, invalid trials, Experiment 2
    value: 0.58
    tolerance: 0.009
    unit: proportion correct
  criterion: Supplement, Experiment 2, Results. Accuracy at reporting the probe as present or absent, per
    participant, cue type and validity; repeated-measures ANOVA, cue type by validity. Reproduced
    when the main effect of validity has P < 0.05 with higher accuracy on valid trials and both
    means are within tolerance; partially reproduced when the test holds and a mean is outside
    tolerance.
- id: supp-exp2-no-cue-type-or-interaction
  statement: In Experiment 2 memory accuracy did not differ between the social (0.60) and non-social
    (0.61) cues, and the validity effect was not modulated by cue type.
  source: Supplement, Experiment 2, Results
  quote: This showed a non-significant main effect of cue type ... meaning that memory accuracy was not
    statistically different for the social (M = 0.60) and non-social (M = 0.61) cuing conditions ...
    There was no significant interaction between cue type and validity
  statistics:
  - about: main effect of cue type
    test: repeated-measures ANOVA
    statistic: F(1,59) = 2.612, partial eta squared = .042, BFincl = 0.70
    p: 0.111
    n: 60 participants
  - about: cue type by validity interaction
    test: repeated-measures ANOVA
    statistic: F(1,59) = 2.666, partial eta squared = .043, BFincl = 0.39
    p: 0.108
    n: 60 participants
  data: elsewhere
  where: OSF https://osf.io/s9xmu/, folder "Experiment 2 data" (ProcessedData_TablestudyOnline.csv)
  expected:
  - quantity: mean accuracy, social cue, Experiment 2
    value: 0.60
    tolerance: 0.06
    unit: proportion correct
  - quantity: mean accuracy, non-social cue, Experiment 2
    value: 0.61
    tolerance: 0.061
    unit: proportion correct
  criterion: A claim of absence, judged on the ANOVA of fig2c-exp2-better-valid. Reproduced when the main
    effect of cue type and the interaction both have P >= 0.05 and both means are within tolerance;
    not reproduced when either has P < 0.05.
- id: fig3-encoding-theta-up-alpha-down
  statement: For both cue types, theta power increased and alpha power decreased, relative to baseline,
    when the items were presented for encoding.
  source: Results, EEG, paragraph 1; Figure 3
  quote: For both cues, the time-frequency representations (TFRs) in Figure 3 show the expected increase
    in theta power at 3.5 s when the targets are presented for encoding as well as expected decreases
    in alpha power
  criterion: Methods E1, E2, E3 and E6. The paper gives no test, so the sign of the group mean is judged.
    As in Figure 3, valid and invalid trials are collapsed for each cue type and power is averaged
    over the anterior and over the posterior electrodes listed in its legend. The window is the
    encoding period, 3.5 to 4 s (Results, Encoding window). Open is which electrodes the sentence is
    about. Readings are (a) both sets, each on its own; (b) the anterior set for theta and the posterior
    set for alpha, where the Introduction places the two effects. Reproduced when, for both cue types
    and under one reading, mean theta is above 0 dB and mean alpha is below 0 dB; partially reproduced
    when this holds for one cue type or one band only.
- id: fig4a-cue-shift-theta-lower-social
  statement: During the cue shift (2.5 to 3.5 s) theta power decreased for both cues, and decreased more
    for the social than for the non-social cue.
  source: Results, Cue shift window, paragraph 2; Figure 4A; Supplementary Figure 2A
  quote: during the cue shift, there was an apparent decrease in theta power for both cues, with this
    being larger for the social than the non-social cue ( P = 0.023
  statistics:
  - about: theta power, social against non-social cue, 2.5 to 3.5 s
    test: cluster-based permutation test, two-tailed
    p: 0.023
    corrected: cluster-based, across time points and electrodes
    n: not stated for this test; 47 participants in the ERP tests on the same data
  criterion: Methods E1 to E4 and E6, theta, social against non-social cue, window 2.5 to 3.5 s, all
    electrodes. Validity was not yet known to the participant, and the paper does not say how valid
    and invalid trials are joined. Readings are (a) all trials of a cue type averaged together; (b) the
    mean of the valid and invalid averages. Reproduced when, under one reading (R1), a cluster with
    P < 0.05 has lower theta for the social cue, and the group mean theta over that cluster is below
    0 dB for both cues; partially reproduced when the cluster is found but theta is not below baseline
    for both cues. Supplementary Figure 2A shows the cluster from 3.30 to 3.50 s; its extent is
    reported and not judged.
- id: cue-shift-alpha-no-difference
  statement: During the cue shift (2.5 to 3.5 s) alpha power did not differ between cue types, with both
    cues showing a reduction in alpha power.
  source: Results, Cue shift window, paragraph 2
  quote: Results show no significant differences in alpha power changes between cue types in this
    interval, with both cues showing the expected reduction in alpha power
  criterion: A claim of absence, judged on the paper's test. Methods E1 to E4 and E6, alpha, social
    against non-social cue, 2.5 to 3.5 s, all electrodes, with the readings for joining valid and
    invalid trials of fig4a-cue-shift-theta-lower-social. The paper prints no P. Reproduced when no
    cluster has P < 0.05 and the group mean alpha over all electrodes and the window is below 0 dB for
    both cues; partially reproduced when no cluster is found but alpha is not below baseline for both;
    not reproduced when a cluster has P < 0.05.
- id: eye-contact-no-difference
  statement: When the cue first moved to face the participant (1.5 to 2.5 s), neither alpha nor theta
    power differed between the social and non-social cues.
  source: Results, Cue shift window, last paragraph
  quote: we compared effects in alpha and theta between the social and non-social cue at the 1.5-s (shift
    up starts) to 2.5-s interval. Results show no significant differences in alpha or theta power
    changes between cue types in this interval
  criterion: A claim of absence, judged on the paper's test. Methods E1 to E4 and E6, alpha and theta
    separately, social against non-social cue, 1.5 to 2.5 s, all electrodes, with the readings for
    joining valid and invalid trials of fig4a-cue-shift-theta-lower-social. The paper prints no P.
    Reproduced when no cluster has P < 0.05 in either band; partially reproduced when that holds in one
    band only; not reproduced when both bands have one.
- id: fig4b-encoding-theta-social-lower-valid
  statement: During encoding (3.5 to 4 s), with the social cue, theta power increased less for valid than
    for invalid trials.
  source: Results, Encoding window, paragraph 1; Figure 4B; Supplementary Figure 2B
  quote: for the social cue there was a significantly smaller increase in theta power (in relation to
    baseline) for the valid compared to the invalid condition ( P = 0.012
  statistics:
  - about: theta power, valid against invalid, social cue, 3.5 to 4 s
    test: cluster-based permutation test, two-tailed
    p: 0.012
    corrected: cluster-based, across time points and electrodes
    n: not stated for this test; 47 participants in the ERP tests on the same data
  criterion: Methods E1 to E4 and E6, theta, valid against invalid trials with the social cue, 3.5 to 4 s,
    all electrodes. Reproduced when, under one reading (R1), a cluster with P < 0.05 has lower theta for
    valid trials; not reproduced otherwise. The mean change from baseline of each condition over the
    cluster is reported, as the paper calls both increases.
- id: fig4b-encoding-theta-nonsocial-higher-valid
  statement: During encoding (3.5 to 4 s), with the non-social cue, theta power increased more for valid
    than for invalid trials.
  source: Results, Encoding window, paragraph 1; Figure 4B; Supplementary Figure 2C
  quote: for the non-social cue there was a significantly larger increase in theta power for the valid
    compared to the invalid condition ( P = 0.044
  statistics:
  - about: theta power, valid against invalid, non-social cue, 3.5 to 4 s
    test: cluster-based permutation test, two-tailed
    p: 0.044
    corrected: cluster-based, across time points and electrodes
    n: not stated for this test; 47 participants in the ERP tests on the same data
  criterion: Methods E1 to E4 and E6, theta, valid against invalid trials with the non-social cue, 3.5 to
    4 s, all electrodes. Reproduced when, under one reading (R1), a cluster with P < 0.05 has higher
    theta for valid trials; not reproduced otherwise. The mean change from baseline of each condition
    over the cluster is reported.
- id: encoding-theta-interaction-all-electrodes
  statement: Over all electrodes, the validity effect on theta power during encoding did not differ
    significantly between the two cue types.
  source: Results, Encoding window, paragraph 1
  quote: Comparing these validity differences across the two cue types across all electrodes revealed a
    non-significant difference ( P > 0.10)
  statistics:
  - about: valid minus invalid theta power, social against non-social cue, all electrodes
    test: cluster-based permutation test
    p: 0.1
    p_relation: ">"
    corrected: cluster-based, across time points and electrodes
    n: not stated for this test; 47 participants in the ERP tests on the same data
  criterion: A claim of absence, judged on the paper's test. Methods E1 to E6, theta, 3.5 to 4 s, all
    electrodes. Reproduced when no cluster has P < 0.05; not reproduced when one does. The smallest
    cluster P is reported against the printed bound of 0.10.
- id: encoding-theta-topography
  statement: The theta effect of validity during encoding was confined to occipital electrodes for the
    non-social cue and was more dispersed in time and location for the social cue.
  source: Results, Encoding window, paragraph 1; Supplementary Figure 2B and 2C
  quote: for the non-social cue, effects appear to be located over occipital electrodes, while for the
    social cue effects are more dispersed both in time and in location
  depends_on:
  - fig4b-encoding-theta-social-lower-valid
  - fig4b-encoding-theta-nonsocial-higher-valid
  criterion: Judged on the significant clusters of the two claims it depends on, as the paper gives no
    test. In Supplementary Figure 2 the social cluster runs from 3.60 to 4.00 s over frontal, temporal
    and posterior electrodes, and the non-social one from 3.60 to 3.70 s over the back of the head.
    Reproduced when the social cluster covers more time points and more distinct electrodes than the
    non-social one, and every electrode of the non-social cluster is in the posterior list of the
    Figure 3 legend; partially reproduced when only some of these three hold. Not testable when either
    cluster is absent.
- id: encoding-theta-interaction-occipital
  statement: Over the occipital electrodes of the significant clusters, the validity effect on theta power
    during encoding differed between the two cue types.
  source: Results, Encoding window, paragraph 1; Figure 4 legend (electrodes)
  quote: Performing a more focussed post hoc cluster-based permutation analysis on the occipital
    electrodes that make up the significant clusters (see Figure 4 caption) during the encoding window
    indicates that the changes in theta power at this location are significantly different between the
    two cue types ( P = 0.046)
  statistics:
  - about: valid minus invalid theta power, social against non-social cue, occipital electrodes
    test: post hoc cluster-based permutation test
    p: 0.046
    corrected: cluster-based, across time points and the selected electrodes
    n: not stated for this test; 47 participants in the ERP tests on the same data
  criterion: Methods E1 to E6, theta, 3.5 to 4 s, on the electrodes the Figure 4 legend prints, not on
    clusters found anew. The legend gives two lists, social (CP1, P3, Pz, POz, P1, P2, PO3, Oz) and
    non-social (Pz, POz, O1, O2, PO5, PO3, PO4, PO6, Oz), and the text does not say how they are joined.
    Readings are (a) the union of both lists; (b) the non-social list, the cluster the text calls
    occipital; (c) the electrodes common to both (Pz, POz, PO3, Oz). Reproduced when, under one reading
    (R1), a cluster with P < 0.05 has valid minus invalid theta higher for the non-social than for the
    social cue; not reproduced otherwise.
- id: fig4c-encoding-alpha-social-lower-valid
  statement: During encoding (3.5 to 4 s), with the social cue, alpha power decreased more for valid than
    for invalid trials.
  source: Results, Encoding window, paragraph 2; Figure 4C; Supplementary Figure 2D
  quote: there was a significantly stronger decrease in alpha power in the validly cued compared to the
    invalidly cued condition for both the social ( P = 0.002) and non-social cue
  statistics:
  - about: alpha power, valid against invalid, social cue, 3.5 to 4 s
    test: cluster-based permutation test, two-tailed
    p: 0.002
    corrected: cluster-based, across time points and electrodes
    n: not stated for this test; 47 participants in the ERP tests on the same data
  criterion: Methods E1 to E4 and E6, alpha, valid against invalid trials with the social cue, 3.5 to 4 s,
    all electrodes. Reproduced when, under one reading (R1), a cluster with P < 0.05 has lower alpha for
    valid trials; not reproduced otherwise. The mean change from baseline of each condition over the
    cluster is reported, as the paper calls both decreases.
- id: fig4c-encoding-alpha-nonsocial-lower-valid
  statement: During encoding (3.5 to 4 s), with the non-social cue, alpha power decreased more for valid
    than for invalid trials.
  source: Results, Encoding window, paragraph 2; Figure 4C; Supplementary Figure 2E
  quote: there was a significantly stronger decrease in alpha power in the validly cued compared to the
    invalidly cued condition for both the social ( P = 0.002) and non-social cue ( P < 0.001
  statistics:
  - about: alpha power, valid against invalid, non-social cue, 3.5 to 4 s
    test: cluster-based permutation test, two-tailed
    p: 0.001
    p_relation: "<"
    corrected: cluster-based, across time points and electrodes
    n: not stated for this test; 47 participants in the ERP tests on the same data
  criterion: Methods E1 to E4 and E6, alpha, valid against invalid trials with the non-social cue, 3.5 to
    4 s, all electrodes. Reproduced when, under one reading (R1), a cluster with P < 0.05 has lower alpha
    for valid trials; not reproduced otherwise. The mean change from baseline of each condition over
    the cluster is reported.
- id: encoding-alpha-no-interaction
  statement: The size of the validity effect on alpha power during encoding did not differ between the two
    cue types.
  source: Results, Encoding window, paragraph 2
  quote: Comparing the validity differences across the two cue types across all electrodes revealed a
    non-significant difference in the magnitude of this alpha power change ( P > 0.20)
  statistics:
  - about: valid minus invalid alpha power, social against non-social cue, all electrodes
    test: cluster-based permutation test
    p: 0.2
    p_relation: ">"
    corrected: cluster-based, across time points and electrodes
    n: not stated for this test; 47 participants in the ERP tests on the same data
  criterion: A claim of absence, judged on the paper's test. Methods E1 to E6, alpha, 3.5 to 4 s, all
    electrodes. Reproduced when no cluster has P < 0.05; not reproduced when one does. The smallest
    cluster P is reported against the printed bound of 0.20.
- id: probe-no-validity-effect
  statement: During the probe interval (retrieval, 5 to 6 s) cue validity did not modulate alpha or theta
    power for either cue type.
  source: Results, Probe window
  quote: Results for both cue types showed that cue validity at encoding did not modulate alpha and theta
    power at retrieval, all P values > 0.1
  statistics:
  - about: valid against invalid, alpha and theta power, each cue type, 5 to 6 s
    test: cluster-based permutation test
    p: 0.1
    p_relation: ">"
    corrected: cluster-based, across time points and electrodes
    n: not stated for this test; 47 participants in the ERP tests on the same data
  criterion: A claim of absence, judged on the paper's test. Methods E1 to E4 and E6, valid against invalid
    trials, 5 to 6 s, all electrodes, four tests (two bands by two cue types). Epochs end 1 s after the
    probe response (Methods), so they cover the window; how wavelets that run past the end of a short
    epoch are treated is not stated, and the number of trials with a value at each time is reported.
    Reproduced when no cluster has P < 0.05 in any of the four tests; partially reproduced when one test
    has such a cluster; not reproduced when two or more do.
- id: supp-edan-absent
  statement: No early directing attention negativity (EDAN) was present for either cue. Posterior amplitude
    200 to 300 ms after the cue shift showed no effect of cue type or laterality and no interaction.
  source: Supplement, ERP analysis, EDAN; Supplementary Figure 4
  quote: There was no main effect of cue type ... no main effect of laterality ... and no interaction
    between cue type and laterality ... meaning that there was no EDAN component present for either
    condition
  statistics:
  - about: main effect of cue type
    test: repeated-measures ANOVA
    statistic: F(1, 46) = 2.025, partial eta squared = 0.042
    p: 0.162
    n: 47 participants, from the degrees of freedom
  - about: main effect of laterality
    test: repeated-measures ANOVA
    statistic: F(1, 46) = 0.078, partial eta squared = 0.002
    p: 0.781
    n: 47 participants, from the degrees of freedom
  - about: cue type by laterality interaction
    test: repeated-measures ANOVA
    statistic: F(1, 46) = 3.968, partial eta squared = .079
    p: 0.052
    n: 47 participants, from the degrees of freedom
  criterion: A claim of absence, judged on the paper's test. Methods E1, E6 and P1, EDAN electrodes and
    window, with the readings of P1. Reproduced when all three effects have P >= 0.05; not reproduced
    when laterality or the interaction, the effects that would show an EDAN, has P < 0.05; partially
    reproduced when only cue type does. The printed interaction (P = .052) is close to the threshold,
    so its size is reported.
- id: supp-adan-cue-type
  statement: Anterior amplitude 300 to 500 ms after the cue shift was more positive for the stick (0.4105)
    than for the gaze cue (0.0815).
  source: Supplement, ERP analysis, ADAN, paragraph 1; Supplementary Figure 6
  quote: main effect of cue type, F(1, 46) = 10.817, p =.002, ηp² = 0.190. This was due to a more positive
    mean amplitude in the stick condition (M = 0.4105) compared to the gaze condition (M = 0.0815)
  statistics:
  - test: repeated-measures ANOVA, main effect of cue type
    statistic: F(1, 46) = 10.817, partial eta squared = 0.190
    p: 0.002
    n: 47 participants, from the degrees of freedom
  expected:
  - quantity: mean anterior amplitude, stick cue (unit not printed, microvolts assumed)
    value: 0.4105
    tolerance: 0.041
    unit: uV
  - quantity: mean anterior amplitude, gaze cue (unit not printed, microvolts assumed)
    value: 0.0815
    tolerance: 0.0082
    unit: uV
  criterion: Methods E1, E6 and P1, ADAN electrodes and window, with the readings of P1. Reproduced when,
    under one reading, the main effect of cue type has P < 0.05 with the stick more positive and both
    means are within tolerance; partially reproduced when the test holds and a mean is outside
    tolerance.
- id: supp-adan-laterality-reversed
  statement: Anterior amplitude 300 to 500 ms after the cue shift was more positive at contralateral (0.6450)
    than at ipsilateral (-0.1532) electrodes, the reverse of the anterior directing attention
    negativity (ADAN).
  source: Supplement, ERP analysis, ADAN, paragraph 2; Supplementary Figure 6
  quote: There was a main effect of laterality, F(1, 46) = 63.688, p <.001, ηp² =0.581, this was not in the
    expected direction with mean amplitudes being more positive at contralateral (M= 0.6450) than
    ipsilateral electrode locations (M = -0.1532) thus not showing the ADAN component in the data
  statistics:
  - test: repeated-measures ANOVA, main effect of laterality
    statistic: F(1, 46) = 63.688, partial eta squared = 0.581
    p: 0.001
    p_relation: "<"
    n: 47 participants, from the degrees of freedom
  expected:
  - quantity: mean anterior amplitude, contralateral electrodes (unit not printed, microvolts assumed)
    value: 0.6450
    tolerance: 0.0645
    unit: uV
  - quantity: mean anterior amplitude, ipsilateral electrodes (unit not printed, microvolts assumed)
    value: -0.1532
    tolerance: 0.0153
    unit: uV
  criterion: Methods E1, E6 and P1, ADAN electrodes and window. Whose left and right name the cue direction
    decides the sign here, so both readings of P1 are run, (a) the participant's view and (b) the
    avatar's own side, and the note says which one matches. Reproduced when, under one reading, the main
    effect of laterality has P < 0.05 with contralateral more positive and both means are within
    tolerance; partially reproduced when the test holds and a mean is outside tolerance.
- id: supp-adan-no-interaction
  statement: The laterality effect at anterior electrodes did not differ between the stick and gaze cues.
  source: Supplement, ERP analysis, ADAN, paragraph 3; Supplementary Figure 6
  quote: There was no interaction between cue type and laterality, F(1, 46) = 2.773, p = .103, ηp² = .057,
    showing that there was no significant difference in the ADAN component between the stick and gaze
    conditions
  statistics:
  - test: repeated-measures ANOVA, cue type by laterality interaction
    statistic: F(1, 46) = 2.773, partial eta squared = .057
    p: 0.103
    n: 47 participants, from the degrees of freedom
  criterion: A claim of absence, judged on the paper's test. Methods E1, E6 and P1, ADAN electrodes and
    window, with the readings of P1. Reproduced when the interaction has P >= 0.05; not reproduced when
    P < 0.05.
- id: table1-avatars-humanlike
  statement: In a separate online study (61 participants), the human avatars were rated as more humanlike
    than a robot avatar on the Godspeed scales of anthropomorphism (5.04 against 2.16), animacy (5.00
    against 2.55) and likeability (5.22 against 3.25).
  source: Table 1 and its legend; Supplement, Avatar rating
  quote: Table 1 also shows the Godspeed ratings (9-point scale) for the human avatars and the robot
    avatar; ratings were significantly higher and thus more humanlike for the human avatars than for
    the robot to the P < 0.001 level
  statistics:
  - about: Godspeed ratings, human avatars against robot
    p: 0.001
    p_relation: "<"
    n: 61 participants
  data: elsewhere
  where: OSF https://osf.io/h89tz/ (ratings by avatar identity and raw data)
  expected:
  - quantity: mean anthropomorphism rating, human avatars
    value: 5.04
    tolerance: 0.504
  - quantity: mean anthropomorphism rating, robot
    value: 2.16
    tolerance: 0.216
  - quantity: mean animacy rating, human avatars
    value: 5.00
    tolerance: 0.5
  - quantity: mean animacy rating, robot
    value: 2.55
    tolerance: 0.255
  - quantity: mean likeability rating, human avatars
    value: 5.22
    tolerance: 0.522
  - quantity: mean likeability rating, robot
    value: 3.25
    tolerance: 0.325
  criterion: The paper does not name the test behind P < 0.001. The tolerance is 10%, as the text does not
    say whether the printed s.d. is over participants or over all ratings. Readings of the test are (a)
    a paired comparison over participants, each participant's ratings averaged over the eight avatars
    against that participant's rating of the robot; (b) a comparison of all single ratings. Reproduced
    when the means are within tolerance and, under one reading, all three scales are higher for the
    avatars at P < 0.001; partially reproduced when that holds for one or two scales.
E
sed -i 's/^# Claims for Gregory, Wang & Kessler (2021)/# Claims for the paper by Gregory and colleagues (2021)/' claims/gregory-2021.yaml
grep -n "rather\|—" claims/gregory-2021.yaml
python tools/claims_check.py claims/gregory-2021.yaml paper/10.1093-scan-nsab123.txt $TMPDIR/supp.txt; echo; python tools/claims_check.py claims/gregory-2021.yaml paper/10.1093-scan-nsab123.txt; head -3 claims/gregory-2021.yaml; git status --short
python -c "
import yaml;c=yaml.safe_load(open('claims/gregory-2021.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')],sum(x.get('data')=='elsewhere' for x in c))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import re
p='claims/gregory-2021.yaml';s=open(p).read()
a=s.index('# R1 Several');b=s.index('# P1 ERP')
s=s[:a]+'''# R1 Several readings (protocol, Reader, step 3). Where the text can mean more than one number, subset
#    or set of electrodes, a claimed effect is reproduced when it holds under any reading named.
#    Where a method detail is open (E1, E4, E6, P1, the joining of valid and invalid trials, an
#    unnamed test), every reading is run and the outcome is the one they all give; if they differ, the
#    author adopts the reading the paper best supports, as an assumption, or blocks the claim. A claim
#    of absence is judged on the paper's test alone, never on whichever reading finds nothing.
'''+s[b:]
s=s.replace('''discusses. For''','''discusses. For''')
s=re.sub(r'# \(5\) Table 1 is not a finding on the EEG participants\.\n','',s)
s=s.replace('under one reading (R1), a','by rule R1, a')
s=s.replace('''    P < 0.05 has lower theta for the social cue, and''','''    P < 0.05 has lower theta for the social cue, and''')
s=s.replace('''Reproduced when, under one reading
    (R1), a cluster''','''Reproduced when, under one reading
    of the electrodes and by rule R1 for the rest, a cluster''')
s=s.replace('''with the readings of P1. Reproduced when,
    under one reading, the main''','''with the readings of P1. Reproduced when,
    by rule R1, the main''')
s=s.replace('''    when the means are within tolerance and, under one reading, all''','''    when the means are within tolerance and, by rule R1, all''')
open(p,'w').write(s)
E
grep -n "one reading\|R1" claims/gregory-2021.yaml; awk 'length>112' claims/gregory-2021.yaml
python tools/claims_check.py claims/gregory-2021.yaml paper/10.1093-scan-nsab123.txt $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/gregory-2021.yaml` is written, with 30 claims, and is not committed. The one thing I could not use is the paper's EEG analysis scripts. They are deposited only inside the dataset, so I did not open them.

## Text read
- **Main text:** the PubMed Central copy of the published paper (PMC9164206), including the Methods and figure legends.
- **Supplement:** the full text of `scan-21-182-File002.docx`, plus its cluster-plot and individual-differences figures.
- **Also read:** the linked preregistration, and the file list and read-me files of the linked OSF project, which has no EEG analysis scripts.

## Claims
- All 30 have a quote and a criterion, 27 have statistics, and 13 have expected values.
- Three rest on data held elsewhere: two on the online Experiment 2 and one on the avatar ratings, both on OSF.
- **Quote check:** 0 problems when the checker gets the main text and the text I extracted from the docx.
- **Main text alone:** it reports 19 problems, all in the seven claims quoted from the supplement. The second reader needs the supplement as text too.

## Details the paper leaves open

| Detail | Readings named |
|---|---|
| Rejected trials and ICA components | authors' own cleaned data or lists; a new cleaning held against the printed averages |
| Two-tailed cluster P | two-sided P; one tail's P against 0.05 |
| Minimum neighbouring electrodes | FieldTrip default (none); 2 |
| CPz after re-referencing | left out; restored |
| EEG participants (47, inferred from the ERP tests) | the 47 the authors used; everyone with usable EEG |
| Joining valid and invalid trials in cue comparisons | pooled trials; mean of the two averages |
| Electrodes for the post hoc theta test | union of both lists; non-social list; electrodes in both |
| Electrodes behind the Figure 3 sentence | both sets; anterior for theta and posterior for alpha |
| Reaction-time summary | mean; median |
| ERP trials | correct location answers only; all clean trials |
| ERP cue side | participant's view; avatar's own side |
| Test for the avatar ratings | paired over participants; over all single ratings |

If the deposited scripts settle any of these, the file tells the author to follow the scripts and cite them.

## Missing or inconsistent in the paper
- **Not supplied:** the images of Figures 2 to 4, which I read from their legends.
- **Not printed:** P values for the alpha cue-shift and 1.5 to 2.5 s comparisons, the sample size for the cluster tests, and units for the ERP amplitudes (microvolts assumed).
- **Printed statistics that disagree:** t(48) = 1.102 with P = 0.315, and F(1,48) = 0.142 with P = 0.798. The criteria do not use either as a value to match.
- **Wording that disagrees:** the Abstract says theta increased during cueing, while the Results say it decreased. The Results also cite Figure 4 Panel C for a theta effect that the legend places in Panel B.

## End of run

22 turns, 5 minutes, $1.73 at API prices, result: success.
