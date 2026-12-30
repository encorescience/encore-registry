# grootswagers-2024 · claims-check · run 52514566047

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims docs; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/grootswagers-2024.yaml $f; done; cat claims/grootswagers-2024.yaml
```

**Agent calls Bash**

```bash
grep -n "Reader" docs/protocol.md; cat docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

```
15:  it against the paper. Readers never see the dataset's data.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
43:## Reader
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
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; for f in paper/*.txt; do echo "== $f"; python tools/claims_check.py claims/grootswagers-2024.yaml $f | tail -15; done; wc claims/grootswagers-2024.yaml; ls papers/datasets/grootswagers-2024.yaml && cat papers/datasets/grootswagers-2024.yaml
```

**Agent calls Read**

```json
{
 "file_path": "claims/grootswagers-2024.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Grootswagers, Robinson, Shatek & Carlson (2024), PLoS Computational Biology, tested on
2	# OpenNeuro ds004357.
3	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-29, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC10798643, JATS), main text, Methods,
7	# Table 1, all figure legends and the captions of S1 to S8 Figs. The two supplementary documents
8	# supplied (s009, s010) are the reviewers' comments and the authors' response, used only as background.
9	# The S1 to S8 image files were not supplied. Figures 2, 3, 4, 5, 6 and the supplementary searchlight
10	# (6.67 Hz) and 20 Hz interaction figures were viewed as the image files in the paper's repository.
11	#
12	# Code read: github.com/Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c. It holds
13	# the experiment script, the MATLAB scripts for preprocessing, decoding, statistics and figures, the
14	# raw text of the online triplet task (data_online_triplets/) and the paper's result files (results/).
15	# The result files were not opened. The default of the LDA classifier was read in CoSMoMVPA
16	# (mvpa/cosmo_classify_lda.m, master branch, 2026-12-29). The dataset's data were not looked at.
17	#
18	# Data the paper used. EEG: 16 participants (11 female, 5 male, 18 to 27 years), 128 channels, BrainVision
19	# ActiChamp, online reference FCz, 1000 Hz. 256 gratings, all combinations of 4 orientations (22.5, 67.5,
20	# 112.5, 157.5 degrees), 4 spatial frequencies (2.17, 1.58, 0.98, 0.39 cycles per degree), 4 colours (RGB
[... 1049 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/*.txt
```

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q --filter=blob:limit=300k https://github.com/Tijl/features-eeg r 2>&1 | tail -3; cd r && git checkout -q dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c; git log -1 --format=%H; ls -R | head -80
```

**Agent calls Bash**

```bash
grep -ln "^  checks\|^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -40; grep -n "checks" -A25 tools/claims_check.py | head -60; grep -rn '"checks"' -A25 schema* | head -50
```

```
dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c
.:
README.md
code
data_online_triplets
eeg_experiment
figures
results
stimuli
stimuli_small

./code:
bayesfactor_R_wrapper.m
fdr.m
plot_RSA.m
plot_decoding.m
plot_decoding_conjunction.m
plot_decoding_conjunction_percomp.m
plot_decoding_individual.m
plot_decoding_interactions.m
[... 62 more lines not kept]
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
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +54900 paper/*.txt | head -c 13000 | grep -v "^\[*[0-9]*\]* *$" | head -c 12800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/code && cat run_preprocessing.m run_decoding.m run_decoding_conjunctions.m run_decoding_interactions.m run_decoding_timegen.m run_make_rdm.m run_searchlight_decoding.m
```

```
function run_preprocessing(partid)

    %% eeglab
    if ~ismac
        addpath('../CoSMoMVPA/mvpa')
        addpath('../eeglab')
    else
        addpath('~/CoSMoMVPA/mvpa')
        addpath('~/PHD/Matlabtoolboxes/eeglab')
    end
    eeglab
    pop_editoptions('option_savetwofiles', 0);
    
    %% get files
    
    contfn = sprintf('data/derivatives/eeglab/sub-%02i_task-rsvp_continuous.set',partid);
    if isfile(contfn)
        fprintf('Using %s\n',contfn)
    	EEG_cont = pop_loadset(contfn);
    else
[... 595 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/code && cat stats_decoding.m stats_decoding_conjunction.m stats_decoding_interactions.m stats_timegen.m bayesfactor_R_wrapper.m plot_RSA.m
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9d5c33cc-f55e-4b44-bb77-b1e9cdc43eae/tool-results/br005006d.txt

Preview (first 2KB):
function stats_decoding()

% analyses for individual features in fast features experiment:
% features: orientation, spatial frequency, contrast and colour
% calculate group (N=16) means, se, bayes factors for each feature above chance
% calculate onsets and peaks of decoding using leave-two-participants-out jackknife

if isempty(which('cosmo_wtf'))
    addpath('~/CoSMoMVPA/mvpa')
end

%% stack results
fprintf('Loading data\n')
files = dir('results/sub-*_decoding.mat');
res_cell={};
cc = clock();mm='';
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/code && cat plot_decoding_individual.m tabulate_onsets_peaks.m plot_decoding.m plot_peaks_interactions.m plot_searchlight_maps.m; cat ../README.md; ls -la ../figures
```

```
%% plot_decoding_indi
addpath('~/Repository/CommonFunctions/Matplotlibcolors2/')

load('../results/stats_decoding.mat')

durations = {'soa150','soa50'};
targetlabels = {'ori','sf','color','contrast'};
tv = stats.timevect;
co = tab10;
f=figure(1);clf
f.Position(3:4) = [1000 700];
for s=1:16
    a=subplot(4,4,s);a.FontSize=12;hold on
    plot(tv,x*0+.25,'k-');
    h=[];
    for feat=1:4
        x = stats.soa150.(targetlabels{feat}).mu_all(s,:);
        h(feat) = plot(tv,x,'Color',co(feat,:),'LineWidth',2);

        d = x(tv<=50); %-100 to 50ms to get as many baseline points as we can
[... 553 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/code && sed -n '55,200p' stats_decoding.m; echo =======CONJ; sed -n '25,140p' stats_decoding_conjunction.m
```

```
[~,ot] = max(movmean(s.bf>10,[0 2])==1); % onset 3 consecutive tp BF>10
    [~,peak] = max(s.mu); % peak

    % use jackknife method and calculate bayesfactors to get onsets
    x = [];
    combs = combnk(1:length(files),(length(files)-2)); %leave-2-out
    for i=1:size(combs,1)
        x = [x s.mu_all(combs(i,:),:)];
    end
    b = bayesfactor_R_wrapper(x',...
        'returnindex',2,'verbose',false,'args','mu=0.25,rscale="medium",nullInterval=c(-Inf,0.5)');
    s.bf_jackknife = reshape(b,[],size(combs,1)); 

    % get onsets and peaks per jackknife
    onset_jack = [];peak_jack=[];
    for b=1:size(s.bf_jackknife,2)

        % get onset (first three consecutive time points BF>10)
        [~,onset_jack(b)] = max(movmean(s.bf_jackknife(:,b)>10,[0 2])==1);

[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/code && sed -n '20,200p' stats_decoding_interactions.m; echo =======TG; sed -n '15,100p' stats_timegen.m; echo ====WR; grep -v "^%" bayesfactor_R_wrapper.m | head -90
```

```
%% stats above chance per contrast
fprintf('Computing stats\n')
stats = struct();
for c = 1:length(unique(res.sa.contrast))
    idx = res_all.sa.contrast==c;
    x = res_all.samples(idx,:);
    s = struct();
    s.soaduration = res_all.sa.soaduration(find(idx,1));
    s.targetname = res_all.sa.targetname{find(idx,1)};
    s.constantname = res_all.sa.constantname{find(idx,1)};
    s.constantlevel = res_all.sa.constantfeatlevel(find(idx,1));
    s.n = size(x,1);
    s.mu = mean(x);
    s.mu_all = x;
    s.se = std(x)./sqrt(s.n);
    h0mean = .25;
    % calculate bayesfactors
    s.bf = bayesfactor_R_wrapper(x',...
        'returnindex',2,'verbose',false,'args','mu=0.5,rscale="medium",nullInterval=c(-Inf,0.5)');

[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/code && head -c 15000 plot_RSA.m; head -c 600 ../data_online_triplets/*08*.txt; grep -n "level\|sf\|ori\|contrast\|color" ../eeg_experiment/runexperiment_fastfeatures.py | head -50
```

```
%%
% addpath('~/Repository/CommonFunctions/matplotlib/')
% addpath('~/Repository/CommonFunctions/tSNE_matlab/')
% addpath('~/Repository/CommonFunctions/CircStat/')

%% load neural data
durations = [150 50];
if exist('results/EEG_RDMs.mat')
    fprintf('loading results/EEG_RDMs.mat')
    load('results/EEG_RDMs.mat')
else
    rdm_cell_all = {};
    for d = 1:2
        for s=1:16
            x=load(sprintf('results/sub-%02i_decoding_rdm_%ims.mat',s,durations(d)));
            rdm = cosmo_average_samples(x.rdm,'split_by',{'target1','target2'});
            stimtable = x.stimtable;
            stimtable.f_colour = stimtable.f_color;
            tv = rdm.a.fdim.values{1};
            
[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/figures && python3 -c "
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
for f,w in [('Figure4_decoding_interaction_peaksoa150',1600),('Supp_decoding_interaction_peaksoa50',1600),('Figure2',1600),('Figure5_soa150',1600),('Figure6',1600),('Figure_individual_decoding',1500)]:
    im=Image.open(f+'.png').convert('RGB'); im.thumbnail((w,1900)); im.save('$TMPDIR/'+f+'_s.png'); print(f,im.size)
"; echo $TMPDIR
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
/tmp/claude-1001
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/r/figures/Figure4_decoding_interaction_peaksoa150.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/r/figures/Figure2.png"
}
```

Result: no output.

## Prompt

[Image: original 5993x5145, displayed at 2000x1717. Multiply coordinates by 3.00 to map to original image.]

Result: no output.

**Message**

[Image: original 4740x5292, displayed at 1791x2000. Multiply coordinates by 2.65 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/r/figures/Figure5_soa150.png"
}
```

Result: no output.

**Message**

[Image: original 6994x5147, displayed at 2000x1472. Multiply coordinates by 3.50 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/r/figures/Figure_individual_decoding.png"
}
```

Result: no output.

**Message**

[Image: original 5628x4298, displayed at 2000x1527. Multiply coordinates by 2.81 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/r/figures/Supp_decoding_interaction_peaksoa50.png"
}
```

Result: no output.

**Message**

[Image: original 5985x5142, displayed at 2000x1718. Multiply coordinates by 2.99 to map to original image.]

**Agent calls Bash**

```bash
python3 -c "
import numpy as np, itertools, math
s=np.array(list(itertools.product(range(4),repeat=4)))
i=np.tril_indices(256,-1)
M=[]
for k in range(4):
    d=abs(s[i[0],k]-s[i[1],k])
    if k==0: d=np.minimum(d,4-d)
    M.append(d)
def rk(x):
    u,inv,c=np.unique(x,return_inverse=True,return_counts=True)
    return (np.cumsum(c)-(c-1)/2)[inv]
R=np.corrcoef([rk(m) for m in M]);print(R.round(5),len(i[0]))
for r in set(R[np.triu_indices(4,1)].round(6)):
    t=r*math.sqrt(32638/(1-r*r));print(r,math.erfc(abs(t)/math.sqrt(2)))
"; which convert ffmpeg magick; cd $TMPDIR/code/r/results; ls -la onsets_peaks.mat stats_behaviour.mat stats_rsa.mat
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, itertools, math
ModuleNotFoundError: No module named 'numpy'
-rwxr-xr-x 1 runner runner     1276 Dec 29 12:14 onsets_peaks.mat
-rw-r--r-- 1 runner runner 10953860 Dec 29 12:14 stats_behaviour.mat
-rw-r--r-- 1 runner runner   601378 Dec 29 12:14 stats_rsa.mat
Shell cwd was reset to
```

**Agent**

The Figure 4 and Figure 5 readings match the images. numpy isn't installed, so I'm recomputing the model correlations with the standard library, and viewing Figure 6 and the searchlight maps.

**Agent calls Bash**

```bash
python3 -c "
import itertools, math
from collections import Counter
s=list(itertools.product(range(4),repeat=4))
P=[(a,b) for a,b in itertools.combinations(s,2)]
def rk(x):
    c=Counter(x);o=0;m={}
    for v in sorted(c): m[v]=o+(c[v]+1)/2;o+=c[v]
    return [m[v] for v in x]
M=[]
for k in range(4):
    d=[abs(a[k]-b[k]) for a,b in P]
    if k==0:d=[min(x,4-x) for x in d]
    M.append(rk(d))
n=len(P)
def r(x,y):
    mx=sum(x)/n;my=sum(y)/n
    return sum((a-mx)*(b-my) for a,b in zip(x,y))/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
for i,j in itertools.combinations(range(4),2):
    q=r(M[i],M[j]);print(i,j,round(q,5),round(math.erfc(abs(q)*math.sqrt((n-2)/(1-q*q))/2**.5),4))
"; curl -sL -m 40 https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/mvpa/cosmo_meeg_chan_neighborhood.m | grep -n -i "count" | head -20
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/r/figures/Figure6.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Message**

[Image: original 4787x5005, displayed at 1876x1961. Multiply coordinates by 2.55 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/r/figures/SuppFigure_searchlight_soa150.png"
}
```

Result: no output.

**Message**

[Image: original 6783x3788, displayed at 2000x1117. Multiply coordinates by 3.39 to map to original image.]

**Agent**

The recomputed correlations match the paper exactly (r = -.0076, p = .171 and r = -.0073, p = .189). I found a few gaps and am correcting them now.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/grootswagers-2024.yaml'
t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
r("""# approach, while run_decoding_timegen.m uses two folds. The claims concerned say how each is handled.
""","""# approach, while run_decoding_timegen.m uses two folds; (5) the Results cite Fig 6C for the correlation of
# neural dissimilarity with behaviour, which the legend and the figure show in panel D. The claims concerned
# say how each is handled.
#
# The paper gives no rule for a partial result. The counts and cut-offs that separate reproduced, partially
# reproduced and not reproduced are the registry's wherever a criterion does not cite the paper for them.
""")
r("""# held at once, which is drawn from the durations; and "slightly different patterns of generalisation"
# between features, for which the paper gives no measure.
""","""# held at once, which is drawn from the durations; "slightly different patterns of generalisation"
# between features, for which the paper gives no measure; and the remark in the legends of S7 and S8 Figs
# that the 36 contrasts of a conjunction differ in accuracy but are consistent in dynamics, which is
# judged by eye and has no measure.
""")
r("""    I2 to find neighbours. The maps""","""    I2 to find neighbours, and passes a count of 4 to the CoSMoMVPA neighbourhood function; the Methods
    (4 neighbours) and the Figure 2A legend (window size 5 channels) decide, so 5 channels are used. The
    maps""")
r("""(plot_decoding.m) and at the second
    peak.""","""(plot_decoding.m) and at the second
    peak. plot_decoding.m indexes the searchlight results of the two rates in the opposite order to the
    decoding results, so the head maps printed in Figure 2A may be under the wrong rate; here each
    rate''s own maps are used.""")
r("""The paper does not name the sensors. The readings are (a)""","""The paper does not name the sensors, so
    both sets are the registry''s readings of "central occipital". The readings are (a)""")
r("""    below both. The paper gives no test""","""    below both. Where a range holds several local maxima, the highest is taken. The paper gives no test""")
r("""more than half of its time points having BF > 10. For (a)""","""more than half of its time points having BF > 10 (the registry's threshold). For (a)""")
r("""    are centred on 120, 112, 112 and 100 ms in stats_decoding_interactions.m; the Methods name only
    96 ms for contrast, which is a variant. The trend""","""    are centred on 120, 112, 112 and 100 ms, from stats_decoding_interactions.m and the rule of the
    Methods, which centre the window on the peak of the original feature analysis (Table 1 gives these
    times at 20 Hz). The Methods print only 96 ms for contrast, its 6.67 Hz peak, which is a variant.
    The trend""")
r("""    five have the same direction only.'""","""    five have the same direction only. The 20 Hz figure marks no reliable pairs, so BF > 10 is taken from
    the code, which runs the same test at both rates. The absences reported at 6.67 Hz (colour by contrast,
    and orientation) are shown at 20 Hz and do not decide, as the sentence does not name them.'""")
r("""    2; Figure 6D; Table 1, Behaviour
""","""    2 (the text cites Fig 6C, the legend gives panel D); Figure 6D; Table 1, Behaviour
""")
t=t.rstrip('\n')+"""
checks:
- date: 2026-12-29
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, the code at the commit named above, and the repository's images of Figures
    2 to 6, of the 20 Hz interaction peaks and of the 6.67 Hz searchlight. Every value and interval of
    Table 1, every tolerance and every pair said to be marked in Figure 4 agrees. No statement, quote,
    statistic or expected value was changed. The dataset's data and the result files were not opened.
  - methods-models-orthogonal, recomputed from the stimulus design alone, gives r = -0.0076 (p = .171) and
    r = -0.0073 (p = .189), as printed; no change.
  - Opening comment, added that the paper cites Fig 6C for what panel D shows, that cut-offs for partial
    results not cited to the paper are the registry's, and that the S7 and S8 remark on the 36 contrasts
    has no claim, since these were not said.
  - fig2a-central-occipital, the code passes a neighbour count of 4 while the Methods and legend give 5
    channels with the centre; the criterion now says the Methods decide.
  - fig2a-central-occipital, added that plot_decoding.m indexes the two rates of the searchlight in the
    opposite order to the decoding results, so the printed head maps may be swapped; each rate's own maps
    are used.
  - fig2a-central-occipital, the two channel sets are now said to be the registry's, as the paper names no
    sensors.
  - fig2a-double-peak, the criterion did not say which local maximum to take when a range holds several;
    the highest is taken.
  - disc-prolonged-decoding, the threshold of half the time points in reading (c) is not in the paper; now
    said to be the registry's.
  - s6-interactions-20hz, the 100 ms window for contrast was given to the code alone, but it also follows
    from the Methods' rule of centring on the feature's own peak; reason added.
  - s6-interactions-20hz, added that the 20 Hz figure marks no reliable pairs, so the BF > 10 test is from
    the code, and that the absences seen at 6.67 Hz are shown without deciding.
  - fig6d-neural-behaviour-timing, the source now says that the text cites Fig 6C for panel D.
  - Not settled, fig2a-features-decodable, the text says all four onsets are below 90 ms and Table 1 gives
    92 and 96 ms for orientation; both readings are kept.
  - Not settled, fig2b-two-stages, the paper gives no rule for judging a stage from the map, and its code
    uses two folds where the Methods imply 40; readings and a variant are kept.
  - Not settled, fig3-individual-subjects, the legend's baseline (before the stimulus) and the code's (up
    to 50 ms, with FDR) differ, and "highly reliable" has no count; the counts are the registry's.
  - Not settled, disc-prolonged-decoding and disc-conjunction-shorter, the paper does not say how a duration
    was measured; readings are kept.
  - Not settled, the paper calls the jackknife intervals 95% while the code takes the 5th and 95th percentiles;
    they decide only fig2a-onset-overlap, which names the variant.
  - Not settled, the image files of S1 to S8 Figs were not supplied; the repository's versions were used
    where they exist.
"""
open(p,'w').write(t)
E
python3 $TMPDIR/ed.py && python tools/claims_check.py claims/grootswagers-2024.yaml paper/10.1371-journal.pcbi.1011760.txt; grep -nP "—|\brather\b" claims/grootswagers-2024.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/grootswagers-2024.yaml'));print(all(isinstance(c,str) for c in d['checks'][0]['changes']),len(d['claims']))"; git status --short; git diff --stat; grep -n -A12 "'count'" <(curl -sL -m 40 https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/mvpa/cosmo_meeg_chan_neighborhood.m) | sed -n 1,16p
```

Result: the fetched text is not kept.

**Agent**

**Checker:** `claims/grootswagers-2024.yaml: 33 claims, 29 quotes, 88 statistical values, 0 problems`, both before and after my edits.

**The file is ready for an attempt (`ready: true`).** No statement, quote, statistic, expected value or claim id was changed. I checked the file against:
- the full text and Table 1
- the authors' code at the cited commit
- the repository's images of Figures 2 to 6 and two supplementary figures

I also recomputed the model correlations from the stimulus design alone. They match the paper: r = -.0076, p = .171 and r = -.0073, p = .189. I did not open the dataset's data or the authors' result files.

**Changes by claim**
- **Opening comment:**
  - The Results cite Fig 6C for what panel D shows.
  - Cut-offs for partial results that are not cited to the paper are the registry's.
  - The S7 and S8 legend remark about the 36 contrasts has no claim, because the paper gives no measure for it.
- **`fig2a-central-occipital`:**
  - The Methods and legend (5 channels) decide over the code's neighbour count of 4.
  - The plotting code indexes the two rates in opposite orders, so the printed head maps may be swapped. The criterion now uses each rate's own maps.
  - The two sensor sets are now labelled as the registry's readings.
- **`fig2a-double-peak`:** when a time range holds several local maxima, the highest is taken.
- **`disc-prolonged-decoding`:** the "more than half" threshold is now labelled as the registry's.
- **`s6-interactions-20hz`:**
  - The 100 ms contrast window is now justified from the Methods' rule as well as the code.
  - The BF > 10 test is from the code, because the 20 Hz figure marks no reliable pairs.
  - The absences seen at 6.67 Hz are shown at 20 Hz but do not decide.
- **`fig6d-neural-behaviour-timing`:** the source now notes the panel mis-citation.

**Still open** (the readings or variants stay in the file)
- The text says all four onsets are below 90 ms, but Table 1 gives 92 and 96 ms for orientation.
- The paper gives no rule for judging a "stage" in the time generalisation maps. Its code uses 2 folds where the Methods imply 40.
- For individual participants, the legend and the code use different baselines, and "highly reliable" has no stated count.
- The paper does not say how decoding durations were measured.
- Intervals called 95% are the 5th to 95th percentiles in the code. This affects only `fig2a-onset-overlap`.
- The S1 to S8 image files were not supplied. I viewed the repository's versions of only the 6.67 Hz searchlight and the 20 Hz interaction peaks.

Nothing was committed or pushed.

## End of run

34 turns, 2 minutes, $1.54 at API prices, result: success.
