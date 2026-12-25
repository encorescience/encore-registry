# schwab-2020 · claims · run 51816197892

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims tools; grep -n '^#' docs/protocol.md; wc paper/*.txt claims/schwab-2020.yaml claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/schwab-2020.yaml"
}
```

```
1	# Claims for Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin & Turner (2020) on dandiset 000947.
2	# Source: the full text (open access, PLOS Biology), read from its Results, tables, figure legends,
3	# Methods and supporting figure legends.
4	# Quotes added 2026-10-19 from the full text (PLOS JATS XML); each source names the section and
5	# paragraph, figure panel or table the quote comes from.
6	# Statistics added 2026-10-19 from the full text (Results, tables, figure legends and Methods).
7	#
8	# When these criteria were written, the author had seen the data check only: the file list and
9	# metadata of every file, the location labels, channels, sort letters and spike counts of the
10	# curated units, the trial tables, and the link of the paper's unit list (the Dryad deposit
11	# doi:10.5061/dryad.0cfxpnvxm, files Gaia_Analy.mat and Isis_Analy.mat) to the dandiset's units,
12	# with the agreement of this attempt's spike density functions and detected onsets with the ones
13	# stored in those files (median correlation 0.999; increase detection agreeing for 91% and decrease
14	# detection for 81% of unit-directions; trial counts equal for 63%). No claim's statistic had been
15	# computed.
16	#
17	# The dandiset holds 378 files; 254 are pre-MPTP recordings, the condition of the paper. Its
18	# curated `units` tables carry a location label per unit; some labels differ only in case (GPI,
19	# VLA), some Gaia VLa units are labelled "Thalamus", and some Isis units have no label.
20	#
[... 490 more lines not kept]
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
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; ls tools; ls papers/datasets | grep -i schwab; cat papers/datasets/schwab-2020.yaml; ls papers/author-notes questions 2>/dev/null | grep -i schwab; grep -rl "^    datasets:\|^  datasets:" claims | head -3; cat tools/claims_check.py | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 60000 paper/*.txt | cut -c1-2500 | head -130; python3 - <<'E'
import zipfile,re
z=zipfile.ZipFile('paper/10.1371-journal.pbio.3000829.supp.docx')
x=z.read('word/document.xml').decode()
print("DOCX",re.sub(r'<[^>]+>','',x.replace('</w:p>','\n'))[:3000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1,200p' schemas/claims.schema.json; head -60 claims/kim-2023.yaml; grep -n "datasets:" -A3 claims/garcia-2025.yaml | head -12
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
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; python3 - <<'E'
import os,re
t=open('10.1371-journal.pbio.3000829.txt').read()
L=t.split('\n')
for i,l in enumerate(L):
    if len(l)>1500: print(i+1,len(l),l[:80].replace('\n',' '))
print(len(L))
t=L[6]
b=[i for i in range(0,len(t),1)]
open(os.environ['TMPDIR']+'/main.txt','w').write('\n'.join(re.findall(r'.{1,1500}(?:\s|$)',t)))
E
wc $TMPDIR/main.txt; sed -n 8,20p *.txt | cut -c1-300; grep -n "=====\|-----" *.txt
```

```
<persisted-output>
Output too large (46KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/538a582f-80e3-4791-a562-b358d8d33e84/tool-results/bwgafrim8.txt

Preview (first 2KB):
7 120566 212 plosbiol PLoS Biology PLoS Biol PLOS PMC7584254 7584254 7584254 33048920 10.
14 2911 Seven problems on the basal ganglia. Curr Opin Neurobiol. 2008; 18(6): 595–604. 
17 3670 Trends Neurosci. 2004; 27(10), 585–588. 10.1016/j.tins.2004.07.009 48. Franco V,
28 2357 10.1038/nature03127 90. Kojima S, Kao MH, Doupe AJ, Brainard MS. The avian basal
33 42425 10.1103/PhysRevLett.100.108102 PLoS Biology PLoS Biol 10.1371/journal.pbio.30008
704 1604 Reviewer #2, Joshua Dudman: In the current submission the authors make a very de
859
    80  19318 121111 /tmp/claude-1001/main.txt
10.3389/fncir.2015.00031 4. Bosch-Bouju C, Smither RA, Hyland BI, Parr-Brownlie, LC. Reduced reach-related modulation of motor thalamus neural activity in a rat model of Parkinson’s disease. J Neurosci. 2014; 34(48): 15836–15850. 10.1523/JNEUROSCI.0893-14.2014 5. Kammermeier S, Pittard D, Hamada I, 
The mode of nigro-thalamic transmission investigated with intracellular recording in the cat. Exp Brain Res. 1983; 49(1): 116–124. 10.1007/BF00235546 7. Penney JB Jr, Young AB. GABA as the pallidothalamic neurotransmitter: implications for basal ganglia function. Brain Res. 1981; 1(23): 195–199. 10.
GABAergic output of the basal ganglia. Prog Brain Res. 2007; 160: 209–226. 10.1016/S0079-6123(06)60012-5 14. Chevalier G, Deniau JM. Disinhibition as a basic process in the expression of striatal functions. Trends Neurosci. 1990; 13(7): 277–280. 10.1016/0166-2236(90)90109-n 15. Deniau JM, Chevalier 
A new dynamic model of the cortico-basal ganglia loop. ProgBrain Res. 2004; 143: 461–466. 10.1016/S0079-6123(03)43043-4 17. Nambu A, Yoshida S Jinnai K. Movement-related activity of thalamic neurons with input from the globus pallidus and projection to the motor cortex in the 
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main.txt",
 "limit": 42
}
```

```
1	212 plosbiol PLoS Biology PLoS Biol PLOS PMC7584254 7584254 7584254 33048920 10.1371/journal.pbio.3000829 Neural activity during a simple reaching task in macaques is counter to gating and rebound in basal ganglia–thalamic communication Schwab Bettina C Formal analysis, Methodology, Software, Visualization, Writing – original draft 1 2 Kase Daisuke Data curation, Formal analysis, Investigation 3 4 Zimnik Andrew Data curation, Investigation, Writing – review & editing 5 Rosenbaum Robert Investigation, Methodology, Software, Writing – review & editing 6 Codianni Marcello G Formal analysis, Methodology, Software 7 Rubin Jonathan E Conceptualization, Funding acquisition, Investigation, Methodology, Software, Supervision, Writing – review & editing 4 7 Turner Robert S Conceptualization, Formal analysis, Funding acquisition, Investigation, Methodology, Project administration, Software, Supervision, Validation, Visualization, Writing – review & editing 3 4 * Gail Alexander Academic Editor 8 1 Department of Neurophysiology and Pathophysiology, University Medical Center Hamburg-Eppendorf, Hamburg, Germany 2 Technical Medical Center, University of Twente, Enschede, the Netherlands 3 Department of Neurobiology, University of Pittsburgh, Pittsburgh, Pennsylvania, United States of America 4 Center for the Neural Basis of Cognition, University of Pittsburgh, Pittsburgh, Pennsylvania, United States of America 5 Department of Neuroscience, Columbia University Medical Center, New York, New 
2	York, United States of America 6 Department of Applied and Computational Mathematics and Statistics, University of Notre Dame, South Bend, Indiana, United States of America 7 Department of Mathematics, University of Pittsburgh, Pittsburgh, Pennsylvania, United States of America 8 German Primate Center, GERMANY The authors have declared that no competing interests exist. ✉ * E-mail: [removed: an e-mail address] 13 10 2020 18 10 e3000829 e3000829 28 10 2020 © 2020 Schwab et al This is an open access articl
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main.txt",
 "offset": 43
}
```

```
43	performed discrete reaches with one arm toward one of two targets that were positioned only 14 cm apart such that muscle activity for those two reach directions differed only quantitatively ( S3 Fig ). We cannot rule out the possibility that a task that required selection between categorically different movements would have yielded results more consistent with gating or rebound hypotheses. It is worth noting, however, that our latency results, in which GPi responses began largely after the onset of agonist EMG, agree with many previous studies that used a wide variety of motor tasks performed in NHPs [ 31 ; 32 ; 28 ; 64 ] and in rodents [ 65 ]. Another approach to test for possible influences of GPi input on VLa activity is to determine the pattern of correlated activity observed in simultaneously recorded GPi-VLa cell pairs. This approach has the potential to elucidate the nature of cell-to-cell communication and how it differs between task conditions [ 66 ]. It is revealing that very few GPi-VLa cell pairs (<6%) showed significant spike-to-spike correlations, and in those few, the correlations were small in magnitude (peak variation in firing rate < 30% of the baseline rate) and independent of task period (i.e., during rest or movement periods). Moreover, the whole population of cross-correlations was similar to a control distribution with jittered spike times. We used simulated Poisson spike trains with known underlying correlations to rate the sensitivity of our method 
44	and excluded pairs with sparse data that did not allow for detection of small correlations. The result differs markedly from the common assumption, as predicted by gating and rebound hypotheses, that cross-correlations for connected GPi-VLa cell pairs will be strongly negative. It also differs from the strong negative cross-correlations observed by Goldberg and Fee in the songbird BG-thalamic circuit [ 25 ]. Our simulations illustrate how the absence of strong cross-correlations in our data
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd ..; mkdir -p $TMPDIR/code; curl -sS -m 60 https://zenodo.org/api/records/4000719 | python3 -I -c "
import json,sys
d=json.load(sys.stdin); print(d.get('metadata',{}).get('title'), d.get('doi'), d.get('metadata',{}).get('publication_date'))
for f in d.get('files',[]): print(f['key'],f['size'],f['links']['self'])"
curl -sS -m 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.0cfxpnvxm" | head -c 3000; ls transcripts/schwab-2020 2>/dev/null; grep -n -i dryad docs/archives.md | head -20
```

**Agent calls Bash**

```bash
cd ..; sed -n 33,860p paper/*.txt | grep -n -i "jitter\|rank sum\|unit count\|185\|218\|VLp\|number of\|normaliz\|preferred\|onset lat\|quartile\|10%\|noise corr" | cut -c1-500 | head -60
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; for f in tight_subplot absmax Fig2_3_S8_S9 Fig4_S10to13 Fig5_S14 Fig6 FigS2 FigS3 FigS4 IsoutlierBCS FigS5 FigS7 PeriEventChange_SDF_pctchng find_local_nmax FigS6_S8 plotevts; do curl -sS -m 60 -o $f.m https://zenodo.org/api/records/4000719/files/$f.m/content; done; wc -l *.m; cat PeriEventChange_SDF_pctchng.m IsoutlierBCS.m absmax.m FigS2.m; curl -sS -m 60 https://zenodo.org/api/records/4000719 | python3 -I -c "
import json,sys,re
d=json.load(sys.stdin);print(re.sub('<[^>]+>','',d['metadata'].get('description','')));print(d['metadata'].get('notes'),d['metadata'].get('license'))"
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat -A Fig2_3_S8_S9.m | head -2 | cut -c1-200; tr -d '\r' < Fig2_3_S8_S9.m | sed -n 1,420p
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; tr -d '\r' < Fig2_3_S8_S9.m | sed -n '421,$p'
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; tr -d '\r' < Fig4_S10to13.m | sed -n 1,420p
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; tr -d '\r' < Fig4_S10to13.m | sed -n '421,$p'; echo =======FIG5; tr -d '\r' <Fig5_S14.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; tr -d '\r' < FigS6_S8.m; echo ====FIG6; tr -d '\r' <Fig6.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; tr -d '\r' < FigS3.m; echo =====S5; tr -d '\r' <FigS5.m; echo ====S7;  tr -d '\r' <FigS7.m
```

Result: the fetched text is not kept.

```
clear all^M$
AREA = {'GPi' 'VLa'};^M$
clear all
AREA = {'GPi' 'VLa'};
RESP = {'Increases' 'Decreases'};
SIGN = [1 -1];
IND_OFFSET = 1500;	% to convert indices to msec relative to mvt onset
CLR = 'rgmc';
min_lat = 1500-310;

%% Read in data from both monks
% fnames = {'Gaia_DataList.mat' 'Isis_DataList.mat'};
fnames = {'Gaia_Analy.mat' 'Isis_Analy.mat'};
early_resp_all = [];
early_sign_all = [];
utype_all = {};
utype_2 = {};
incr_resp_all = [];
decr_resp_all = [];
incr_resp_all_mag = [];
[... 403 more lines not kept]
```

```
% Summarize Integrated change
mean(idGP_sum(GP_LookUp.monk_all==1))/1000
std(idGP_sum(GP_LookUp.monk_all==1))/1000
mean(idGP_sum(GP_LookUp.monk_all==2))/1000
std(idGP_sum(GP_LookUp.monk_all==2))/1000
mean(idGP_sum)/1000
std(idGP_sum)/1000

mean(idVL_sum(VL_LookUp.monk_all==1))/1000
std(idVL_sum(VL_LookUp.monk_all==1))/1000
mean(idVL_sum(VL_LookUp.monk_all==2))/1000
std(idVL_sum(VL_LookUp.monk_all==2))/1000
mean(idVL_sum)/1000
std(idVL_sum)/1000

% Difference between GPi & VLa?
[p,~,stats] = ranksum(idGP_sum,idVL_sum)
% Different from zero?
[p,~,stats] = signrank(idGP_sum)
[p,~,stats] = signrank(idVL_sum)
[... 731 more lines not kept]
```

```
% % plot cross-correlations and noise correlations (Fig.4) and supplements
% S9- S12

clear all;close all;clc;
% Fig. 4
load Data_Fig4_S10

Tbefore=.02;
Tafter=.02;
CorrWinSize=.002;
CorrWinShift=CorrWinSize/2;
tau=-Tbefore:CorrWinShift:Tafter;

strtitle{1}='whole recordings';
strtitle{2}='during rest';
strtitle{3}='during movement';  
nsc=400;

meanpopCCFWhole=nanmean(CCF{1},2);
meanpopCCFRest=nanmean(CCF{2},2);
[... 401 more lines not kept]
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/538a582f-80e3-4791-a562-b358d8d33e84/tool-results/b1ndprsoe.txt

Preview (first 2KB):
    signpairs{eventnumber}=CCF{eventnumber}(:,sign_pairs_ind);
    signpairsC{eventnumber}=cCCF{eventnumber}(sign_pairs_ind,:,:);
    signpairsSort{eventnumber}=signpairs{eventnumber}(:,fliplr(indb));
    signpairsSortC{eventnumber}=signpairsC{eventnumber}(fliplr(indb),:,:);
    
    for k=1:size(signpairsSortC{eventnumber},1)
        for l=1:size(signpairsSortC{eventnumber},2)
            ci1{eventnumber}(l,k)=prctile(signpairsSortC{eventnumber}(k,l,:),97.5);
            ci2{eventnumber}(l,k)=prctile(signpairsSortC{eventnumber}(k,l,:),2.5);
        end
    end
    
    confidenceGPiVLadistr{eventnumber}(peaksignS{eventnumber}==0)=[];
    peaksignSC{eventnumber}(peaksignS{eventnumber}==0,:)=[];
    signpairs_peakC{eventnumber}(signpairs_peak{eventnumber}==0,:)=[];
    signpairs_peak{eventnumber}(signpairs_peak{eventnumber}==0)=[];
[... 21 more lines not kept]
```

```
clear all
AREA = {'GPi' 'VLa'};
RESP = {'Increases' 'Decreases'};
SIGN = [1 -1];
IND_OFFSET = 1500;	% to convert indices to msec relative to mvt onset
CLR = 'rgmc';
min_lat = 1500-310;

%% Read in data from both monks
% fnames = {'Gaia_DataList.mat' 'Isis_DataList.mat'};
fnames = {'Gaia_Analy.mat' 'Isis_Analy.mat'};
early_resp_all = [];
early_sign_all = [];
utype_all = {};
utype_2 = {};
incr_resp_all = [];
decr_resp_all = [];
incr_resp_2 = [];
decr_resp_2 = [];
cntl_slope_all = [];
[... 833 more lines not kept]
```

```
load S3_EMGdata_NHP_G

	rts = evts_tab.cue_onset - evts_tab.mvt_onset;
	rt_mean = nanmedian(rts);

	mds = evts_tab.mvt_end - evts_tab.mvt_onset;
	md_mean = nanmedian(mds);
	out = isoutlier(rts) | isoutlier(mds);

	targs = unique(evts_tab.target);
	ltarg = evts_tab.target==targs(1);
	emg_perim_mean_l = squeeze(nanmean(cum_emg(ltarg & ~out,:,:),1));
	emg_perim_mean_r = squeeze(nanmean(cum_emg(~ltarg & ~out,:,:),1));

	figure
	[h,~] = tight_subplot(N_CHAN,1,0.05,0.05,0.05);
	for c=1:N_CHAN
		axes(h(c))
		hold on
		[~] = fill_plot(perimvt_t,squeeze(cum_emg(ltarg & ~out,c,:)),[0 0 0.5])
[... 315 more lines not kept]
```

**Agent**

The deposited code settles several details that the Methods leave open. I still need to read the end of the Figure 4 script and the Figure 5 script.

**Agent calls Bash**

```bash
cd $TMPDIR/code; tr -d '\r' < Fig4_S10to13.m | sed -n '421,$p' | grep -v "subplot\|set(gca\|hold on\|xlabel\|ylabel\|text(\|axis\|xlim\|ylim\|title(" | sed -n 60,420p | cut -c1-220;
```

```
end

for eventnumber=1:3
    scatter(abs(peaksignS{eventnumber}),abs(confidenceGPiVLadistr{eventnumber}),'kx')
    %lsline
    scatter(abs(signpairs_peak{eventnumber}),abs(signconfidenceGPiVLadistr{eventnumber}),'rx');
    hline=refline(1,0);
    hline.Color = 'K';
    if eventnumber==1
    elseif eventnumber==2
    elseif eventnumber==3
    end
    coef1=abs(peaksignS{eventnumber});
    coef2=abs(confidenceGPiVLadistr{eventnumber});
    coef2(isnan(coef1))=[];
    coef1(isnan(coef1))=[];
    [r{eventnumber},p{eventnumber}]=corrcoef(coef1,coef2);
    r{eventnumber}(2)
    p{eventnumber}(2)
end
[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; tr -d '\r' < Fig5_S14.m; echo; echo ==== S4; tr -d '\r' <FigS4.m | head -70
```

```
% % plot VLa discharge after GPi bursts & pauses (burst-triggered average; Fig.5)
% & Supplement S13
clear all;close all;clc;

% Fig. 5
load Data_Fig5
tt=linspace(-800,800,1601);


vlaControlEnd=vlaControl(:,800:end);
BUp=prctile(vlaControlEnd(:),97.5);
BDown=prctile(vlaControlEnd(:),2.5);

vlaControlBOEnd=vlaBOControl(:,800:end);
BOUp=prctile(vlaControlBOEnd(:),97.5);
BODown=prctile(vlaControlBOEnd(:),2.5);

vlaControlPEnd=vlaPauseControl(:,800:end);
PUp=prctile(vlaControlPEnd(:),97.5);
PDown=prctile(vlaControlPEnd(:),2.5);
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
T=$(ls paper/*.txt); sed -n 34,858p "$T" | grep -v '^\s*$' | cut -c1-1600 | head -c 48000 | tail -c +1 | grep -v "^10\.\|Neurosci" | head -400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/chi.py <<'E'
from math import erfc,sqrt
def p1(x): return erfc(sqrt(x/2))
def t(a,b,c,d,y=0):
    n=a+b+c+d; x=n*(max(abs(a*d-b*c)-y*n/2,0))**2/((a+b)*(c+d)*(a+c)*(b+d)); return round(x,2),p1(x)
def g(a,b): x=(a-b)**2/(a+b); return round(x,2),p1(x)
print('responsive 206/209 v 163/185',t(206,3,163,22)); print(' v 174/185',t(206,3,174,11)); print(' v 205/218',t(206,3,205,13),t(206,3,205,13,1)); print(' v 179/185',t(206,3,179,6)); print('179/191', 179/.94, 163/.94)
print('mono',t(259,129,290,36),t(259,129,290,36,1))
print('incr v decr pooled',g(567,312),'GPi',g(318,199),'VLa',g(249,113))
print('incr area',t(318,199,249,113))
print('ccf sig 6/171 v 8/171',t(6,165,8,163)); print('8v7',g(8,7),'nc',g(8,10),g(11,16),'burst',g(14,5),g(10,3),g(9,4))
print('mono as diag',326-290, 517*362,178846/187154, 109/206,56/179, 56/185)
# one-sided / two-sided p for z
for z in (3.31,3.19,2.58,7.37,6.59): print(z,p1(z*z),p1(z*z)/2)
print('VLa mean weighted',(66*14.8+119*14.2)/185, 'GPi',(105*70.8+104*69.4)/209, 'integ',(66*3.24+119*.96)/185,(105*4.38+104*3.41)/209)
print('AP',(66*.46+119*.53)/185)
E
python3 $TMPDIR/chi.py
curl -sS -m 60 https://api.dandiarchive.org/api/dandisets/000947/versions/draft/ | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('name','description','version','citation','relatedResource','keywords','about'): print(k,':',d.get(k))"
grep -n "kstest\|NCs\b" $TMPDIR/code/Fig4_S10to13.m | head -40
grep -l "kind: link" $(grep -l "^  datasets:" claims/*.yaml) | head; grep -A3 -h "^  datasets:" claims/*.yaml | grep -c dryad
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
L=open('paper/10.1371-journal.pbio.3000829.txt').read().split('\n')
i=next(k for k,l in enumerate(L) if 'We are grateful for the thorough' in l)
s='\n'.join(L[i:])
print(i,len(s)); print(s[3000:28000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for f in $(grep -l "^  - dryad" claims/*.yaml); do echo "== $f"; grep -c "^- id" $f; grep -A4 "^  datasets:" $f | sort | uniq -c | head -5; grep -n -i "both datasets\|either dataset\|both deposits\|derived" $f | head -5; grep -n -A14 "kind: link" $f | head -20; done | head -150; sed -n 1,60p docs/archives/dryad.md
```

```
# Dryad

- **Datasets.** A Dryad dataset, named by its DOI's suffix without the
  `dryad.` prefix: `10.5061/dryad.bvq83bkk9` is `DRYAD:bvq83bkk9`, in folders
  `dryad-bvq83bkk9` (Dryad DOIs ignore case). The registry's list,
  `targets/dryad.json`, is built from chosen DOIs by
  `tools/build_dryad_targets.py`, which reads each dataset's metadata, latest
  version and file list from the public API v2; for now it holds three datasets
  outside neuroscience, to test the pipeline on a general-purpose repository.
  The papers are the dataset's related works marked `primary_article` (and
  `preprint`); related works marked `software` are the paper's code, usually on
  Zenodo.
- **Versions.** The DOI always resolves to the latest version, and versions
  have no DOIs of their own. Each version has an id in the API
  (`/api/v2/versions/<id>`), which is `published_version` in the target list
  and pins it; a version's number (`versionNumber`) counts metadata edits as
  well as file changes, so it is not a pin. Record the version id under
  `dataset: version` and the DOI under `dataset: doi`, and give in the notebook
  header the digest of each file read that the file list gives: its SHA-256,
  or for an older file that Dryad lists with an MD5 only, its MD5.
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "dryad-" claims/*.yaml | head -8; for f in howard-2022 siegle-2021 pelot-2020; do grep -n -B1 -A16 "kind: link" claims/$f.yaml | head -24; sed -n 1,30p claims/$f.yaml | cut -c1-160; done; sed -n 200,330p schemas/claims.schema.json; git log --oneline | head -3; ls docs/agents | head -40
```

```
claims/rioult-pedotti-2015.yaml:10:# the title and the descriptions quoted in papers/match/dryad-mp5s3.yaml were read.
84-- id: metadata-table-link
85:  kind: link
86-  statement: Each file of the two dandisets can be matched to one row of the paper's metadata table, and the
87-    file and the row agree on what both describe.
88-  source: Methods, Axon binary format to NWB file conversion; Data Availability (reference 37),
89-    data/processed/meta/metadata.csv
90-  datasets:
91-  - "000292"
92-  - "000293"
93-  data: with_inputs
94-  criterion: Files are matched by the table's dandi_id, treating "_", "." and "-" as the same character. The
95-    link holds (reproduced) when at least 95% of the files match exactly one row, the age and sex (human)
96-    and the recording solution agree for at least 95% of the matched files, and the maximum baseline drift
97-    recomputed from the traces (qc-baseline-drift) is within 1 mV of the table's max_drift_Vm for at least
98-    90%. It is partially reproduced when at least 80% of the files match and a part of the agreement fails.
99-- id: human-cells-subjects
100-  statement: The human dataset holds whole-cell recordings of 118 neurons from 35 people, 17 male and
101-    18 female.
# Claims for Howard et al. (2022), "An in vitro whole-cell electrophysiology dataset of human
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 80,200p tools/claims_check.py; grep -n -i "datasets" docs/paper-first.md | head -40; curl -sS -m 30 "https://api.zenodo.org" -o /dev/null; grep -n -i "allcomb\|S1 \|n_ttl" $TMPDIR/code/FigS6_S8.m | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 60 -o p.xml https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7584254/fullTextXML; ls -l p.xml; cat > para.py <<'E'
import sys,xml.etree.ElementTree as E
r=E.parse(sys.argv[1]).getroot()
def tx(e): return ' '.join(''.join(e.itertext()).split())
def walk(s,path):
    t=s.find('title'); n=path+[tx(t) if t is not None else '?']
    for i,p in enumerate(s.findall('p'),1): print(' > '.join(n)[:110],'| P%d |'%i,tx(p)[:75])
    for c in s.findall('sec'): walk(c,n)
for s in r.find('body').findall('sec'):
    t=tx(s.find('title')) 
    if t[:3] in('Res','Mat'): walk(s,[])
for tw in r.iter('table-wrap'):
    if tw.get('id','').endswith('t001'):
        for tr in tw.iter('tr'): print([('*' if td.find('.//bold') is not None else '')+tx(td) for td in tr])
E
python3 -I para.py p.xml; python3 - <<'E'
# F tail check and the diagonal test, normal approx not needed
try:
    from scipy.stats import f; print(f.sf(4.3,3,112),f.sf(4.3,3,248),f.sf(3.0,3,198))
except Exception as e: print(e)
E
```

Result: the fetched text is not kept.

**Agent**

Paragraph numbers are confirmed. Now I'll write the file.

**Agent calls Bash**

```bash
cat > $TMPDIR/head.yaml <<'E'
# Claims for Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin & Turner (2020), "Neural activity
# during a simple reaching task in macaques is counter to gating and rebound in basal
# ganglia-thalamic communication", PLoS Biol 18(10), e3000829, doi:10.1371/journal.pbio.3000829,
# tested on DANDI:000947 and DRYAD:0cfxpnvxm.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md. It brings up to that protocol the file of 2026-10-19,
# which was read for 000947 alone, and keeps its claim ids.
#
# Text read. The version of record, full text from PubMed Central (PMC7584254),
# paper/10.1371-journal.pbio.3000829.txt: main text, Tables 1 to 3, Methods, and the legends of
# Figs 1 to 6 and S1 to S14. Paragraphs were numbered and Table 1 checked on the JATS XML at Europe
# PMC. The one supplement file supplied is the response to the reviewers; it adds no result. No PDF
# was supplied, so no figure image was read (S1 to S14 are images with their legends in the text).
#
# Code read. The MATLAB scripts deposited with the data, doi:10.5061/dryad.0cfxpnvxm, as mirrored
# on Zenodo record 4000719 (2020-08-24; a deposit, so no commit). Read whole, except the plotting
# lines of Fig4_S10to13.m: Fig2_3_S8_S9.m, FigS6_S8.m, Fig4_S10to13.m, Fig5_S14.m, Fig6.m, FigS2.m,
# FigS3.m, FigS4.m, FigS5.m, FigS7.m and PeriEventChange_SDF_pctchng.m (the detection function). The
# scripts start from stored results. Not deposited is the code that builds the SDFs, fits the
# control trend, computes the cross-correlations, noise correlations and their surrogates, sorts
# spikes, detects bursts and pauses, averages VLa rates around them, or finds EMG onsets.
#
# What was seen of the data. No data file was opened. The Zenodo record's list of file names and
# sizes was seen while fetching the scripts, and 000947's title and description were read. The
# earlier version of this file was written by someone who had seen the data check of 000947 and of
# its link to the paper's unit list, and its opening comment reported parts of it. Its unit rule for
# 000947 and its choices made without a passage of the paper are removed here. Two traces remain and
# are marked where they occur: the thresholds of unit-link, and the knowledge that such a link can
# be tried.
#
# The datasets.
# - 000947, "Reach-related Single Unit Activity in the Parkinsonian Macaque": recordings from GPi,
#   VLa, VLp, motor cortex and other areas of two monkeys, Gaia and Isis, in the reaching task,
#   before and after MPTP. The paper studied "neurologically normal animals" (Introduction), so
#   only recordings from before MPTP are its data. Its NHP G and I are Gaia and Isis (the scripts
#   load Gaia_Analy.mat and Isis_Analy.mat as animals G and I).
# - dryad-0cfxpnvxm: the paper's own deposit (Data Availability), the scripts above and the stored
#   results they load. By the scripts, these are per unit and direction the area, file name,
#   channel, sort code, trial spike times, mean SDF, control slope, and onset, size and sign of each
#   detected change (Gaia_Analy.mat, Isis_Analy.mat); per session reaction times and movement
#   durations (Gaia_MvtSum.mat, Isis_MvtSum.mat); EMG (S3_EMGdata_NHP_G.mat and _I.mat); CCFs and
#   noise correlations with 400 surrogates each (Data_Fig4_S10.mat, Data_S12.mat), their sensitivity
#   (Data_S11.mat); population burst and pause averages with surrogates (Data_Fig5.mat); inputs of
#   the detection simulations (Data_S5.mat, Data_S7.mat); and the model's correlations
#   (Data_Fig6.mat). An "elsewhere" claim of the earlier file whose data are here now rests on this
#   dataset, with data the default.
#
# TWO DATASETS (this file's rule, not the paper's). Where a claim names both datasets, its
# criterion is applied twice: (R) from the spike times, waveforms and trial events of 000947, and
# (D) from the values stored in the Dryad deposit, run as the paper's scripts run them. The outcome
# is that of R, which tests the finding from the recordings; D is reported beside it, and a
# difference between them is described. If R cannot be run, D gives the outcome and the notes say so.
#
# Data the paper used, as it reports them. Two Macaca mulatta (G and I, females). A two-choice
# reaction time reach with the left hand from a home position to a left or right target; hold 1 to
# 2 s; go cue (LED); reach within 1 s; target hold 0.5 to 1.0 s; food reward. GPi and VLa recorded
# at the same time with glass-insulated tungsten electrodes or 16-contact probes, 24 kHz, sorted
# offline. 209 GPi units (105 G, 104 I) and 185 VLa units (66 G, 119 I) in Table 1, 126 +/- 82
# trials per unit. GPi-VLa pairs per analysis: 427 (whole recordings), 183 (rest) and 172
# (movement) for CCFs, 332 and 372 for noise correlations, 163, 167 and 153 for burst onsets, burst
# offsets and pauses. EMG in a subset of sessions (667 trials G, 476 I). A model of one VLa cell
# with N = 5, 20 or 100 GPi inputs.
#
# UNITS (used by every claim on units).
# - Units of GPi and VLa accepted by the paper: at least 10 valid trials, and a mean rate over the
#   whole recording of at least 30 Hz (GPi) or 1 Hz (VLa) (Methods, Spike sorting and detection,
#   paragraph 2). The scripts take the units of Gaia_Analy.mat and Isis_Analy.mat, leaving out unit
#   type VLp and records with a missing SDF. For R, the units are those of that list found in 000947
#   by file name, channel and sort code (unit-link). As a variant, every pre-MPTP unit of 000947 in
#   GPi or VLa that meets the Methods' two minima.
# - A unit is one record of the paper's list. The paper does not say whether one neuron can be in
#   more than one file.
# - Valid trials: no error, and reaction time and movement duration not more than 6 times the median
#   absolute difference from the mean (Methods, Behavior). Open: whether mean and difference are
#   taken (a) over all trials of a file or (b) per direction. (a) is used and (b) shown.
# - "Unit-direction" is one unit in reaches to one target. The scripts pool the two directions of
#   every unit for rates, integrated changes, response forms and latencies.
#
# DETECTION of peri-movement changes (Methods, Spike sorting and detection, paragraphs 3, 4 and 6;
# PeriEventChange_SDF_pctchng.m; FigS5.m calls it with alpha 0.001 and 70 ms).
# - Per unit-direction, the mean over valid trials, aligned to movement onset from -1500 to +1000 ms
#   (Fig2_3_S8_S9.m), of the SDF (1 kHz, Gaussian, SD 25 ms) and of the ISI function (the current
#   interspike interval at each ms, same kernel).
# - Control period: the 700 ms that end at the median go cue time relative to movement onset. Test
#   period: the 701 samples from that time (700 ms in the Methods). The control period's linear
#   trend is subtracted, and the control mean and SD are taken after that.
# - A change is a run of at least 70 successive ms above norminv(1 - 0.001/(700/70)) control SDs,
#   3.72 SDs, one-sided. In the SDF it is an increase, in the ISI function a decrease. Its latency
#   is the first ms of the run. At most one increase and one decrease, the first of each, are taken
#   per unit-direction. The Methods call this a t test with p < 0.001 after Bonferroni correction;
#   the function is the reading used.
# - Open: whether the median cue time is taken (a) per direction or (b) over both. (a) is used,
#   since the mean functions are built per direction, and (b) shown where an outcome is close.
#
# SIGNIFICANCE. p < 0.05 where a criterion names no other level, the level the paper uses.
#
# Where the paper disagrees with itself (each is dealt with in the claim it touches).
# - VLa units: 218 in the Results, 185 in Table 1. Responsive VLa units: 94% in the Results (174 of
#   185, or 205 of 218), 88.1% (163 of 185) in Table 1, and 179 as the denominator of the
#   directional units.
# - Median onsets: GPi decreases -27 ms, GPi increases -62 ms and VLa decreases -108 ms in the
#   Results and Fig 3 legend; -31.5, -76 and -95.5 ms in Table 1.
# - VLa rest rate: 13.5 spikes/s in total, below both animals' means (14.8 and 14.2).
# - The z and p of three tests do not fit each other (z = 3.31 with p = 2.4e-5, z = 3.19 with p =
#   4.9e-4, F[3,112] = 4.3 with p = 1e-7). They are recorded as printed; no outcome rests on them.
#
# Not written as claims: the exemplar units and pairs (Fig 2A, S4, S10D-F, S13, S14), which the text
# does not identify by file, and the comparisons with other studies in the Discussion.
E
cat > $TMPDIR/c1.yaml <<'E'
schema_version: 2
paper: doi:10.1371/journal.pbio.3000829
claims:
- id: unit-link
  kind: link
  statement: The units of the paper's list in the Dryad deposit can be found in 000947, and the spike times
    and trials there give the peri-movement activity the deposit stores for them.
  source: Data Availability; Gaia_Analy.mat and Isis_Analy.mat as FigS6_S8.m reads them
  quote: Data and code can be found at https://doi.org/10.5061/dryad.0cfxpnvxm
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  criterion: A check of the registry, not a finding of the paper, kept from the earlier file. Units are
    matched by file name, channel and sort code, the fields FigS6_S8.m reads "to identify units", for the
    records the scripts keep (not VLp, no missing SDF), which Table 1 counts as 394 (209 GPi, 185 VLa). The
    link holds (reproduced) when at least 90% of them are found and, for matched unit-directions with at
    least 10 valid trials, the SDF computed from 000947 (header, DETECTION) correlates with the stored one
    at r > 0.9 for at least 90%. It holds in part (partially reproduced) when either share is 50 to 90%, and
    fails below 50%. These thresholds are the registry's, set by an author who had seen the data check.
    Trial counts, areas and animals of the matched units are compared and reported.
- id: table1-unit-counts
  statement: 209 single units met the criteria to be included as GPi neurons (105 in NHP G, 104 in
    NHP I) and 185 as VLa neurons (66 and 119).
  source: Results, Basic approach, database, and activity at rest, paragraph 5; Table 1
  quote: a total of 209 single units met the criteria to be included as GPi neurons and 218 as VLa neurons
    ( Table 1 ).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  expected:
  - quantity: GPi units
    value: 209
    tolerance: 20.9
  - quantity: VLa units
    value: 185
    tolerance: 18.5
  criterion: Units counted by area and animal as in the header (UNITS). Reproduced when both counts are within
    tolerance. The VLa count has two readings, (a) 185, the total of Table 1, and (b) 218, the Results
    (tolerance 21.8); either counts. The count of 000947's own units that meet the Methods' minima is
    reported beside the count of the paper's units found there.
- id: recording-trials-per-unit
  statement: Units were studied over 126 +/- 82 trials (mean and SD), 63 per direction on average, with at
    least 16 trials per direction and at least 174.7 s of recording.
  source: Results, Basic approach, database, and activity at rest, paragraph 5
  quote: These units were studied over the course of 126 ± 82 trials of the behavioral task (mean ± SD; mean 63
    trials for each of two movement directions; minimum number of trials per direction ... 16; minimum
    duration of recording ... 174.7 s).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  expected:
  - quantity: Mean trials per unit
    value: 126
    tolerance: 12.6
  - quantity: Minimum trials per direction
    value: 16
    tolerance: 1.6
  - quantity: Minimum recording duration
    value: 174.7
    tolerance: 17.47
    unit: s
  criterion: Valid trials per unit and per unit-direction (header, UNITS; in the deposit, the rows of evt_spkt),
    and the duration of the recording. Reproduced when the three values are within tolerance; partially
    reproduced when the mean is and a minimum is not. The mean uses 10%, not the SD of 82, which is the
    spread of units. Open, whether duration is (a) the length of the recording or (b) the span of the
    unit's spike times; either counts. The scripts show no duration in the deposit, so it rests on 000947.
- id: table1-rest-rate
  statement: The resting firing rate of GPi neurons (mean 70.1 spikes/s) is significantly higher
    than that of VLa neurons (13.5 spikes/s), and the rates are consistent between the two animals.
  source: Results, Basic approach, database, and activity at rest, paragraph 5; Table 1
  quote: the resting firing rate of GPi neurons was significantly higher than that of VLa neurons
    ... and those rates and the differences between neural populations were highly consistent for
    the two animals
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: GPi against VLa resting rates
    test: rank sum
    p: 1.0e-81
  - about: rates and differences between the two animals
    test: rank sum
    p: 1
  expected:
  - quantity: GPi mean rest rate
    value: 70.1
    tolerance: 7.01
    unit: spikes/s
  - quantity: VLa mean rest rate
    value: 13.5
    tolerance: 1.35
    unit: spikes/s
  criterion: Rest rate per unit-direction is the mean SDF over its first 1200 samples, -1500 to -301 ms from
    movement onset, averaged over unit-directions, as Fig2_3_S8_S9.m does; the Methods do not define it.
    Reproduced when both means are within tolerance and a rank sum test over unit-directions finds GPi
    higher (p < 0.05). VLa has two readings, (a) 13.5, the printed total, and (b) 14.4, the mean of the
    animals' printed means weighted by their units (tolerance 1.44); either counts. The rank sum test
    between animals (p = 1 as printed; the paper does not say on what values) is reported per area.
- id: table1-ap-width
  statement: Action potentials of GPi neurons are shorter than those of VLa neurons (minimum to
    maximum 0.24 against 0.50 ms; rank sum p = 1e-33).
  source: Results, Basic approach, database, and activity at rest, paragraph 5; Table 1
  quote: Also, as expected, the action potentials of GPi neurons were short in duration as compared
    with those of VLa neurons
  datasets:
  - "000947"
  statistics:
  - test: rank sum
    p: 1.0e-33
  expected:
  - quantity: GPi mean action potential width
    value: 0.24
    tolerance: 0.024
    unit: ms
  - quantity: VLa mean action potential width
    value: 0.50
    tolerance: 0.05
    unit: ms
  criterion: Width is the time between minimum and maximum of a unit's action potential ("ms min-to-max",
    Table 1), one value per unit, from the data high-pass filtered at 300 Hz (Methods, Spike sorting and
    detection, paragraph 1). Reproduced when both means are within tolerance and GPi widths are smaller
    (rank sum p < 0.05); partially reproduced when only the difference holds. Open, with no script for it,
    whether the width is that of (a) the unit's mean waveform or (b) the mean over its single spikes, and
    whether the maximum is (i) the one after the minimum or (ii) the largest anywhere in the waveform. Each
    pairing is run. 000947's description gives a 200 Hz high-pass filter where the Methods give 300 Hz; if
    only the filtered trace is there, that is a deviation.
- id: hold-period-ramps
  statement: The firing rate of most units ramps during the start-position hold period (97% of
    GPi and 98% of VLa units with a significant linear trend); slopes are distributed symmetrically
    around zero (49% positive, 51% negative), without a difference between GPi and VLa (rank sum p = 0.29).
  source: Results, Basic approach, database, and activity at rest, paragraph 6
  quote: The mean firing rate of most single units showed small but significant ramps during the
    start-position hold period ... 97% and 98% of GPi and VLa cells, respectively). ... For both GPi
    and VLa unit populations, the observed slopes were distributed symmetrically around zero
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: slopes, GPi against VLa
    test: rank sum
    p: 0.29
  - about: fractions of positive and negative slopes, between areas and directions
    test: chi-squared
    p: 0.27
    p_relation: ">"
  expected:
  - quantity: GPi units with a significant hold-period slope
    value: 97
    tolerance: 9.7
    unit: percent
  - quantity: VLa units with a significant hold-period slope
    value: 98
    tolerance: 9.8
    unit: percent
  - quantity: Positive slopes among significant slopes
    value: 49
    tolerance: 4.9
    unit: percent
  criterion: A unit counts when the 95% CI of the slope of a linear regression of its rate on time excludes
    zero in at least one direction (p < 0.05 in the Results; the BINT test of Fig2_3_S8_S9.m on stored fits).
    Reproduced when the three percentages are within tolerance and slopes do not differ between GPi and VLa by
    a rank sum test (p >= 0.05); partially reproduced when the two unit fractions hold and another part does
    not. The mean slopes (-0.05 and -0.14 spikes/s2) are reported. The script that fits the slopes is not
    deposited. Open, the period fitted, (a) the 700 ms control period, whose trend the Methods subtract, or
    (b) from -1500 ms to the median cue, nearer the "approximately 1.2-s hold period" of the Results; and
    whether the rank sum test takes (i) all unit-direction slopes or (ii) only significant ones, the only
    ones Fig2_3_S8_S9.m keeps. The regression is on the mean SDF at 1 ms steps, as in that script's own trend
    fit for S8D-F Fig. Each pairing is run for R, and (i) and (ii) for D.
- id: behavior-rt-mt
  statement: Reaction times do not differ between the animals or reach directions; movement
    durations are longer for reaches to the right target, and NHP G moves more slowly than NHP I. Both
    measures show an interaction of animal and direction.
  source: Results, Task performance, paragraph 1; S2 Fig
  quote: Reaction times did not differ significantly between the two animals ... or between the two
    reach directions ... Movement durations were longer for reaches to the more-distant, right
    target than to the left ... NHP G moved more slowly overall compared with NHP I
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: reaction time, animal
    test: ANOVA
    statistic: F[1,452] = 0
    p: 0.97
  - about: reaction time, direction
    test: ANOVA
    statistic: F[1,452] = 0.2
    p: 0.68
  - about: reaction time, animal × direction interaction
    test: ANOVA
    statistic: F[1,452] = 9.6
    p: 0.002
  - about: movement duration, direction
    test: ANOVA
    statistic: F[1,453] = 416
    p: 4.0e-66
  - about: movement duration, animal
    test: ANOVA
    statistic: F[1,453] = 1,419
    p: 1.0e-141
  - about: movement duration, animal × direction interaction
    test: ANOVA
    statistic: F[1,452] = 36.3
    p: 1.0e-9
  criterion: One value per session and direction of reaction time and of movement duration over valid trials
    (Methods, Behavior), in a two-way ANOVA of animal, direction and their interaction. 452 error degrees of
    freedom fit 456 values, 228 sessions by two directions, and FigS2.m plots one stored value per session
    (RTm and MTm). Reproduced when reaction time has no main effect of animal or direction (p >= 0.05) and
    movement duration has both (p < 0.05), longer to the right and in G. Partially reproduced when only the
    movement duration part or only the reaction time part holds. The interactions (7 ms for reaction time)
    are reported. Open, whether the value is (a) the mean or (b) the median of the session's trials; both are
    run for R. The deposit fixes it for D.
- id: behavior-error-rates
  statement: Errors and outliers in task performance are rare in both animals, 4.8% of trials in G and 3.4% in I.
  source: Results, Task performance, paragraph 1
  quote: Errors and outliers in task performance occurred at low rates in both animals (4.8% ± 1.2% and 3.4% ±
    0.7% of trials in animals G and I, respectively; mean ± standard error of the mean [SEM]).
  datasets:
  - "000947"
  expected:
  - quantity: Errors and outliers, NHP G
    value: 4.8
    tolerance: 1.2
    unit: percent of trials
  - quantity: Errors and outliers, NHP I
    value: 3.4
    tolerance: 0.7
    unit: percent of trials
  criterion: Per session, the fraction of trials that are errors or outliers by the 6 times median absolute
    difference rule (Methods, Behavior), averaged over sessions per animal. The tolerances are the paper's
    SEMs. Reproduced when both means are within them; partially reproduced when one is.
- id: figs3-emg-onset
  statement: Agonist EMG activity begins well before movement onset, at similar times in both
    animals (-123 and -135 ms).
  source: Results, Task performance, paragraph 1; S3 Fig
  quote: reach-related changes in agonist muscle EMG began well before the overt onset of movement
    as detected mechanically and those onset latencies were similar for the two animals (-123 and
    -135 ms in NHP G and I, respectively; S3 Fig ).
  datasets:
  - dryad-0cfxpnvxm
  expected:
  - quantity: Agonist EMG onset, NHP G
    value: -123
    tolerance: 12.3
    unit: ms
  - quantity: Agonist EMG onset, NHP I
    value: -135
    tolerance: 13.5
    unit: ms
  criterion: Rectified, low-pass filtered EMG averaged over trials per muscle and direction, outlier trials left
    out as in FigS3.m (MATLAB isoutlier on reaction time or movement duration), and the onset of the increase
    in the two agonists, anterior deltoid and biceps (S3 Fig legend). Reproduced when both animals' onsets are
    within tolerance; partially reproduced when both precede movement onset but one is not. How the onset was
    found is open, as neither the Methods nor FigS3.m says. The readings are the paper's two onset rules for
    neurons applied to the mean EMG, (a) the first ms of a 70 ms run above the control threshold (header,
    DETECTION) and (b) the crossing of 10% of the peak change (Methods, Spike sorting and detection, paragraph
    6). Also open, whether the one time per animal is the earlier of the two muscles or their mean, and which
    direction it is from; all are shown.
- id: mvt-responsive-fraction
  statement: Nearly all units change their discharge around movement for at least one direction
    (GPi 99%, VLa 94% in the text and 88.1% in Table 1), with slightly fewer VLa units responding.
  source: Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 1;
    Table 1
  quote: Nearly all single units showed a significant peri-movement change in discharge for at least
    one direction of movement, with slightly fewer VLa units responding (99% of GPi neurons and 94%
    of VLa neurons; p = 0.02, chi-squared test).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - test: chi-squared
    p: 0.02
  expected:
  - quantity: GPi movement-responsive units
    value: 99
    tolerance: 9.9
    unit: percent
  - quantity: VLa movement-responsive units
    value: 94
    tolerance: 9.4
    unit: percent
  criterion: A unit is responsive when an increase or a decrease is detected (header, DETECTION) for at least one
    direction. Reproduced when both fractions are within tolerance and a chi-squared test finds fewer VLa than
    GPi units responsive (p < 0.05); partially reproduced when only the fractions hold. VLa is read as (a) 94%,
    the Results, or (b) 88.1% (163 of 185, tolerance 8.81), Table 1; either counts. Fig2_3_S8_S9.m finds units
    without a response by row number, and row numbers restart for each animal, so its count can take two units
    for one; the count here is per unit and animal, and the script's count is a variant for D.
- id: monophasic-more-in-vla
  statement: Monophasic changes are more common in VLa than in GPi (88.9% against 66.7% of
    responses; chi-squared p = 2.8e-12), and polyphasic responses more common in GPi.
  source: Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 2;
    Table 1
  quote: Monophasic changes in firing ... were the most common change detected in both GPi and VLa,
    amounting to 66.7% and 88.9% of all responses detected, respectively. Monophasic responses were
    more common in VLa than in GPi
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - test: chi-squared
    p: 2.8e-12
  expected:
  - quantity: GPi monophasic responses
    value: 66.7
    tolerance: 6.67
    unit: percent of responses
  - quantity: VLa monophasic responses
    value: 88.9
    tolerance: 8.89
    unit: percent of responses
  criterion: Over unit-directions with a detected change (header, DETECTION), monophasic has an increase or a
    decrease and polyphasic has both (Fig2_3_S8_S9.m). A chi-squared test of form by area. Reproduced when both
    values are within tolerance and VLa is higher with p < 0.05; partially reproduced when only the significant
    difference holds.
- id: increases-most-common
  statement: Monophasic increases are the most common form of response in both GPi and VLa (48.7%
    and 65.3% of responses), and increases make up most detected changes (61.5% and 68.8%,
    biphasic responses counted twice), more than decreases (chi-squared p = 1.2e-17).
  source: Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 3;
    Table 1; Fig 2B
  quote: Monophasic increases were the most common form of response both in GPi and in VLa (48.7%
    and 65.3% of responses detected, respectively; Table 1 ). ... increases in firing were also more
    common than decreases both in GPi and in VLa (61.5% and 68.8% of changes, respectively
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: increases against decreases
    test: chi-squared
    p: 1.2e-17
  expected:
  - quantity: GPi monophasic increases
    value: 48.7
    tolerance: 4.87
    unit: percent of responses
  - quantity: VLa monophasic increases
    value: 65.3
    tolerance: 6.53
    unit: percent of responses
  - quantity: GPi increases
    value: 61.5
    tolerance: 6.15
    unit: percent of changes
  - quantity: VLa increases
    value: 68.8
    tolerance: 6.88
    unit: percent of changes
  criterion: Over unit-directions with a detected change (header, DETECTION), in four forms, increase only,
    decrease only, and both with the increase or the decrease first (Fig2_3_S8_S9.m). Reproduced when increase
    only is the most common form in both areas, increases outnumber decreases (chi-squared test against equal
    numbers, p < 0.05), and all four values are within tolerance; partially reproduced when the order holds but
    a value is outside. The paper does not say how its test is formed; the counts of Table 1 give about its p
    when both areas are pooled (567 increases, 312 decreases), so that is used, with each area alone as well.
- id: increases-nominally-more-in-vla
  statement: Increases make up a nominally larger share of changes in VLa than in GPi.
  source: Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 3; Table 1
  quote: with increases being nominally more common in VLa than in GPi ( p = 0.03, chi-squared test).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - test: chi-squared
    p: 0.03
  criterion: A chi-squared test of increases and decreases by area over detected changes, biphasic responses
    counted twice (Table 1 footnote), which gives p = 0.03 on the counts of Table 1 (318 of 517, 249 of 362).
    Reproduced when the share is higher in VLa with p < 0.05; partially reproduced when it is higher without.
- id: fig2c-population-increase
  statement: The firing rate averaged over all units of each area, whatever their response, rises around movement
    in both GPi and VLa.
  source: Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 4; Fig 2C
  quote: Population averages combined across all responses types (all in Fig 2C ) showed increases in firing rate
    during the peri-movement period for both cell types.
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  criterion: Each unit-direction's SDF is z-scored by the mean and SD of its samples from -1500 to -301 ms and
    averaged per area with its SEM (Fig2_3_S8_S9.m, which takes the VLa mean from the first 1000 ms only). The
    paper gives no test for the figure. Read here as an increase when, in both areas, the mean minus the SEM
    (the figure's band) is above zero at some time from -300 to +399 ms, the peri-movement epoch of that
    script, and the mean over the epoch is positive. Reproduced when both areas meet it, partially reproduced
    when one does.
- id: integrated-change-positive
  statement: The mean integrated change in firing over the peri-movement epoch is positive in both
    GPi and VLa (3.89 and 1.75 spikes), significantly different from zero.
  source: Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 4;
    Table 1
  quote: This inclination toward increases was confirmed quantitatively by integrating changes in
    firing rate from baseline across the peri-movement epoch individually for each neuron. The mean
    of this integrated change was positive both for GPi and VLa
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: GPi
    test: rank sum
    statistic: z = 7.37
    p: 1.7e-13
  - about: VLa
    test: rank sum
    statistic: z = 6.59
    p: 4.7e-11
  expected:
  - quantity: GPi mean integrated change
    value: 3.89
    tolerance: 0.389
    unit: spikes
  - quantity: VLa mean integrated change
    value: 1.75
    tolerance: 0.175
    unit: spikes
  criterion: Per unit-direction, the SDF from -300 to +399 ms minus its mean from -1500 to -301 ms, summed at 1 ms
    and divided by 1000 (Fig2_3_S8_S9.m; the Methods do not define the measure). Table 1 heads it "sp x 10^3",
    and this sum in spikes/s ms divided by 1000 is in spikes. Reproduced when both means are positive with a
    signed rank test against zero at p < 0.05 and within tolerance; partially reproduced when both are
    significantly positive but a value is outside. The Results say rank sum test, but a test of one sample
    against zero is the signed rank test, and the script calls signrank.
E
cat > $TMPDIR/c2.yaml <<'E'
- id: directional-units
  statement: A majority of GPi neurons (109 of 206) and some VLa neurons (56 of 179) respond
    significantly more strongly to one movement direction.
  source: Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 5; S6C Fig
  quote: the majority of GPi neurons (109 out of 206) and some VLa neurons (56 out of 179) showed
    significantly stronger responses to one of the movement directions
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  expected:
  - quantity: GPi directional units
    value: 52.9
    tolerance: 5.29
    unit: percent of responsive units
  - quantity: VLa directional units
    value: 31.3
    tolerance: 3.13
    unit: percent of responsive units
  criterion: For responsive units, spike counts per trial in the 300 ms from the unit's earliest detected onset in
    either direction, left against right trials by a rank sum test at p < 0.005 (Methods, Spike sorting and
    detection, paragraph 8; FigS6_S8.m). The expected values are the printed counts as percentages. Reproduced
    when both are within tolerance; partially reproduced when more GPi than VLa units are directional but a
    value is outside. The denominator is the units with a detected change, as in the script.
- id: figs6a-population-no-direction-effect
  statement: Movement direction does not affect the magnitude or timing of peri-movement activity averaged over
    the GPi or VLa population.
  source: Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 5; S6A Fig
  quote: movement direction did not affect the magnitude or timing of peri-movement activity across whole GPi and
    VLa populations
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: GPi, left against right, every time point
    test: rank sum
    statistic: z < 1.76
    p: 0.07
    p_relation: ">"
  - about: VLa, left against right, every time point
    test: rank sum
    statistic: z < 1.0
    p: 0.35
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's test, a rank sum test of the units' SDFs for left against
    right reaches at each ms from -1500 to +1000 ms, per area, uncorrected (Results; FigS6_S8.m). Reproduced when
    no time point in either area has p < 0.05; not reproduced when any has. The smallest p, its time and the
    largest |z| are reported.
- id: figs6b-form-consistent-across-directions
  statement: The form of a neuron's response is typically the same for left and right reaches (71% of GPi and 78%
    of VLa neurons).
  source: Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 5; S6B Fig
  quote: The form of an individual neuron's peri-movement response (increase, decrease, or polyphasic) was
    typically consistent for reaches to the left and right targets ( S6B Fig ). This was true for both GPi neurons
    and VLa neurons (71% and 78% of neurons, respectively
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: homogeneity of the direction by form table, GPi and VLa separately
    test: chi-squared test for homogeneity
    p: 1.0e-16
    p_relation: "<"
  expected:
  - quantity: GPi neurons with the same form
    value: 71
    tolerance: 7.1
    unit: percent
  - quantity: VLa neurons with the same form
    value: 78
    tolerance: 7.8
    unit: percent
  criterion: Per area, a 4 by 4 table of the form for left and for right reaches (increase, decrease, increase
    first, decrease first), over units with a response in both directions, the percentage on the diagonal, and a
    chi-squared test of the table (S6B Fig; FigS6_S8.m). Reproduced when both percentages are within tolerance
    and both tests give p < 0.05; partially reproduced when more than half are on the diagonal in both areas with
    p < 0.05 but a value is outside. The script fills the increase-increase cell with
    all(Incr_only_inds(GP2_inds),2), which indexes the left column only and so counts every unit with an
    increase to the left, whatever its form to the right. That is a variant, as it differs from the text, and it
    is reported whether the printed percentages match only with it. Open, whether the two polyphasic forms are
    (a) separate, as in the figure and script, or (b) one, as the Results list them; either counts.
- id: figs6c-integrated-change-correlated
  statement: A neuron's integrated change for leftward reaches is correlated with that for rightward reaches in both
    GPi and VLa (r > 0.6), and few neurons change in opposite directions.
  source: Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 5; S6C Fig
  quote: For both GPi and VLa populations, the polarity and magnitude of a neuron's integrated change in firing for
    leftward movements was correlated with its change for rightward movements
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: left against right, GPi and VLa each
    test: correlation
    statistic: r > 0.6
    p: 1.0e-25
    p_relation: "<"
  criterion: Integrated change per unit and direction, summed from -300 to +399 ms on SDFs z-scored by their samples
    from -1500 to -301 ms, and the Pearson correlation of left with right over units (FigS6_S8.m, corr).
    Reproduced when r > 0.6 with p < 0.05 in both areas, partially reproduced when both are positive with p <
    0.05 but one is 0.6 or less. The shares of units in the two quadrants of opposite sign are reported ("few
    points", no number given), and so is r on the changes in spikes of integrated-change-positive.
- id: figs6d-polarity-similar
  statement: The polarities of integrated changes and their agreement between directions are distributed alike in GPi
    and VLa.
  source: Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 5; S6D Fig
  quote: the degree to which polarities agreed between movement directions were distributed very similarly for GPi
    and VLa populations ( S6D Fig ; p = 0.68, chi-squared test).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - test: chi-squared
    p: 0.68
  criterion: A claim of absence, judged on the paper's test. Units in four classes by the signs of the integrated
    changes of figs6c-integrated-change-correlated (both up, both down, up left and down right, the reverse), and
    a chi-squared test of the 4 by 2 table of class by area (FigS6_S8.m). Reproduced when p >= 0.05; not
    reproduced when p < 0.05. The shares per class are reported.
- id: fig3a-vla-leads-gpi
  statement: Peri-movement changes begin later in GPi than in VLa (median onsets -47 and -90 ms;
    rank sum p = 2.4e-5).
  source: Results, Response onset latencies in GPi and VLa are incompatible with gating and rebound,
    paragraph 1; Fig 3A
  quote: "on average, GPi changes in discharge began later than those in VLa (median onset times:
    -47 and -90 ms for GPi and VLa populations, respectively"
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - test: rank sum
    statistic: z = 3.31
    p: 2.4e-5
  expected:
  - quantity: GPi median onset, all changes
    value: -47
    tolerance: 4.7
    unit: ms
  - quantity: VLa median onset, all changes
    value: -90
    tolerance: 9
    unit: ms
  criterion: Latencies of all detected increases and decreases, pooled over units and directions per area (header,
    DETECTION; Fig2_3_S8_S9.m, "ALL RESPONSES"). Reproduced when GPi onsets are later than VLa onsets by a
    rank sum test (p < 0.05) and both medians are within tolerance; partially reproduced when only the
    significant difference holds.
- id: fig3b-gpi-decr-lag-vla-incr
  statement: GPi decreases lag behind VLa increases (median onsets -27 and -88 ms; rank sum p =
    4.9e-4), against the gating prediction.
  source: Results, Response onset latencies in GPi and VLa are incompatible with gating and rebound,
    paragraph 1; Fig 3B
  quote: "the distribution of GPi decreases lagged in time behind that of VLa increases (median
    onset times: -27 and -88 ms for GPi and VLa populations, respectively"
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - test: rank sum
    statistic: z = 3.19
    p: 4.9e-4
  expected:
  - quantity: GPi decrease median onset
    value: -27
    tolerance: 2.7
    unit: ms
  - quantity: VLa increase median onset
    value: -88
    tolerance: 8.8
    unit: ms
  criterion: As fig3a-vla-leads-gpi, for the latencies of GPi decreases against those of VLa increases. The GPi median
    has two readings, (a) -27 ms, the Results, and (b) -31.5 ms, Table 1 (tolerance 3.15); either counts.
- id: fig3c-vla-decr-lead-gpi-incr
  statement: VLa decreases precede GPi increases (median onsets -108 and -62 ms; rank sum p =
    0.01).
  source: Results, Response onset latencies in GPi and VLa are incompatible with gating and rebound,
    paragraph 1; Fig 3C
  quote: "VLa decreases did not follow but ... preceded GPi increases (median onset times: -62
    and -108 ms for GPi and VLa populations, respectively; z = 2.58, p = 0.01, rank sum test; Fig
    3C )."
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - test: rank sum
    statistic: z = 2.58
    p: 0.01
  expected:
  - quantity: VLa decrease median onset
    value: -108
    tolerance: 10.8
    unit: ms
  - quantity: GPi increase median onset
    value: -62
    tolerance: 6.2
    unit: ms
  criterion: As fig3a-vla-leads-gpi, for the latencies of VLa decreases against those of GPi increases. The medians have
    two readings, (a) -108 and -62 ms, the Results, and (b) -95.5 and -76 ms, Table 1 (tolerances 9.55 and 7.6);
    either pair counts.
- id: gating-conflict-fraction
  statement: Comparing every GPi response with every VLa response, 96% of comparisons conflict with
    gating (178,846 of 187,154); only 4% have a GPi onset 0 to 50 ms before the VLa onset with the
    opposite sign.
  source: Results, Response onset latencies in GPi and VLa are incompatible with gating and rebound,
    paragraph 2
  quote: A large preponderance of these comparisons (96%, n = 178,846 of 187,154 comparisons)
    directly conflicted with the gating hypothesis because of the relative timing or signs of the
    responses
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  expected:
  - quantity: Comparisons that conflict with gating
    value: 95.6
    tolerance: 9.56
    unit: percent
  - quantity: Comparisons that fit gating
    value: 4.4
    tolerance: 0.44
    unit: percent
  criterion: Every detected GPi change against every detected VLa change, both directions pooled, whether or not
    recorded together (187,154 is the 517 GPi by the 362 VLa changes of Table 1). A comparison fits gating when the
    signs are opposite and the GPi onset minus the VLa onset is above -50 and below 0 ms (FigS6_S8.m). Both expected
    values come from the printed counts. Reproduced when both are within tolerance; partially reproduced when only
    the first is, which any fitting fraction up to 13.9% allows.
- id: latency-no-direction-difference
  statement: Onset latencies do not differ between the two movement directions in GPi or VLa.
  source: Results, Response onset latencies in GPi and VLa are incompatible with gating and rebound, paragraph 3
  quote: The latency distributions described here did not differ significantly between the two directions of movement
    for neurons in either GPi or VLa (z < 1.19, p > 0.08, rank sum test).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - test: rank sum
    statistic: z < 1.19
    p: 0.08
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's test, rank sum tests of left against right latencies, run
    separately for increases and decreases in each area, four tests (Fig2_3_S8_S9.m, "Latencies by direction").
    Reproduced when all four give p >= 0.05; not reproduced when any gives p < 0.05. Median differences are reported.
- id: figs8ac-preferred-direction-latencies
  statement: Restricted to the preferred direction of directional units, VLa changes still precede GPi changes (by a
    median of 28 ms) and VLa decreases precede GPi increases (29.5 ms), while the lead of VLa increases over GPi
    decreases (28.5 ms) is not significant.
  source: S8A-C Fig legend; Results, Response onset latencies in GPi and VLa are incompatible with gating and
    rebound, paragraph 3
  quote: VLa responses precede GPi by a median of 28 ms (** p < 0.001 rank sum test). (B) Response onset latencies of
    VLa increases (purple) lead GPi decreases (blue) by a median of 28.5 ms (ns p > 0.05 rank sum test). (C)
    Response onset latencies of VLa decreases (purple) lead GPi increases (blue) by a median of 29.5 ms (* p < 0.05
    rank sum test).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  depends_on:
  - directional-units
  statistics:
  - about: all changes, GPi against VLa
    test: rank sum
    p: 0.001
    p_relation: "<"
  - about: GPi decreases against VLa increases
    test: rank sum
    p: 0.05
    p_relation: ">"
  - about: GPi increases against VLa decreases
    test: rank sum
    p: 0.05
    p_relation: "<"
  expected:
  - quantity: Median lead of VLa, all changes
    value: 28
    tolerance: 2.8
    unit: ms
  - quantity: Median lead of VLa increases over GPi decreases
    value: 28.5
    tolerance: 2.85
    unit: ms
  - quantity: Median lead of VLa decreases over GPi increases
    value: 29.5
    tolerance: 2.95
    unit: ms
  criterion: Directional units only. The preferred direction is the one whose rate in the 300 ms window differs more from
    baseline (Methods, Spike sorting and detection, paragraph 8). One latency per unit in that direction; for a
    biphasic response, the onset of the change with the sign of the rate difference in the window (FigS6_S8.m, whose
    baseline is the rate from the start of the raster to the window). Leads are differences of medians. Reproduced
    when the three leads are within tolerance and the first and third tests, not the second, give p < 0.05; partially
    reproduced when VLa leads in all three medians and the first test gives p < 0.05.
- id: figs8df-ten-percent-latencies
  statement: With onsets defined at 10% of the peak change, latencies are slightly earlier overall (median shift -14 ms),
    and VLa changes again precede GPi changes (41 ms) and VLa increases GPi decreases (65 ms), while the lead of VLa
    decreases over GPi increases (13.5 ms) is not significant.
  source: S8D-F Fig legend; Results, Response onset latencies in GPi and VLa are incompatible with gating and
    rebound, paragraph 4
  quote: VLa responses precede GPi by a median of 41 ms (** p < 0.001 rank sum test). (E) Response onset latencies of VLa
    increases (purple) lead GPi decreases (blue) by a median of 65 ms (** p < 0.001 rank sum test). (F) Response onset
    latencies of VLa decreases (purple) lead GPi increases (blue) by a median of 13.5 ms (ns p > 0.05 rank sum test).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: all changes, GPi against VLa
    test: rank sum
    p: 0.001
    p_relation: "<"
  - about: GPi decreases against VLa increases
    test: rank sum
    p: 0.001
    p_relation: "<"
  - about: GPi increases against VLa decreases
    test: rank sum
    p: 0.05
    p_relation: ">"
  expected:
  - quantity: Median lead of VLa, all changes
    value: 41
    tolerance: 4.1
    unit: ms
  - quantity: Median lead of VLa increases over GPi decreases
    value: 65
    tolerance: 6.5
    unit: ms
  - quantity: Median lead of VLa decreases over GPi increases
    value: 13.5
    tolerance: 1.35
    unit: ms
  - quantity: Median latency shift against the standard method
    value: -14
    tolerance: 1.4
    unit: ms
  criterion: For each detected change, the SDF minus a line fitted to its first 1000 ms (for decreases too, sign
    inverted), the first local maximum after the standard onset (find_local_nmax, 141 samples), and the last time
    before it at which the trace is below 10% of that peak, kept only when later than -310 ms (Fig2_3_S8_S9.m,
    "FIGURE S8D-F"; Methods, Spike sorting and detection, paragraph 6, which takes 10% of the maximum change from
    the control rate). Reproduced when the four values are within tolerance and the first two tests, not the
    third, give p < 0.05; partially reproduced when VLa leads in all three medians and the first two tests give p <
    0.05. Open, whether the shift is (a) the median of the paired differences or (b) the difference of the medians;
    either counts.
- id: figs9-latency-magnitude
  statement: In VLa, early responses are larger than late ones, for increases and decreases; in GPi, response magnitude
    does not fall with latency.
  source: Results, Response onset latencies in GPi and VLa are incompatible with gating and rebound, paragraph 5;
    S9 Fig
  quote: In VLa, early latency responses were larger in magnitude than late onset responses as evidenced by the
    presence of significant negative correlations between latency and magnitude for both increase- and decrease-type VLa
    responses ... In GPi, however, no such relationship was found for increase-type responses
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: VLa, latency against magnitude, increases and decreases
    test: Spearman
    p: 0.05
    p_relation: "<"
  - about: VLa increases, magnitude across latency quartiles
    test: 1-way ANOVA
    statistic: F[3,248] = 4.3
    p: 0.005
  - about: VLa decreases, magnitude across latency quartiles
    test: 1-way ANOVA
    statistic: F[3,112] = 4.3
    p: 1.0e-7
  - about: GPi increases, latency against magnitude
    test: Spearman
    p: 0.95
  - about: GPi increases, magnitude across latency quartiles
    test: 1-way ANOVA
    statistic: F[3,308] = 1.5
    p: 0.2
  - about: GPi decreases, latency against magnitude
    test: Spearman
    p: 0.65
  - about: GPi decreases, magnitude across latency quartiles
    test: 1-way ANOVA
    statistic: F[3,198] = 3.0
    p: 0.03
  criterion: Magnitude is the absolute mean change from the control level from onset to offset of the change, in
    spikes/s for increases and in ISI for decreases (PeriEventChange_SDF_pctchng.m, mean_change; Fig2_3_S8_S9.m).
    Spearman correlation with latency for each area and sign, and a one-way ANOVA across latency quartiles.
    Reproduced when both VLa correlations are negative with p < 0.05 and neither GPi correlation has p < 0.05;
    partially reproduced when the VLa part holds for one sign, or the VLa part holds and a GPi correlation is
    significantly negative. The ANOVAs are reported, as they give no direction. The Results define magnitude as "mean
    change from baseline firing rate"; decreases measured in the SDF are a variant.
- id: figs5-detection-bias
  statement: On simulated responses, the detection algorithm finds increases and decreases equally well in GPi, and in VLa
    finds decreases better than increases when the change is below 100% of baseline, so it has no bias towards increases.
  source: S5 Fig legend; Results, Movement-related increases in firing are common in both GPi and VLa, paragraph 3
  quote: For GPi, the fraction of simulated responses detected was very similar for increases and decreases (red and blue
    curves, respectively) independent of the response size. For VLa, the algorithm was more effective at detecting
    decreases than increases when the simulated change in rate was relatively small (<100% of baseline). That bias
    disappeared for larger response sizes (>100% of baseline).
  datasets:
  - dryad-0cfxpnvxm
  criterion: The simulation of FigS5.m on the units' control means and SDs (Data_S5.mat), with normal values every 25 ms,
    spline interpolation, a step to (1 + x) times baseline for x from 0 in steps of 0.05, 100 runs per unit and size,
    and the detection function (alpha 0.001, 70 ms, control samples 500 to 1199, test from 1500). The script and the
    Methods differ in length (response part 1000 against 500 ms), and the script is run, as it made the figure.
    The curves are the mean fraction detected over units. The paper gives no test. Reproduced when, averaged over sizes
    above 0 and below 100%, decreases exceed increases in VLa; that difference is smaller for sizes above 100%; and
    the GPi curves differ by less than the SD bands of the figure at every size. Partially reproduced when the VLa
    parts hold and the GPi part does not, or the reverse.
- id: figs7-no-latency-bias
  statement: Onsets estimated on simulated responses that match the real ones do not differ significantly between GPi and VLa.
  source: Results, Response onset latencies in GPi and VLa are incompatible with gating and rebound, paragraph 3; S7 Fig
  quote: the latency estimation algorithms used here showed only slight nonsignificant biases when applied to simulated
    neuronal responses that matched the metrics of real GPi and VLa neuronal responses (z < 0.19, p > 0.2, rank sum test
  datasets:
  - dryad-0cfxpnvxm
  statistics:
  - test: rank sum
    statistic: z < 0.19
    p: 0.2
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's test, a rank sum test of the simulated onsets. Per detected change the
    onset is the first ms at which a ramp of its maximum slope exceeds 3.7 baseline SDs (FigS7.m on Data_S7.mat).
    Compared are GPi decreases with VLa increases and GPi increases with VLa decreases, the panels of FigS7.m.
    Reproduced when both give p >= 0.05; not reproduced when either gives p < 0.05. The script starts its loop at the
    8th change and stops before the last, leaving zeros in the plotted vectors. All changes with an onset are used,
    and the script's vectors are a variant. The script holds no test. Median differences are reported.
E
cat > $TMPDIR/c3.yaml <<'E'
- id: fig4-ccf-rare
  statement: The peaks of spike-to-spike cross-correlations between simultaneously recorded GPi and VLa units are not larger
    than those of jittered controls, over whole recordings, at rest or during movement.
  source: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 1; Fig 4A-C
  quote: the overall distribution of the peak absolute correlation values was not greater than the distribution of control
    peak absolute correlations taken from CCFs generated after jittering spike times within 20-ms time windows
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: whole recordings
    test: one-sided permutation test
    p: 0.975
    n: 427 pairs
  - about: rest
    test: one-sided permutation test
    p: 0.675
    n: 183 pairs
  - about: movement
    test: one-sided permutation test
    p: 0.998
    n: 172 pairs
  criterion: A claim of absence, judged on the paper's test. Pairs of GPi and VLa units recorded together, for whole
    recordings, rest (1.5 to 1 s before movement onset) and movement (-0.2 to 0.3 s), leaving out units below 30 Hz
    (GPi) or 1 Hz (VLa) or with fewer than 100 spikes in the period, and pairs whose minimum reliably detectable
    correlation c0 is above 0.3 (ccf-sensitivity). CCFs of VLa spikes around GPi spikes, normalized by the VLa rate,
    1 ms steps, minus the mean of 400 surrogates with spikes jittered within 20 ms intervals, smoothed over 2 ms; the
    peak is the largest absolute value at lags 0 to 10 ms after the GPi spike (Methods, Spike and rate correlations,
    paragraphs 1 to 3). The test is the one-sided KS statistic of the peaks against 399 control sets, compared with
    those of each control set against the others; p is the fraction of control statistics above it (Methods,
    Statistical testing, paragraph 2; Fig4_S10to13.m). Reproduced when p >= 0.05 in all three periods; not reproduced
    when p < 0.05 in any. In the deposit the lag axis is reversed, so 0 to 10 ms is samples 11 to 21 of 41, as the
    script takes. Open for R, whether the jitter moves (a) the spikes of both units or (b) those of one, and whether
    it (i) redraws each spike in fixed 20 ms windows or (ii) moves it by up to 10 ms either way; (a) with (i) is
    judged, as the text says "spike times within intervals of 20 ms", and the others are shown.
- id: table2-ccf-fraction
  statement: Few GPi-VLa pairs have a significant cross-correlation, 3.5% over whole recordings (15 of 427), 2.2% at rest (4
    of 183) and 5.2% during movement (9 of 172), no more than the 5% expected by chance.
  source: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 1; Table 2
  quote: only 3.5% of the CCFs showed any statistically significant modulation ... For none of the time periods considered did
    the rate of occurrence of significant correlations exceed by a significant degree the 5% rate of false positives
    detected in the control distributions.
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  expected:
  - quantity: Significant pairs, whole recordings
    value: 3.5
    tolerance: 0.9
    unit: percent
  - quantity: Significant pairs, rest
    value: 2.2
    tolerance: 1.1
    unit: percent
  - quantity: Significant pairs, movement
    value: 5.2
    tolerance: 1.7
    unit: percent
  criterion: Pairs, CCFs and surrogates as fig4-ccf-rare. A pair is significant when its peak exceeds the 95th percentile of the
    peaks of its own 400 surrogates (Table 2 footnote; Fig4_S10to13.m). The tolerances are one binomial standard error of
    the printed counts, since 10% of 4 pairs is less than one pair and the surrogates are random draws. Reproduced when
    no fraction is significantly above 5% and the three are within tolerance; partially reproduced when only the first
    part holds. The paper names no test for "by a significant degree"; the readings are (a) a one-sided binomial test
    against 5% and (b) the 95th percentile of the fraction found when each surrogate set takes the place of the data.
- id: ccf-direction-specific
  statement: Computing cross-correlations separately for the two movement directions does not raise the fraction of
    significant pairs (4.1%, 14 of 342), and neither direction has more (6 and 8 of 171).
  source: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 1
  quote: the fraction of significant correlations did not increase when correlations were computed separately for the two
    movement directions (4.1% of pairs; 14 out of 342), and there was no evidence that the occurrence of significant
    correlations was greater for one direction of movement over the other
  datasets:
  - "000947"
  statistics:
  - about: significant pairs, one direction against the other
    test: chi-squared
    p: 0.59
    n: 171 pairs per direction
  criterion: The movement CCFs of fig4-ccf-rare, with trials of each direction alone and significance as in
    table2-ccf-fraction. A claim of absence. Reproduced when a chi-squared test of significant pairs by direction gives p >=
    0.05 and the pooled fraction is not above that of movement CCFs over both directions by a chi-squared test (p >=
    0.05); not reproduced when either gives p < 0.05. The paper names no test for the second part, which here takes the
    test it uses for the first. The scripts load no direction-specific CCFs, so the claim rests on 000947.
- id: fig4df-population-ccf
  statement: The GPi-VLa cross-correlation averaged over pairs stays inside the confidence interval of the jittered controls
    over whole recordings, at rest and during movement.
  source: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 1; Fig 4D-F
  quote: population averages of the CCFs did not extend beyond the CIs from the control data ( Fig 4D-4F , p > 0.05 relative to
    shuffled control).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: population average CCFs against control, each period
    test: comparison with surrogate confidence interval
    p: 0.05
    p_relation: ">"
    corrected: confidence interval shifted so that 5% of shuffled controls cross it at any lag
  criterion: A claim of absence, judged on the paper's test. The mean CCF over pairs (fig4-ccf-rare, before smoothing) at lags
    -20 to 20 ms, against the 2.5th and 97.5th percentiles of the 400 surrogate means at each lag, each bound shifted by
    the 2.5th or 97.5th percentile over surrogates of their largest excess (Methods, Statistical testing, paragraph 1;
    Fig4_S10to13.m). Reproduced when the mean stays inside at every lag in all three periods; not reproduced when it
    leaves in any. The mean and the bounds must share one direction of lag; the script reverses them separately to plot.
- id: ccf-sign-balance
  statement: Among the significant GPi-VLa cross-correlations over whole recordings, positive and negative peaks are about
    equally common (8 and 7), against the inhibition that gating predicts.
  source: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 2; S10A-C Fig
  quote: roughly equal numbers of the CCF peaks detected as significant were positive and negative (8 versus 7, respectively; p
    = 0.79, chi-squared test
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  depends_on:
  - table2-ccf-fraction
  statistics:
  - test: chi-squared
    p: 0.79
    n: 15 pairs
  criterion: A claim of absence, judged on the paper's test, a chi-squared test of the numbers of positive and negative
    significant peaks against equal numbers, which gives the printed p on 8 and 7. Whole recordings, sign of the largest
    absolute deviation at 0 to 10 ms (Fig4_S10to13.m). Reproduced when p >= 0.05; not reproduced when p < 0.05. The counts
    at rest and during movement are reported.
- id: ccf-peak-tracks-noise
  statement: The size of a pair's cross-correlation peak grows with the width of its control confidence interval (r = 0.82, 0.62
    and 0.61), so peaks reflect estimation noise.
  source: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 2; S10G-I Fig
  quote: "The magnitude of individual CCF peaks correlated closely with the width of the CCF's 95% CI (whole recordings: r = 0.82, p
    < 10 -10 ; during rest: r = 0.62, p < 10 -10 ; during movement: r = 0.61, p < 10 -10 )"
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: whole recordings
    test: correlation
    statistic: r = 0.82
    p: 1.0e-10
    p_relation: "<"
  - about: rest
    test: correlation
    statistic: r = 0.62
    p: 1.0e-10
    p_relation: "<"
  - about: movement
    test: correlation
    statistic: r = 0.61
    p: 1.0e-10
    p_relation: "<"
  expected:
  - quantity: Correlation, whole recordings
    value: 0.82
    tolerance: 0.082
  - quantity: Correlation, rest
    value: 0.62
    tolerance: 0.062
  - quantity: Correlation, movement
    value: 0.61
    tolerance: 0.061
  criterion: Pearson correlation over pairs of the absolute peak with the 95th percentile of the pair's surrogate peaks, the
    script's measure of the interval (Fig4_S10to13.m, S10). Reproduced when the three values are within tolerance;
    partially reproduced when all are positive with p < 0.05 but a value is outside.
- id: ccf-sensitivity
  statement: Simulated correlations smaller than 20.1%, 10.5% and 6.1% of baseline rate can be detected in 90%, 50% and the most
    sensitive 10% of pairs over whole recordings, and measured peaks follow this minimum detectable correlation (r = 0.98,
    0.97 and 0.98).
  source: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 3; S11 Fig
  quote: it was possible to detect correlations smaller than 20.1% of baseline rate in 90% of pairs ( n = 388) and correlations
    smaller than 10.5% in 50% of pairs ( n = 216) ( S11A Fig ). In the most sensitive 10% of pairs, it was possible to detect
    simulated correlations smaller than 6.1% of baseline.
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: peak against minimum detectable correlation, whole recordings
    test: correlation
    statistic: r = 0.98
    p: 1.0e-10
    p_relation: "<"
  - about: peak against minimum detectable correlation, rest
    test: correlation
    statistic: r = 0.97
    p: 1.0e-9
    p_relation: "<"
  - about: peak against minimum detectable correlation, movement
    test: correlation
    statistic: r = 0.98
    p: 1.0e-10
    p_relation: "<"
  expected:
  - quantity: Detectable correlation in 90% of pairs, whole recordings
    value: 20.1
    tolerance: 2.01
    unit: percent of baseline
  - quantity: Detectable correlation in 50% of pairs, whole recordings
    value: 10.5
    tolerance: 1.05
    unit: percent of baseline
  - quantity: Detectable correlation in 10% of pairs, whole recordings
    value: 6.1
    tolerance: 0.61
    unit: percent of baseline
  criterion: c0 per pair is the lowest correlation p for which 95% of the correlations of 400 simulated Poisson pairs, matched in
    rates and duration, exceed 95% of the control distribution (Methods, Spike and rate correlations, paragraph 3).
    Reproduced when the 90th, 50th and 10th percentiles of c0 are within tolerance; partially reproduced when one or two
    are. The correlations with the peaks are reported, over (a) all pairs and (b) the significant pairs alone, which is
    what Fig4_S10to13.m computes. Open, whether the percentiles are over (a) the pairs kept at c0 of 0.3 or less, whose
    number (427) fits the printed 388 and 216, or (b) all pairs before that exclusion; either counts. The time course
    of the imposed correlation and the grid of p are not given, so R rests on an assumption, while D reads the stored c0.
- id: fig4-noise-corr-rare
  statement: The distribution of trial-to-trial noise correlations between GPi and VLa does not differ from that of shuffled
    controls, at rest or during movement.
  source: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 5; Fig 4G-H
  quote: We found that the overall distribution of noise correlations was not significantly
    different from the control distribution ( Fig 4G and 4H ; p = 0.07 during rest, p = 0.388 during
    movement; permutation test).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - about: rest
    test: permutation test
    p: 0.07
    n: 332 pairs
  - about: movement
    test: permutation test
    p: 0.388
    n: 372 pairs
  criterion: A claim of absence, judged on the paper's test. Per pair and target, the correlation over trials of the z-scored
    spike counts of the two units in the 500 ms rest window (1.5 to 1 s before movement onset) and movement window (-0.2
    to 0.3 s), leaving out a unit's window with fewer than 10 spikes over all trials and trials with a score above 3;
    controls shuffle trials, 400 times (Methods, Spike and rate correlations, paragraph 4; Statistical testing). The test
    is the one-sided KS permutation test of fig4-ccf-rare, for a shift to the right, on the signed correlations, which
    Fig 4G-H plot. Reproduced when p >= 0.05 in both periods; not reproduced when p < 0.05 in either. The scripts do not
    hold this test, so the choice of signed values is this reading's; absolute values, and a shift to the left (the
    direction gating predicts), are shown as variants. Open, whether "score >3" is (a) z > 3 or (b) |z| > 3; (a), as
    written, is judged and (b) shown.
- id: table2-noise-corr-fraction
  statement: Few GPi-VLa pairs have a significant noise correlation, 5.4% at rest (18 of 332) and 7.2% during movement (27 of 372).
  source: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 5; Table 2
  quote: noise correlations did reach significance during rest for 5.4% of cell pairs (18 of 332 pairs; p < 0.05 relative to
    shuffled controls; Table 2 ) and during movement for 7.2% of cell pairs (27 of 372 pairs).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  expected:
  - quantity: Significant noise correlations, rest
    value: 5.4
    tolerance: 1.2
    unit: percent
  - quantity: Significant noise correlations, movement
    value: 7.2
    tolerance: 1.3
    unit: percent
  criterion: Noise correlations as fig4-noise-corr-rare. One is significant outside the 2.5th and 97.5th percentiles of the
    surrogates of all pairs pooled, per period (Fig4_S10to13.m; Table 2 footnote). The tolerances are one binomial standard
    error of the printed counts, as in table2-ccf-fraction. Reproduced when both fractions are within tolerance. The unit
    counted has two readings, (a) a pair and target, since the Methods compute correlations "separately for each pair and
    each of the two targets", and (b) a pair, as the text words it, significant for either target; either counts.
- id: noise-corr-sign-balance
  statement: Significant noise correlations are positive and negative about equally often (44% and 56% at rest, 41% and 59% during
    movement).
  source: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 5; Table 2
  quote: There was no evidence that the significant effects showed a bias in prevalence toward positive or negative correlations ( p
    = 0.64 during rest, p = 0.34 during movement; chi-squared test).
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  depends_on:
  - table2-noise-corr-fraction
  statistics:
  - about: rest
    test: chi-squared
    p: 0.64
    n: 18 pairs
  - about: movement
    test: chi-squared
    p: 0.34
    n: 27 pairs
  criterion: A claim of absence, judged on the paper's test, a chi-squared test of positive against negative significant
    correlations against equal numbers, which gives the printed p on 8 and 10 and on 11 and 16. Reproduced when p >= 0.05 in
    both periods; not reproduced when p < 0.05 in either. The scripts also give a permutation version, a variant.
- id: figs12-gpi-gpi-synchrony-low
  statement: Spike-to-spike correlations between GPi units are rare (13 of 148 pairs significant), and the average
    cross-correlation, just above its control interval, is no longer so once three outlier pairs are removed.
  source: Results, Simulations suggest GPi-VLa communication scales with GPi synchrony and convergence, paragraph 1; S12A
    and S12D Fig
  quote: finding only 13 significant spike-to-spike correlations among 148 pairs of GPi neurons examined ( S12A Fig ). ...
    Although the mean of all CCFs just exceeded the threshold for significance ( S12D Fig , black line), that significance
    was lost after removal of those three outliers
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  expected:
  - quantity: Significant GPi-GPi pairs, whole recordings
    value: 8.8
    tolerance: 2.3
    unit: percent
  criterion: As fig4-ccf-rare, table2-ccf-fraction and fig4df-population-ccf, for pairs of GPi units on different electrodes (S12
    Fig legend), whole recordings, with peaks at lags -5 to 5 ms (Methods, Spike and rate correlations, paragraph 2;
    Fig4_S10to13.m). The expected value is 13 of 148, its tolerance one binomial standard error, as in table2-ccf-fraction.
    Outliers are pairs whose peak lies 10 or more scaled median absolute deviations from the median (Results;
    IsoutlierBCS.m scales by 1.4826; the unscaled deviation is a variant). Reproduced when the fraction is within
    tolerance, the mean CCF leaves the shifted interval with all pairs, and it does not without the outliers. Partially
    reproduced when the fraction holds and the mean behaves otherwise.
- id: fig5-vla-decrease-after-gpi-bursts
  statement: At rest, GPi burst onsets, burst offsets and pause onsets are each followed by a small,
    slow decrease of the population VLa firing rate, starting 119, 95 and 50 ms after the event.
  source: Results, VLa activity decreases with bursts and pauses in GPi activity, paragraphs 1 and
    2; Fig 5A-C
  quote: Small but significant transient decreases in VLa population spike rate were evident
    following both the onsets and offsets of bursts. That decrease began at a longer lag following the onset of bursts (119 ms)
    than after their offsets (95 ms) ... a deceleration in VLa activity was also
    associated with pauses in GPi activity ( Fig 5C ). The VLa decrease reached significance 50 ms after GPi pause onset.
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  expected:
  - quantity: Start of VLa decrease after GPi burst onset
    value: 119
    tolerance: 11.9
    unit: ms
  - quantity: Start of VLa decrease after GPi burst offset
    value: 95
    tolerance: 9.5
    unit: ms
  - quantity: Start of VLa decrease after GPi pause onset
    value: 50
    tolerance: 5
    unit: ms
  criterion: Bursts by Poisson surprise of 5 or more, at least 3 spikes and an intraburst rate at least twice baseline; pauses as
    ISIs of at least 100 ms with surprise of 5 or more; events from 0.4 s before movement onset to 0.8 s after return to the
    home key left out (Methods, Analysis of bursts and pauses, paragraph 1). VLa trains smoothed (Gaussian, SD 10 ms),
    averaged from -0.8 to 0.8 s per pair and event type; pairs left out when the 2.5th to 97.5th percentile range of the
    average from -800 to -50 ms exceeds 60% of its mean; then averaged over pairs (paragraphs 2 and 3), as percent of
    baseline (Fig5_S14.m, axis). The band is the 2.5th and 97.5th percentiles of 400 surrogate averages at each ms, shifted so
    that 5% of surrogates leave it after the event; the start is the first ms from the event on below it (Methods,
    Statistical testing; Fig5_S14.m). Reproduced when the average falls below the band within 800 ms after all three events
    and the starts are within tolerance; partially reproduced when it does so after one, two or all three without that.
    The deposit stores averages and surrogates, so D follows the script whole. Open for R, how the surrogates were made
    (the Methods say only "as described above", where jitter and trial shuffles are described). The readings are (a)
    events placed at random times in the same recording's rest periods, (b) VLa spikes jittered within 20 ms, as for the
    CCFs. Also open, the logarithm in S = -log(P), read as (i) natural or (ii) base 10; the baseline rate of a unit
    (its mean rate over the periods searched is used); and the search for bursts, which follows reference 54. If the
    readings differ, the author chooses as the protocol says.
- id: fig5-pairs-mostly-decreases
  statement: Few GPi-VLa pairs show a significant change of VLa rate after GPi burst onsets (11.6% of 163), burst offsets (7.8% of
    167) or pause onsets (8.5% of 153), and more than two-thirds of those changes are decreases.
  source: Results, VLa activity decreases with bursts and pauses in GPi activity, paragraph 3; Table 2
  quote: Only small fractions of GPi-VLa pairs showed any significant change in VLa activity following GPi burst onsets, burst
    offsets, or pause onsets ... decreases in VLa firing rate were far more common than increases, composing more than
    two-thirds of the significant effects for all events
  datasets:
  - "000947"
  statistics:
  - about: decreases against increases, burst onsets
    test: chi-squared
    p: 0.04
    n: 19 pairs
  - about: decreases against increases, burst offsets
    test: chi-squared
    p: 0.05
    n: 13 pairs
  - about: decreases against increases, pause onsets
    test: chi-squared
    p: 0.16
    n: 13 pairs
  expected:
  - quantity: Pairs with a significant change, burst onsets
    value: 11.6
    tolerance: 2.5
    unit: percent
  - quantity: Pairs with a significant change, burst offsets
    value: 7.8
    tolerance: 2.1
    unit: percent
  - quantity: Pairs with a significant change, pause onsets
    value: 8.5
    tolerance: 2.3
    unit: percent
  criterion: Events, pairs and averages as fig5-vla-decrease-after-gpi-bursts. A pair is decreasing or increasing when its average
    crosses the 2.5th or 97.5th percentile of its baseline (Methods, Analysis of bursts and pauses, paragraph 3).
    Reproduced when the three fractions are within tolerance (one binomial standard error of the printed counts, as in
    table2-ccf-fraction) and decreases are more than two-thirds for all three events; partially reproduced when decreases
    outnumber increases for all three but another part fails. The chi-squared tests against equal numbers, which give the
    printed p on the counts of Table 2, are reported. Open, whether "the average TA within 0-100 ms" is (a) the mean over the
    100 ms, as Table 2 words it ("average VLa firing rates 0-100 ms after"), or (b) the averaged trace at any ms in it;
    either counts. Fig5_S14.m loads no values per pair, so the claim rests on 000947.
- id: fig5d-pauses-follow-bursts
  statement: GPi pauses are less likely to start before the end of a burst and more likely to start right after it, for more than
    500 ms.
  source: Results, VLa activity decreases with bursts and pauses in GPi activity, paragraph 2; Fig 5D
  quote: The probability of a pause swung sharply to positive values at the time of burst offset and remained positive for >500 ms
    thereafter.
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  criterion: Per GPi unit, the cross-correlation of pause onset times with burst offset times, each smoothed with a Gaussian of SD 10
    ms, at lags -500 to 500 ms, averaged over units with its SEM (Methods, Analysis of bursts and pauses, paragraph 3; Fig 5D
    legend, "GPi pause onset times relative to the times of GPi burst offset"; Fig5_S14.m). Events as
    fig5-vla-decrease-after-gpi-bursts. The paper gives no test. Read here as reproduced when the mean is negative over a
    period of more than 200 ms before burst offset (Results), positive just after it, and positive on average in each 100 ms
    from 0 to 500 ms; partially reproduced when it is negative on average before and positive after but not so throughout.
    The normalization of the correlation is not given; it must have the mean level removed, as the plot is centred on zero.
- id: gpi-burst-pause-durations
  statement: GPi bursts last 24 ms and pauses 195 ms on average.
  source: Results, VLa activity decreases with bursts and pauses in GPi activity, paragraphs 1 and 2
  quote: the observed mean duration of GPi bursts (24 ms). ... Given that GPi pauses had a mean duration of 195 ms
  datasets:
  - "000947"
  expected:
  - quantity: Mean GPi burst duration
    value: 24
    tolerance: 2.4
    unit: ms
  - quantity: Mean GPi pause duration
    value: 195
    tolerance: 19.5
    unit: ms
  criterion: Bursts and pauses of GPi units at rest as fig5-vla-decrease-after-gpi-bursts, with its two readings of the surprise. A
    burst lasts from its first to its last spike, and a pause is an ISI. Reproduced when both means are within tolerance;
    partially reproduced when one is. Open, whether the mean is over (a) all events or (b) units' means; either counts.
- id: fig1-vla-localization
  statement: Thalamic neurons inhibited by GPi stimulation lie dorsal and anterior to neurons
    excited by SCP stimulation, with a narrow border between VLa and VLp.
  source: Results, Basic approach, database, and activity at rest, paragraph 2; Fig 1A-B; S1 Fig
  quote: thalamic neurons inhibited by GPi stimulation ... were always encountered at locations that
    were dorsal and anterior to neurons excited by SCP stimulation ... In most cases a narrow border
    (<0.5 mm) separated the deepest GPi-inhibited neuron and the dorsal-most SCP-excited cell
  datasets:
  - "000947"
  criterion: Needs, per neuron of the mapping sessions made "prior to formal data collection", its position and its responses to
    GPi and SCP stimulation. Neither dataset's description, nor any script, names such recordings, and the paper names no other
    deposit of them, so the claim is listed under the dataset of recordings. Reproduced when, on every track with both kinds,
    GPi-inhibited neurons lie above and in front of SCP-excited ones, and the gap between the deepest of the first and the
    highest of the second is below 0.5 mm on more than half the tracks. The rule for calling a response is not given.
- id: fig6-simulation
  statement: In a model thalamocortical cell with N converging GPi inputs, post-spike inhibition
    grows with GPi synchrony c and shrinks with convergence N, approximately as ((N - 1)/N)c + 1/N.
  source: Results, Simulations suggest GPi-VLa communication scales with GPi synchrony and
    convergence, paragraph 1; Fig 6B-C
  quote: Results showed a clear growth of the post-spike inhibition of VLa with increasing c ... the
    post-spike inhibition of VLa decreased in magnitude as the number of converging GPi neurons (
    N ) increased. Average correlations ... were approximately proportional to [( N - 1)/ N ]c + 1/ N
  datasets:
  - dryad-0cfxpnvxm
  criterion: From the stored model output (Data_Fig6.mat, 20 cross-correlations for each N of 5, 20 and 100 and c of 0 to 0.4),
    the mean cross-correlation at 0 to 10 ms per condition (samples 100 to 110, Fig6.m). Inhibition is its negative size.
    Reproduced when, for each N, it grows from c = 0 to c = 0.4 at every step; for each c, it shrinks from N = 5 to 20 to
    100; and the line -k(((N - 1)/N)c + 1/N), with one k for all by least squares (Fig6.m), explains most of the variance of
    the 15 means (R2 above 0.5). Partially reproduced when both trends hold from the first to the last value but not at every
    step, or the fit fails. The paper gives no measure for "approximately proportional"; R2 and k are reported. The simulation
    itself (Methods, Simulations; a published cell model run in XPPAUT) is not deposited as code and is not re-run.
E
cat $TMPDIR/head.yaml $TMPDIR/c1.yaml $TMPDIR/c2.yaml $TMPDIR/c3.yaml > claims/schwab-2020.yaml
python3 tools/claims_check.py claims/schwab-2020.yaml paper/10.1371-journal.pbio.3000829.txt; grep -n -i "rather\|—" claims/schwab-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; tr -d '\r' < Fig4_S10to13.m > f4.txt; grep -n "fliplr\|^tau\|11:21\|16:26" f4.txt | cut -c1-170; sed -n 445,485p f4.txt | cut -c1-140; sed -n 985,1039p f4.txt | cut -c1-140
```

```
12:tau=-Tbefore:CorrWinShift:Tafter;
68:    peaksign{eventnumber}(:)=max(abs(CCF{eventnumber}(11:21,:)));
70:        peaksignC{eventnumber}(:,k)=max(abs(cCCF{eventnumber}(:,11:21,k))');
143:h = fill([tau*1000,fliplr(tau*1000)], [fliplr(meanpopcCCFWholeciMC(:,1)'),(meanpopcCCFWholeciMC(:,2)')], 'k','LineStyle','none');
146:plot(tau*1000,fliplr(meanpopCCFWhole),'k');
159:h = fill([tau*1000,fliplr(tau*1000)], [fliplr(meanpopcCCFRestciMC(:,1)'),(meanpopcCCFRestciMC(:,2)')], 'k','LineStyle','none');
162:plot(tau*1000,fliplr(meanpopCCFRest),'k');
178:h = fill([tau*1000,fliplr(tau*1000)], [fliplr(meanpopcCCFMvtciMC(:,1)'),(meanpopcCCFMvtciMC(:,2)')], 'k','LineStyle','none');
181:plot(tau*1000,fliplr(meanpopCCFMvt),'k');
402:    peaksignS{eventnumber}(:)=(absmax(CCF{eventnumber}(11:21,:)));
405:        peaksignSC{eventnumber}(:,k)=(absmax(cCCF{eventnumber}(:,11:21,k)'));
423:    signpairsSort{eventnumber}=signpairs{eventnumber}(:,fliplr(indb));
424:    signpairsSortC{eventnumber}=signpairsC{eventnumber}(fliplr(indb),:,:);
683:    peaksignGPi{eventnumber}(:)=max(abs(CCFGPi{eventnumber}(16:26,:)));
685:        peaksignCGPi{eventnumber}(:,k)=max(abs(cCCFGPi{eventnumber}(:,16:26,k))');
777:h = fill([tau*1000,fliplr(tau*1000)], [meanpopcCCFWholeciMCGPi(:,1)',meanpopcCCFWholeciMCGPi(:,2)'], 'k','LineStyle','none');
795:h = fill([tau*1000,fliplr(tau*1000)], [meanpopcCCFRestciMCGPi(:,1)',meanpopcCCFRestciMCGPi(:,2)'], 'k','LineStyle','none');
891:h = fill([tau*1000,fliplr(tau*1000)], [meanpopcCCFMvtciMCGPi(:,1)',meanpopcCCFMvtciMCGPi(:,2)'], 'k','LineStyle','none');
    [Ngpivla{eventnumber},Xgpivla] = hist(signpairs_peak{eventnumber}(:),[1.1*min([0;signpairs_peak{eventnumber}(:);signpairs_peakC{eventnum
    Ngpivla{eventnumber}=Ngpivla{eventnumber}/leS{eventnumber};
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
p='claims/schwab-2020.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""In the deposit the lag axis is reversed, so 0 to 10 ms is samples 11 to 21 of 41, as the
    script takes. Open""","""For D the script takes samples 11 to 21 of 41, which
    are -10 to 0 ms on the axis it defines (tau); it states no sign convention, and by the Methods they should be the VLa
    spikes 0 to 10 ms after the GPi spike. D uses the script's samples and shows samples 21 to 31 as a variant. Open""")
r("""The mean and the bounds must share one direction of lag; the script reverses them separately to plot.""","""The mean and the bounds are compared at the same sample. The script reverses the
    bounds to plot them, and its reversal of the mean (fliplr) has no effect if the mean is a column, so the figure may
    pair them the wrong way round; that pairing is a variant for D.""")
r("""on Zenodo record 4000719 (2020-08-24; a deposit, so no commit). Read whole, except the plotting
# lines of Fig4_S10to13.m:""","""on Zenodo record 4000719 (2020-08-24; a deposit, so no commit). Read, but for some plotting
# lines of Fig4_S10to13.m and FigS4.m:""")
open(p,'w').write(s)
E
python3 $TMPDIR/fix.py; python3 tools/claims_check.py claims/schwab-2020.yaml paper/10.1371-journal.pbio.3000829.txt
python3 - <<'E'
import yaml,re,subprocess
d=yaml.safe_load(open('claims/schwab-2020.yaml')); c=d['claims']; ids=[x['id'] for x in c]
o=yaml.safe_load(subprocess.check_output(['git','show','HEAD:claims/schwab-2020.yaml']))['claims']
print(len(c),len(set(ids)),*[(k,sum(k in x for x in c)) for k in('quote','statistics','expected','criterion','datasets','depends_on')])
print('lost',[x['id'] for x in o if x['id'] not in ids]); print('new',len([i for i in ids if i not in [x['id'] for x in o]]))
from collections import Counter; print(Counter(tuple(x['datasets']) for x in c))
print([y for x in c for y in x.get('depends_on',[]) if y not in ids])
# claim ids cited in criteria exist
import itertools
for x in c:
    for w in re.findall(r'\b[a-z0-9]+(?:-[a-z0-9]+){2,}\b',x['criterion']):
        if w not in ids: print(x['id'],w)
E
grep -n -i "\brather\b\|—" claims/schwab-2020.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/schwab-2020.yaml` is brought up to the current protocol and passes the quote checker with 0 problems. I did not commit it. A second reader still has to check it.

## Text and code read
- **Paper:** the version of record (PMC7584254), with main text, Methods, Tables 1 to 3 and the legends of S1 to S14. The one supplement file is the response to reviewers. There was no PDF, so I saw no figure images.
- **Code:** the authors' MATLAB scripts, from the Zenodo mirror of the Dryad deposit (record 4000719).
- **Data:** I opened no data files. I did see the deposit's file names and sizes. The old file's opening comment also reported parts of an earlier check of 000947. Both are disclosed in the new opening comment.

## Claims

| | Number of claims |
|---|---|
| Total (46 findings, 1 link check) | 47 |
| With a quote | 47 |
| With statistics | 30 |
| With expected values | 27 |
| With a criterion | 47 |
| Resting on both datasets | 37 |
| Resting on `000947` only | 6 |
| Resting on `dryad-0cfxpnvxm` only | 4 |

## What changed
- **Coverage:** all 21 old ids are kept and 26 claims are new. They cover S5 to S9 and S12, direction effects, cross-correlation fractions and sensitivity, noise-correlation fractions, burst and pause details, error rates and trial counts.
- **Split claims:** in `fig4-ccf-rare` and `fig4-noise-corr-rare`, the fractions of significant pairs and the sign balance are now separate claims.
- **Unit selection:** the old rule was written after seeing the data. The paper's own unit list and the Methods' minima replace it.
- **EMG and simulation claims:** these now rest on the Dryad dataset instead of `elsewhere`.
- **Two datasets:** I added a rule that is mine, not the paper's. The outcome comes from recomputing on `000947`, with the Dryad values reported beside it.
- **Criteria changed on the paper's or code's evidence:**
  - The noise-correlation test now uses signed values.
  - The burst surrogates no longer use an invented 2 to 20 s offset.
  - The gating claim also tests the 4.4% of comparisons that fit gating, because the 96% figure could hardly fail.

## Details the paper leaves open
Each criterion names its readings:
- **Trials and detection:** whether outliers and the median cue time are taken per file or per direction.
- **Recording duration:** the length of the recording, or the span of the unit's spikes.
- **Spike width:** mean waveform or single spikes, and which maximum.
- **Hold-period slopes:** the period fitted, and all slopes or only significant ones.
- **Reaction time and movement duration:** session mean or median.
- **EMG onset:** no method is given. The readings are the paper's two onset rules for neurons.
- **Response form across directions:** two polyphasic forms, or one.
- **S8 latency shift:** median of the paired differences, or difference of the medians.
- **Cross-correlations:** how spikes were jittered, the test against the 5% rate, and which pairs the sensitivity percentiles cover.
- **Noise correlations:** z > 3 or |z| > 3, and whether pairs or pair-and-target are counted.
- **Bursts and pauses:** how the surrogates were made, the logarithm in the surprise value, the 0 to 100 ms rule, and how durations are averaged.

## Where the paper disagrees with itself
- **VLa unit count:** 218 in the text, 185 in Table 1.
- **Responsive VLa units:** 94% in the text, 88.1% in Table 1.
- **Median onsets:** three of them differ between the Results and Table 1.
- **VLa resting rate:** the total (13.5) is below both animals' means.
- **Test statistics:** three do not fit their p-values.
- **Response-form consistency (71% and 78%):** the script counts one cell of this table from left reaches only, which may inflate both numbers. It is kept as a variant.

## Missing
- **Undeposited code:** none was deposited for cross-correlations, noise correlations, bursts and pauses, slope fits or EMG onsets.
- **`fig1-vla-localization`:** it needs stimulation-mapping recordings that neither dataset's description mentions, so it will probably be blocked.

## End of run

32 turns, 8 minutes, $3.67 at API prices, result: success.
