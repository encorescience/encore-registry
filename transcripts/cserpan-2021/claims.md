# cserpan-2021 · claims · run 52724540170

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper; ls claims | head; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,700p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 701,1218p paper/*.txt; ls papers/datasets/ | grep -i cserpan && cat papers/datasets/cserpan-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper cites no supplement. Next I'll read the linked detector code.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/code" && cd "$TMPDIR/code" && git clone -q --depth 1 https://github.com/ZurichNCH/Automatic-High-Frequency-Oscillation-Detector det; cd det && git log -1 --format='%H %ad'; git ls-files | grep -v '\.git/' | head -150; du -sh .; cat README* | head -150
```

**Agent calls Bash**

```bash
curl -sS -m 60 -o /dev/null -w '%{http_code}\n' https://pmc.ncbi.nlm.nih.gov/articles/PMC8042248/; curl -sS -m 60 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1038/s41598-017-13064-1&format=json&resultType=lite' | head -c 1500; curl -sS -m 60 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8042248/fullTextXML' | grep -oE '<ref id="[^"]*(28|12)".{0,900}' | head -5
```

```
4632ee5ac01b9ae9799659ee459a8c86230d6bd0 Thu Jun 11 11:14:54 2026 +0200
+Core/Baseline.m
+Core/CoOccurence.m
+Core/EventsOfInterest.m
+Core/EventsOfInterestProperties.m
+Core/FilterSignal.m
+Core/HFO.m
+Core/ParaAndData.m
+Core/eventProperties.m
+Core/massHFO.m
+Demo/Morph/Data/Data.mat
+Demo/Morph/Parameters/FRMorphPara.mat
+Demo/Morph/Parameters/RMorphPara.mat
+Demo/Spec/ECoG/Data/Data.mat
+Demo/Spec/ECoG/Parameters/FRSpecPara.mat
+Demo/Spec/ECoG/Parameters/RSpecPara.mat
+Demo/Spec/Scalp/Parameters/FRSpecScalpPara.mat
+Demo/Spec/Scalp/Parameters/RSpecScalpPara.mat
+Reproducibility/getTestReTest.m
+Transform/StockwellTransform.m
[... 167 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/det"; cat +Reproducibility/getTestReTest.m +Core/HFO.m +Core/massHFO.m +Core/CoOccurence.m +Core/ParaAndData.m +Core/FilterSignal.m
```

```
<persisted-output>
Output too large (59.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b671ad0-727c-4495-a477-6a4d8e7d8196/tool-results/btipb82yf.txt

Preview (first 2KB):
%one can use the function below to calculate the reliability in percentage,
%where RevEvSel is a matric of event numbers in fix length interval for
%each channel
% function PatientPercSucceed= ReliabilityCalc(RevEvSel)
% try
%     [RandomDistofSP, ActualDistofSP] = Reproducibility.getTestReTest(RevEvSel',5000); 
%     %             disp('NAn elements')
%     %             disp(sum(isnan(RandomDistofSP)))
%     PerToCompare=97.5;
%     PercentileVal = prctile(RandomDistofSP(:), PerToCompare);
%     PatientPercSucceed = (1 - mean(ActualDistofSP(~isnan(ActualDistofSP)) < PercentileVal))*100;
% catch
%     PatientPercSucceed= NaN;
%     
% end
% 
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/det"; cat +Core/Baseline.m +Core/EventsOfInterest.m +Core/eventProperties.m +Core/EventsOfInterestProperties.m
```

```
<persisted-output>
Output too large (74.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b671ad0-727c-4495-a477-6a4d8e7d8196/tool-results/bs3ekgezq.txt

Preview (first 2KB):
classdef Baseline
    properties
        hfo
        Output
    end
    methods
%% Set the noise threshold        
        function obj = setBaselineMaxNoisemuV(obj)
            % input: parameters, data and signal
            % output: maximum noise threshold
             maxNoisePARA     = obj.hfo.Para.maxNoisePARA; 
             ConstMaxNoisemuV = obj.hfo.Para.ConstMaxNoisemuV; 
             nbChan           = obj.hfo.Data.nbChannels;
             filtSignal       = obj.hfo.filtSig.filtSignal;
             
             isNoisePreSet = ~isempty(ConstMaxNoisemuV);
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/det"; cat PresetParameterCreator/DetectorParameterMaker.m HFOWalkthrough.m; python3 -c "
import scipy.io as s
for f in ['RSpecScalpPara','FRSpecScalpPara']:
    d=s.loadmat('+Demo/Spec/Scalp/Parameters/'+f+'.mat',squeeze_me=True,struct_as_record=False)
    for k,v in d.items():
        if hasattr(v,'_fieldnames'):
            for n in v._fieldnames: print(f,n,str(getattr(v,n))[:150])
"
for i in PMC8042248 PMC5653833; do curl -sS -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/$i/fullTextXML" -o "$TMPDIR/$i.xml"; done
python3 -I - "$TMPDIR" <<'E'
import re,sys
d=sys.argv[1]
t=open(d+'/PMC8042248.xml').read()
print(len(t),'supplementary-material' in t)
for m in re.findall(r'<ref id="[^"]*">.*?</ref>',t,re.S):
    x=re.sub('<[^>]+>',' ',m); x=re.sub(r'\s+',' ',x)
    if re.match(r' ?(12|27|28|29|30) ',x): print(x)
t=re.sub(r'\s+',' ',re.sub('<[^>]+>','',open(d+'/PMC5653833.xml').read()))
for m in re.finditer(r'(?i)test.retest|scalar product',t): print('..',t[max(0,m.start()-250):m.end()+450])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/det"; sed -n 45,200p +Reproducibility/getTestReTest.m; git log --format='%h %ad %s' -3 -- +Reproducibility; grep -n -i 'scalp' -r --include=*.m . | head -60
```

```
SortedSP = getRandomDistribution(RatePair, M);
    SortedSPAllNightPairs(:,iComb) = SortedSP(:);
    %pairswiseSP(iComb) =  (RatePair(:,1)/norm(RatePair(:,1)))'*(RatePair(:,2)/norm(RatePair(:,2)));
    
    ToNorm1=RatePair(:,1);
    ToNorm2=RatePair(:,2);
    % for the scalar product remove the NANs
    Mult1=RatePair(:,1);
    Mult2=RatePair(:,2);
    Mult1(isnan(Mult1))=0;
    Mult2(isnan(Mult2))=0;
    %         ScalarProduct(iter) = Mult1'*Mult2/...
    %             norm(ToNorm1(~isnan(ToNorm1)))/norm(ToNorm2(~isnan(ToNorm2)));
    pairswiseSP(iComb) =  Mult1'*Mult2/...
        norm(ToNorm1(~isnan(ToNorm1)))/norm(ToNorm2(~isnan(ToNorm2)));
    
    
    
end
end
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR"; ls -la *.xml; head -c 1500 PMC8042248.xml; echo; head -c 300 PMC5653833.xml; pip install -q --target "$TMPDIR/py" scipy 2>&1 | tail -2; curl -sSL -m 60 https://pmc.ncbi.nlm.nih.gov/articles/PMC5653833/ -o r28.html; wc -c r28.html; grep -c -i 'scalar product' r28.html
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/det"; cat +Core/HFO.m +Core/FilterSignal.m +Core/massHFO.m | head -330
```

Result: the fetched text is not kept.

```
classdef HFO
   properties
%% Meta 
      ParaFileLocation = [pwd, '\+Demo\Morph\Parameters\RMorphPara.mat'];
      DataFileLocation = [pwd, '\+Demo\Morph\Data\Data.mat'];
%% STAGE O.1 Parameters
      Para           
%% STAGE O.2 Data
      Data             
%% STAGE I
      filtSig  
%% STAGE II
      baseline          
%% STAGE III
      Events 
%% STAGE IV
      Refinement
%% STAGE VI
      RefinedEvents
%% STAGE V      
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/det"; sed -n 95,330p +Core/EventsOfInterest.m
```

```
Datasetup         = Hfo.Data.dataSetup;
            nbChan            = Hfo.Data.nbChannels;
            datSet            = Hfo.Data.dataSetup; 
            Signalfilt        = Hfo.filtSig.filtSignal;
            
            maskMultChanRefine = cell(1,nbChan);
            for iChan    = 1:nbChan
                disp(['Finding events condition mask for channel ',num2str(iChan),' of ',num2str(nbChan)])
                EventStartCHAN = obj.Output.Markings.start{iChan};
                EventLenCHAN   = obj.Output.Markings.len{iChan};
                
                nbEvents      = length(EventLenCHAN);
                isNoDatasetup = isempty(datSet);
                if  isNoDatasetup
                    maskMultChan = true(1,nbEvents);
                else
                    maskMultChan = Core.EventsOfInterest.MultChanSelectCHAN(...
                        maxcorr, MaxInterElectNeig, multChanEvnRad, Datasetup, Signalfilt,...
                         iChan, EventStartCHAN, EventLenCHAN, nbEvents);
                end
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/det"; sed -n 330,520p +Core/EventsOfInterest.m; cat +Core/EventsOfInterestProperties.m | head -330
```

```
end
              
        function [Event_len, Event_start, Event_end] = ...
                RemoveTooLongEvents(MaxIEveDur, Event_len, Event_start, Event_end)
              mask = (Event_len <= MaxIEveDur);
              Event_len   = Event_len(mask);
              Event_start = Event_start(mask);
              Event_end   = Event_end(mask);  
        end
        
%% Spectrum
        function [Event_len, Event_start, Event_end] = ...
                findSpectrumEventInd(env, shift_env, blThr, filtSignal, PeaksCount, Frequency, TrigThrHighPARA, TrigThrLowPARA, durThr)
            
            [Event_len, Event_start, Event_end] = ...
               Core.EventsOfInterest.findEventInd(env, shift_env, blThr, durThr);
           
            [Event_len, Event_start, Event_end] = ...
                Core.EventsOfInterest.removeLongShortEvents(Frequency, TrigThrHighPARA, TrigThrLowPARA, Event_len, Event_start, Event_end);
            
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/det"; cat +Core/CoOccurence.m | head -150; cat +Core/FilterSignal.m; sed -n 100,330p +Core/massHFO.m; sed -n 100,170p +Core/ParaAndData.m
```

```
classdef CoOccurence
   properties
       Rhfo
       FRhfo
       ContThresh
       maskCellMultiFR2R
       maskCellCoOccurence
       Events 
   end
   
   methods
       function Events = runCoOccurence(obj, Rhfo, FRhfo, ContThresh)
           CoOc = obj;
           if nargin < 4
               CoOc.ContThresh = 1;
           end
           CoOc = CoOc.loadHFO(Rhfo, FRhfo);
           CoOc = CoOc.setContainmentThreshold(ContThresh);
           
           CoOc = CoOc.getCoOccurence;
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/det"; PYTHONPATH="$TMPDIR/py" python3 -c "
import scipy.io as s
for f in ['RSpecScalpPara']:
    d=s.loadmat('+Demo/Spec/Scalp/Parameters/'+f+'.mat',squeeze_me=True,struct_as_record=False)
    for k,v in d.items():
        if hasattr(v,'_fieldnames'):
            for n in v._fieldnames:
                x=getattr(v,n)
                if hasattr(x,'_fieldnames'):
                    for m in x._fieldnames: 
                        y=getattr(x,m); print(' ',n,m,getattr(y,'_fieldnames',str(y)[:120]))
                else: print(n,str(x)[:150])
"; cd "$TMPDIR"
curl -sSL -m 60 https://www.nature.com/articles/s41598-017-13064-1 -o n28.html -w '%{http_code}\n'
for i in PMC8042248 PMC5653833; do sleep 2; curl -sS -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/$i/fullTextXML" -o $i.xml -w '%{http_code}\n'; done
python3 -I - <<'E'
import re
t=re.sub(r'\s+',' ',re.sub('<[^>]+>','',open('n28.html').read()))
for m in re.finditer(r'(?i)test.retest|scalar product',t): print('..',t[max(0,m.start()-200):m.end()+500])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > "$TMPDIR/t.py" <<'E'
import re,sys
sys.path.insert(0,sys.argv[2])
import numpy as np
from scipy import stats as S
L=[l.strip() for l in open(sys.argv[1])]
i=next(k for k,l in enumerate(L) if l.startswith('Test− retest reliability 10 min'))
j=next(k for k,l in enumerate(L) if l.startswith('The total duration of scalp'))
v=[x for x in L[i+1:j] if x]
rows=[v[k:k+16] for k in range(0,len(v),16)]
assert len(rows)==30 and all(r[0]==str(n+1) for n,r in enumerate(rows))
f=lambda x: float(x) if x!='–' else np.nan
A=np.array([[f(r[1]),*map(f,r[5:14]),f(r[15])] for r in rows])
age,sz,iv,ev,rate,fr,du,am,snr,rba,rel=A.T
cs=np.array(['CSWS' in r[3] for r in rows]); foc=np.array([r[3].lower().startswith('focal') for r in rows])
st=np.array([r[4].startswith('Struct') for r in rows]); ge=np.array([r[4].startswith('Genetic') for r in rows])
mq=lambda x,m='hazen':(round(float(np.nanmedian(x)),2),round(float(np.subtract(*np.nanpercentile(x,[75,25],method=m))),2))
ex=ev/(iv*5)
print('n',(age<7).sum(),'female',sum(r[2]=='F' for r in rows),'focal',foc.sum(),'struct',st.sum(),'gen',ge.sum(),'csws',cs.sum(),[r[0] for r,c in zip(rows,cs) if c])
print('age',np.median(age),age.min(),age.max(),'intervals',iv.sum(),iv.sum()*5,mq(iv*5),(iv*5).min(),(iv*5).max(),'ev',ev.sum())
print('rate-ev/dur diffs',[(n+1,rate[n],round(ex[n],2)) for n in range(30) if abs(rate[n]-ex[n])>.051])
y=age<7
def rs(a,b,n):
  print(n,mq(a),mq(b),'exact/ties',S.mannwhitneyu(a,b,method='exact').pvalue,'approx',S.mannwhitneyu(a,b,method='asymptotic').pvalue)
print('all',mq(rate),mq(ex))
for q,nm in((rate,'printed'),(ex,'exact')):
  rs(q[y],q[~y],nm+' age'); rs(q[foc],q[~foc],nm+' foc'); rs(q[st],q[ge],nm+' st/ge'); print('csws',mq(q[cs])); rs(q[cs],q[~cs],'csws v not')
  print('sz',S.spearmanr(q,sz)); 
  fs=foc&st&~cs; h=np.array(['hemispheric' in r[3] for r in rows]); print('focstruct',fs.sum(),S.spearmanr(q[fs],sz[fs]),(fs&~h).sum(),S.spearmanr(q[fs&~h],sz[fs&~h]))
  print('rate-age',S.spearmanr(q,age))
k=ev>3; print('ev>3',k.sum(),'all4iv',(iv>=4).sum(),'rel n',np.isfinite(rel).sum())
for nm,q in dict(freq=fr,dur=du,amp=am,snr=snr,rba=rba).items():
  print(nm,'all',mq(q),'>3',mq(q[k]),'S30',S.spearmanr(q,age),'S>3',S.spearmanr(q[k],age[k]))
print('snr-rba',S.spearmanr(snr,rba),S.spearmanr(snr[k],rba[k]))
g=np.isfinite(rel); rs(rel[g&y],rel[g&~y],'rel'); print('all rel',mq(rel),(rel==100).sum(),g.sum(),'rate',S.spearmanr(rel[g],rate[g]), 'n',(g&y).sum(),(g&~y).sum())
def ols(Yv,sel,lab,csx,agx):
  X=np.c_[np.ones(sel.sum()),csx[sel],agx[sel],np.log10(sz[sel]),rba[sel]].astype(float);Y=Yv[sel]
  b=np.linalg.lstsq(X,Y,rcond=None)[0];r=Y-X@b;dof=len(Y)-5;se=np.sqrt(np.diag(np.linalg.inv(X.T@X))*(r@r)/dof);t=S.t.ppf(.975,dof)
  print(lab); [print('  ',round(a,2),round(a-t*s,2),round(a+t*s,2),round(2*S.t.sf(abs(a/s),dof),4)) for a,s in zip(b,se)]
ols(rate,np.ones(30,bool),'log10',cs,~y)
c=S.zscore(rate); 
E
python3 -I "$TMPDIR/t.py" paper/10.1093-braincomms-fcab052.txt "$TMPDIR/py"
cd "$TMPDIR/code/det"; sed -n 1,95p +Core/EventsOfInterest.m; sed -n 520,640p +Core/EventsOfInterest.m; sed -n 150,240p +Core/CoOccurence.m
```

Result: not kept, because it reads the paper's text.

**Agent**

Reference 28 defines the reliability measure, and the linked code implements it. Table 1's arithmetic also settles several open conventions. Now writing the claims file.

**Agent calls Bash**

```bash
cat > claims/cserpan-2021.yaml <<'E'
# Claims for Cserpan et al. (2021), "Scalp high-frequency oscillation rates are higher in younger
# children", Brain Communications, doi:10.1093/braincomms/fcab052.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md. The dataset's data and files were not looked at.
#
# Text read: the published article as served by PubMed Central (PMC8042248, JATS flattened), in
# full: main text, Methods, Tables 1 and 2, figure legends. The text cites no supplement. There was
# no PDF, so the figures themselves were not seen, only their legends.
#
# Code read: https://github.com/ZurichNCH/Automatic-High-Frequency-Oscillation-Detector, commit
# 4632ee5ac01b9ae9799659ee459a8c86230d6bd0 (2026-06-11, later than the paper). It holds the detector
# (+Core, scalp branch "specScalp"), a scalp ripple parameter file
# (+Demo/Spec/Scalp/Parameters/RSpecScalpPara.mat) and the test-retest function
# (+Reproducibility/getTestReTest.m). It holds no script for the paper's figures, group tests or
# linear model. For the reliability measure, which the paper gives only by citation (reference 28,
# Fedele et al. 2017, doi:10.1038/s41598-017-13064-1), the Methods of that article were read too.
#
# Data the paper used: whole-night scalp video-EEG of 30 children and adolescents with epilepsy (16
# female, median age 6.4 years, range 0.7 to 17.4), one recording each, 21 electrodes (10-20
# system), 1024 Hz, Micromed. N3 sleep from the first 3 h of sleep, cut into 5-min intervals: 1055
# min in all, median 27.5 min per patient (range 10 to 85, iqr 25). 52 bipolar channels. 16 patients
# are younger than 7 years, 14 older; 21 focal, 9 generalized; 19 structural, 5 genetic, the rest
# unknown; 4 with CSWS (patients 1, 3, 4 and 5 of Table 1). Table 1 prints, per patient, age, sex,
# classification, aetiology, seizures per month, number of data intervals, HFO events, HFO/min, HFO
# frequency, duration, amplitude, SNR, ripple band activity (RBA), channel with the highest rate and
# 10-min reliability. The paper says that the raw EEG and the HFO markings are both in ds003555.
#
# SHARED METHODS, referred to by name in the criteria.
#
# HFOs. The events the paper analysed: ripples (80 to 250 Hz) found by the automated detector in the
# bipolar channels (Methods, Automated HFO detection). The paper deposits their markings, so these
# are the events to use. If they are detected again from the EEG: Stage I, an amplitude threshold
# from intervals of high Stockwell entropy; Stage II, a high frequency peak isolated from low
# frequency activity; Stage III, reject amplitude >= 40 uV, SNR < 4, or partial overlap in time with
# an event in homologous channels of the other hemisphere. The remaining parameters are in
# RSpecScalpPara.mat. Left open: that file's filter is designed for 2000 Hz and the EEG is at 1024
# Hz, and neither source says whether the signal was resampled or the filter redesigned. The code
# computes a Stage II mask but does not apply it for scalp, and rejects overlap with any event whose
# electrode names mix left and right, not only homologous channels; the Methods come first and the
# code's choices are variants.
#
# HFO rate. Events divided by the total duration of the patient's data intervals (Methods, HFO
# characterization; the HFO/min column of Table 1 equals HFO events divided by 5 min times the
# number of data intervals in all 30 rows). Left open: the Methods define the rate per channel, and
# no passage says how one rate per patient is formed. Readings: (a) the rate of the channel with the
# highest rate, the channel the Methods use for every other measure and Table 1 names; (b) the
# events of all channels added together.
#
# HFO measures. Per patient, means over the HFOs of the channel with the highest rate, for patients
# with more than 3 HFOs (Methods, HFO characterization). By Table 1 that leaves out patient 30 only
# (2 events), so n = 29. The Methods state the limit for "the morphology characterization"; the P
# values printed for SNR and RBA also fit n = 29 and not 30. Duration is the time the Hilbert
# envelope stays above the detection threshold; amplitude is the highest peak-to-peak amplitude of
# the HFO. SNR is signal power within the HFO divided by signal power 0.5 s before and after it; in
# the code, on the filtered signal, the squared ratio of root mean squares, with other HFOs left out
# of the surroundings. RBA is the average of the root-mean-square values of the signal filtered at
# 80 to 250 Hz in that channel. Left open: over which windows the root mean square is taken before
# averaging; the readings are (a) each 5-min data interval, the paper's processing unit, and (b) the
# patient's whole selected data as one. Left open: the frequency is "the frequency of the crest and
# trough waves of the HFO", with no formula. Readings: (a) from the spacing of successive crests and
# troughs of the filtered HFO; (b) the frequency of the high frequency peak of the Stockwell
# spectrum during the event, as the detector code computes it (fmax_FR). Values stored with the
# paper's own markings, if any, are the paper's measure and come before both.
#
# Test-retest reliability. The paper gives no formula and cites reference 28. That article and
# getTestReTest.m agree: for each pair of a patient's intervals, the normalized scalar product of
# the two vectors of HFO rates over channels, compared with the scalar products after randomly
# permuting the channel order (5000 permutations); a pair passes when it is not below the 97.5th
# percentile; reliability is the percentage of pairs that pass. In the code missing channels count
# as 0, pairs with an interval without HFOs are undefined and left out, and the 5000 permutations
# make 2500 products per pair. Left open: whether the percentile is taken (a) over the products of
# all pairs of the patient pooled, as in the code's usage example, or (b) for each pair separately,
# as reference 28 can be read. Left open: how 10-min intervals are formed. Readings: (a) consecutive
# 5-min intervals joined two by two, an odd last one kept as a segment of its own, which gives the
# numbers of pairs that the percentages in Table 1 imply (43% for 13 intervals is 9 of 21 pairs, 17%
# for 7 intervals is 1 of 6); (b) the same with the odd last interval dropped. Left open: which 26
# patients have a 10-min value. The text says recordings longer than 20 min, but by Table 1 only 24
# patients have four or more intervals, and patients 14 and 27 have a value with three. Readings:
# (a) the 26 patients with a value in Table 1; (b) all patients longer than 20 min for whom the
# measure is defined.
#
# Statistics. Two-sided Wilcoxon rank sum and signed rank tests and Spearman correlations in MATLAB
# 2020a, significance at P < 0.05, medians and interquartile ranges (Methods, Statistics). The paper
# does not state sidedness; two-sided is MATLAB's default. Quartiles as MATLAB's prctile takes them.
#
# Where the paper disagrees with itself: Table 1's amplitudes have a median of 10.3 uV and an iqr of
# 5.65 over 29 patients, half the 20.5 and 11.3 of the text, so the table seems to list half the
# peak-to-peak amplitude. Table 1 has 16 patients at 100% reliability and a median of 100% in the
# older children, where the text has 15 of 26 and 80%. The Methods ask for more than two 5-min
# intervals, but patient 13 has two.
schema_version: 2
paper: doi:10.1093/braincomms/fcab052
claims:
- id: rate-median-all
  statement: Across all 30 patients the median scalp HFO rate is 0.77 HFO/min, with an
    interquartile range of 2.6.
  source: Results, HFO rates are higher in younger children, paragraph 1
  quote: The median HFO rate across all patients was 0.77 HFO/min (iqr 2.6)
  expected:
  - quantity: median HFO rate, all patients
    value: 0.77
    tolerance: 0.077
    unit: HFO/min
  - quantity: interquartile range of the HFO rate, all patients
    value: 2.6
    tolerance: 0.26
    unit: HFO/min
  criterion: One HFO rate per patient, over all 30 patients (Methods, HFO characterization).
    The paper does not say how a patient's rate is formed from its channels. The readings are
    (a) the rate of the channel with the highest rate, and (b) the events of all channels added
    together, each divided by the total duration of the patient's data intervals. Reproduced
    when both values are within tolerance under one reading. Partially reproduced when only the
    median is.
- id: fig1b-rate-younger-higher
  statement: Scalp HFO rates are higher in children younger than 7 years (median 2.4 HFO/min)
    than in children of 7 years or older (median 0.6 HFO/min).
  source: Figure 1A and 1B; Results, HFO rates are higher in younger children, paragraph 1
  quote: Scalp HFO rates in younger children (<7 years, N = 16, 2.4 HFO/min, iqr 3.8) were higher
    than in older children (≥7 years, N = 14, 0.6 HFO/min, iqr 0.5, Wilcoxon rank sum test, P =
    0.021)
  statistics:
  - test: Wilcoxon rank sum test
    p: 0.021
    n: 16 children younger than 7 years and 14 of 7 years or older
  expected:
  - quantity: median HFO rate, younger than 7 years
    value: 2.4
    tolerance: 0.24
    unit: HFO/min
  - quantity: interquartile range of the HFO rate, younger than 7 years
    value: 3.8
    tolerance: 0.38
    unit: HFO/min
  - quantity: median HFO rate, 7 years or older
    value: 0.6
    tolerance: 0.06
    unit: HFO/min
  - quantity: interquartile range of the HFO rate, 7 years or older
    value: 0.5
    tolerance: 0.05
    unit: HFO/min
  criterion: A Wilcoxon rank sum test of the patients' HFO rates between the age groups split at
    7 years (Methods, Scalp EEG recording and data selection; Statistics). The patient's rate
    is read as (a) the rate of the channel with the highest rate or (b) the events of all
    channels added together, over the total duration. Reproduced when, under one reading, the
    younger group's median is higher with P < 0.05 and the two medians and ranges are within
    tolerance. Partially reproduced when the test holds in that direction but a value is out of
    tolerance.
- id: rate-focal-generalized
  statement: HFO rates do not differ significantly between focal (median 0.7 HFO/min) and
    generalized (median 1.0 HFO/min) epilepsies.
  source: Results, HFO rates are higher in younger children, paragraph 2
  quote: HFO rates did not differ significantly between focal (0.7 HFO/min, iqr 2.4) and
    generalized epilepsies (1.0 HFO/min, iqr 3.1) (Wilcoxon rank sum test, P = 0.526)
  statistics:
  - test: Wilcoxon rank sum test
    p: 0.526
    n: 21 patients with focal and 9 with generalized epilepsy
  criterion: A claim of absence, judged on the paper's test, a Wilcoxon rank sum test of the
    patients' HFO rates between focal and generalized epilepsies at P < 0.05 (Methods,
    Statistics), with the classification of Table 1. Reproduced when the test is not
    significant, not reproduced when it is. The patient's rate is that of the reading that
    reproduces fig1b-rate-younger-higher; the other reading is shown, and if the two differ in
    outcome the result rests on that assumption. The group medians and interquartile ranges are
    reported beside the paper's.
- id: rate-structural-genetic
  statement: HFO rates do not differ significantly between epilepsies of structural (median 0.8
    HFO/min) and genetic (median 3.1 HFO/min) aetiology.
  source: Results, HFO rates are higher in younger children, paragraph 2
  quote: HFO rates did not differ significantly between structural (0.8 HFO/min, iqr 2.8) and
    genetic epilepsies (3.1 HFO/min, iqr 5.1; Wilcoxon rank sum test, P = 0.240)
  statistics:
  - test: Wilcoxon rank sum test
    p: 0.24
    n: 19 patients with structural and 5 with genetic aetiology (counts from Table 1)
  criterion: A claim of absence, judged on the paper's test, a Wilcoxon rank sum test of the
    patients' HFO rates between structural and genetic aetiology at P < 0.05 (Methods,
    Statistics), with the aetiology of Table 1 and patients of unknown aetiology left out.
    Reproduced when the test is not significant, not reproduced when it is. The patient's rate
    is that of the reading that reproduces fig1b-rate-younger-higher; the other reading is
    shown, and if the two differ in outcome the result rests on that assumption. The group
    medians and interquartile ranges are reported beside the paper's.
- id: rate-csws-highest
  statement: Patients with continuous spike-and-wave during sleep (CSWS) have the highest HFO
    rates, with a median of 6.1 HFO/min.
  source: Results, HFO rates are higher in younger children, paragraph 2; Figure 1A
  quote: Patients with CSWS presented the highest HFO rates (6.1 HFO/min, iqr 4.7), regardless of
    aetiology.
  expected:
  - quantity: median HFO rate, patients with CSWS
    value: 6.1
    tolerance: 0.61
    unit: HFO/min
  - quantity: interquartile range of the HFO rate, patients with CSWS
    value: 4.7
    tolerance: 0.47
    unit: HFO/min
  criterion: The paper gives no test here (the linear model of table2-csws-age tests it). The
    four patients marked CSWS in Table 1 are compared by median HFO rate with the groups the
    same paragraph reports (focal, generalized, structural, genetic) and with all patients
    without CSWS. Reproduced when the CSWS median is above every one of them and both values
    are within tolerance, under one reading of the patient's rate, (a) the channel with the
    highest rate or (b) all channels added together. Partially reproduced when the order holds
    but a value is out of tolerance. The rates of the CSWS patients by aetiology (three
    structural, one genetic) are listed, as "regardless of aetiology" has no test.
- id: rate-seizure-frequency
  statement: Scalp HFO rates do not correlate significantly with seizure frequency, in all
    patients or in patients with focal structural epilepsy after leaving out those with CSWS
    and those after hemispherotomy.
  source: Results, HFO rates are higher in younger children, paragraph 3
  quote: Scalp HFO rates showed no significant correlation with seizure frequency in all patients
    (Spearman correlation, P > 0.05) or in the subgroup of patients with focal structural
    epilepsy, after excluding those with CSWS and after hemispherotomy (Spearman correlation, P >
    0.05).
  statistics:
  - about: all patients
    test: Spearman correlation
    p: 0.05
    p_relation: ">"
    n: 30 patients
  - about: focal structural epilepsy without CSWS and without hemispherotomy
    test: Spearman correlation
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's test, a Spearman correlation of the
    patients' HFO rate with seizures per month (Table 1) at P < 0.05 (Methods, Statistics).
    Reproduced when it is significant neither in all patients nor in the subgroup, not
    reproduced when it is significant in all patients, partially reproduced when it is
    significant in the subgroup only. The paper does not say which patients had a
    hemispherotomy, nor the subgroup's size. The readings are the focal structural patients
    without CSWS (a) less those Table 1 classes as "Focal, hemispheric" (11 patients), and (b)
    with those kept (16 patients); both are run, and if they differ the subgroup's outcome
    rests on the assumption. The patient's rate is that of the reading that reproduces
    fig1b-rate-younger-higher, with the other shown.
- id: table2-csws-age
  statement: In a linear model of the HFO rate with CSWS, age group, log seizure frequency and
    ripple band activity as predictors, the rate is higher with CSWS (by 6.5 HFO/min) and lower
    in the older age group (by 1.5 HFO/min).
  source: Table 2; Results, HFO rates are higher in younger children, paragraph 4
  quote: In the fitted linear model, the HFO rates were significantly lower in the older age group
    (≥7 years) and in the absence of CSWS
  statistics:
  - about: coefficient of CSWS (yes)
    test: linear model (SPSS automatic linear modelling)
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 4.2
      high: 8.8
      unit: HFO/min
    n: 30 patients
  - about: coefficient of the older against the younger age group
    test: linear model (SPSS automatic linear modelling)
    p: 0.037
    ci:
      level: 0.95
      low: -2.9
      high: -0.1
      unit: HFO/min
    n: 30 patients
  expected:
  - quantity: coefficient of CSWS (yes); tolerance is the half width of the paper's 95% CI
    value: 6.5
    tolerance: 2.3
    unit: HFO/min
  - quantity: coefficient of the older age group; tolerance is the half width of the paper's 95%
      CI
    value: -1.5
    tolerance: 1.4
    unit: HFO/min
  criterion: A linear model with an intercept of the patients' HFO rate on CSWS (yes, no), age
    group (split at 7 years), the logarithm of seizure frequency and RBA, all four entered
    together, as Table 2 lists all four (Methods, Statistics). Reproduced when both
    coefficients are within tolerance with P < 0.05. Partially reproduced when that holds for
    one of them. The paper names SPSS automatic linear modelling and not its settings. The
    readings are (a) ordinary least squares on the values as they are, and (b) the same after
    that procedure's automatic data preparation (trimming of outliers), if the author can cite
    it from the SPSS documentation. The base of the logarithm is not given and cannot change
    these two coefficients. The patient's rate is read as (a) the channel with the highest rate
    or (b) all channels added together, and RBA by either window reading of the header.
- id: table2-seizure-frequency-rba
  statement: In the same linear model the HFO rate is not related to seizure frequency
    (coefficient 0.3) or to ripple band activity (coefficient -0.4).
  source: Table 2; Results, HFO rates are higher in younger children, paragraph 4
  quote: In the fitted linear model, the HFO rates were significantly lower in the older age group
    (≥7 years) and in the absence of CSWS but were not related to lower seizure frequency. The
    related coefficients, t -values, confidence intervals and significance values are presented in
    Table 2
  statistics:
  - about: coefficient of log seizure frequency
    test: linear model (SPSS automatic linear modelling)
    p: 0.171
    ci:
      level: 0.95
      low: -0.1
      high: 0.7
    n: 30 patients
  - about: coefficient of ripple band activity
    test: linear model (SPSS automatic linear modelling)
    p: 0.749
    ci:
      level: 0.95
      low: -2.8
      high: 2
    n: 30 patients
  depends_on:
  - table2-csws-age
  criterion: A claim of absence, judged on the paper's test, the model of table2-csws-age with
    the readings adopted there, at P < 0.05 (Methods, Statistics). Reproduced when neither
    coefficient is significant, partially reproduced when one is, not reproduced when both are.
    The coefficients and intervals are reported either way. The base of the logarithm is not
    given; it scales the seizure frequency coefficient without changing its P value, so both
    base 10 and the natural logarithm are shown.
- id: fig2a-reliability-10min
  statement: With 10-min data intervals the test-retest reliability of the HFO rates has a median
    of 100% (iqr 50%), and reaches 100% in 15 of 26 patients (58%).
  source: Figure 2A; Results, Reliability of HFO detection, paragraph 2
  quote: The overall median reliability reached 100% (iqr 50%) with a 100% reliability being
    reached in 15/26 (58%) of children.
  expected:
  - quantity: median reliability, 10-min intervals
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: interquartile range of the reliability, 10-min intervals
    value: 50
    tolerance: 5
    unit: "%"
  - quantity: share of patients with 100% reliability, 10-min intervals
    value: 58
    tolerance: 5.8
    unit: "%"
  criterion: Reliability per patient is the percentage of pairs of 10-min intervals whose
    normalized scalar product of HFO rates over channels is not below the 97.5th percentile of
    the products after permuting the channels (5000 permutations), from getTestReTest.m and the
    Methods of reference 28, which the Discussion cites for the analysis. Left open, with the
    readings given in the header, are the pooling of the random products (all pairs of a
    patient, or each pair), the forming of 10-min intervals (an odd last 5-min interval kept,
    or dropped) and the 26 patients (those with a value in Table 1, or all longer than 20 min).
    Reproduced when the three values are within tolerance under one combination of readings.
    Partially reproduced when only the median is. Table 1 itself has 16 of 26 patients at 100%,
    which is also within tolerance.
- id: fig2b-reliability-10min-age
  statement: With 10-min intervals the reliability of older children (median 80%, iqr 92) does
    not differ significantly from that of younger children (median 100%, iqr 17%).
  source: Figure 2B; Results, Reliability of HFO detection, paragraph 2
  quote: For younger children (<7 years) the median reliability also reached 100% (iqr 17%). For
    older children (>7 years), the median reliability was 80% (iqr 92) but this value was not
    significantly different from the younger children (Wilcoxon rank sum test, P = 0.208)
  statistics:
  - test: Wilcoxon rank sum test
    p: 0.208
    n: 14 younger and 12 older children (counts from the values in Table 1)
  depends_on:
  - fig2a-reliability-10min
  criterion: A claim of absence, judged on the paper's test, a Wilcoxon rank sum test of the
    10-min reliability between the age groups split at 7 years, at P < 0.05 (Methods,
    Statistics), with the reliability readings adopted in fig2a-reliability-10min. Reproduced
    when the test is not significant, not reproduced when it is. The group medians and
    interquartile ranges are reported beside the paper's; the values in Table 1 give the older
    children a median of 100%, not 80%.
- id: fig2c-reliability-rate
  statement: The reliability of HFO detection increases with the HFO rate (r = 0.721).
  source: Figure 2C legend
  quote: The reliability of scalp HFO detection increased with the HFO rate ( r = 0.721, P <
    0.001)
  statistics:
  - test: Spearman's rank correlation
    statistic: r = 0.721
    p: 0.001
    p_relation: "<"
    n: 26 patients
  depends_on:
  - fig2a-reliability-10min
  expected:
  - quantity: Spearman correlation of 10-min reliability with HFO rate
    value: 0.721
    tolerance: 0.072
  criterion: Spearman's rank correlation, the paper's measure for all correlations (Methods,
    Statistics), over the patients with a 10-min reliability, with the readings adopted in
    fig2a-reliability-10min and the patient's rate read as (a) the channel with the highest
    rate or (b) all channels added together. Reproduced when the coefficient is within
    tolerance with P < 0.05. Partially reproduced when it is positive with P < 0.05 but out of
    tolerance.
- id: reliability-5min-age
  statement: With 5-min intervals the reliability is significantly higher in younger (median 93%,
    iqr 59) than in older children (median 33%, iqr 47).
  source: Results, Reliability of HFO detection, paragraph 3
  quote: Compared with 10-min intervals, the median reliability dropped to 93% (iqr 59) in
    younger, and to 33% (iqr 47) in older children and there was a significant difference between
    age groups (Wilcoxon rank sum test, P = 0.023)
  statistics:
  - test: Wilcoxon rank sum test
    p: 0.023
    n: 30 patients
  expected:
  - quantity: median reliability, 5-min intervals, younger than 7 years
    value: 93
    tolerance: 9.3
    unit: "%"
  - quantity: interquartile range, 5-min intervals, younger than 7 years
    value: 59
    tolerance: 5.9
    unit: "%"
  - quantity: median reliability, 5-min intervals, 7 years or older
    value: 33
    tolerance: 3.3
    unit: "%"
  - quantity: interquartile range, 5-min intervals, 7 years or older
    value: 47
    tolerance: 4.7
    unit: "%"
  criterion: The reliability of fig2a-reliability-10min computed over all pairs of a patient's
    5-min data intervals, in all 30 patients (same paragraph), and a Wilcoxon rank sum test
    between the age groups split at 7 years (Methods, Statistics). The one open detail is the
    pooling of the random products, (a) over all pairs of the patient or (b) for each pair.
    Reproduced when, under one reading, the younger group is higher with P < 0.05 and the four
    values are within tolerance. Partially reproduced when the test holds in that direction but
    a value is out of tolerance. If the measure is undefined for a patient, this is reported
    and the patient is left out, as in the code.
- id: reliability-5min-worse-than-10min
  statement: Reliability is lower for 5-min than for 10-min intervals, reaching 100% in only 10
    patients.
  source: Results, Reliability of HFO detection, paragraph 3
  quote: The reliability reached 100% only in 10 cases and was worse (Wilcoxon signed rank, P =
    0.004) than for the 10-min data intervals.
  statistics:
  - test: Wilcoxon signed rank test
    p: 0.004
  depends_on:
  - fig2a-reliability-10min
  - reliability-5min-age
  expected:
  - quantity: patients with 100% reliability, 5-min intervals
    value: 10
    tolerance: 1
    unit: patients
  criterion: A Wilcoxon signed rank test (Methods, Statistics) of the 5-min against the 10-min
    reliability, paired by patient, over the patients that have both, as a paired test needs;
    the paper gives no n. The readings adopted in the two claims this depends on are used.
    Reproduced when the 5-min reliability is lower with P < 0.05 and the count is within
    tolerance. Partially reproduced when only the test holds.
- id: hfo-characteristics-medians
  statement: Across patients the median HFO frequency is 112.6 Hz, the median duration 43.5 ms
    and the median amplitude 20.5 µV.
  source: Results, HFO frequency decreases with age, paragraph 1
  quote: Across patients, the median frequency was 112.6 Hz (iqr 22.8), the median duration 43.5
    ms (iqr 14.1), and the median amplitude 20.5 µV (iqr 11.3).
  expected:
  - quantity: median HFO frequency
    value: 112.6
    tolerance: 11.26
    unit: Hz
  - quantity: interquartile range of HFO frequency
    value: 22.8
    tolerance: 2.28
    unit: Hz
  - quantity: median HFO duration
    value: 43.5
    tolerance: 4.35
    unit: ms
  - quantity: interquartile range of HFO duration
    value: 14.1
    tolerance: 1.41
    unit: ms
  - quantity: median HFO amplitude, peak to peak
    value: 20.5
    tolerance: 2.05
    unit: µV
  - quantity: interquartile range of HFO amplitude, peak to peak
    value: 11.3
    tolerance: 1.13
    unit: µV
  criterion: Per patient, the means over the HFOs of the channel with the highest HFO rate, for
    patients with more than 3 HFOs, then the median and interquartile range over patients
    (Methods, HFO characterization and Statistics). Duration is the time the Hilbert envelope
    is above the detection threshold and amplitude the highest peak-to-peak amplitude. The
    frequency has no formula; the readings are (a) from the spacing of crests and troughs and
    (b) the high frequency peak of the Stockwell spectrum, as in the code. Amplitudes listed in
    Table 1 are half those of the text, so a stored amplitude is to be shown to be peak to peak
    or half of it, and doubled in the second case. Reproduced when all six values are within
    tolerance, partially reproduced when the three medians are.
- id: fig3a-frequency-age
  statement: The frequency of scalp HFOs decreases with age (r = -0.558).
  source: Figure 3A; Results, HFO frequency decreases with age, paragraph 1
  quote: The scalp HFO frequency decreased with age (Spearman’s r = −0.558, P = 0.002
  statistics:
  - test: Spearman's rank correlation
    statistic: r = -0.558
    p: 0.002
  expected:
  - quantity: Spearman correlation of HFO frequency with age
    value: -0.558
    tolerance: 0.056
  criterion: Spearman's rank correlation (Methods, Statistics) of age in years with the
    patient's mean HFO frequency on the channel with the highest HFO rate, for patients with
    more than 3 HFOs (Methods, HFO characterization). The frequency is read as (a) from the
    spacing of crests and troughs or (b) the high frequency peak of the Stockwell spectrum, as
    in the code. Reproduced when the coefficient is within tolerance with P < 0.05 under one
    reading. Partially reproduced when it is negative with P < 0.05 but out of tolerance.
- id: fig3bc-duration-amplitude-age
  statement: Neither the duration nor the amplitude of scalp HFOs correlates significantly with
    age.
  source: Figure 3B and 3C; Results, HFO frequency decreases with age, paragraph 1
  quote: whereas the HFO duration and the HFO amplitude showed no significant correlation with age
  criterion: A claim of absence, judged on the paper's test, Spearman's rank correlation with
    age at P < 0.05 (Methods, Statistics; Figure 3 legend), of the patient's mean HFO duration
    and mean HFO amplitude on the channel with the highest HFO rate, for patients with more
    than 3 HFOs (Methods, HFO characterization). Reproduced when neither is significant,
    partially reproduced when one is, not reproduced when both are. The paper prints no
    coefficient for either; both are reported. A factor of two in the amplitude does not change
    the test.
- id: snr-rba-medians
  statement: Across patients the median SNR of the HFOs is 9.4 (iqr 5.5) and the median ripple
    band activity is 1.3 µV (iqr 0.4).
  source: Results, The SNR improves with age, paragraph 1
  quote: Across patients, the median SNR was 9.4 ± 3.9 (iqr 5.5) and the median RBA was 1.3 µV
    (iqr 0.4).
  expected:
  - quantity: median SNR
    value: 9.4
    tolerance: 0.94
  - quantity: interquartile range of the SNR
    value: 5.5
    tolerance: 0.55
  - quantity: median ripple band activity
    value: 1.3
    tolerance: 0.13
    unit: µV
  - quantity: interquartile range of the ripple band activity
    value: 0.4
    tolerance: 0.04
    unit: µV
  criterion: SNR is the patient's average over the HFOs of the channel with the highest HFO rate
    of signal power within the HFO over signal power 0.5 s before and after it; RBA is the
    average of the root-mean-square values of the 80 to 250 Hz signal in that channel (Methods,
    HFO characterization), read as (a) root mean square per 5-min interval, averaged, or (b)
    over the whole selected data. The SNR uses the filtered signal with other HFOs left out of
    the surroundings, as in the code (EventsOfInterestProperties.m). Patients are read as (a)
    those with more than 3 HFOs, which the printed P values of Figure 3D to 3F fit, or (b) all
    30. Reproduced when the four values are within tolerance under one combination, partially
    reproduced when the two medians are. The "± 3.9" is not explained in the paper and is not
    tested.
- id: fig3d-snr-age
  statement: The signal-to-noise ratio of scalp HFOs improves with age (r = 0.37).
  source: Figure 3D; Results, The SNR improves with age, paragraph 1
  quote: The SNR of scalp HFO improved with increasing age (Spearman’s r = 0.37, P = 0.048)
  statistics:
  - test: Spearman's rank correlation
    statistic: r = 0.37
    p: 0.048
  expected:
  - quantity: Spearman correlation of SNR with age
    value: 0.37
    tolerance: 0.037
  criterion: Spearman's rank correlation (Methods, Statistics) of age in years with the
    patient's SNR as defined in snr-rba-medians. The limit of more than 3 HFOs is stated for
    the morphology measures; the readings are (a) that it holds for the SNR too, which the
    printed coefficient and P value fit (n = 29), and (b) all 30 patients. Reproduced when the
    coefficient is within tolerance with P < 0.05 under one reading. Partially reproduced when
    it is positive with P < 0.05 but out of tolerance.
- id: fig3e-rba-age
  statement: Background ripple band activity decreases with age (r = -0.463).
  source: Figure 3E; Results, The SNR improves with age, paragraph 1
  quote: The RBA decreased with increasing age (Spearman’s r = −0.463, P = 0.011)
  statistics:
  - test: Spearman's rank correlation
    statistic: r = -0.463
    p: 0.011
  expected:
  - quantity: Spearman correlation of ripple band activity with age
    value: -0.463
    tolerance: 0.046
  criterion: Spearman's rank correlation (Methods, Statistics) of age in years with the
    patient's RBA in the channel with the highest HFO rate, with the two window readings of
    snr-rba-medians. Patients are read as (a) those with more than 3 HFOs, which the printed
    coefficient and P value fit (n = 29), or (b) all 30. Reproduced when the coefficient is
    within tolerance with P < 0.05 under one combination. Partially reproduced when it is
    negative with P < 0.05 but out of tolerance.
- id: fig3f-snr-rba
  statement: The signal-to-noise ratio of scalp HFOs decreases with increasing ripple band
    activity (r = -0.453).
  source: Figure 3F; Results, The SNR improves with age, paragraph 1
  quote: The SNR decreased with the increasing RBA (Spearman’s r = −0.453, P = 0.014)
  statistics:
  - test: Spearman's rank correlation
    statistic: r = -0.453
    p: 0.014
  expected:
  - quantity: Spearman correlation of SNR with ripple band activity
    value: -0.453
    tolerance: 0.045
  criterion: Spearman's rank correlation (Methods, Statistics) of the patient's SNR with its
    RBA, both as defined in snr-rba-medians with its window readings. Patients are read as (a)
    those with more than 3 HFOs, which the printed coefficient and P value fit (n = 29), or (b)
    all 30. Reproduced when the coefficient is within tolerance with P < 0.05 under one
    combination. Partially reproduced when it is negative with P < 0.05 but out of tolerance.
E
python tools/claims_check.py claims/cserpan-2021.yaml paper/10.1093-braincomms-fcab052.txt; grep -nE '—|–|\brather\b' claims/cserpan-2021.yaml
python3 -c "
import yaml;d=yaml.safe_load(open('claims/cserpan-2021.yaml'))['claims'];print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')], sum(len(c.get('statistics',[])) for c in d))
from math import comb
L=[(11,60),(21,0)]
for n,p in[(11,60),(12,87),(13,43),(12,27),(7,83),(7,50),(7,17)]:
  for m in((n+1)//2,n//2):
    N=comb(m,2);print(n,p,'ceil' if m==(n+1)//2 else 'floor',N,[k for k in range(N+1) if round(100*k/N)==p])"
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/cserpan-2021.yaml';s=open(p).read()
for i in('rate-focal-generalized','rate-structural-genetic','rate-seizure-frequency'):
    a=s.index('- id: '+i+'\n'); b=s.index('  criterion:',a)
    s=s[:b]+'  depends_on:\n  - fig1b-rate-younger-higher\n'+s[b:]
open(p,'w').write(s)
E
python tools/claims_check.py claims/cserpan-2021.yaml paper/10.1093-braincomms-fcab052.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/cserpan-2021.yaml` with 20 claims. The checker reports 0 problems.

## What was read
- **Paper:** the full published article as served by PubMed Central (PMC8042248), including Methods, Tables 1 and 2, and the figure legends. The text cites no supplement. There was no PDF, so I read the legends but did not see the figures.
- **Code:** the linked HFO detector, `ZurichNCH/Automatic-High-Frequency-Oscillation-Detector`, commit `4632ee5`. It has the detector, a scalp parameter file and the test-retest function. It has no scripts for the figures, group tests or linear model.
- **Reference 28 (Fedele et al. 2017), Methods:** the paper gives its reliability measure only by citing this article.

## Counts
- All 20 claims have a quote and a criterion.
- 14 have statistics (17 entries) and 14 have expected values.
- 5 are claims of absence judged on the paper's test alone.

## Details the paper leaves open
| Detail | Readings named |
|---|---|
| One HFO rate per patient | channel with the highest rate; all channels added |
| HFO frequency (no formula) | spacing of crests and troughs; Stockwell peak, as in the code |
| Window for ripple band activity | each 5-min interval; the whole selection |
| Patients used for SNR and ripple band activity | more than 3 HFOs (n = 29, which fits the printed P values); all 30 |
| Random distribution for reliability | pooled over interval pairs, as in the code; per pair |
| Forming 10-min intervals | odd last 5-min interval kept, which fits the Table 1 percentages; dropped |
| The 26 patients with 10-min reliability | those with a value in Table 1; all recorded longer than 20 min |
| Hemispherotomy patients to exclude | those classed "Focal: hemispheric" removed; kept |
| SPSS linear model settings | plain least squares; automatic data preparation, if the author can cite it |
| Base of the logarithm | base 10; natural (P values unaffected) |

If HFOs are detected again from the EEG, the code's filter is for 2000 Hz but the recordings are at 1024 Hz. Neither source explains this, and I named no readings for it. The criteria use the authors' deposited HFO markings first.

## Where the paper disagrees with itself
These are noted in the file:
- Table 1 amplitudes are half those in the text (median 10.3 against 20.5 µV).
- Table 1 shows 16 patients at 100% reliability, and a median of 100% in older children. The text says 15 and 80%.
- Only 24 patients have more than 15 min of data, although the text says 26 had more than 20 min.
- Patient 13 has two intervals, although the Methods require more than two.

## Missing from the paper
- which patients had a hemispherotomy, and the size of that subgroup
- coefficients for duration and amplitude against age
- the number of patients in the 5-min against 10-min comparison
- the SPSS settings

None of these stopped a claim from being written.

## End of run

22 turns, 4 minutes, $1.63 at API prices, result: success.
