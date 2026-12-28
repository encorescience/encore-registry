# hjortkjr-2018 · claims · run 52058527131

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
ls -la paper; wc paper/*.txt; ls claims/hjort*; wc docs/protocol.md; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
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
sed -n 1,900p paper/10.1111-ejn.13855.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 901,1616p paper/10.1111-ejn.13855.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1111-ejn.13855.supp-EJN-51-1279-s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/hjortkjr-2018.yaml; grep -n -A8 'hjortkjr' papers/keys.yaml; grep -rl 1158410 --include=*.yaml --include=*.json --include=*.md . | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1111/ejn.13855
title: Cortical oscillations and entrainment in speech processing during working memory load
datasets:
- archive: zenodo
  id: '1158410'
  relation: primary
395:  10.1111/ejn.13855: hjortkjr-2018
396-  10.1111/ejn.13921: shindou-2018
397-  10.1111/epi.18606: hristova-2025
398-  10.1111/jne.13286: bakalar-2023
399-  10.1113/jp272231: kohus-2016
400-  10.1113/jp278016: wang-2019
401-  10.1113/jp290937: liu-2026-synchrony
402-  10.1113/jp291809: glassburn-2026
403-  10.1117/1.nph.12.s1.s14606: bakker-2025
grep: ./.mcp.json: Permission denied
./targets/zenodo.json
./papers/manifest.yaml
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1111-ejn.13855.txt",
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/zenodo-1158410.yaml; grep -n -A25 '1158410' targets/zenodo.json | head -60; grep -n -i 'figure 1\|figure 2\|figure 3\|figure 4\|^## \|^### \|github\|sourceforge\|zenodo' paper/*.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent**

The text is complete. Next I'll look at the TRF code the paper links to.

**Agent calls Bash**

```bash
cd "$TMPDIR"; for u in http://www.ine-web.org/software/decoding https://www.ine-web.org/software/decoding "http://web.archive.org/web/2018/http://www.ine-web.org/software/decoding"; do echo "== $u"; curl -sSL -m 60 -o p.html -w '%{http_code} %{url_effective} %{size_download}\n' "$u" && sed 's/<[^>]*>/ /g' p.html | grep -v '^\s*$' | head -60; grep -oiE 'href="[^"]*(zip|github|decod|\.m)[^"]*"' p.html | sort -u | head -30; done
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

```
== http://www.ine-web.org/software/decoding
200 https://ine-web.org/ 90364
         Real Money Online Casino USA - Best Casino Sites Reviewed by Experts 
    {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": "Real Money Online Casino USA - Best Casino Sites Reviewed by Experts",
        "description": "A practical guide to US online casinos: five state-licensed operators reviewed, plus bonus terms, payment methods, withdrawal times, KYC rules and state availability.",                "publisher": {
            "@type": "Organization",
            "name": "Best Online Casinos",
            "logo": {
                "@type": "ImageObject",
                "url": "/assets/01mafew97sqh4gm99yvyzve63a.svg"
            }
        },
        "datePublished": "2026-12-22",
        "dateModified": "2026-12-22"
    }
     @media (max-width: 768px) {
  main table { display: block; width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch; }
[... 172 more lines not kept]
```

Result: no output.

**Agent**

The linked page's domain has lapsed and now hosts an unrelated site. The 2018 Wayback Machine copy points to the Telluride Decoding Toolbox on GitHub, so I'll read that.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/tdt" && cd "$TMPDIR/tdt" && git clone -q https://github.com/Neuromorphs/telluride-decoding-toolbox . && git log --format='%H %ad %s' --date=short | head -20; git log --before=2018-02-01 -1 --format='AT PAPER: %H %ad' --date=short; git ls-files | grep -iv '\.wav\|\.png' | head -120; grep -rliE 'ridge|lambda|regular|shrink' --include=*.m . | head -40
```

```
4d64f96b4d0ca3932ad56fe2a31558c4b8510c5f 2017-03-24 new tfregression enea
ab8a05a23850fe10a562012b359fcdaa2f9d9000 2017-02-14 Merge pull request #3 from Neuromorphs/new_tf
7e42119bf0e4a38fd71ab2b45591c834bd4ae323 2017-02-14 Added missing vMF function to StateSpace code.
7423992d8af10a2761ffcd07d7cd66f38bef837e 2016-11-21 Merge pull request #2 from Neuromorphs/new_tf
093d0cc5d7faa5485c313ca9473028cb496535f5 2016-11-20 First attempt at a TensorFlow implementation of EEG/MEG Regression.
28838e80a8827b4adf6fabbfe1ee6a2257ceab97 2016-09-17 Merge branch 'master' of https://github.com/Neuromorphs/telluride-decoding-toolbox
8b5008fe0efa400699a2fb06e95f9754a41c2c05 2016-09-17 Adding two files for documenting and testing this CCA implementation.
5ae6a3f8fb94120eba54ad01835c4dc90fa92575 2016-09-12 Added segment and gpu option.
9262cdcceeb3a62182dd9f81c77f8531505a0bfd 2016-07-09 Various cleanups in the testing and documentation.
8bb34d09544e82f3e1c0ec13a38b54bf5af15b8b 2016-03-16 Merge pull request #1 from jenshj/patch-1
8456f540c6cbfb5b04b63eea2087bdbce1d0716c 2016-03-15 Update FindTRF.m
223356966556b4ccdcede4fa9e25e9f92b675951 2016-01-14 Fixed references and names.
2be0ad7484d893a39ab1a65e8e5eed700c3119c7 2016-01-03 Fixed x axis of plot.
697a5289f9c03c2fa7ebd5415bbe251753c11208 2016-01-02 Initial testing code for the Tensorflow decoding routine
32feed8566ff3fa28103edb98ab587e00448da4e 2016-01-02 Test utility routine for the MEG data.
48b06f76e3a311284e2e5511e0d9d46141a26858 2016-01-02 Initial attemp to add Tensorflow decoding to this toolbox.
22cad0ef3d94e0bb3b8f16aa8c8737b1a42c9a3c 2016-01-02 Additional tests.
cd61908fc164c5f498bf7d1eee49b32c05ee91b6 2016-01-02 Fixes from Peter Diehl.
373576ff2a991d9863a098c800b8042591bc5610 2016-01-02 Fixes from Jens Hjortkjaer.
5e7cb386fe725bc8a918658f863767c3e8d35d0a 2016-01-02 Added regularization to the original code.
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/tdt" && cat FindTRF.m LagGenerator.m CreateLoudnessFeature.m; grep -n -i 'FindTRF\|corr\|zscore\|mean' testing/TestDemoData.m | head -40
```

```
function [g,pred] = FindTRF(stimulus, response, Dir, testdata, g, Lags, Method, K, doscale, Valid, seg, gpu)
% FindTRF - Find the temporal response function connecting stimulus and
% response.
% [g,pred] = TRF(stimulus, response, Dir, testdata, g, Lags, Method, K, doscale)
% 
%   Find Temporal Response Function (FindTRF). Performs regression to find g that maps
%   linearly between stimulus and response. The TRF is a function of time lag 
%   between stimulus and response. Dir specifies the direction of the mapping. 
%   Dir =  1 -> forward mapping (predict neural response from stimulus) (encoding) 
%   Dir = -1 -> backward mapping (predict stimulus from neural response) (decoding)
%
%   Forward mapping uses a stimulus in testdata to predict a neural response.
%   Backward mapping uses a response in testdata to reconstruct a stimulus. 
%   Method is the regularization method used to prevent overfitting and K is a 
%   regularization parameter.
% 
%   Inputs:
%      stimulus - Stimulus training set (time x 1 or time x features)
%      response - Neural responses  (time x 1 or time x channels)
% 
[... 487 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,75p claims/alasfour-2024.yaml; ls -t claims | head -3; grep -L '^dataset:' claims/*.yaml | wc -l
```

```
# Claims for Alasfour & Gilja (2024), Front. Hum. Neurosci. 18:1388267, "Consistent
# spectro-spatial features of human ECoG successfully decode naturalistic behavioral states",
# on dandiset 000055 (AJILE12).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-10, protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11169785), in
# paper/10.3389-fnhum.2024.1388267.txt: abstract, Introduction, Methods, Results, figure legends
# (Figures 1 to 7), Table 1, Discussion and Data availability statement. The paper has no
# supplement (PMC lists none, and the text cites none). No PDF was supplied, so the figures
# could not be read; every claim rests on the text and the legends. Values shown only in the
# figures (per-feature accuracies, confidence intervals, the finite chance level, the
# per-participant matrices and curves) are not known here.
#
# Code read. None. The paper links no analysis code and names no software or toolbox.
#
# Data the paper used. Five of the twelve AJILE12 participants (Peterson et al., 2022), 2 male
# and 3 female, numbered 1, 2, 4, 5 and 8 in Table 1, chosen as those with at least 1 h of the
# behaviours of interest, in epilepsy monitoring with ECoG placed for clinical needs.
# Post-surgical days 3 to 7 only. ECoG at 1 kHz, preprocessed as in AJILE12 (median removed,
[... 59 more lines not kept]
```

**Agent**

I've now read the text, the peer-review supplement and the toolbox. Writing the claims file.

**Agent calls Bash**

```bash
cat > "$TMPDIR/gen.py" <<'EOF'
import yaml, textwrap
HEAD = r'''
Claims for Hjortkjaer, Marcher-Rorsted, Fuglsang & Dau (2018), Eur. J. Neurosci.,
"Cortical oscillations and entrainment in speech processing during working memory load",
doi:10.1111/ejn.13855.
Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
2026-12-27, protocol as stated in docs/protocol.md.

Text read. The full text from Europe PMC (PMC7155003, open access JATS), in
paper/10.1111-ejn.13855.txt (abstract, Introduction, Methods, Results, legends of Figures 1 to
4, Discussion, Limitations, data statement), and its one supplied supplement,
EJN-51-1279-s001.pdf, which is the journal's peer review file (reviews and the authors'
responses). The responses describe methods and are cited below as "Response". The text lists
a second supporting file with no name or description; it was not supplied, and no result or
method in the text cites it. No PDF of the article was supplied, so the figures were not seen.
Values shown only in figures (condition means of d', pupil size, power, TRF peaks and
prediction accuracies, and the noise floor) are not known here.

Code read. The Methods link http://www.ine-web.org/software/decoding for the TRF models. That
address now serves an unrelated site. Its Internet Archive copy of 2018-12-28 is the page of the
Telluride Decoding Toolbox and points to github.com/Neuromorphs/telluride-decoding-toolbox,
read at commit 4d64f96b4d0ca3932ad56fe2a31558c4b8510c5f (2017-03-24, the last before the paper).
It is a general toolbox (FindTRF.m, LagGenerator.m, demonstrations). It holds none of this
paper's scripts: not the preprocessing, power, cross-validation, noise floor or statistics.

Data the paper used. 22 healthy volunteers (6 female, 19 to 28 years); pupil size in 15 of
them. Each heard 40 trials, 10 in each cell of a 2 x 2 within-subject design, n-back level
(1-back, 2-back) by noise level (low, 10 dB SNR; high, 0 dB SNR). A trial has a silent baseline,
1.5 s of noise alone, then 45 to 55 s of speech, a list of 30 spoken Danish numbers, in noise.
There are 20 lists, and the same lists serve both n-back levels. EEG: 64 scalp electrodes
(BioSemi, 10/20), two mastoids and EOG, recorded at 512 Hz, analysed at 128 Hz. Button presses
to targets. Speech envelopes. Subjects analysed: 22 for behaviour (df 1,21), 12 for pupil (df
1,11), 19 for all EEG measures (df 1,18). The excluded subjects are not named.
The archive's description of Zenodo 1158410 says that it holds, per subject (N = 22), the aligned
EEG, mastoid and EOG channels and the clean speech envelope for 40 trials at 128 Hz, with a
condition code (1 low noise 1-back, 2 low noise 2-back, 3 high noise 1-back, 4 high noise
2-back). It names no pupil data, button presses, noise or noisy mixture. Whether they are there
is for the author to find.

Method fixed by the paper. Criteria refer to these by number.
M1 Epochs. From 5 s before to 45 s after speech onset, high-pass 0.5 Hz, re-referenced to the
   mean of the two mastoids (one subject with noisy mastoids to the mean of the 64 scalp
   electrodes), 128 Hz (EEG data pre-processing, paragraph 1).
M2 Cleaning. Bad channels found by eye (2.4 +/- 1.9 per subject) and interpolated from nearest
   neighbours. Infomax ICA on the data high-passed at 1 Hz; components judged ocular (most, and
   highly correlated with the EOG), muscle or cardiac removed (6.9 +/- 2.6%, 2 to 7 components)
   and the filter applied to the 0.5 Hz data. Remaining bad trials found by eye and removed, as
   were trials with under 25% of targets detected (7.6 +/- 4.2 trials per subject). Three
   subjects with more than 50% of the data rejected in any condition removed, 19 left, with 8.1
   +/- 1.4 trials per condition (EEG data pre-processing, paragraph 2).
M3 Band power. Theta 4-7 Hz and alpha 8-13 Hz by high-order FIR filters. The sum of the squared
   absolute values in 5 s windows with 90% overlap (0.5 s steps). Each subject's power in each
   trial divided by that subject's average band power over all trials (paragraph 3; the division
   per subject is stated in the Response to Reviewer 1, point 6). Averaged over trials and over
   5-45 s (Figure 3B legend; Response to P11.L10). Theta at AFz, alpha at Oz (Statistical
   analysis).
M4 Cluster test. t-tests of each effect on trial-averaged power at all 64 electrodes, cluster
   alpha P < 0.01, neighbours within 40 mm (on average 7.6 electrodes), summed t per cluster,
   the maximum compared with permutations of the condition labels as in FieldTrip's
   ft_freqstatistics, cluster significant at P < 0.01 (Statistical analysis).
M5 TRF. Forward model from the clean envelope to each electrode, fitted per subject and
   condition by regression with a quadratic penalty, lambda = 2^12 for all subjects, lags 0 to
   400 ms in steps of 7.8 ms (0 to 51 samples at 128 Hz), EEG and envelope standardized to zero
   mean and unit variance. EEG filtered 1-13 Hz (broadband), or 1-3 Hz (delta), 4-7 Hz (theta)
   and 8-13 Hz (alpha), by high-order FIR filters (paragraphs 4 and 5).
M6 Electrodes. FC5, FC3, FC1, FC2, FC4, FC6, F5, F3, F1, F2, F4 and F6 (paragraph 5; called
   frontotemporal there and frontocentral in the Figure 4 legend).
M7 TRF peak. For each subject, the maximum between 100 and 300 ms of the broadband TRF averaged
   over the M6 electrodes, and the time of that maximum (paragraph 5; the average over the 12
   electrodes is stated in the Response to P15.L14).
M8 Prediction accuracy. Leave-one-trial-out within each condition; Pearson's r between the
   predicted and the recorded EEG of the held-out trial, averaged over the M6 electrodes
   (paragraph 5).
M9 Group test. Two-way repeated measures ANOVA, n-back (2) by noise (2), subjects as the random
   factor, one value per subject and condition (Statistical analysis). The threshold is 0.05,
   the largest level marked in the figure legends and the alpha of the paper's Shapiro-Wilk tests.

Details the paper leaves open, with the readings it allows. Criteria refer to these by number.
An outcome that rests on one of them rests on an assumption.
O1 Cleaning by eye. Bad channels, components and trials were chosen by eye and no list is given,
   the three excluded subjects are not named, and the rule on detected targets needs the button
   presses. Readings: (a) the M2 steps with stated automatic rules in place of the eye, set
   without reference to any claim's result so that the counts come near those in M2, and
   subjects excluded by the 50% rule; (b) M1 only, with no rejection and all 22 subjects, as the
   bound on what cleaning does. (a) is the closer to the paper. If the deposited data turn out to
   be cleaned already, they are used as they are.
O2 Power windows. "5-45 s" can mean (a) windows lying wholly inside 5-45 s or (b) windows
   centred from 5 to 45 s, as far as the 45 s epoch allows.
O3 Power normalization. "Normalized globally" can mean (a) one divisor per subject and band at
   each electrode or (b) one divisor per subject and band over all electrodes.
O4 Penalty. "A quadratic penalty term" with lambda = 2^12 can be (a) the first-derivative
   penalty, which FindTRF.m applies when 'Ridge' is given one number and which it attributes to
   Lalor et al. 2006, or (b) the identity (ordinary ridge), which it applies with order 0. In
   both the code adds lambda times the penalty matrix to X'X, not divided by the samples.
O5 Joining trials. The training trials can be (a) concatenated for one fit or (b) fitted one by
   one and the TRFs averaged, as the toolbox's demonstration does. Lambda weighs more in (b).
O6 Averaging r. Pearson's r can be (a) computed per held-out trial and averaged or (b) computed
   once over all held-out predictions joined.
O7 Noise floor. The number of permutations is not given, nor the level at which the chance
   distribution is formed. Readings: (a) the distribution of the group mean r under
   permutation; (b) the pooled distribution of the subjects' r. "Nonmatching" means the envelope
   of another list; the same list occurs under both n-back levels and does not count as
   nonmatching.
Standard choices, not in the paper and said to be such: FIR order (at least three cycles of the
lowest frequency, zero phase), number of permutations (at least 1000), electrode positions from
the BioSemi 64 template. The TRFs use all samples from speech onset to 45 s, as the Methods state
no exclusion for them.
How readings are combined follows docs/protocol.md, Reader, step 3. The main result for the EEG
claims is under O1(a).
'''
AN="M9 on 19 subjects"
EEGT="M1 to M3, readings O1 to O3. "
TRFT="M1, M2 and M5 to M7, readings O1, O4 and O5. "
ENT="M1, M2, M5, M6 and M8, readings O1, O4, O5 and O6. "
SEE=" The group means of the conditions and the effect size are reported either way."
A="repeated measures ANOVA, main effect of "
def st(stat,p,rel=None,test=None,about=None,n=None,corrected=None):
    d={}
    if about:d['about']=about
    d['test']=test
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if corrected:d['corrected']=corrected
    if n:d['n']=n
    return d
C=[]
def c(id,statement,source,quote,criterion,statistics=None,expected=None,**k):
    d=dict(id=id,statement=statement,source=source,quote=quote)
    if statistics:d['statistics']=statistics
    if expected:d['expected']=expected
    d['criterion']=criterion; d.update(k); C.append(d)
N22,N19,N12='22 subjects','19 subjects','12 subjects'
S1='Results, Behavioural performance, paragraph 1; '
Q1='Response accuracy in the n-back task (measured in d’) was significantly lower in the 2-back condition compared to the 1-back task'
DP=("d' per subject and condition is the inverse normal CDF of the hit rate minus that of the false alarm rate "
 "(Behavioural data). A response is a hit from the onset of the target number to the onset of the next number plus 200 ms, "
 "and any other response is a false alarm (Experimental design, paragraph 2). Two details are open. The denominator of the "
 "false alarm rate can be (a) all numbers that are not targets or (b) only the lures, the repetitions to be ignored. "
 "The handling of rates of 0 or 1 is not given; a standard correction is used and said to be one, with a second shown. ")
c('behaviour-dprime-lower-2back',"Sensitivity (d') in the n-back task is lower in the 2-back than in the 1-back condition.",S1+'Figure 2B',Q1,
 DP+"Test M9 on 22 subjects. Reproduced when the main effect of n-back has p < 0.05 with d' lower for 2-back; not reproduced otherwise."+SEE,
 [st('F(1, 21) = 203.77',.001,'<',A+'n-back',n=N22)])
c('behaviour-dprime-no-noise-effect',"Sensitivity (d') is not affected by the level of the background noise.",S1+'Figure 2B',
 Q1+' ... but was not affected by the level of the background noise',
 "A claim of absence, judged on the paper's test. "+DP+"Test M9 on 22 subjects. Reproduced when the main effect of noise has p >= 0.05; not reproduced when p < 0.05."+SEE,
 [st('F(1, 21) = 0.7487',.397,None,A+'noise',n=N22)])
c('behaviour-2back-declines-over-trial','Detection of 1-back targets stays high throughout the trial, while detection of 2-back targets declines as the trial progresses.',
 S1+'Figure 2A','the identification of 1-back targets remained high throughout the trial, whereas the identification of 2-back targets declined as the trial progressed',
 "Percentage of targets detected at their temporal positions in the trial (Behavioural data), grouped as the first, second, third and fourth target of the list (Response, Figure 2), "
 "averaged over subjects for each n-back level. The paper gives no test, so the claim is judged on these group averages, which is what Figure 2A shows. Reproduced when the 2-back "
 "average is lower at the fourth target than at the first, and the 1-back average is above the 2-back average at every position and falls by less from first to fourth. Partially reproduced when "
 "the 2-back average falls but the 1-back part fails; not reproduced when the 2-back average does not fall.")
S2='Results, Influence of WM load on pupil dilations, paragraph 1; '
PU=("Pupil processing as in Methods, Pupil data. Blinks are samples whose absolute diameter exceeds three SD of the mean, interpolated linearly from 350 ms before to 700 ms after; trials with more than 20% "
 "corrupted data dropped, then subjects with more than 50% of trials rejected (three of 15); 25-point moving average; normalized to the mean diameter in the 200 ms before noise onset. ")
PO="Open: the normalization can be (a) division by the baseline or (b) subtraction of it, and time 0 can be (a) speech onset, as in the EEG epochs, or (b) noise onset. "
c('pupil-dilation-time-course','In all conditions the pupil dilates to a peak 5 to 10 s after trial onset and then gradually decreases for the rest of the trial.',S2+'Figure 2C',
 'All WM task conditions evoked a pupil dilation response with a peak 5-10 s after trial onset, followed by a gradual decrease in the remaining duration of the trial',
 PU+PO+"Averaged over trials and subjects for each of the four conditions. Reproduced when, in every condition, the maximum of the average trace falls between 4.5 and 11 s (the reported range with each bound widened by 10%) and "
 "the trace at 45 s is below its maximum with a negative linear slope between the two. Partially reproduced when this holds in some conditions only. The paper gives no test; the slope is the plain measure of the decrease it describes.")
c('pupil-larger-2back','Mean and peak pupil dilation are larger in the 2-back than in the 1-back task.',S2+'Figure 2D',
 'Both the mean and peak pupil dilation were significantly higher for the 2-back task compared to the 1-back task',
 PU+PO+"Mean dilation is over 0-45 s (Results). Peak dilation is the maximum over the trial (Figure 2D legend); it can be (a) taken from each condition's average trace of a subject or (b) taken per trial and averaged. Test M9 on the 12 subjects left. "
 "Reproduced when the main effect of n-back has p < 0.05 with larger dilation for 2-back for both measures; partially reproduced when for one; not reproduced otherwise.",
 [st('F(1, 11) = 17.00',.0017,None,A+'n-back','mean dilation, 0-45 s',N12),st('F(1, 11) = 20.16',.001,'<',A+'n-back','peak dilation',N12)])
c('pupil-no-noise-effect','The level of the background noise has no significant effect on mean or peak pupil dilation.',S2+'Figure 2D',
 'No significant effects of noise level were found on the pupil measures',
 "A claim of absence, judged on the paper's test. "+PU+PO+"Mean over 0-45 s and peak over the trial, as in pupil-larger-2back. Test M9. Reproduced when the main effect of noise has p >= 0.05 for both measures; "
 "partially reproduced when for one; not reproduced when both have p < 0.05.",
 [st('F(1, 11) = 0.31',.58,None,A+'noise','mean dilation',N12),st('F(1, 11) = 0.76',.40,None,A+'noise','peak dilation',N12)])
S3='Results, Influence of WM load on alpha and theta power, paragraph 1; '
c('alpha-oz-decreases-2back','Posterior alpha power (8-13 Hz, electrode Oz) is lower in the 2-back than in the 1-back task.',S3+'Figure 3B',
 'increasing WM load in the more difficult 2-back task compared to the 1-back task was associated with a decrease in posterior alpha power. An ANOVA on trial-averaged alpha power at electrode Oz revealed a main effect of n-back level',
 EEGT+f"Alpha power at Oz, test {AN}. Reproduced when the main effect of n-back has p < 0.05 with lower alpha for 2-back; not reproduced otherwise."+SEE,
 [st('F(1, 18) = 30.15',.001,'<',A+'n-back',n=N19)])
c('alpha-nback-cluster','The decrease in alpha power with n-back level covers a widespread cluster of posterior and central electrodes.',S3+'Figure 3C',
 'Cluster-based permutation analysis revealed a widespread cluster of posterior and central electrodes showing a significant decrease in alpha power with n-back level',
 EEGT+"Cluster test M4 on 2-back minus 1-back alpha power, averaged over noise levels, paired within subject as the design is. The paper does not say whether the thresholds are one-sided or two-sided; two-sided is used, FieldTrip's cluster alpha being per test, and one-sided is shown. "
 "Reproduced when a negative cluster is significant at P < 0.01 and includes both posterior (parietal, parieto-occipital or occipital) and central (C or CP) electrodes. Partially reproduced when a significant negative cluster covers only one of the two. "
 "The number and names of its electrodes are reported.",
 [st(None,.01,'<','cluster-based permutation test on t-statistics',n=N19,corrected='maximum cluster statistic over permutations')])
c('theta-afz-increases-2back','Frontal theta power (4-7 Hz, electrode AFz) is higher in the 2-back than in the 1-back task.',S3+'Figure 3B',
 'Frontal theta power increased at the start of the trial and increased additionally during the 2-back task compared to the 1-back task',
 EEGT+f"Theta power at AFz, test {AN}. Reproduced when the main effect of n-back has p < 0.05 with higher theta for 2-back; not reproduced otherwise."+SEE+" The Response (Reviewer 2, point 3) refers to Fz for the first submission; the published analysis uses AFz.",
 [st('F(1, 18) = 10.88',.004,None,A+'n-back',n=N19)])
c('theta-rises-at-trial-start','Frontal theta power rises at the start of the trial and stays high for the rest of it.',S3+'Figure 3A; Discussion, Dynamics of alpha and theta power and pupil dilations during WM load, paragraph 2',
 'An initial increase in theta power was observed in the beginning of the trials ... In the remaining parts of the trial, theta power remained high',
 EEGT+"The normalized theta trace at AFz in 5 s windows, averaged over trials and subjects for each n-back level (Figure 3A legend). The paper gives no test and no window for the start; the Response (Reviewer 1, point 3) puts the rise in the first ~10 s. "
 "The first window can be (a) the one starting at speech onset or (b) the one centred on it. Reproduced when, for both n-back levels, the first window is below both the window ending at or centred on 10 s and the mean over 5-45 s. Partially reproduced when for one level or one comparison only.")
c('theta-no-clusters','Across all electrodes, trial-averaged theta power shows no significant cluster.',S3+'Figure 3C',
 'Examining the trial-averaged theta power across all electrode sites revealed no significant clusters',
 "A claim of absence, judged on the paper's test. "+EEGT+"Cluster test M4 on theta power for the effect of n-back and the effect of noise, both of which the Statistical analysis section names. Two-sided, as in alpha-nback-cluster. "
 "Reproduced when neither effect has a cluster at P < 0.01; not reproduced when one does. The smallest cluster P is reported.")
for b,e,F,p in (('alpha','Oz','1.90',.18),('theta','AFz','0.29',.60)):
    c(f'{b}-no-noise-effect',f'The level of the background noise has no significant effect on {b} power at {e}.',S3+'Figure 3B',
     'No significant effects of the background noise level were observed on either alpha ... or theta ... power changes',
     f"A claim of absence, judged on the paper's test. "+EEGT+f"{b.capitalize()} power at {e}, test {AN}. Reproduced when the main effect of noise has p >= 0.05; not reproduced when p < 0.05."+SEE,
     [st(f'F(1, 18) = {F}',p,None,A+'noise',n=N19)])
c('no-2back-specific-decline-in-power-or-pupil','The decline over the trial seen in 2-back performance has no counterpart specific to the 2-back task in theta power, alpha power or pupil size.',
 'Discussion, Dynamics of alpha and theta power and pupil dilations during WM load, paragraph 1; Figures 2C and 3A',
 'a similar pattern specific to the high-load condition was not reflected in either the EEG band power or the pupil responses. In the EEG theta or alpha power (Fig. 3 A), we did not find similar patterns of change throughout the trial',
 "The paper reads this off the traces of Figures 2C and 3A and names no test, measure or threshold, so the procedure is open. The measures are fixed (M3 for power at AFz and Oz, Pupil data for pupil size). What the text allows is a comparison between n-back levels of the change "
 "over the trial, as (a) the linear slope over 5-45 s or (b) the last minus the first quarter of 5-45 s, tested between levels with the paper's M9. Reproduced when no measure falls more in 2-back than in 1-back at p < 0.05. The outcome rests on an assumption whichever reading is used.")
S4='Results, Influence of WM load on speech envelope entrainment, paragraph 1; '
c('trf-late-positive-peak','In all conditions the TRF to the speech envelope has a late positive peak at about 170 ms.',S4+'Figure 4A to 4C',
 'In all conditions, we observed a late (~ 170 ms) positive peak in the TRF amplitudes',
 TRFT+"The broadband TRF averaged over the M6 electrodes and over subjects, for each condition. The peak time is the maximum between 100 and 300 ms. The reported time can be read as (a) the peak of the TRF averaged over the four conditions or (b) the mean over subjects and conditions of the individual latencies. "
 "Reproduced when each condition's average TRF has a positive local maximum inside 100-300 ms and the time is within tolerance under one reading. Partially reproduced when the peak is there but the time is not.",
 expected=dict(quantity='latency of the late positive TRF peak',value=170,tolerance=17,unit='ms'))
Q4='For the higher noise level, the peak latency increased ... and the peak amplitude decreased'
for i,w,verb,F,p,r in (('latency','latency','longer','20.43',.001,'<'),('amplitude','amplitude','smaller','12.95',.002,None)):
    c(f'trf-peak-{i}-noise',f'The {w} of the late TRF peak is {verb} at the higher noise level.',S4+'Figure 4C',Q4,
     TRFT+f"Test {AN}, on peak {w}. Reproduced when the main effect of noise has p < 0.05 with {verb} {w} in high noise; not reproduced otherwise."+SEE,
     [st(f'F(1, 18) = {F}',p,r,A+'noise',n=N19)])
c('trf-peak-no-nback-effect','The n-back level changes neither the amplitude nor the latency of the late TRF peak significantly.',S4+'Figure 4C',
 'No significant changes in peak amplitude ... or latency ... were found for the change in n-back level',
 "A claim of absence, judged on the paper's test. "+TRFT+f"Test {AN}. Reproduced when the main effect of n-back has p >= 0.05 for both measures; partially reproduced when for one; not reproduced when both have p < 0.05."+SEE,
 [st('F(1, 18) = 0.80',.381,None,A+'n-back','peak amplitude',N19),st('F(1, 18) = 0.84',.371,None,A+'n-back','peak latency',N19)])
S5='Results, Influence of WM load on speech envelope entrainment, paragraph 2; '
c('entrainment-topography','Broadband prediction accuracy, averaged over conditions, is high over the frontotemporal electrodes.',S5+'Figure 4D',
 'the average prediction correlation across experimental conditions was high over frontotemporal electrodes',
 ENT+"Broadband (1-13 Hz) r at each of the 64 electrodes, averaged over conditions and subjects. The paper gives no test or cut-off for high; the comparison here is with the rest of the scalp map it shows. Reproduced when the mean over the M6 electrodes exceeds the mean over the other 52; not reproduced otherwise. "
 "The electrodes with the highest r are listed.")
c('broadband-entrainment-decreases-nback','Broadband (1-13 Hz) speech envelope entrainment is lower in the 2-back than in the 1-back task.',S5+'Figure 4E',
 'The prediction values were found to decrease with increasing n-back level',
 ENT+f"Broadband r, test {AN}. Reproduced when the main effect of n-back has p < 0.05 with lower r for 2-back; not reproduced otherwise."+SEE,
 [st('F(1, 18) = 10.68',.005,'<',A+'n-back',n=N19)])
c('broadband-entrainment-decreases-noise','Broadband (1-13 Hz) speech envelope entrainment is lower at the higher noise level.',S5+'Figure 4E',
 'The prediction values were found to decrease with increasing n-back level ... and increasing noise level',
 ENT+f"Broadband r, test {AN}. Reproduced when the main effect of noise has p < 0.05 with lower r in high noise; not reproduced otherwise."+SEE,
 [st('F(1, 18) = 10.54',.005,None,A+'noise',n=N19)])
c('broadband-entrainment-interaction','N-back level and noise level interact in their effect on broadband entrainment, with a larger effect of noise in the 1-back than in the 2-back condition.',S5+'Figure 4E',
 'Analysis of prediction correlations between WM conditions revealed a significant interaction between n-back level and noise level ... the effect of the background noise was found to be larger in the 1-back condition than in the 2-back condition',
 ENT+f"Broadband r, test {AN}. Reproduced when the interaction has p < 0.05 and low minus high noise is larger for 1-back than for 2-back; not reproduced otherwise."+SEE,
 [st('F(1, 18) = 6.02',.025,None,'repeated measures ANOVA, n-back by noise interaction',n=N19)])
S6='Results, Influence of WM load on speech envelope entrainment, paragraph 3; Figure 4E'
c('band-entrainment-above-noise-floor','Prediction accuracy is above the noise floor in the delta and theta bands but not in the alpha band.',S6,
 'The prediction correlations were only above the noise floor in the delta and theta band, but not in the alpha band',
 ENT+"Delta, theta and alpha r, each against the 97.5th percentile of the chance distribution from envelopes of nonmatching speech sequences (Methods, paragraph 5), readings O7. The paper does not say whether the comparison is (a) of the mean over the four conditions or (b) of each condition. "
 "Reproduced when delta and theta are above the floor and alpha is not. Partially reproduced when delta and theta are above it and alpha is too, or when only one of delta and theta is above it. Not reproduced when neither is.")
for b,F1,p1,r1,F2,p2 in (('delta','16.75',.001,'<','5.91',.026),('theta','4.95',.039,None,'7.10',.016)):
    c(f'{b}-entrainment-decreases-noise',f'{b.capitalize()}-band speech envelope entrainment is lower at the higher noise level.',S6,
     'Increasing the background noise level reduced prediction correlations in the delta band ... and in the theta band',
     ENT+f"{b.capitalize()} r, test {AN}. Reproduced when the main effect of noise has p < 0.05 with lower r in high noise; not reproduced otherwise."+SEE,
     [st(f'F(1, 18) = {F1}',p1,r1,A+'noise',n=N19)])
    c(f'{b}-entrainment-decreases-nback',f'{b.capitalize()}-band speech envelope entrainment is lower in the 2-back than in the 1-back task.',S6,
     'Increased WM load in the n-back task also decreased entrainment in both the theta band ... and the delta band',
     ENT+f"{b.capitalize()} r, test {AN}. Reproduced when the main effect of n-back has p < 0.05 with lower r for 2-back; not reproduced otherwise."+SEE,
     [st(f'F(1, 18) = {F2}',p2,None,A+'n-back',n=N19)])
c('clean-envelope-predicts-better-than-noisy','EEG is predicted less well from the envelope of the noisy speech mixture than from the envelope of the clean speech.',
 'Results, Influence of WM load on speech envelope entrainment, paragraph 4',
 'Prediction accuracies based on the noisy speech envelopes were significantly lower than for the envelope of the clean signals',
 ENT+"The same TRF analysis with the envelope of the mixture presented to the listener, extracted as the clean one was (gammatone filterbank, Hilbert envelope to the power 0.3, resampled, averaged over channels; Speech stimuli, paragraph 3). This needs the mixture or the noise of each trial, as the noise differed on every trial. "
 "Paired t-test of clean against noisy r. The paper gives neither the degrees of freedom nor the pairs. Readings: (a) one value per subject, averaged over the four conditions; (b) one value per subject and condition; (c) one value per subject, high noise only. The band is taken as broadband, the paper's main analysis. "
 "Reproduced when p < 0.05 with lower r for the noisy envelope; not reproduced otherwise.",
 [st('t = 4.93',.001,'<','paired t-test')])

class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
head='\n'.join(('# '+l).rstrip() for l in HEAD.strip('\n').split('\n'))
body=yaml.dump(dict(schema_version=2,paper='doi:10.1111/ejn.13855',claims=C),Dumper=D,sort_keys=False,allow_unicode=True,width=96)
open('claims/hjortkjr-2018.yaml','w').write(head+'\n'+body)
print(len(C),sum('statistics' in x for x in C),sum('criterion' in x for x in C),sum('quote' in x for x in C))
EOF
python "$TMPDIR/gen.py" && python tools/claims_check.py claims/hjortkjr-2018.yaml paper/10.1111-ejn.13855.txt
grep -nE '—|–|[Rr]ather' claims/hjortkjr-2018.yaml; awk 'length>105' claims/hjortkjr-2018.yaml | head; git status --short; sed -n 118,190p claims/hjortkjr-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

My indentation override was inverted, so I'll fix that and re-check.

**Agent calls Bash**

```bash
sed -i 's/super().increase_indent(flow,True)/super().increase_indent(flow,False)/' "$TMPDIR/gen.py" && python "$TMPDIR/gen.py" && python tools/claims_check.py claims/hjortkjr-2018.yaml paper/10.1111-ejn.13855.txt
grep -nE '—|–|[Rr]ather' claims/hjortkjr-2018.yaml; ls -la scripts | head -3; sed -n 104,150p claims/hjortkjr-2018.yaml; sed -n '/id: trf-late/,/id: trf-peak-amp/p' claims/hjortkjr-2018.yaml
python - <<'E'
import yaml;d=yaml.safe_load(open('claims/hjortkjr-2018.yaml'))
print([type(s['p']).__name__ for c in d['claims'] for s in c.get('statistics',[])], sum(len(c.get('statistics',[])) for c in d['claims']))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/hjortkjr-2018.yaml` with 28 claims. The checker finds no problems, and every quote and p-value is in the text. I did not commit anything.

**Text read**
- **Main text:** full text from Europe PMC (PMC7155003), including Methods, Results, figure legends and Discussion.
- **Supplement:** the one supplied file is the journal's peer review file. The authors' responses in it settle some methods, such as per-subject power normalization and taking the TRF peak on the 12-electrode average.
- **Dataset:** I read only the title and description on Zenodo, not the data.
- **Code:** the paper's link now leads to an unrelated casino site. An archived 2018 copy points to the Telluride Decoding Toolbox, which I read at commit `4d64f96`. It is a general toolbox and holds none of this paper's own scripts.

**Counts**

| | Claims |
|---|---|
| Total | 28 |
| With a quote | 28 |
| With a criterion | 28 |
| With statistics | 20 (23 entries) |
| With an expected value | 1 (TRF peak at about 170 ms) |

**Details the paper leaves open, with the readings named**
- **EEG cleaning by eye, three excluded subjects not named:** automatic rules set to approach the paper's counts, or no rejection with all 22 subjects.
- **Power from 5 to 45 s:** windows wholly inside that span, or windows centred in it.
- **Power normalization:** per electrode, or over all electrodes.
- **TRF penalty (lambda = 2^12):** first derivative, or plain ridge.
- **Combining training trials:** joined for one fit, or fitted singly and averaged.
- **Prediction accuracy (Pearson's r):** per trial then averaged, or over all held-out data at once.
- **Noise floor:** distribution of the group mean, or pooled over subjects; condition mean, or each condition.
- **d' false alarm rate:** over all non-targets, or lures only. The correction for rates of 0 or 1 is not given.
- **Pupil:** baseline divided or subtracted; time zero at speech or noise onset; peak from the average trace or per trial.
- **Theta rise at trial start:** first window starting at speech onset, or centred on it.
- **TRF peak time (170 ms):** from the average TRF, or the mean of individual latencies.
- **Clean against noisy envelope t-test:** three possible pairings, as no degrees of freedom are given.
- **Cluster test:** one-sided or two-sided is not stated. The criterion uses two-sided and shows one-sided.
- **Claims with no test in the paper:** the 2-back performance decline, the pupil time course, the theta rise, the entrainment topography, and the lack of a matching 2-back decline in power or pupil. The last has no stated procedure at all, so its outcome will rest on an assumption.

**Missing from what I had**
- **Article PDF:** not supplied, so values shown only in figures are unknown.
- **Second supporting file:** the text lists one without a name or description. Nothing in the paper cites it, so I did not stop for it.
- **Possible gaps in the dataset:** its description names no pupil data, button presses or noisy audio. The behaviour, pupil and noisy-envelope claims may therefore be untestable, which is for the author to establish.

I left out the paper's check that rejected trials did not differ between conditions, because it is a data-quality check and depends on rejection by eye.

## End of run

18 turns, 3 minutes, $1.96 at API prices, result: success.
