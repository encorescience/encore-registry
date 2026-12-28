# larosa-2025 · claims · run 52055219231

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py; grep -rl "larosa\|14647059" --include=* . 2>/dev/null | grep -v '^./.git/' | head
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
[... 419 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{p=1} /^#+ .*[Aa]uthor/{p=0} p' docs/protocol.md | head -400; grep -n '^#' docs/protocol.md; ls -la paper; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/match/zenodo-14647059.yaml
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 350 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.bpsgos.2025.100455.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/larosa-2025.yaml; grep -n -A12 "larosa" papers/manifest.yaml papers/keys.yaml; ls claims; which pdftotext; pdftotext -layout paper/*mmc1.pdf - | head -900; python3 -c "import openpyxl"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -il "xlsx\|spreadsheet" claims/*.yaml | head -20; grep -ih -B1 -A3 "xlsx\|spreadsheet" claims/*.yaml | head -120; grep -n -i "supplement\|source data\|raw data" docs/protocol.md | head -30
```

```
claims/aimon-2019.yaml
claims/bardsley-2018.yaml
claims/barzo-2025.yaml
claims/beinlich-2024.yaml
claims/belal-2026.yaml
claims/bouabid-2026.yaml
claims/carcea-2021.yaml
claims/chantranupong-2023.yaml
claims/chartrand-2023.yaml
claims/chehade-2026.yaml
claims/cogno-2023.yaml
claims/dana-2016.yaml
claims/fleming-2026.yaml
claims/gabriel-2025.yaml
claims/haley-2018.yaml
claims/hart-2024.yaml
claims/henze-2000.yaml
claims/huang-2025.yaml
claims/inagaki-2022.yaml
claims/iram-2024.yaml
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/tpwonglab/social-ensemble-analysis repo && cd repo && git log -5 --format='%H %ad %s' && find . -path ./.git -prune -o -type f -printf '%s %p\n' | head -100
curl -s https://zenodo.org/api/records/14647059 | python3 -I -c "
import json,sys; m=json.load(sys.stdin)['metadata']; print(m['title'],m.get('description'),m.get('publication_date'),m.get('version'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/x.py <<'E'
import zipfile,re,sys
import xml.etree.ElementTree as ET
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
z=zipfile.ZipFile(sys.argv[1])
ss=[''.join(t.text or '' for t in si.iter('{%s}t'%ns['m'])) for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',ns)]
wb=ET.fromstring(z.read('xl/workbook.xml'))
names=[s.get('name') for s in wb.find('m:sheets',ns)]
for i,n in enumerate(names,1):
    print('=====',n)
    r=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
    for row in r.iter('{%s}row'%ns['m']):
        out=[];num=0
        for c in row.findall('m:c',ns):
            v=c.find('m:v',ns)
            if v is None: continue
            if c.get('t')=='s':
                s=ss[int(v.text)].strip()
                if s: out.append(c.get('r')+'='+s)
            else: num+=1
        if out or num: print(' | '.join(out),f'[{num} numeric]' if num else '')
E
python3 -I $TMPDIR/x.py paper/*mmc2.xlsx
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat functions/csi.m functions/ensemble.m functions/binning.m simulate.m .gitmodules; mkdir -p ../mlx && cd ../mlx && unzip -qo ../repo/ensemble_activity_firingrate_seg40_CSDS.mlx && python3 -I - <<'E'
import re,html
s=open('matlab/document.xml',encoding='utf8').read()
print(html.unescape(re.sub(r'<[^>]+>','',re.sub(r'<w:p[ >]','\n<w:p ',s).replace('<![CDATA[','').replace(']]>',''))))
E
```

```
<persisted-output>
Output too large (44.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c81e9ebe-000b-4ce0-9ff1-96f3dce70078/tool-results/brakzdops.txt

Preview (first 2KB):
function csi(filename, experimentName)
    if isempty(filename)
        quit(2);
    end

    data = load(filename);
    NeuP = data.NeuP;
    HeadX = data.HeadX;
    HeadY = data.HeadY;
    Speed = data.Speed;


    % Determine how many segments
    [seg,frame]=size(NeuP);
    seg = 1:seg;
    num_seg = numel(seg);
[... 69 more lines not kept]
```

**Agent**

The text, supplement and code are all present. Next: the rest of the code, and the reported means and test values from the supplement's statistics rows.

**Agent calls Bash**

```bash
sed -n '60,1200p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c81e9ebe-000b-4ce0-9ff1-96f3dce70078/tool-results/brakzdops.txt | cut -c1-260 | awk 'length>0' | head -c 29000
```

```
meanP_SZOccu(PixelNoX,PixelNoY,numel(num_seg))=0;
    for i=1:num_seg
        for m=1:PixelNoX
            for n=1:PixelNoY
                indices = find(SZ(frames,1)==m & SZ(frames,2)==n);
                meanP_SZOccu(m,n,i)=(sum(NeuP(seg(i),indices))/numel(indices))*5;
            end
        end
    end
    meanP(numel(num_seg))=0;
    PSZOccu=SZOccu/(frame);
    for i=1:num_seg
        meanP(i)=(sum(NeuP(seg(i),frames))/numel(frames))*5;
    end
    MSI(PixelNoX,PixelNoY,numel(num_seg))=0;
    for i=1:num_seg
        for r=1:PixelNoX
            for s=1:PixelNoY
                MSI(r,s,i)=PSZOccu(r,s)*(meanP_SZOccu(r,s,i))*(log2((meanP_SZOccu(r,s,i)/meanP(i))));
                SPARtop(r,s,i)=(PSZOccu(r,s)*meanP_SZOccu(r,s,i));
[... 656 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -I - <<'E'
s=open('x.py').read().replace("else: num+=1","else: num+=1; nums.append(c.get('r')+'='+v.text[:8])").replace("out=[];num=0","out=[];num=0;nums=[]")
s=s.replace("if out or num: print(' | '.join(out),f'[{num} numeric]' if num else '')","""
        if any(re.search(r'=(Mean$|N$|Std. Error|One|Tukey|Kruskal|Paired|Mann|Student|Wilcoxon|ChiSq|DF|Prob|con vs|res vs|Two)',o) for o in out) and nums: print([o for o in out if '=Mean' in o or '=N' in o or 'Std' in o or 'way' in o or 'vs' in o or 'Krus' in o or 'Chi' in o or 'DF' in o], *nums)
        elif out and out[0].split('=')[1].startswith('Fig'): print(out)""")
open('y.py','w').write(s)
E
python3 -I y.py paper/*mmc2.xlsx
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i "s/v.text\[:8\]/format(float(v.text),'.4g')/" y.py && python3 -I y.py paper/*mmc2.xlsx | grep -v "^\['A" | grep "Mean\|C44=P\|vs\|One-way\|Krus\|C82\|^\[\]"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c81e9ebe-000b-4ce0-9ff1-96f3dce70078/tool-results/brakzdops.txt; awk '/Create m/{p=1} p' $F | cut -c1-240 | awk 'NF'; head -c 0 $F; grep -n "SPAR\|endS2new" $F | head
```

```
%% Create mouse
    suffixes = [""];
    if experimentName == "SDT"
        suffixes = ["_A", "_N"];
    end
    mice = struct();
    for k = 1:length(suffixes)
        clear Angle Angle2 Xbox Ybox DistanceH Compass;
        suffix = suffixes(k);
        mouse = struct();
        %% Calculate behavioural Distance, Angle and Compass
        if experimentName == "Def"
            DistanceH(numel(HeadX))=0;DistanceH=DistanceH.';
            Angle(numel(HeadX))=0;Angle=Angle.';Angle2=Angle;
            Compass(numel(HeadX))=0;
            Compass = Compass.';
            for i=1:numel(HeadX)
                DistanceH(i)=sqrt((HeadX(i)-HeadX2(i))^2+(HeadY(i)-HeadY2(i))^2);
                a=sqrt((NoseX(i)-HeadX2(i))^2+(NoseY(i)-HeadY2(i))^2);
                b=sqrt((NoseX(i)-HeadX(i))^2+(NoseY(i)-HeadY(i))^2);
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/mlx && python3 -I - <<'E'
import re,html
s=open('matlab/document.xml',encoding='utf8').read()
for c in re.findall(r'<!\[CDATA\[(.*?)\]\]>',s,flags=re.S):
    i=c.find('if isempty(extract(segment.session')
    if i>=0: print(c[i:])
E
ls matlab; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c81e9ebe-000b-4ce0-9ff1-96f3dce70078/tool-results/brakzdops.txt; grep -n "Approach\|Escape\|CellReg" -r $TMPDIR/code/repo --include=*.m | head
cd  git status --short | head; head -40 claims/bender-2026.yaml
```

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i "pdf\|fitz\|mupdf\|yaml"
```

```
if isempty(extract(segment.session,'Def'))==0
    Figure1c_DistHead=mean(DistanceH)
    Figure1c_AngleHead=mean(Angle(isfinite(Angle)))
    Figure2a_D10=sum(numel(find(DistanceH<=10)))/numel(DistanceH)
    Figure2a_A50=sum(numel(find(Angle<=50)))/numel(Angle)
    if exist('ensb_Behav40')
        Figure3a_close=totalNeuP_C40C/8
        Figure3a_far=totalNeuP_C40F/8
        Figure3b_CSI=ensb_Behav40.ensbCSI_Behav_A50_D10
        Figure3c_EnsembleSize=ensb_Behav40.ensbPercent
        Figure4a_interaction=numel(ensb_Behav40.CloseEvents)
        tempMSIindex=isfinite(place.All_MSI);tempMSIfinite=find(tempMSIindex==1);finiteensbID=intersect(ensb_Behav40.ensbID,tempMSIfinite);
        Figure4c_mSI=mean(place.All_MSI(finiteensbID))
    end
    FigureS2a_Dfar=sum(numel(find(DistanceH>=25)))/numel(DistanceH)
    FigureS2b_Compass=mean(Compass(isfinite(Compass)))
    FigureS2c_Displacement=sum(Displacement)/length(Displacement)*5*60
    FigureS2d_ISR=sum(mean(NeuP))/numel(DistanceH)*5
   
else
[... 67 more lines not kept]
```

```
PyYAML                    6.0.5
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.bpsgos.2025.100455.supp-mmc1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -I - paper/*mmc2.xlsx <<'E'
import zipfile,re,sys
z=zipfile.ZipFile(sys.argv[1])
for i in range(1,10):
    s=z.read(f'xl/worksheets/sheet{i}.xml').decode()
    f=re.findall(r'<c r="([A-Z]+\d+)"[^>]*><f([^>]*)>([^<]*)</f>',s)
    print(i,len(f),[(a,c) for a,b,c in f if c][:40])
print(z.namelist())
E
cd  grep -n "claims_check\|claims/" .github/workflows/papers.yml | head -30
grep -n -B2 -A12 "Data S1" claims/barzo-2025.yaml claims/beinlich-2024.yaml | sed -n '1,90p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -I - paper/*mmc2.xlsx <<'E'
import zipfile,re,sys
import xml.etree.ElementTree as ET
n='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
z=zipfile.ZipFile(sys.argv[1]); r=ET.fromstring(z.read('xl/worksheets/sheet5.xml'))
v={c.get('r'):float(c.find(n+'v').text) for c in r.iter(n+'c') if c.find(n+'v') is not None and c.get('t') is None}
g=lambda c,i:v.get(f'{c}{i}')
rows=[i for i in list(range(25,33))+list(range(36,43))+list(range(46,54)) if g('B',i) is not None]
def test(name,out,f):
    ok=[abs(g(out,i)-f(i))<0.02*max(1,abs(g(out,i))) for i in rows if None not in (g('B',i),g('C',i),g('D',i),g('E',i),g(out,i))]
    print(name,sum(ok),'/',len(ok))
B,C,D,E=[lambda i,c=c:g(c,i) for c in 'BCDE']
test('STM=F2-F1','F',lambda i:C(i)-B(i)); test('STM=%','F',lambda i:(C(i)-B(i))/B(i)*100)
test('SN=N-F2','G',lambda i:D(i)-C(i)); test('SN=N/(N+F2)','G',lambda i:D(i)/(D(i)+C(i)))
test('SN=N-F1','G',lambda i:D(i)-B(i))
test('LTM=D2-F1','H',lambda i:E(i)-B(i)); test('LTM=D2-F2','H',lambda i:E(i)-C(i))
r=range(77,88)
for a,b,k,p,q in (('A','C','SN-',None,None),('B','D','SN+',None,None)):
    pass
for lab,ratio,nov,fam,sir,s1,s2s in (('SN-','C','C','E','E','G','IJ'),('SN+','D','D','F','F','H','IJ')):
    k=[i for i in range(58,68) if g(ratio,i) is not None]
    for off in (19,):
        print(lab,len(k),'N/(N+F)',sum(abs(g(ratio,i)-g(nov,i+off)/(g(nov,i+off)+g(fam,i+off)))<.01 for i in k if g(nov,i+off)),
         *[('s2/s1 '+s2,sum(abs(g(sir,i)-g(s2,i+off)/g(s1,i+off))<.02 for i in k if g(s2,i+off) and g(s1,i+off))) for s2 in s2s], 'ratio>.5:',sum(g(ratio,i)>.5 for i in k))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -I - paper/*mmc2.xlsx <<'E'
import zipfile,re,sys,itertools
import xml.etree.ElementTree as ET
n='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
z=zipfile.ZipFile(sys.argv[1]); r=ET.fromstring(z.read('xl/worksheets/sheet5.xml'))
v={c.get('r'):float(c.find(n+'v').text) for c in r.iter(n+'c') if c.find(n+'v') is not None and c.get('t') is None}
g=lambda c,i:v.get(f'{c}{i}')
F={'x/(x+y)':lambda x,y:x/(x+y),'x/y':lambda x,y:x/y,'(x-y)/(x+y)':lambda x,y:(x-y)/(x+y),'x-y':lambda x,y:x-y}
for ratio in 'CDEF':
  k=[i for i in range(58,68) if g(ratio,i) is not None]
  for off in (18,19,20):
    for a,b in itertools.permutations('CDEFGHIJ',2):
      for nm,f in F.items():
        try: m=sum(abs(g(ratio,i)-f(g(a,i+off),g(b,i+off)))<.01 for i in k if g(a,i+off) is not None and g(b,i+off) is not None)
        except ZeroDivisionError: continue
        if m>=max(4,len(k)//2): print(ratio,len(k),off,a,b,nm,m)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/larosa-2025.yaml <<'EOF'
# Claims for Larosa et al. (2025), Biol Psychiatry Glob Open Sci, "Diminished Social Memory and
# Hippocampal Correlates of Social Interactions in Chronic Social Defeat Stress Susceptibility".
# Its data are in ZENODO:14647059 ("Raw miniscope and behavioral data for the publication").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
#
# Text read. The version of record as open access JATS in PubMed Central (PMC11925529), with
# Methods, Results, Discussion and legends (paper/10.1016-j.bpsgos.2025.100455.txt), and the
# supplement: mmc1.pdf (Figures S1 to S4, seen), mmc2.xlsx (Raw Data and Statistical Analyses,
# below "mmc2") and mmc3.xlsx (Key Resources Table). No PDF of the main text was supplied, so
# Figures 1 to 5 were not seen; their legends and mmc2 were read instead. The legends give only
# asterisks, so nearly all p-values below come from mmc2, where the quote checker cannot find
# them; each such entry is marked "mmc2" with its sheet. From mmc2 the reader read the column
# titles and the summary and test rows (mean, N, SEM, ANOVA, post hoc). Its per-animal values were
# not displayed; for Figure 5 only, scripts tested which arithmetic links the raw columns to the
# index columns and printed match counts (used in the fig5 claims). The bioRxiv preprint
# (doi:10.1101/2024.08.06.606823) was not read. On the archive only the title and description of
# the dataset were read.
#
# Code read. github.com/tpwonglab/social-ensemble-analysis, commit f428913 (2024-12-16):
# functions/binning.m (5 Hz binning, inferred spikes, distance, angle, compass),
# functions/ensemble.m (social ensemble and its CSI), functions/csi.m (single-cell CSI and spatial
# information), simulate.m (driver), and ensemble_activity_firingrate_seg40_CSDS.mlx (below "the
# mlx"), which prints one value per recording under the name of the figure panel it feeds. The
# code has no CellReg step, no approach or escape scoring, no interaction zone or corner timing,
# no social memory test and no group statistics.
#
# Data the paper used. Male C57BL/6 mice, 2 to 3 months; CD1 retired breeders as aggressors.
#   - Imaging cohort (Figs 1 to 4, S1, S2): GCaMP6f in dorsal CA1, UCLA Miniscope v3. Groups
#     control (con), resilient (res), susceptible (sus). Fig S1 has 9, 10 and 8 mice. Recordings
#     during cohousing after defeats 2, 5 and 8 (Def2, Def5, Def8), 1 hour after defeat: con 7, 8,
#     8; res 10, 8, 10; sus 6, 8, 7 recordings (72 in all) for behavior and spike rate; con 6, 8,
#     7; res 10, 8, 10; sus 6, 8, 6 (69 in all) for the social ensemble. Social interaction test
#     (SIT) on day 9, two 150 s sessions, empty enclosure (SIT1) then a novel CD1 in it (SIT2):
#     con 7, res 10, sus 6 mice for head distance and angle.
#   - Second cohort (Fig S3): con 8, res 12, sus 18. Fig S4: res 11, sus 12, SIT with a CD1 and
#     with a C57BL/6 target. Social memory after CSDS (Fig 5B): con 8, res 7, sus 8. Social novelty
#     test before CSDS (Fig 5D): 17 stressed mice.
#   Measured variables: DeepLabCut body parts of subject and neighbor; CNMF-E neurons; timestamps;
#   CellReg registration; TopScan zone times; cup exploration times.
#   Group: a stressed mouse with a social interaction ratio (SIT2 zone time / SIT1 zone time) above
#   1 is resilient, every other stressed mouse susceptible (Methods, Chronic Social Defeat Stress).
#   If the dataset has mouse IDs without groups, mmc2 lists the IDs of each group on every sheet.
#
# Shared method. The criteria refer to these by letter.
#   A. Signals at 5 Hz (Methods, In Vivo Calcium Imaging). binning.m: 200 ms bins; positions
#      averaged and CNMF-E S summed per bin; HeadX/Y are the coordinates named xn, yn and NoseX/Y
#      those named xh, yh. An inferred spike is a local maximum (findpeaks) of a neuron's binned S,
#      set to 1, all else 0 (NeuP). The Methods say only that the rising phase was binarized; the
#      code settles how.
#   B. Dist head is the distance from the subject's head to the neighbor's head, or in the SIT to
#      the mean position of the enclosure (xbox, ybox). Angle head is the angle at the subject's
#      head between its nose and that target, 0 to 180 degrees (binning.m; Results, Mouse
#      Behaviors, paragraph 2). One value per recording: the mean over all analysed frames (finite
#      ones for angle in cohousing), or over the frames of each SIT session (the mlx).
#   C. Social interaction frame (D10 and A50): Dist head < 10 cm and Angle head < 50 degrees. A bout
#      is a run of at least 5 such frames (Methods, Social Ensembles). ensemble.m clears the first
#      25 and last 16 frames, and marks one event at the fifth frame of each run. Far bouts are the
#      same with Dist head > 25 cm (binning.m, the mlx).
#   D. Social ensemble: neurons active in at least 40% of bouts (Methods). ensemble.m: active is at
#      least one inferred spike from 25 frames before to 15 frames after the event; the neuron is
#      kept when its count of active bouts exceeds fix(0.4 x number of bouts). The Methods' "at
#      least 40%" is the main rule and the code's strict one a variant. In the SIT the ensemble is
#      built per session, with the other session's interaction frames set to zero.
#   E. CSI: cosine between the ensemble's mean inferred spike vector C and the binary interaction
#      vector B, B.C / (|B| |C|) (ensemble.m). The formula printed in the Methods has a factor 2 and
#      its subscripts are garbled in the text; it can be read as (a) twice the cosine, which
#      changes no comparison between groups, or (b) 2 B.C / (|B|^2 |C|^2). The paper names the
#      index a cosine similarity, and mmc2's means (0.13 to 0.23) are to be compared with the
#      code's form, which is the main result; (b) is shown as a variant.
#   F. Two-way ANOVA of group and session (Def2, Def5, Def8, or SIT1, SIT2) with their interaction,
#      every recording an independent observation: the residual degrees of freedom in mmc2 (63 for
#      72 recordings, 60 for 69, 40 for 46) fix this. "Effect test of group" (legends) is JMP's
#      term for the marginal (type III) test, so type III sums of squares are used. The means that
#      Tukey's test compares are not stated; the readings are (a) least-squares means of the
#      model, (b) group means pooled over sessions, both with the model's residual variance.
#      One-way ANOVA is followed by Tukey's HSD. Alpha is 0.05, two-sided.
#   The length of the cohousing recording is not stated; the whole analysed recording is used, as
#   the mlx does. Thresholds at equality (the mlx has <= 10, <= 50, >= 25; the text <, <, >) cannot
#   matter for continuous values; the text is followed.
#
# Details the paper leaves open, with the readings named at the claims: the means in Tukey's test
# (F); the printed CSI formula (E); the definition of reactivation and its denominator (fig3d,
# fig3e); how approaches and escapes were scored (fig4b); the recordings pooled in Fig 2D (fig2d);
# how the ensemble's CSI was compared with that of other vectors (ensemble-csi-other-vectors);
# the time window of spatial information in the SIT (fig4c-sit); the measure behind "more time in
# the corner zones" (figs1c); how cup exploration was scored (fig5b, fig5d).
#
# Places where the paper disagrees with itself, noted at the claims: Fig S1C (text against
# mmc2), Fig 3D (approximately 50% against means of 54 to 62%), Fig S4C (Discussion against the
# test), Fig 5B social novelty in resilient mice, Fig 5D (column labels). Also in mmc2, the Def5 test of
# Fig 3A prints F(2, 42) = 0.0663 with P = 0.8070, which do not agree; no claim uses it.
schema_version: 2
paper: doi:10.1016/j.bpsgos.2025.100455
claims:
- id: figs1b-susceptible-less-interaction
  statement: >-
    In the SIT, control and resilient mice of the imaging cohort spent more time than susceptible
    mice in the interaction zone around the enclosure holding a CD1 mouse.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 1; Figure S1B
  quote: >-
    in the SIT, control and resilient mice spent more time in the area surrounding a CD1
    mouse–containing enclosure, termed the interaction zone, than susceptible mice
  statistics:
  - about: social interaction ratio, three groups (mmc2, sheet Fig S1)
    test: Kruskal-Wallis test
    statistic: H(2) = 16.3159
    p: 0.0003
    n: 9 con, 10 res, 8 sus mice
  - about: social interaction ratio, con against sus (mmc2, sheet Fig S1)
    test: post hoc Wilcoxon test
    p: 0.0006
  - about: social interaction ratio, res against sus (mmc2, sheet Fig S1)
    test: post hoc Wilcoxon test
    p: 0.0004
  - about: interaction time, session 1 against 2, con (mmc2, sheet Fig S1)
    test: paired t-test
    p: 0.0031
  - about: interaction time, session 1 against 2, res (mmc2, sheet Fig S1)
    test: paired t-test
    p: 0.0023
  - about: interaction time, session 1 against 2, sus (mmc2, sheet Fig S1)
    test: paired t-test
    p: 0.1238
  criterion: >-
    Interaction time is the time in the zone within 10 cm of the enclosure (10 x 5 cm, center of
    the north wall of a 44 x 44 cm field) in each 150 s session, and the ratio is session 2 over
    session 1 (Methods, Chronic Social Defeat Stress). TopScan made the original estimate; from
    tracking, the head position is used, a choice the paper does not make. The paper's test is on
    the ratio, Kruskal-Wallis then pairwise Wilcoxon rank-sum tests (Figure S1 legend, mmc2).
    Reproduced when the Kruskal-Wallis p < 0.05 and both con and res exceed sus with p < 0.05;
    partially reproduced when one pair does. The res against sus part is circular, as the ratio
    defines the groups, and the notes say so. Mean session 2 times (mmc2: con 99.8, res 88.2,
    sus 50.9 s) are shown beside the result.
- id: figs1c-susceptible-more-corner
  statement: Susceptible mice of the imaging cohort spent more time in the corner zones in the SIT.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 1; Figure S1C
  quote: Susceptible mice spent more time in the corner zones
  statistics:
  - about: >-
      corner ratio, three groups (mmc2, sheet Fig S1; the same H is printed for Fig S3B with
      p = 0.0345, so one of the two entries is a copy)
    test: Kruskal-Wallis test
    statistic: H(2) = 6.7323
    p: 0.073
    n: 9 con, 10 res, 8 sus mice
  - about: corner time, session 1 against 2, sus (mmc2, sheet Fig S1)
    test: paired t-test
    p: 0.2487
  criterion: >-
    The text says more time; Figure S1C shows no significant difference and mmc2 gives p = 0.073.
    Corner zones are the two corners opposite the enclosure (Figure S1A); their size is not
    printed and is read from the drawing. The measure has two readings, (a) the corner ratio
    (session 2 over session 1), the one the paper tests, and (b) corner time in session 2.
    Kruskal-Wallis then pairwise Wilcoxon tests, as in the legend. Reproduced when, under one
    reading, the Kruskal-Wallis p < 0.05 and sus exceed both con and res with p < 0.05; partially
    reproduced when the sus mean is the highest under either reading without that
    support; not reproduced otherwise. Means in mmc2, ratio con 0.69, res 0.87, sus 2.84;
    session 2 time con 18.3, res 12.3, sus 47.9 s.
- id: figs1d-similar-defeat-experience
  statement: >-
    Resilient and susceptible mice did not differ in latency to the first attack, number of attacks
    or weight change during CSDS.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 1; Figure S1D
  quote: >-
    No differences in the latency to first attack, attack number, or weight change during CSDS were
    observed between the 2 stressed groups
  statistics:
  - about: attack latency (mmc2, sheet Fig S1)
    test: Mann-Whitney test
    p: 0.731
    n: 10 res, 8 sus mice
  - about: attack number (mmc2, sheet Fig S1)
    test: Mann-Whitney test
    p: 0.421
    n: 10 res, 8 sus mice
  - about: weight change, three groups (mmc2, sheet Fig S1)
    test: Kruskal-Wallis test
    statistic: H(2) = 4.319
    p: 0.1154
    n: 9 con, 10 res, 8 sus mice
  criterion: >-
    A claim of absence, judged on the paper's tests (mmc2, sheet Fig S1), a Mann-Whitney test of
    res against sus for each mouse's mean attack latency and mean attack number, and a
    Kruskal-Wallis test over con, res and sus for weight change. Reproduced when all three have p
    > 0.05; not reproduced when any is below. Group means are given either way.
- id: fig1c-resilient-smaller-distance
  statement: >-
    During cohousing, resilient mice kept a smaller head distance to the aggressor than control mice
    did to their neighbor.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 2; Figure 1C left
  quote: >-
    During cohousing, resilient mice maintained a smaller Dist head and Angle head with aggressors
    than control mice
  statistics:
  - about: effect of group (mmc2, sheet Figure 1)
    test: two-way ANOVA
    statistic: F(2, 63) = 8.0264
    p: 0.0008
    n: con 7 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against res (mmc2, sheet Figure 1)
    test: Tukey's multiple comparisons test
    p: 0.0005
    corrected: Tukey
  criterion: >-
    Mean Dist head per recording (header A, B) for Def2, Def5 and Def8; two-way ANOVA and Tukey as in
    header F (legend and mmc2). Reproduced when the group effect has p < 0.05 and res is below con
    with Tukey p < 0.05; partially reproduced when the group effect and the direction hold but
    the pair does not reach 0.05. Means in mmc2 for Def2, Def5, Def8 are con 23.2, 22.4, 21.8;
    res 18.3, 18.8, 18.6; sus 19.9, 20.0, 21.9 cm.
- id: fig1c-resilient-smaller-angle
  statement: >-
    During cohousing, resilient mice kept a smaller head angle toward the aggressor than control
    mice did toward their neighbor.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 2; Figure 1C right
  quote: >-
    During cohousing, resilient mice maintained a smaller Dist head and Angle head with aggressors
    than control mice
  statistics:
  - about: effect of group (mmc2, sheet Figure 1)
    test: two-way ANOVA
    statistic: F(2, 63) = 6.4289
    p: 0.0029
    n: con 7 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against res (mmc2, sheet Figure 1)
    test: Tukey's multiple comparisons test
    p: 0.0072
    corrected: Tukey
  criterion: >-
    Mean Angle head per recording (header A, B), tested and judged as fig1c-resilient-smaller-distance.
    mmc2 also gives con against sus p = 0.0083 for the angle, which the text does not mention; it is
    shown beside the result. Means in mmc2 for Def2, Def5, Def8 are con 85.7, 86.4, 88.5; res
    72.3, 78.0, 73.7; sus 83.3, 76.0, 62.6 degrees.
- id: fig1d-sit-resilient-closer
  statement: In the SIT, resilient mice had a shorter head distance to the target than susceptible mice.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 2; Figure 1D middle
  quote: >-
    behavioral analysis during the SIT revealed a shorter Dist head in resilient mice than
    susceptible mice
  statistics:
  - about: effect of group over both sessions (mmc2, sheet Figure 1)
    test: two-way ANOVA
    statistic: F(2, 40) = 4.179
    p: 0.0225
    n: 7 con, 10 res, 6 sus mice
  - about: res against sus (mmc2, sheet Figure 1)
    test: Tukey's multiple comparisons test
    p: 0.0226
    corrected: Tukey
  criterion: >-
    Mean Dist head to the enclosure per mouse and SIT session (header A, B); two-way ANOVA of group and
    session and Tukey (header F). Reproduced when the group effect has p < 0.05 and res is below sus
    with Tukey p < 0.05; partially reproduced when the group effect and direction hold but the
    pair does not reach 0.05. Means in mmc2, sessions 1 and 2, are con 21.0, 17.6; res 19.8,
    18.1; sus 21.4, 22.7 cm.
- id: fig1d-sit-stressed-angle-drops
  statement: >-
    Between the SIT sessions, both susceptible and resilient mice reduced their head angle toward the
    target when the CD1 was present, while control mice did not.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 2; Figure 1D right
  quote: >-
    unlike control mice, both susceptible and resilient mice displayed a between-session reduction
    of Angle head
  statistics:
  - about: con, session 1 against 2 (mmc2, sheet Figure 1)
    test: paired t-test
    p: 0.1595
    n: 7 mice
  - about: res, session 1 against 2 (mmc2, sheet Figure 1, printed 0.002979)
    test: paired t-test
    p: 0.002979
    n: 10 mice
  - about: sus, session 1 against 2 (mmc2, sheet Figure 1, printed 0.001457)
    test: paired t-test
    p: 0.001457
    n: 6 mice
  criterion: >-
    Mean Angle head per mouse and session (header A, B); a two-sided paired t-test per group (Figure
    1D legend). Reproduced when session 2 is lower with p < 0.05 in res and in sus, and con has p >
    0.05; partially reproduced when res and sus both hold but con also drops, or when one stressed
    group holds and con does not drop. Means in mmc2, sessions 1 and 2, are con 93.6, 86.3; res
    92.1, 83.0; sus 92.5, 70.7 degrees.
- id: fig1d-sit-session2-group-effects
  statement: >-
    With the CD1 present (SIT session 2), susceptible mice had a greater head distance than resilient
    mice and a smaller head angle than control mice.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 2; Figure 1D
  quote: >-
    One-way analysis of variance of session 2 data from the SIT also revealed a group effect of
    greater Dist head and smaller Angle head in susceptible mice compared with resilient and control
    mice, respectively
  statistics:
  - about: Dist head, effect of group (mmc2, sheet Figure 1)
    test: one-way ANOVA
    statistic: F = 5.0959
    p: 0.0163
    n: 7 con, 10 res, 6 sus mice
  - about: Dist head, res against sus (mmc2, sheet Figure 1)
    test: Tukey's test
    p: 0.0288
    corrected: Tukey
  - about: Dist head, con against sus (mmc2, sheet Figure 1)
    test: Tukey's test
    p: 0.0241
    corrected: Tukey
  - about: Angle head, effect of group (mmc2, sheet Figure 1)
    test: one-way ANOVA
    statistic: F = 5.4114
    p: 0.0132
    n: 7 con, 10 res, 6 sus mice
  - about: Angle head, con against sus (mmc2, sheet Figure 1)
    test: Tukey's test
    p: 0.0142
    corrected: Tukey
  - about: Angle head, res against sus (mmc2, sheet Figure 1)
    test: Tukey's test
    p: 0.0384
    corrected: Tukey
  criterion: >-
    Session 2 values as in fig1d-sit-resilient-closer and fig1d-sit-stressed-angle-drops; one-way ANOVA
    of group and Tukey's HSD (Results and mmc2). The sentence can be read as (a) pairing distance
    with resilient and angle with control, "respectively", or (b) both measures against both
    groups, which mmc2 also supports. Reproduced when both ANOVAs have p < 0.05 and, under (a), sus
    is farther than res and has a smaller angle than con, each with Tukey p < 0.05; partially
    reproduced when this holds for one of the two measures. The two other pairs are shown.
- id: fig2a-stressed-more-close-time
  statement: >-
    During cohousing, both resilient and susceptible mice spent a larger share of time within 10 cm of
    their neighbor's head than control mice.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 3; Figure 2A left
  quote: Both stressed groups spent more time at D10 than control mice
  statistics:
  - about: effect of group (mmc2, sheet Figure 2)
    test: two-way ANOVA
    statistic: F(2, 63) = 10.48
    p: 0.0001
    n: con 7 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against res (mmc2, sheet Figure 2)
    test: Tukey's multiple comparisons test
    p: 0.0002
    corrected: Tukey
  - about: con against sus (mmc2, sheet Figure 2)
    test: Tukey's multiple comparisons test
    p: 0.0026
    corrected: Tukey
  criterion: >-
    Share of all frames of a recording with Dist head < 10 cm (header B; the mlx, Figure2a_D10), two-way
    ANOVA and Tukey (header F). Reproduced when the group effect has p < 0.05 and both res and sus
    exceed con with Tukey p < 0.05; partially reproduced when one of the two pairs does. Means in
    mmc2 for Def2, Def5, Def8 are con 15.9, 15.5, 14.0; res 27.0, 23.7, 26.7; sus 27.5, 23.1,
    22.3%.
- id: figs2a-resilient-less-far-time
  statement: >-
    During cohousing, resilient mice spent less time than control mice more than 25 cm from their
    neighbor's head.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 3; Figure S2A
  quote: resilient mice spent less time in this zone than control mice
  statistics:
  - about: effect of group (mmc2, sheet Fig S2)
    test: two-way ANOVA
    statistic: F(2, 63) = 5.542
    p: 0.0061
    n: con 7 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against res (mmc2, sheet Fig S2)
    test: Tukey's multiple comparisons test
    p: 0.006
    corrected: Tukey
  criterion: >-
    Share of all frames with Dist head > 25 cm (header B; the mlx, FigureS2a_Dfar), two-way ANOVA and
    Tukey (header F). Reproduced when the group effect has p < 0.05 and res is below con with Tukey p
    < 0.05; partially reproduced when the group effect and direction hold but the pair does not
    reach 0.05. Means in mmc2 for Def2, Def5, Def8 are con 42.0, 39.1, 35.3; res 27.1, 28.0,
    26.7; sus 34.0, 32.4, 40.1%.
- id: fig2a-susceptible-more-facing
  statement: >-
    During cohousing, susceptible mice faced their neighbor (head angle within 50 degrees) for a
    larger share of time than control mice.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 3; Figure 2A right
  quote: we found that susceptible mice remained at A50 longer than control mice
  statistics:
  - about: effect of group (mmc2, sheet Figure 2)
    test: two-way ANOVA
    statistic: F(2, 63) = 4.095
    p: 0.0213
    n: con 7 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against sus (mmc2, sheet Figure 2)
    test: Tukey's multiple comparisons test
    p: 0.0315
    corrected: Tukey
  criterion: >-
    Share of all frames with Angle head < 50 degrees, frames with no finite angle kept in the
    denominator (the mlx, Figure2a_A50); two-way ANOVA and Tukey (header F). Reproduced when the
    group effect has p < 0.05 and sus exceeds con with Tukey p < 0.05; partially reproduced when the
    group effect and direction hold but the pair does not reach 0.05. Means in mmc2 for Def2,
    Def5, Def8 are con 32.7, 31.9, 27.8; res 40.0, 36.8, 36.8; sus 30.7, 36.9, 49.7%.
- id: fig2a-susceptible-facing-increases
  statement: >-
    In susceptible mice the time spent facing the neighbor increased from the second to the eighth
    defeat session.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 3; Figure 2A right
  quote: >-
    A significant increase in time at A50 was also seen in susceptible mice between the second and
    eighth defeat session
  statistics:
  - about: sus, effect of session (mmc2, sheet Figure 2)
    test: one-way ANOVA
    statistic: F = 3.7885
    p: 0.0423
    n: 6, 8 and 7 mice in Def2, Def5 and Def8
  - about: sus, Def2 against Def8 (mmc2, sheet Figure 2)
    test: Tukey's multiple comparisons test
    p: 0.0399
    corrected: Tukey
  criterion: >-
    The A50 share of fig2a-susceptible-more-facing, sus mice only; one-way ANOVA over the three sessions
    with recordings as independent observations, then Tukey's HSD (Figure 2A legend, mmc2).
    Reproduced when the ANOVA has p < 0.05 and Def8 exceeds Def2 with Tukey p < 0.05; partially
    reproduced when Def8 exceeds Def2 and only the ANOVA reaches 0.05. The same test in con and res
    (mmc2, p = 0.4154 and 0.767) is shown.
- id: figs2b-no-compass-difference
  statement: The compass direction of the subject's head, unrelated to the target, did not differ between groups.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 3; Figure S2B
  quote: >-
    when we compared the compass angle of subject mouse head direction ... we observed no
    between-group differences
  statistics:
  - about: effect of group (mmc2, sheet Fig S2)
    test: two-way ANOVA
    statistic: F(2, 63) = 1.5572
    p: 0.2187
    n: con 7 to 8, res 8 to 10, sus 6 to 8 mice per session
  criterion: >-
    A claim of absence. Compass is the signed angle of the head-to-nose vector from the image's
    vertical axis, -180 to 180 degrees, averaged arithmetically over finite frames (binning.m; the
    mlx, FigureS2b_Compass). Two-way ANOVA (header F). Reproduced when the group effect has p > 0.05;
    not reproduced when it is below. The arithmetic mean of a circular quantity is the paper's
    measure and is used as written; a circular mean may be shown as a variant.
- id: figs2c-stressed-move-less
  statement: >-
    During cohousing recordings both stressed groups moved less than control mice, with no difference
    between resilient and susceptible mice.
  source: Results, Mouse Behaviors During CSDS Cohousing and SIT, paragraph 3; Figure S2C
  quote: >-
    while both stressed groups moved less than control mice during recording, no difference between
    resilient and susceptible groups was found
  statistics:
  - about: effect of group (mmc2, sheet Fig S2)
    test: two-way ANOVA
    statistic: F(2, 63) = 5.728
    p: 0.0052
    n: con 7 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against res (mmc2, sheet Fig S2)
    test: Tukey's multiple comparisons test
    p: 0.0151
    corrected: Tukey
  - about: con against sus (mmc2, sheet Fig S2)
    test: Tukey's multiple comparisons test
    p: 0.0105
    corrected: Tukey
  - about: res against sus (mmc2, sheet Fig S2)
    test: Tukey's multiple comparisons test
    p: 0.9379
    corrected: Tukey
  criterion: >-
    Path length of the head at 5 Hz per minute of recording (binning.m, Displacement; the mlx,
    FigureS2c_Displacement); two-way ANOVA and Tukey (header F). Reproduced when the group effect has
    p < 0.05, both res and sus are below con with Tukey p < 0.05, and res against sus has p > 0.05;
    partially reproduced when res against sus has p > 0.05 and one stressed group is below con.
    Means in mmc2 for Def2, Def5, Def8 are con 326, 288, 273; res 211, 193, 187; sus 223, 170,
    161 (cm/min; the figure's axis is in m/min).
- id: figs2d-resilient-higher-spike-rate
  statement: >-
    During cohousing the inferred spike rate of all recorded dCA1 neurons was higher in resilient than
    in control mice.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 1; Figure S2D
  quote: >-
    We found an elevated inferred spike rate of dCA1 neurons in resilient compared with control mice
  statistics:
  - about: effect of group (mmc2, sheet Fig S2, printed "P-0.0341")
    test: two-way ANOVA
    statistic: F(2, 63) = 3.565
    p: 0.0341
    n: con 7 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against res (mmc2, sheet Fig S2)
    test: Tukey's multiple comparisons test
    p: 0.0388
    corrected: Tukey
  criterion: >-
    Per recording, inferred spikes (header A) averaged over neurons and frames, times 5 for Hz (the
    mlx, FigureS2d_ISR); two-way ANOVA and Tukey (header F). Reproduced when the group effect has p <
    0.05 and res exceeds con with Tukey p < 0.05; partially reproduced when the group effect and
    direction hold but the pair does not reach 0.05. Means in mmc2 for Def2, Def5, Def8 are con
    0.035, 0.035, 0.030; res 0.046, 0.041, 0.043; sus 0.051, 0.042, 0.034 Hz.
- id: ensemble-csi-above-shuffle
  statement: >-
    The social ensemble's activity is more similar to the social interaction bout vector than expected
    by chance, its cosine similarity index (CSI) exceeding 95% of those with shuffled bout vectors.
  source: Methods and Materials, Social Ensembles, paragraph 1
  quote: >-
    We found that the cosine similarity index (CSI) ... of the social ensemble vector ... was
    significantly higher than 95% of shuffled social interaction bout vectors (10,000 shuffled
    vectors)
  criterion: >-
    Ensemble and CSI as in header C, D and E. Shuffle as in ensemble.m, the interaction vector cut into
    8 equal consecutive pieces (the last takes the remainder) and rebuilt in 10,000 different random
    orders of the 40,320 possible. A recording passes when its CSI exceeds that of more than 95% of
    the shuffles. The paper does not say whether every recording passed. The readings are (a) every
    cohousing recording with an ensemble passes, (b) the recordings' CSI exceeds the 95th percentile
    of their shuffles on average (mean CSI above mean 95th percentile). Reproduced when either
    holds; partially reproduced when neither holds but more than half of the recordings pass. The
    number that pass is given. The random seed is a standard choice.
- id: ensemble-csi-other-vectors
  statement: >-
    The social ensemble's activity is less similar to other behavioral vectors, such as running speed
    and head direction, than to social interaction.
  source: Methods and Materials, Social Ensembles, paragraph 1
  quote: >-
    The social ensemble vector also showed poorer similarity with other behavioral vectors, such as
    subject mouse running speed and head direction
  depends_on:
  - ensemble-csi-above-shuffle
  criterion: >-
    CSI of the same ensemble vector with running speed (head displacement per frame times 5) and with
    compass head direction, as ensemble.m computes them (ensbCSI_Speed, ensbCSI_Compass), against
    its CSI with the interaction vector. The paper gives no test and does not say how similarity was
    compared. The readings are (a) the raw CSI, lower on average over cohousing recordings for speed
    and for compass, (b) the CSI relative to its own 10,000 shuffles, fewer recordings exceeding 95%
    of shuffles for speed and for compass than for interaction. Reading (a) compares a binary with
    continuous vectors, so its scale differs; both are shown. Reproduced when, under one reading,
    both vectors are less similar; partially reproduced when only one is.
- id: fig2d-ensemble40-close-over-far
  statement: >-
    The 40% ensemble has a higher inferred spike rate at the onset of close interactions (head
    distance under 10 cm) than at far encounters (over 25 cm).
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 1; Figure 2D left
  quote: >-
    An increase in the inferred calcium spike rate of the 40% ensemble was observed at the onset of
    close interactions (Dist head < 10 cm) compared with far encounters (Dist head > 25 cm)
  criterion: >-
    Ensemble and bouts as in header C and D. For each close and far event, the ensemble's mean inferred
    spikes from 25 frames before to 15 frames after it (41 frames), averaged over events (the mlx,
    mNeuP_C40C and mNeuP_C40F), and as a rate the sum over the window divided by 8 s (the mlx).
    Figure 2D reports no test, and does not say what it averages. The readings are (a) all cohousing
    recordings, one close and one far rate each, compared by the two-sided paired t-test the paper
    uses for the same measure in Figure 3A, (b) the events of single recordings, as the mlx plots
    one recording at a time (mean and SEM over events), close above far in most recordings.
    Reproduced when close exceeds far under either, with p < 0.05 for (a).
- id: fig2d-ensemble10-no-distance-effect
  statement: >-
    The inferred spike rate of the 10% ensemble is similar at close and far distances from the
    aggressor.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 1; Figure 2D right
  quote: >-
    The inferred calcium spike rate of the 10% ensemble remained similar regardless of distance from
    the aggressor
  criterion: >-
    A claim of absence for which the paper names no test. The 10% ensemble is built as in header D with
    10% in place of 40% (ensemble.m), and its close and far rates are computed as in
    fig2d-ensemble40-close-over-far. The test is the paired t-test that Figure 3A applies to the same
    measure in the 40% ensemble, over all cohousing recordings; that it applies here is an
    assumption. Reproduced when p > 0.05, not reproduced when p < 0.05. The close minus far
    difference is given beside that of the 40% ensemble.
- id: fig3a-close-over-far-except-susceptible-def2
  statement: >-
    In every cohousing session and group, social ensemble neurons fired more when the subject was
    close to the target than when it was far, except in susceptible mice after the second defeat.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 2; Figure 3A
  quote: >-
    the inferred spiking rate of social ensemble neurons from all groups was greater when subjects
    were close to social targets than when they were far, except in susceptible mice after the second
    session of social defeat
  statistics:
  - about: Def2, con (mmc2, sheet Figure 3)
    test: paired t-test
    p: 0.0339
    n: 6 mice
  - about: Def2, res (mmc2, sheet Figure 3)
    test: paired t-test
    p: 0.0073
    n: 10 mice
  - about: Def2, sus (mmc2, sheet Figure 3)
    test: paired t-test
    p: 0.6109
    n: 6 mice
  - about: Def5, con (mmc2, sheet Figure 3)
    test: paired t-test
    p: 0.0242
    n: 8 mice
  - about: Def5, res (mmc2, sheet Figure 3)
    test: paired t-test
    p: 0.0002
    n: 8 mice
  - about: Def5, sus (mmc2, sheet Figure 3)
    test: paired t-test
    p: 0.0004
    n: 8 mice
  - about: Def8, con (mmc2, sheet Figure 3)
    test: paired t-test
    p: 0.00007
    n: 7 mice
  - about: Def8, res (mmc2, sheet Figure 3)
    test: paired t-test
    p: 0.0018
    n: 10 mice
  - about: Def8, sus (mmc2, sheet Figure 3)
    test: paired t-test
    p: 0.0096
    n: 6 mice
  criterion: >-
    Per recording, the close and far rates of the social ensemble (the mlx, Figure3a_close and
    Figure3a_far; measure as in fig2d-ensemble40-close-over-far); a two-sided paired t-test per group
    and session (Figure 3A legend), uncorrected. Reproduced when close exceeds far with p < 0.05 in
    the eight group and session cells other than sus Def2, and sus Def2 has p > 0.05; partially
    reproduced when sus Def2 has p > 0.05 and close exceeds far on average in the other eight, with p
    < 0.05 in at least half of them; not reproduced otherwise. Means in mmc2 (close, far) are,
    for sus, 0.093, 0.086 (Def2), 0.091, 0.065 (Def5) and 0.093, 0.061 (Def8) Hz.
- id: fig3b-resilient-higher-csi
  statement: >-
    During cohousing the CSI between social ensemble activity and social interaction was higher in
    resilient than in both susceptible and control mice.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 2; Figure 3B
  quote: >-
    Social ensembles showed a greater CSI in resilient mice than in both susceptible and control mice
  statistics:
  - about: effect of group (mmc2, sheet Figure 3)
    test: two-way ANOVA
    statistic: F(2, 60) = 5.606
    p: 0.0059
    n: con 6 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against res (mmc2, sheet Figure 3)
    test: Tukey's multiple comparisons test
    p: 0.0093
    corrected: Tukey
  - about: res against sus (mmc2, sheet Figure 3)
    test: Tukey's multiple comparisons test
    p: 0.0368
    corrected: Tukey
  criterion: >-
    CSI of the social ensemble per recording (header C, D, E; the mlx, Figure3b_CSI); two-way ANOVA and
    Tukey (header F). Reproduced when the group effect has p < 0.05 and res exceeds both con and sus
    with Tukey p < 0.05; partially reproduced when one of the two pairs does. Means in mmc2 for
    Def2, Def5, Def8 are con 0.135, 0.136, 0.137; res 0.225, 0.174, 0.224; sus 0.154, 0.154,
    0.135.
- id: fig3c-resilient-larger-ensemble
  statement: >-
    Across cohousing sessions the social ensemble was a larger share of the recorded neurons in
    resilient than in control mice.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 2; Figure 3C
  quote: >-
    social ensemble size, which represents the percentage of recorded neurons in social ensembles,
    was also greater in resilient than in control mice
  statistics:
  - about: effect of group (mmc2, sheet Figure 3)
    test: two-way ANOVA
    statistic: F(2, 60) = 3.718
    p: 0.03
    n: con 6 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against res (mmc2, sheet Figure 3)
    test: Tukey's multiple comparisons test
    p: 0.0288
    corrected: Tukey
  criterion: >-
    Neurons in the social ensemble (header C, D) over all neurons of the same recording (Methods, Social
    Ensembles, paragraph 2; the mlx, Figure3c_EnsembleSize); two-way ANOVA and Tukey (header F).
    Reproduced when the group effect has p < 0.05 and res exceeds con with Tukey p < 0.05; partially
    reproduced when the group effect and direction hold but the pair does not reach 0.05. Means in
    mmc2 for Def2, Def5, Def8 are con 11.9, 10.9, 7.5; res 21.5, 19.1, 20.1; sus 21.3, 19.8,
    14.3%.
- id: fig3d-half-of-neurons-reactivate
  statement: On average about half of the recorded dCA1 neurons were active again across the CSDS cohousing sessions.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 2; Figure 3D left
  quote: On average, approximately 50% of neurons reactivated across CSDS cohousing sessions
  expected:
  - quantity: reactivated neurons, all recorded cells, con (mean, SEM as tolerance; mmc2, sheet Figure 3)
    value: 61.5
    tolerance: 3.3
    unit: "%"
  - quantity: reactivated neurons, all recorded cells, res (mean, SEM as tolerance; mmc2, sheet Figure 3)
    value: 53.6
    tolerance: 3.3
    unit: "%"
  - quantity: reactivated neurons, all recorded cells, sus (mean, SEM as tolerance; mmc2, sheet Figure 3)
    value: 58.0
    tolerance: 6.4
    unit: "%"
  criterion: >-
    The text says approximately 50%; mmc2 gives group means of 53.6 to 61.5%, so those are the expected
    values. Neurons are matched across Def2, Def5 and Def8 with CellReg (Methods, Social Ensembles,
    paragraph 2), its settings not stated; the authors' registration is used if the dataset holds
    it, otherwise CellReg's defaults. The definition of a reactivated neuron is given nowhere, in the
    text, legends, supplement or code. There is one value per mouse (mmc2, 8 con, 10 res, 7 sus).
    The readings are, per mouse, (a) neurons found in at least two sessions over all distinct
    registered neurons, (b) for each pair of sessions the matched neurons over the neurons of the
    earlier session, averaged over pairs, (c) as (b) over the neurons of the later session, (d) as
    (b) over the union of both sessions. Reproduced when under one reading all three means are
    within tolerance; partially reproduced when under one reading all three lie between 45 and
    67.65% (the text's 50% and the highest mean in mmc2, each widened by 10%).
- id: fig3d-ensemble-reactivation-comparable
  statement: >-
    Approximately 50% to 70% of social ensemble neurons were active again across cohousing sessions,
    and this share was comparable across groups.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 2; Figure 3D right
  quote: >-
    Approximately 50% to 70% of social ensemble neurons reactivated across CSDS cohousing sessions and
    remained comparable across groups
  depends_on:
  - fig3d-half-of-neurons-reactivate
  criterion: >-
    Registration and the readings of reactivation as in fig3d-half-of-neurons-reactivate, applied to
    ensemble neurons (header D). A further choice is open, whether an ensemble neuron of one session is
    reactivated when it is (i) recorded in another session or (ii) in the ensemble of another
    session as well; (i) fits "ensemble neurons reactivated". The range part holds when all three
    group means lie between 45 and 77% (50 to 70% widened by 10% of each bound) under one reading.
    The absence part is judged on the paper's test, a one-way ANOVA of group (Figure 3 legend; mmc2 names it
    but prints no value), run under the reading that meets the range (all are shown), and holds
    when p > 0.05. Reproduced when both hold, partially reproduced when one does. Means in
    mmc2 are con 63.9, res 56.9, sus 65.6%.
- id: fig3e-susceptible-less-ensemble-reactivation
  statement: >-
    In the SIT, susceptible mice reactivated a smaller share of social ensemble neurons than resilient
    and control mice.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 2; Figure 3E right
  quote: >-
    We found that susceptible mice displayed reduced reactivation of social ensemble neurons compared
    with resilient and control mice
  statistics:
  - about: social ensemble, effect of group (mmc2, sheet Figure 3)
    test: one-way ANOVA
    statistic: F(2, 18) = 8.1264
    p: 0.0031
    n: 6 con, 10 res, 5 sus mice
  - about: social ensemble, con against sus (mmc2, sheet Figure 3)
    test: Tukey's multiple comparisons test
    p: 0.038
    corrected: Tukey
  - about: social ensemble, res against sus (mmc2, sheet Figure 3)
    test: Tukey's multiple comparisons test
    p: 0.002
    corrected: Tukey
  - about: all recorded cells, effect of group (mmc2, sheet Figure 3; no Tukey pair reaches 0.05)
    test: one-way ANOVA
    statistic: F(2, 18) = 3.7757
    p: 0.0427
    n: 5 con, 10 res, 6 sus mice
  criterion: >-
    CellReg matching as in fig3d-half-of-neurons-reactivate. The paper compares "the reactivation of dCA1
    neurons recorded in CSDS cohousing during the SIT" and defines it no further. The readings are,
    per mouse, the share of social ensemble neurons (header D) of the cohousing sessions that are found
    in the SIT recording, taken (a) over the ensemble neurons of all cohousing sessions pooled, or
    (b) per cohousing session and averaged; and (c) the share of the SIT ensemble's neurons that were
    recorded in any cohousing session. One-way ANOVA of group and Tukey's HSD (Figure 3E legend).
    Reproduced when, under one reading, the ANOVA has p < 0.05 and sus is below both res and con with
    Tukey p < 0.05; partially reproduced when one pair is. Means in mmc2 are con 47.7, res
    55.9, sus 24.4%. The same analysis on all recorded cells (con 49.2, res 46.9, sus 28.2%) is
    shown.
- id: fig4a-similar-bout-number-cohousing
  statement: The number of social interaction bouts during CSDS cohousing was similar in the three groups.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 3; Figure 4A left
  quote: The number of social bouts during CSDS cohousing was similar in the different mouse groups
  statistics:
  - about: effect of group (mmc2, sheet Figure 4)
    test: two-way ANOVA
    statistic: F(2, 60) = 0.0944
    p: 0.9101
    n: con 6 to 8, res 8 to 10, sus 6 to 8 mice per session
  criterion: >-
    A claim of absence. Bouts counted per recording as in header C (the mlx, Figure4a_interaction);
    two-way ANOVA (header F). Reproduced when the group effect has p > 0.05, not reproduced when it is
    below. Means in mmc2 for Def2, Def5, Def8 are con 23.8, 26.6, 24.0; res 29.2, 22.5, 26.5; sus
    28.3, 29.0, 22.2.
- id: fig4a-susceptible-fewer-sit-bouts
  statement: Susceptible mice had fewer social interactions with the aggressor in the SIT.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 3; Figure 4A right
  quote: As expected, susceptible mice interacted less with the aggressors in the SIT
  statistics:
  - about: effect of group over both SIT sessions (mmc2, sheet Figure 4)
    test: two-way ANOVA
    statistic: F(2, 36) = 5.363
    p: 0.0091
    n: 5 con, 10 res, 6 sus mice
  - about: res against sus (mmc2, sheet Figure 4)
    test: Tukey's test
    p: 0.0081
    corrected: Tukey
  - about: con against sus (mmc2, sheet Figure 4)
    test: Tukey's test
    p: 0.0636
    corrected: Tukey
  criterion: >-
    Bouts (header C) toward the enclosure's position, counted in each SIT session (the mlx,
    Figure4a_interaction_SIT; ensemble.m separates the sessions); two-way ANOVA of group and SIT
    session and Tukey (header F), the paper's test, which also takes in session 1 without a mouse.
    The text names no comparison group; mmc2 supports res only. Reproduced when the group effect has
    p < 0.05 and sus is below res with Tukey p < 0.05; partially reproduced when the group effect
    holds and sus is lowest in session 2 but the pair does not reach 0.05. Session 2 means in mmc2
    are con 19.8, res 19.6, sus 12.8.
- id: fig4b-stressed-fewer-approaches
  statement: >-
    During social bouts in cohousing, both defeated groups initiated the approach less often than
    control mice.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 3; Figure 4B left
  quote: >-
    During social bouts, both defeated groups initiated approach less frequently and reacted to
    interactions with escape behavior more than control mice
  statistics:
  - about: effect of group (mmc2, sheet Figure 4, printed "P<0.000000000000001")
    test: two-way ANOVA
    statistic: F(2, 60) = 66.43
    p: 1.0e-15
    p_relation: "<"
    n: con 6 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against res (mmc2, sheet Figure 4, printed "P=0.00000000001535")
    test: Tukey's multiple comparisons test
    p: 1.535e-11
    corrected: Tukey
  - about: con against sus (mmc2, sheet Figure 4, printed "P=0.00000000001544")
    test: Tukey's multiple comparisons test
    p: 1.544e-11
    corrected: Tukey
  criterion: >-
    The measure is the percentage of approaches initiated by the subject (Figure 4B legend). How an
    approach was scored, by hand or by a rule, is given nowhere, and the code has no such step. If the
    dataset holds the scores they are used. Otherwise the text allows, per bout (header C), (a) the
    subject initiates when its own movement reduces the head distance more than the neighbor's does
    before the bout begins, over all bouts, or (b) the same over bouts with an identified initiator;
    the length of the period before the bout is open too, and the 25 frames before the event that
    ensemble.m uses are the only window the paper's code offers. When these give different outcomes
    and no scores exist, the claim is a candidate for methods_underspecified. Two-way ANOVA and
    Tukey (header F). Reproduced when the group effect has p < 0.05 and both res and sus are below con
    with Tukey p < 0.05; partially reproduced when one is. Means in mmc2 for Def2, Def5, Def8
    are con 84.6, 78.0, 72.6; res 27.5, 22.1, 29.3; sus 31.2, 20.7, 25.2%.
- id: fig4b-stressed-more-escapes
  statement: >-
    During social bouts in cohousing, both defeated groups reacted with escape more often than control
    mice.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 3; Figure 4B right
  quote: >-
    During social bouts, both defeated groups initiated approach less frequently and reacted to
    interactions with escape behavior more than control mice
  statistics:
  - about: effect of group (mmc2, sheet Figure 4)
    test: two-way ANOVA
    statistic: F(2, 60) = 10.97
    p: 0.0001
    p_relation: "<"
    n: con 6 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against res (mmc2, sheet Figure 4)
    test: Tukey's multiple comparisons test
    p: 0.0148
    corrected: Tukey
  - about: con against sus (mmc2, sheet Figure 4)
    test: Tukey's multiple comparisons test
    p: 0.0001
    p_relation: "<"
    corrected: Tukey
  criterion: >-
    The measure is the percentage of escapes initiated by the subject (Figure 4B legend), scored in a way
    the paper does not give. If the dataset holds the scores they are used. Otherwise the text allows,
    per bout (header C), an escape when the subject's own movement increases the head distance more than
    the neighbor's does after the interaction, (a) over all bouts or (b) over bouts with an
    identified leaver; the period after the bout is open, and the 15 frames after the event that
    ensemble.m uses are the only window the paper's code offers. A candidate for
    methods_underspecified as fig4b-stressed-fewer-approaches is. Two-way ANOVA and Tukey (header F).
    Reproduced when the group effect has p < 0.05 and both res and sus exceed con with Tukey p <
    0.05; partially reproduced when one does. Means in mmc2 for Def2, Def5, Def8 are con 10.0,
    14.6, 8.7; res 28.9, 24.1, 23.2; sus 31.2, 39.4, 37.9%.
- id: fig4c-stressed-less-spatial-information
  statement: >-
    During CSDS cohousing the social ensemble's neurons carried less spatial information on average in
    both defeated groups than in control mice.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 3; Figure 4C left
  quote: >-
    We found that lower mean spatial information was carried by the social ensemble in both defeated
    groups compared with control mice during CSDS
  statistics:
  - about: effect of group (mmc2, sheet Figure 4)
    test: two-way ANOVA
    statistic: F(2, 60) = 8.517
    p: 0.0006
    n: con 6 to 8, res 8 to 10, sus 6 to 8 mice per session
  - about: con against res (mmc2, sheet Figure 4)
    test: Tukey's multiple comparisons test
    p: 0.001
    corrected: Tukey
  - about: con against sus (mmc2, sheet Figure 4)
    test: Tukey's multiple comparisons test
    p: 0.0034
    corrected: Tukey
  criterion: >-
    Per neuron, I = sum over bins of p(x) lambda(x) log2(lambda(x) / lambda), with 4 cm2 bins (2 x 2 cm
    in csi.m), only frames with the mouse moving above 5 cm/s, lambda the neuron's mean rate and p(x)
    the occupancy (Methods, Social Ensembles, paragraph 2). Rates are inferred spikes per frame times
    5, speed is that of the head, nothing is smoothed and no minimum occupancy is set (csi.m). Per
    recording, the mean over ensemble neurons (header D) with a finite value (the mlx, Figure4c_mSI).
    csi.m departs from the Methods in two ways, shown as a variant. It divides occupancy by all frames,
    not the moving ones, and it takes each bin's spikes with indices counted among the moving
    frames but applied to the full recording, which misplaces them. Two-way ANOVA and Tukey (header F).
    Reproduced when the group effect has p < 0.05 and both res and sus are below con with Tukey p <
    0.05; partially reproduced when one is. Means in mmc2 for Def2, Def5, Def8 are con 0.062,
    0.056, 0.051; res 0.041, 0.035, 0.032; sus 0.042, 0.026, 0.041.
- id: fig4c-sit-susceptible-more-spatial-information
  statement: In the SIT, social ensembles carried more spatial information in susceptible than in resilient mice.
  source: Results, dCA1 Social Ensemble Activity Throughout CSDS and the SIT, paragraph 3; Figure 4C right
  quote: >-
    social ensembles carried more spatial information in susceptible than in resilient mice during the
    SIT
  statistics:
  - about: effect of group over both SIT sessions (mmc2, sheet Figure 4)
    test: two-way ANOVA
    statistic: F(2, 34) = 4.6552
    p: 0.0163
    n: 5 con, 9 res, 6 sus mice
  - about: res against sus (mmc2, sheet Figure 4)
    test: Tukey's test
    p: 0.0263
    corrected: Tukey
  criterion: >-
    Spatial information per neuron as in fig4c-stressed-less-spatial-information, averaged over the
    ensemble of each SIT session (the mlx, Figure4c_mSI_SIT). The Methods do not say which frames enter
    it. The readings are (a) the whole SIT recording for both sessions, as csi.m has it, (b) the frames
    of each session. Two-way ANOVA of group and SIT session and Tukey (header F). Reproduced when, under
    one reading, the group effect has p < 0.05 and sus exceeds res with Tukey p < 0.05; partially
    reproduced when the group effect and direction hold but the pair does not reach 0.05. Means in
    mmc2, sessions 1 and 2, are con 0.128, 0.124; res 0.101, 0.098; sus 0.136, 0.122.
- id: figs3-avoidance-second-cohort
  statement: >-
    In a second cohort, susceptible mice avoided the CD1 mouse in the SIT, with a lower social
    interaction ratio and a higher corner ratio than control and resilient mice.
  source: Figure S3A and S3B; Results, CSDS Impairs Social Memory, paragraph 1
  quote: Susceptible mice show social avoidance in SIT despite similar CSDS experience
  statistics:
  - about: social interaction ratio, three groups (mmc2, sheet Fig S3)
    test: Kruskal-Wallis test
    statistic: H(2) = 30.13
    p: 0.0001
    p_relation: "<"
    n: 8 con, 12 res, 18 sus mice
  - about: social interaction ratio, con against sus (mmc2, sheet Fig S3)
    test: Wilcoxon test
    p: 0.0001
    p_relation: "<"
  - about: social interaction ratio, res against sus (mmc2, sheet Fig S3)
    test: Wilcoxon test
    p: 0.0001
    p_relation: "<"
  - about: corner ratio, three groups (mmc2, sheet Fig S3)
    test: Kruskal-Wallis test
    statistic: H(2) = 6.7323
    p: 0.0345
    n: 8 con, 12 res, 18 sus mice
  - about: corner ratio, con against sus (mmc2, sheet Fig S3)
    test: Wilcoxon test
    p: 0.0237
  - about: corner ratio, res against sus (mmc2, sheet Fig S3)
    test: Wilcoxon test
    p: 0.0456
  criterion: >-
    Interaction ratio as in figs1b-susceptible-less-interaction and corner ratio as reading (a) of
    figs1c-susceptible-more-corner, in the second cohort; Kruskal-Wallis then pairwise Wilcoxon
    rank-sum tests (Figure S3 legend). Reproduced when both ratios have a Kruskal-Wallis p < 0.05 and
    sus differs from con and from res, lower for interaction and higher for corner, with p < 0.05;
    partially reproduced when this holds for one ratio. The ratio of res against sus is circular, as
    it defines the groups.
- id: figs4-avoidance-specific-to-cd1
  statement: >-
    Avoidance in susceptible mice is specific to the CD1 strain. They interacted less than resilient
    mice with a CD1 target but not with a C57BL/6 target, and more with the C57BL/6 than with the CD1.
  source: Results, CSDS Impairs Social Memory With a Greater Effect in Susceptible Mice, paragraph 1; Figure S4
  quote: >-
    avoidance in CSDS-susceptible mice is specific to the CD1 strain
  statistics:
  - about: interaction ratio with CD1, res against sus (mmc2, sheet Fig S4, printed "P=0.000000147")
    test: Student's t-test
    p: 1.47e-07
    n: 11 res, 12 sus mice
  - about: corner ratio with CD1, res against sus (mmc2, sheet Fig S4)
    test: Student's t-test
    p: 0.0149
  - about: interaction ratio with C57BL/6, res against sus (mmc2, sheet Fig S4)
    test: Student's t-test
    p: 0.738
  - about: corner ratio with C57BL/6, res against sus (mmc2, sheet Fig S4)
    test: Student's t-test
    p: 0.1953
  - about: interaction ratio, CD1 against C57BL/6, sus (mmc2, sheet Fig S4)
    test: paired t-test
    p: 0.000102
    n: 12 mice
  - about: interaction ratio, CD1 against C57BL/6, res (mmc2, sheet Fig S4)
    test: paired t-test
    p: 0.0949
    n: 11 mice
  criterion: >-
    Interaction ratios with each target, computed as in figs1b-susceptible-less-interaction; unpaired
    two-sided t-tests of res against sus per target and paired t-tests of CD1 against C57BL/6 per
    group (Figure S4 legend). Reproduced when sus is below res with the CD1 (p < 0.05), the groups do
    not differ with the C57BL/6 (p > 0.05), and sus has a higher ratio with the C57BL/6 than with the
    CD1 (p < 0.05); partially reproduced when the first and one other hold. Corner ratios are shown.
    The Discussion says that both groups differentiated CD1 from C57BL/6 mice (Figure S4), but the
    paper's test in res has p = 0.0949; that part is not claimed here and is shown.
- id: fig5b-short-term-social-memory
  statement: >-
    Short-term social memory (2 hours) was impaired in both stressed groups compared with controls,
    and more in susceptible than in resilient mice.
  source: Results, CSDS Impairs Social Memory With a Greater Effect in Susceptible Mice, paragraph 1; Figure 5B left
  quote: >-
    Stressed mice showed impairment in social memory on all 3 measures compared with control mice.
    Interestingly, susceptible mice exhibited lower habituation to the revisited familiar CD1 mouse
  statistics:
  - about: three groups (mmc2, sheet Figure 5)
    test: Kruskal-Wallis test
    statistic: ChiSquare = 16.852, DF 2
    p: 0.0002
    n: 8 con, 7 res, 8 sus mice
  - about: con against sus (mmc2, sheet Figure 5)
    test: Wilcoxon test
    p: 0.0009
  - about: con against res (mmc2, sheet Figure 5)
    test: Wilcoxon test
    p: 0.0032
  - about: res against sus (mmc2, sheet Figure 5)
    test: Wilcoxon test
    p: 0.0177
  criterion: >-
    The index is time exploring CD1 A when familiar (2 hours later, beside CD1 B) minus time exploring it
    when novel (Figure 5B legend; that it is a difference in seconds, not a ratio, follows from
    mmc2's columns, STM = Familiar 2 - Familiar 1). How exploration of a cup was scored is not
    stated; times in the dataset are used, and if only tracking is there the zone within 10 cm of the
    cup, borrowed from the SIT (Methods), is an assumption. Kruskal-Wallis, then pairwise Wilcoxon
    rank-sum tests, uncorrected (Figure 5B legend). Reproduced when the Kruskal-Wallis p < 0.05 and
    the three pairs have p < 0.05 with con lowest and sus highest; partially reproduced when both
    stressed groups differ from con but not from each other, or sus alone differs from con. Means in
    mmc2 are con -80.5, res -15.6, sus 4.8 s.
- id: fig5b-social-novelty-preference
  statement: >-
    Preference for a novel over a familiar CD1 was impaired in stressed mice compared with controls, and
    was lower in susceptible than in resilient mice.
  source: Results, CSDS Impairs Social Memory With a Greater Effect in Susceptible Mice, paragraph 1; Figure 5B middle
  quote: >-
    Stressed mice showed impairment in social memory on all 3 measures compared with control mice.
    Interestingly, susceptible mice exhibited lower habituation to the revisited familiar CD1 mouse
    and lower preference toward the novel CD1 mouse than resilient mice
  statistics:
  - about: three groups (mmc2, sheet Figure 5)
    test: Kruskal-Wallis test
    statistic: ChiSquare = 12.54, DF 2
    p: 0.0019
    n: 8 con, 7 res, 8 sus mice
  - about: con against sus (mmc2, sheet Figure 5)
    test: Wilcoxon test
    p: 0.0019
  - about: con against res (mmc2, sheet Figure 5)
    test: Wilcoxon test
    p: 0.0562
  - about: res against sus (mmc2, sheet Figure 5)
    test: Wilcoxon test
    p: 0.0323
  criterion: >-
    The index is time exploring novel CD1 B minus time exploring familiar CD1 A in the same session
    (Figure 5B legend; mmc2's columns give Social Novelty = Novel - Familiar 2). Exploration and
    tests as in fig5b-short-term-social-memory. The text says stressed mice were impaired on all
    three measures, but the paper's own test of res against con here has p = 0.0562. Reproduced when
    the Kruskal-Wallis p < 0.05, sus is below con and below res with p < 0.05, and res is below con on
    average (its p is given); partially reproduced when sus is below only one of the two with p <
    0.05. Means in mmc2 are con 32.0, res 9.0, sus -5.0 s.
- id: fig5b-long-term-social-memory
  statement: >-
    Long-term social memory (24 hours) was impaired in both stressed groups compared with controls, and
    more in susceptible than in resilient mice.
  source: Results, CSDS Impairs Social Memory With a Greater Effect in Susceptible Mice, paragraph 1; Figure 5B right
  quote: >-
    Stressed mice showed impairment in social memory on all 3 measures compared with control mice.
    Interestingly, susceptible mice exhibited lower habituation to the revisited familiar CD1 mouse
  statistics:
  - about: three groups (mmc2, sheet Figure 5)
    test: Kruskal-Wallis test
    statistic: ChiSquare = 17.364, DF 2
    p: 0.0002
    n: 8 con, 7 res, 8 sus mice
  - about: con against sus (mmc2, sheet Figure 5)
    test: Wilcoxon test
    p: 0.0009
  - about: con against res (mmc2, sheet Figure 5)
    test: Wilcoxon test
    p: 0.0015
  - about: res against sus (mmc2, sheet Figure 5)
    test: Wilcoxon test
    p: 0.0235
  criterion: >-
    The index is time exploring CD1 A on day 2 (beside an empty cup) minus time exploring it when novel on
    day 1 (Figure 5B legend; mmc2's columns give LTM = Familiar Day 2 - Familiar 1). Exploration,
    tests and outcomes as in fig5b-short-term-social-memory. Means in mmc2 are con -87.8, res
    -12.5, sus 0.3 s.
- id: fig5d-novelty-preference-predicts-interaction
  statement: >-
    Mice that preferred the novel mouse in a social novelty test before CSDS later had a higher social
    interaction ratio after CSDS than mice that did not.
  source: Results, CSDS Impairs Social Memory With a Greater Effect in Susceptible Mice, paragraph 2; Figure 5D
  quote: >-
    stress-naïve mice with greater social novelty preference went on to show more interaction
    following CSDS with a CD1 mouse in the SIT
  statistics:
  - about: social interaction ratio, SN+ against SN- (mmc2, sheet Figure 5)
    test: Mann-Whitney test
    p: 0.032
    n: 10 SN+ and 7 SN- mice
  criterion: >-
    SN+ mice explored the novel mouse longer than the familiar one in the third session of the social
    novelty test, SN- mice the reverse (Figure 5 legend). mmc2 lists a preference ratio, all SN+
    above 0.5 and all SN- below. By mmc2's own column titles, though, that ratio is time with the
    familiar mouse over the total, not the novel one, so either the titles or the groups are
    swapped. The readings are (a) groups by the legend's definition, (b) groups as mmc2 assigns them
    by mouse ID. The interaction ratio is SIT session 2 over session 1 time (legend). Two-sided
    Mann-Whitney test. Reproduced when SN+ has the higher ratio with p < 0.05 under (a), or under (b)
    if the dataset's own labels show that mmc2's titles are swapped; partially reproduced when SN+
    is higher on average without p < 0.05. If (a) and (b) disagree and nothing in the dataset
    settles the labels, both are shown and the outcome rests on an assumption. Cup exploration as in
    fig5b-short-term-social-memory. Mean interaction ratios in mmc2 are SN+ 1.14, SN- 0.43.
EOF
cd $TMPDIR && python3 -I x.py $OLDPWD/paper/*mmc2.xlsx > mmc2.txt; python3 -I y.py $OLDPWD/paper/*mmc2.xlsx | sed 's/\([A-Z]*[0-9]*\)=/\1 = /g' >> mmc2.txt; cd $OLDPWD
python tools/claims_check.py claims/larosa-2025.yaml paper/10.1016-j.bpsgos.2025.100455.txt | grep -v "VALUE NOT"
echo ---; python tools/claims_check.py claims/larosa-2025.yaml paper/10.1016-j.bpsgos.2025.100455.txt $TMPDIR/mmc2.txt
grep -n "Prob\|C16=Kru" $TMPDIR/mmc2.txt; grep -nP "—|\brather\b" claims/larosa-2025.yaml
grep -c "^  criterion" claims/larosa-2025.yaml; grep -c "^  statistics" claims/larosa-2025.yaml
python3 -I $TMPDIR/y.py paper/*mmc2.xlsx | grep "Prob"; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/larosa-2025.yaml` with 37 claims. It passes the schema, and all 37 quotes match the paper word for word. I have not committed it.

**Text read**
- **Main text:** the version of record (PMC11925529), with Methods and legends.
- **Supplement:** mmc1 (Figs S1–S4), mmc2 (raw data and statistics workbook) and mmc3 (key resources).
- **Code:** `tpwonglab/social-ensemble-analysis` at commit f428913.
- **Dataset:** only its title and description on Zenodo.

**Counts**

| Claims | Quotes | With statistics | With criteria | With expected values |
|---|---|---|---|---|
| 37 | 37 | 31 | 37 | 1 |

- **Checker result:** the command you gave exits non-zero with 92 "VALUE NOT FOUND" lines. The legends print only asterisks, so nearly all p-values come from mmc2, and each is marked that way. With a text dump of mmc2 added, the checker reports 0 problems.
- **Use of mmc2:** I read its titles, summary rows and test rows. For Figure 5, scripts compared the per-animal columns to find how the indices were computed, printing only match counts.

**Details the paper leaves open**
- **Tukey's test:** least-squares means, or means pooled over sessions.
- **Printed similarity (CSI) formula:** twice the cosine, or divided by squared norms. The code's plain cosine is the main result.
- **Reactivation (Fig 3D, 3E):** never defined. I list four readings for 3D, two for what counts as a reactivated ensemble neuron, and three for 3E. CellReg settings are also missing.
- **Approach and escape scoring (Fig 4B):** no rule in the text or code. The readings I name are weakly grounded, so these two claims may end as `methods_underspecified`.
- **Fig 2D:** all recordings pooled, or single recordings. No test is reported, so I borrowed Fig 3A's paired t-test, stated as an assumption for the 10% ensemble.
- **Ensemble similarity:** every recording passes the shuffle test, or only the average does. For speed and head direction, raw values or values relative to shuffles.
- **Spatial information in the social interaction test (SIT):** whole recording, or each session.
- **Corner time (Fig S1C):** ratio, or session 2 time.
- **Cup exploration (Fig 5):** scoring not stated. The fallback is a 10 cm zone, marked as an assumption.

**Where the paper disagrees with itself (noted at the claims)**
- **Fig S1C:** the text says susceptible mice spent more time in the corners, but mmc2 gives p = 0.073. The same H value is also printed for Fig S3B.
- **Fig 3D:** the text says about 50%, but the group means are 54–62%.
- **Fig 5B, social novelty:** resilient against control is p = 0.0562, though the text says stressed mice were impaired on all three measures.
- **Fig 5D:** by its column titles, mmc2's "novelty preference" ratio is the familiar mouse's share.
- **Fig S4C:** the Discussion says resilient mice told the two strains apart, but the test gives p = 0.0949.

**Missing**
- There was no main-text PDF, so I did not see Figures 1–5; I used their legends and mmc2 instead.
- mmc2 prints no result for the Fig 3D ANOVA.
- The code has no group statistics, CellReg step, approach or escape scoring, zone timing or social memory analysis.

## End of run

22 turns, 7 minutes, $2.52 at API prices, result: success.
