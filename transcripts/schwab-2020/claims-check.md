# schwab-2020 · claims-check · run 51819312450

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt; grep -n -i "reader" docs/protocol.md | head -20; for f in paper/*.txt; do python tools/claims_check.py claims/schwab-2020.yaml "$f"; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/schwab-2020.yaml"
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
1	# Claims for Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin & Turner (2020), "Neural activity
2	# during a simple reaching task in macaques is counter to gating and rebound in basal
3	# ganglia-thalamic communication", PLoS Biol 18(10), e3000829, doi:10.1371/journal.pbio.3000829,
4	# tested on DANDI:000947 and DRYAD:0cfxpnvxm.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
6	# protocol as stated in docs/protocol.md. It brings up to that protocol the file of 2026-10-19,
7	# which was read for 000947 alone, and keeps its claim ids.
8	#
9	# Text read. The version of record, full text from PubMed Central (PMC7584254),
10	# paper/10.1371-journal.pbio.3000829.txt: main text, Tables 1 to 3, Methods, and the legends of
11	# Figs 1 to 6 and S1 to S14. Paragraphs were numbered and Table 1 checked on the JATS XML at Europe
12	# PMC. The one supplement file supplied is the response to the reviewers; it adds no result. No PDF
13	# was supplied, so no figure image was read (S1 to S14 are images with their legends in the text).
14	#
15	# Code read. The MATLAB scripts deposited with the data, doi:10.5061/dryad.0cfxpnvxm, as mirrored
16	# on Zenodo record 4000719 (2020-08-24; a deposit, so no commit). Read, but for some plotting
17	# lines of Fig4_S10to13.m and FigS4.m: Fig2_3_S8_S9.m, FigS6_S8.m, Fig4_S10to13.m, Fig5_S14.m, Fig6.m, FigS2.m,
18	# FigS3.m, FigS4.m, FigS5.m, FigS7.m and PeriEventChange_SDF_pctchng.m (the detection function). The
19	# scripts start from stored results. Not deposited is the code that builds the SDFs, fits the
20	# control trend, computes the cross-correlations, noise correlations and their surrogates, sorts
[... 1374 more lines not kept]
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

**Agent calls Bash**

```bash
cd paper; ls -la . ; grep -n -E "^(#|Abstract|Introduction|Results|Discussion|Methods|References|Supporting|Table|Fig)" *.txt | cut -c1-160 | head -120; ls ../questions/schwab* ../papers/datasets/schwab* ../papers/author-notes/schwab* 2>/dev/null; cat ../papers/datasets/schwab*
```

```
total 312
drwxr-xr-x  2 runner runner   4096 Dec 25 17:14 .
drwxr-xr-x 20 runner runner   4096 Dec 25 17:15 ..
-rw-r--r--  1 runner runner  34737 Dec 25 17:14 10.1371-journal.pbio.3000829.supp.docx
-rw-r--r--  1 runner runner 270524 Dec 25 17:14 10.1371-journal.pbio.3000829.txt
653:##### Supplement: pbio.3000829.s015.docx
../papers/datasets/schwab-2020.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pbio.3000829
datasets:
- archive: dandi
  id: 000947
  relation: primary
- archive: dryad
  id: 0cfxpnvxm
  relation: primary
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3000829.txt",
 "limit": 330,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The criteria cite the deposited scripts heavily, so I'll fetch those (scripts only, no data files) to check the citations.

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/z && cd $TMPDIR/z && curl -sS -m 60 https://zenodo.org/api/records/4000719 | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for f in d['files']:
  print(f['key'],f['size'])
  if f['key'].lower().endswith('.m') or 'readme' in f['key'].lower(): open('urls','a').write(f['links']['self']+' '+f['key'].replace('/','_')+'\n')
"; while read u k; do curl -sSL -m 60 "$u" -o "$k"; done < urls; wc -l *.m; pwd
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/z; cat PeriEventChange_SDF_pctchng.m FigS2.m FigS3.m FigS5.m FigS7.m IsoutlierBCS.m absmax.m find_local_nmax.m Fig6.m Fig5_S14.m | grep -v '^\s*$'
```

```
<persisted-output>
Output too large (30.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2a62944b-1339-4259-8cc6-d9dc8ac71603/tool-results/bp3xot7iu.txt

Preview (first 2KB):
function [s,cntl_mean,sig_thr] = PeriEventChange_SDF_pctchng(data,cntl_inds,test_start,alpha,pctchng,contig,incr_decr)
% function [s,cntl_mean,sig_thr] = PeriEventChange_SDF_pctchng(data,cntl_inds,test_start,alpha,pctchng,contig,incr_decr)
%
%	Finds significant changes in peri-event SDF using 
%	statistics.
%
% Inputs:
%	data - SDF vector
%	cntl_inds - indices into data for control period
%	test_start - index at which to start testing
%	alpha - p-value for significance
%	pctchng - more stringent threshold for est. of response onset as
%	fraction of max response.
%	contig - number of contiguous significant points required
%	incr_decr - optional: if defined controls whether alg. looks for
%	increases (+1) or decreases (-1) or both (0 or undefined)
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/z; sed -n 1,620p Fig2_3_S8_S9.m | grep -n -v '^\s*$'
```

```
1:clear all
2:AREA = {'GPi' 'VLa'};
3:RESP = {'Increases' 'Decreases'};
4:SIGN = [1 -1];
5:IND_OFFSET = 1500;	% to convert indices to msec relative to mvt onset
6:CLR = 'rgmc';
7:min_lat = 1500-310;
9:%% Read in data from both monks
10:% fnames = {'Gaia_DataList.mat' 'Isis_DataList.mat'};
11:fnames = {'Gaia_Analy.mat' 'Isis_Analy.mat'};
12:early_resp_all = [];
13:early_sign_all = [];
14:utype_all = {};
15:utype_2 = {};
16:incr_resp_all = [];
17:decr_resp_all = [];
18:incr_resp_all_mag = [];
19:decr_resp_all_mag = [];
20:cntl_slope_all = [];
21:monk_all = [];
[... 508 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/z; sed -n 621,1172p Fig2_3_S8_S9.m | grep -v '^\s*$'
```

```
vl_decr_lat = decr_resp_all(VL_inds);
	vl_decr_latv = vl_decr_lat(~isnan(vl_decr_lat) & ~isnan(vl_decr_mag));
	vl_decr_magv = vl_decr_mag(~isnan(vl_decr_lat) & ~isnan(vl_decr_mag));
	vl_decr_latq = tile(vl_decr_latv,NBINS);
	% [p,anovatab,stats] = kruskalwallis(vl_decr_magv,vl_decr_latq,'on');
	[p,anovatab,stats] = anova1(vl_decr_magv,vl_decr_latq,'on');
	multcompare(stats);
	vl_incr_lat = incr_resp_all(VL_inds);
	vl_incr_latv = vl_incr_lat(~isnan(vl_incr_lat) & ~isnan(vl_incr_mag));
	vl_incr_magv = vl_incr_mag(~isnan(vl_incr_lat) & ~isnan(vl_incr_mag));
	vl_incr_latq = tile(vl_incr_latv,NBINS);
	% [p,anovatab,stats] = kruskalwallis(vl_incr_magv,vl_incr_latq,'on');
	[p,anovatab,stats] = anova1(vl_incr_magv,vl_incr_latq,'on');
	multcompare(stats);
	% Set up for multi-way ANOVA
	gp_decr_sign = -1*ones(length(gp_decr_latv),1);
	gp_incr_sign = ones(length(gp_incr_latv),1);
	vl_decr_sign = -1*ones(length(vl_decr_latv),1);
	vl_incr_sign = ones(length(vl_incr_latv),1);
	gp_sign = [gp_decr_sign; gp_incr_sign];
[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/z; grep -n -v '^\s*$' FigS6_S8.m | grep -v -E 'set\(|xlabel|ylabel|title\(|axis|colorbar'
```

```
1:clear all
2:AREA = {'GPi' 'VLa'};
3:RESP = {'Increases' 'Decreases'};
4:SIGN = [1 -1];
5:IND_OFFSET = 1500;	% to convert indices to msec relative to mvt onset
6:CLR = 'rgmc';
7:min_lat = 1500-310;
9:%% Read in data from both monks
10:% fnames = {'Gaia_DataList.mat' 'Isis_DataList.mat'};
11:fnames = {'Gaia_Analy.mat' 'Isis_Analy.mat'};
12:early_resp_all = [];
13:early_sign_all = [];
14:utype_all = {};
15:utype_2 = {};
16:incr_resp_all = [];
17:decr_resp_all = [];
18:incr_resp_2 = [];
19:decr_resp_2 = [];
20:cntl_slope_all = [];
21:monk_all = [];
[... 589 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/z; grep -n -v '^\s*$' Fig4_S10to13.m | grep -v -E 'set\(|xlabel|ylabel|title\(|axis|colorbar'
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2a62944b-1339-4259-8cc6-d9dc8ac71603/tool-results/b6z1ucooo.txt

Preview (first 2KB):
1:% % plot cross-correlations and noise correlations (Fig.4) and supplements
2:% S9- S12
4:clear all;close all;clc;
5:% Fig. 4
6:load Data_Fig4_S10
8:Tbefore=.02;
9:Tafter=.02;
10:CorrWinSize=.002;
11:CorrWinShift=CorrWinSize/2;
12:tau=-Tbefore:CorrWinShift:Tafter;
14:strtitle{1}='whole recordings';
15:strtitle{2}='during rest';
16:strtitle{3}='during movement';  
17:nsc=400;
19:meanpopCCFWhole=nanmean(CCF{1},2);
20:meanpopCCFRest=nanmean(CCF{2},2);
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,700p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/bp3xot7iu.txt | grep -v -E 'set\(|xlabel|ylabel|title\(|print\(' | head -c 29000
```

```
thr_inds = find(test > sig_thr );
elseif incr_decr<0
	thr_inds = find(test < -1*sig_thr );
end
% Compute o'th-order differences - only o-successive indices will place
% o'th order difference o indices apart
o = contig-1;
odiff = thr_inds((1+o):end)-thr_inds(1:(end-o));
% Find first index into odiff that is o indices apart
on_ind = thr_inds( min(find( odiff == o )) );
if isempty( on_ind )
	s.sgn = [];
	s.on_ind = [];
	s.on_ind2 = [];
	s.off_ind = [];
	s.mean_change = [];
	s.int_change = [];
else
	s.sgn = sign(data(on_ind+test_start));
	s.on_ind = on_ind + test_start-1;
[... 595 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/b6z1ucooo.txt | head -c 29000
```

```
54:shift1Mvt=prctile(meanpopcCCFMvtDiff1Max,2.5);
55:shift2Mvt=prctile(meanpopcCCFMvtDiff2Max,97.5);
57:meanpopcCCFWholeciMC(:,1)=meanpopcCCFWholeci(:,1)+shift1Whole;
58:meanpopcCCFWholeciMC(:,2)=meanpopcCCFWholeci(:,2)+shift2Whole;
59:meanpopcCCFRestciMC(:,1)=meanpopcCCFRestci(:,1)+shift1Rest;
60:meanpopcCCFRestciMC(:,2)=meanpopcCCFRestci(:,2)+shift2Rest;
61:meanpopcCCFMvtciMC(:,1)=meanpopcCCFMvtci(:,1)+shift1Mvt;
62:meanpopcCCFMvtciMC(:,2)=meanpopcCCFMvtci(:,2)+shift2Mvt;
64:for eventnumber=1:3     
65:    CCF{eventnumber}=(CCF{eventnumber}+CCF{eventnumber}([41,1:40],:))/2;
66:    cCCF{eventnumber}=(cCCF{eventnumber}+cCCF{eventnumber}(:,[41,1:40],:))/2;
68:    peaksign{eventnumber}(:)=max(abs(CCF{eventnumber}(11:21,:)));
69:    for k=1:nsc
70:        peaksignC{eventnumber}(:,k)=max(abs(cCCF{eventnumber}(:,11:21,k))');
71:    end
73:    for m=1:size(peaksignC{eventnumber},1)
74:        confidenceGPiVLadistr{eventnumber}(m)=prctile(peaksignC{eventnumber}(m,:),95);
75:    end
78:    confidenceGPiVLadistr{eventnumber}(peaksign{eventnumber}==0)=[];
79:    peaksignC{eventnumber}(peaksign{eventnumber}==0,:)=[];
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 401,1000p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/b6z1ucooo.txt | head -c 29000
```

```
506:        text(-0.25,1.05,'\bf F','Units', 'Normalized', 'VerticalAlignment', 'Top')
507:    end
508:end
510:for eventnumber=1:3
511:    subplot(11,3,[eventnumber+24,eventnumber+27,eventnumber+30])
512:    scatter(abs(peaksignS{eventnumber}),abs(confidenceGPiVLadistr{eventnumber}),'kx')
513:    %lsline
514:    hold on
515:    scatter(abs(signpairs_peak{eventnumber}),abs(signconfidenceGPiVLadistr{eventnumber}),'rx');
516:    hline=refline(1,0);
517:    hline.Color = 'K';
520:    if eventnumber==1
521:        text(-0.25,1.1,'\bf G','Units', 'Normalized', 'VerticalAlignment', 'Top')
523:    elseif eventnumber==2
524:        text(-0.25,1.1,'\bf H','Units', 'Normalized', 'VerticalAlignment', 'Top')
526:    elseif eventnumber==3
527:        text(-0.25,1.1,'\bf I','Units', 'Normalized', 'VerticalAlignment', 'Top')
528:    end
529:    coef1=abs(peaksignS{eventnumber});
530:    coef2=abs(confidenceGPiVLadistr{eventnumber});
[... 392 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/z; sed -n 175,230p Fig5_S14.m; grep -n "load" *.m; python3 - <<'E'
from math import erfc,sqrt
c=lambda x:erfc(sqrt(x/2))
def t(a,b,c_,d):
    n=a+b+c_+d; return n*(a*d-b*c_)**2/((a+b)*(c_+d)*(a+c_)*(b+d))
print('inc v dec pooled',c((567-312)**2/879)); print('inc by area',c(t(318,199,249,113)))
print('mono',c(t(259,129,290,36)))
for a,b in((8,7),(8,10),(11,16),(14,5),(10,3),(9,4)):print(a,b,c((a-b)**2/(a+b)))
print('6v8',c(t(6,165,8,163)));print('resp',c(t(206,3,174,11)),c(t(206,3,163,22)))
for z in(3.31,3.19,2.58,7.37,6.59):print(z,erfc(z/sqrt(2)))
E
cd - ; tail -30 claims/adams-2017.yaml; grep -n -A12 "^checks" claims/*.yaml | head -60; python3 -c "import docx" ; python3 - <<'E'
import zipfile,re
x=zipfile.ZipFile('paper/10.1371-journal.pbio.3000829.supp.docx').read('word/document.xml').decode()
t=re.sub('<[^>]+>','',re.sub('</w:p>','\n',x))
for l in t.split('\n'):
  if re.search('surrogate|shuffl|jitter|burst|p ?[<=]',l): print('*',l[:500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/schwab-2020.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#   GPi or VLa that meets the Methods' two minima.
""","""#   GPi or VLa that meets the Methods' two minima. If unit-link fails, R takes that variant's units,
#   which the Methods define without the list, so claims do not name unit-link under depends_on.
""")
r("""# Not written as claims: the exemplar units and pairs (Fig 2A, S4, S10D-F, S13, S14), which the text
# does not identify by file, and the comparisons with other studies in the Discussion.
""","""# Not written as claims: the exemplar units and pairs (Fig 2A, S4, S10D-F, S13, S14), which the text
# does not identify by file; the comparisons with other studies in the Discussion; and secondary
# statements that repeat a claim or come without a number of their own: the four response forms
# distributed alike in the two areas (S6E Fig), more polyphasic responses in GPi on the diagonals of
# S6B Fig (p = 2.9e-6, the finding of monophasic-more-in-vla), upper bounds of the correlations
# distributed like c0 (S11D-F Fig), low noise correlations between GPi units (S12 Fig), and the
# early reduction of triceps EMG (S3 Fig legend).
""")
r("""ones Fig2_3_S8_S9.m keeps. The regression""","""ones Fig2_3_S8_S9.m keeps. Also open, whether the positive share is over (x) significant unit-direction
    slopes or (y) units, as that script counts them (units with slopes of one sign only, those with both signs
    counted apart); either counts. The regression""")
r("""difference rule (Methods, Behavior), averaged over sessions per animal. The tolerances""","""difference rule (Methods, Behavior), averaged over sessions per animal. The paper does not say over what
    its mean and SEM are taken; sessions are the reading used, since an SEM needs repeated values. The tolerances""")
r("""baseline is the rate from the start of the raster to the window). Leads""","""baseline is the rate from the start of the raster to the window). For the second and third comparisons that script
    calls a unit increasing or decreasing by the sign of this rate difference, also when its one detected change has the
    other sign; this is followed, and grouping by the sign of the detected change is a variant. Leads""")
r("""the SDF minus a line fitted to its first 1000 ms (for decreases too, sign
    inverted),""","""the SDF minus a line fitted to its first 1000 ms (for decreases too, sign
    inverted; where the line is below zero at movement onset the script resets its slope to the intercept divided by
    1500, and the number of such cases is reported),""")
r("""a step to (1 + x) times baseline for x""","""a step to (1 + x) times baseline (of the SDF for increases, of the ISI function for decreases) for x""")
r("""Methods differ in length (response part 1000 against 500 ms), and the script is run, as it made the figure.""","""Methods differ in length (response part 1000 against 500 ms). The script is run, as the 500 ms of the Methods are
    shorter than the 700 ms test window of the detection function, which cannot be applied to them as it stands.""")
r("""onset is the first ms at which a ramp of its maximum slope exceeds 3.7 baseline SDs (FigS7.m on Data_S7.mat).""","""onset is the first ms at which a ramp of its maximum slope exceeds 3.7 baseline SDs (FigS7.m on Data_S7.mat).
    The Methods (Spike sorting and detection, paragraph 7) describe more, a trapezoidal change of the measured size and
    slope on the unit's baseline (+/- SD), passed through the detection algorithm. They do not say how the SD enters or how
    long the change lasts, so the script, which made the figure, is judged, and the Methods' version is a variant where
    the deposit holds what it needs.""")
r("""the printed counts, as in table2-ccf-fraction. Reproduced when both fractions are within tolerance. The unit""","""the printed counts, as in table2-ccf-fraction. Reproduced when both fractions are within tolerance; partially
    reproduced when one is. The unit""")
r("""The readings are (a)
    events placed at random times in the same recording's rest periods, (b) VLa spikes jittered within 20 ms, as for the
    CCFs. Also""","""The readings are (a)
    trials shuffled within a recording, the GPi events of one trial's rest period set against the VLa train of another, as
    for the noise correlations, and (b) spikes jittered within 20 ms, as for the CCFs. (b) leaves rate changes slower than
    20 ms in the surrogates (Methods, Spike and rate correlations, paragraph 2), so its band would follow a slow decrease,
    and (a) is the better supported. How trials of unequal length are aligned in (a) is open too. Also""")
r("""excited by SCP stimulation, with a narrow border between VLa and VLp.""","""excited by SCP stimulation, in most cases with a narrow border (<0.5 mm) between them.""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Basis of this check. The full text, the response to the reviewers, and the deposited scripts (Zenodo record 4000719, .m files only) were read; no data file was opened. No figure image was available.
  - fig5-vla-decrease-after-gpi-bursts, criterion. Surrogate reading (a), events placed at random times, is nowhere in the paper. Replaced by the trial shuffle, which with the 20 ms jitter is what "as described above" (Statistical testing) can refer to, and noted why the jitter fits a slow decrease poorly.
  - figs8ac-preferred-direction-latencies, criterion. Added that FigS6_S8.m sorts units into increases and decreases by the sign of the rate difference in the window, not by the detected change; it can alter panels B and C.
  - figs8df-ten-percent-latencies, criterion. Added the script's reset of the fitted slope where the line is below zero at movement onset, which was left out.
  - figs7-no-latency-bias, criterion. The Methods describe a trapezoid with baseline SD passed through the detection algorithm, FigS7.m a noise-free ramp; the difference was not named. The script stays the judged version, with the reason, and the Methods' version is a variant.
  - figs5-detection-bias, criterion. The reason for running the script and not the Methods is now that the Methods' 500 ms response is shorter than the 700 ms test window. Also said that the step is in the SDF for increases and in the ISI function for decreases.
  - hold-period-ramps, criterion. The share of positive slopes can be over unit-directions or over units (the script counts units); both readings are named.
  - behavior-error-rates, criterion. The paper does not say over what the mean and SEM are taken; sessions are now marked as a reading.
  - table2-noise-corr-fraction, criterion. Partial reproduction was undefined; now one fraction of two within tolerance.
  - fig1-vla-localization, statement. The paper gives the narrow border "in most cases" and as below 0.5 mm; both added.
  - Header, UNITS. Said which units R takes if unit-link fails, and why claims do not list it under depends_on.
  - Header, not written as claims. The list left out secondary statements without a claim (S6E, the S6B diagonal test, S11D-F upper bounds, GPi-GPi noise correlations, triceps EMG); added.
  - Open. The surrogates of Fig 5, the EMG onset rule, the action potential width measure, the period of the hold-period fit and the time course of the imposed correlations for c0 are given in neither the paper nor the scripts; the criteria name readings or say that R rests on an assumption.
  - Open. The paper disagrees with itself on VLa counts, responsive fractions and median onsets (header); the claims accept either printed value, and the text cannot say which is right.
  - Open. fig2c-population-increase, figs5-detection-bias, fig5d-pauses-follow-bursts and fig6-simulation have no test in the paper; the rules that decide them (such as R2 above 0.5) are this file's, and each criterion says the paper gives none.
  - Open. unit-link is a check of the registry whose thresholds were set by an author who had seen the data check; it is kept, as its id may not change, and is no finding of the paper.
"""
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/schwab-2020.yaml paper/10.1371-journal.pbio.3000829.txt; git status --short | head; git diff | grep '^+' | grep -n -i -E "rather|—"; grep -n -i -w rather claims/schwab-2020.yaml
python3 -c "
import yaml;d=yaml.safe_load(open('claims/schwab-2020.yaml'));print(len(d['claims']),d['checks'][0]['date'],all(isinstance(c,str) for c in d['checks'][0]['changes']))"; ls tools | grep -i -E "valid|check"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/schwab-2020.yaml: 47 claims, 47 quotes, 59 statistical values, 0 problems`, both before and after my edits.

I read the full text, the reviewer response and the paper's deposited MATLAB scripts (the `.m` files from Zenodo 4000719). I opened no data files. The printed statistics and expected values match the paper. The chi-squared p-values I recomputed from the printed counts agree, except that two very small ones (1.2e-17 and 2.8e-12) match only approximately.

**Changes, by claim**
- **`fig5-vla-decrease-after-gpi-bursts`**: one surrogate reading, events placed at random times, is not in the paper. I replaced it with the trial shuffle the Methods describe, and noted why the 20 ms jitter fits a slow decrease poorly.
- **`figs8ac-preferred-direction-latencies`**: added that the script groups units by the sign of the rate difference in the window, not by the detected change.
- **`figs8df-ten-percent-latencies`**: added the script's slope reset, which had been left out.
- **`figs7-no-latency-bias`**: named the difference between the Methods (trapezoid passed through the algorithm) and the script (noise-free ramp). The script is judged and the Methods version is a variant.
- **`figs5-detection-bias`**: corrected the reason for running the script. The Methods' 500 ms response is shorter than the 700 ms test window. I also said which function the step applies to.
- **`hold-period-ramps`**: the share of positive slopes can be over unit-directions or over units, and both readings are now named.
- **`behavior-error-rates`**: averaging over sessions is now marked as a reading, because the paper does not say.
- **`table2-noise-corr-fraction`**: defined partial reproduction.
- **`fig1-vla-localization`**: the statement now says "in most cases" and "<0.5 mm", as the paper does.
- **Header**: says which units are used if `unit-link` fails, and lists the secondary statements that have no claim.

Each main finding has a claim, and every claim comes from this paper except `unit-link`, which is the registry's own check.

**Still open** (recorded under `checks`)
- **Methods not given:** neither the paper nor the scripts fully specify these:
  - the Fig 5 surrogates
  - the EMG onset rule
  - the action potential width measure
  - the hold-period fit window
  - the time course of the imposed correlations in the sensitivity simulation
- **Contradictions in the paper:** it gives two values each for the VLa unit count, the responsive fraction and some median onsets. The claims accept either printed value.
- **Decision rules set by this file:** the paper gives no test for `fig2c-population-increase`, `figs5-detection-bias`, `fig5d-pauses-follow-bursts` or `fig6-simulation`.
- **`unit-link` thresholds:** they were set by an author who had seen the data check.
- **Figures:** no figure images were available to check.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.

## End of run

17 turns, 3 minutes, $2.57 at API prices, result: success.
