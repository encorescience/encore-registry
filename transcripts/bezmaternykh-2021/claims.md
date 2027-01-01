# bezmaternykh-2021 · claims · run 52939359548

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls paper claims | head -50; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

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

Result: not kept, because it reads the paper's text.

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
cat papers/datasets/bezmaternykh-2021.yaml; cat tools/claims_check.py; ls schemas; ls -la paper; ls papers | head; grep -ln "^  datasets:" claims/*.yaml | head -3; cat schemas/claims* | head -250
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1155/2021/8846097
title: 'Brain Networks Connectivity in Mild to Moderate Depression: Resting State fMRI Study with Implications
  to Nonpharmacological Treatment'
datasets:
- archive: openneuro
  id: ds003007
  relation: primary
- archive: openneuro
  id: ds002748
  relation: primary
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
[... 375 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1155-2021-8846097.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 250,420p schemas/claims.schema.json; grep -il "ICA\b.*template\|resting.state network.*template\|template.*network" claims/*.yaml | head; grep -n -i "supplement\|github" paper/*.txt | head
for d in ds002748 ds003007; do curl -s -m 30 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' --data "{\"query\":\"{dataset(id:\\\"$d\\\"){latestSnapshot{tag description{Name} readme}}}\"}" | head -c 3500; echo; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
from math import sqrt
try:
    from scipy import stats
except ImportError: stats=None
print(stats is not None)
P=lambda t,df: 2*stats.t.sf(abs(t),df) if stats else None
for n,a,s,b,u,t,p in [("1-9",-.09,.27,.14,.32,-2.93,.005),("1-16",.52,.19,.35,.38,2.59,.012),("2-20",.04,.32,.21,.30,-2.13,.037),("5-8",.15,.36,.37,.38,-2.32,.023),("5-17",.13,.29,-.02,.35,1.89,.066),("9-16",-.12,.21,.07,.29,-2.97,.004),("11-13",.03,.37,.23,.30,-2.34,.022),("11-17",.04,.30,.18,.34,-2.13,.037)]:
    sp=sqrt((20*s*s+50*u*u)/70)*sqrt(1/21+1/51); w=sqrt(s*s/21+u*u/51)
    print(n,"student %.2f welch %.2f printed %.2f %s p70=%s"%((a-b)/sp,(a-b)/w,t,p,P(t,70)))
if stats:
  for n,t,p in [(15,2.21,.044),(15,3.75,.002),(15,2.58,.022),(15,-2.34,.035),(14,3.71,.003),(14,2.61,.022),(14,2.44,.03),(14,2.48,.028),(14,2.21,.046),(8,2.35,.051),(8,3.53,.01),(8,2.39,.049),(8,2.85,.026),(8,2.5,.04),(6,3,.03),(6,3.35,.02),(6,3.26,.022)]: print(n,t,p,round(P(t,n-1),4))
  for r in (.273,.296):
    print(r,[(n,round(P(r*sqrt((n-2)/(1-r*r)),n-2),4)) for n in range(62,73)])
  print([ (n,round(stats.t.ppf(.975,n-1)/sqrt(n),3)) for n in (21,51,15,14,8,6)])
E
```

```
False
1-9 student -2.89 welch -3.11 printed -2.93 0.005 p70=None
1-16 student 1.95 welch 2.52 printed 2.59 0.012 p70=None
2-20 student -2.14 welch -2.09 printed -2.13 0.037 p70=None
5-8 student -2.27 welch -2.32 printed -2.32 0.023 p70=None
5-17 student 1.73 welch 1.87 printed 1.89 0.066 p70=None
9-16 student -2.72 welch -3.10 printed -2.97 0.004 p70=None
11-13 student -2.40 welch -2.20 printed -2.34 0.022 p70=None
11-17 student -1.64 welch -1.73 printed -2.13 0.037 p70=None
```

**Agent calls Bash**

```bash
sed -n 1,75p claims/lahijanian-2024.yaml; grep -n "data:" claims/lahijanian-2024.yaml | sort | uniq -c | head
for u in http://mialab.mrn.org/software/fnc https://trendscenter.org/software/fnc/ https://trendscenter.org/trends/software/fnc/index.html; do echo "== $u"; curl -sL -m 30 -o $TMPDIR/p.html -w '%{http_code} %{url_effective}\n' $u; sed 's/<[^>]*>/ /g' $TMPDIR/p.html | tr -s ' \n' | head -c 2500; grep -oi 'href="[^"]*\(zip\|pdf\|fnc\)[^"]*"' $TMPDIR/p.html | sort -u | head; done
```

```
# Claims for Lahijanian, Aghajan & Vahabi (2024), Sci. Rep., "Auditory gamma-band entrainment
# enhances default mode network connectivity in dementia patients", doi:10.1038/s41598-024-63727-z,
# on OpenNeuro ds005048.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC11161471, open access JATS), in
# paper/10.1038-s41598-024-63727-z.txt, with Methods, legends and Discussion, and the
# supplement (MOESM1, PDF, Supplementary Tables 1 and 2). No PDF of the paper was supplied, so
# Figures 1 to 4 were read from the image files on the publisher's site. Values said below to be
# read from a figure are approximate and are never used as expected values.
#
# Code read. None. The paper links no analysis code. It names EEGLAB with DIPFIT (Methods, EEG
# recording and preprocessing; Source (dipole) localization), BrainNet Viewer, and "Makoto's
# preprocessing pipeline" (its reference 62), a public wiki page
# (eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline). About the first 200,000 of its 251,513
# characters were consulted, through a page summary, for the values in O1; the page is a living
# document and may differ from the version the authors used.
#
# Seen of the dataset. Its title ("40Hz Auditory Entrainment") and the registry's own archive
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
from math import sqrt,gamma,pi
def P(t,v,N=20000):
    t=abs(t);c=gamma((v+1)/2)/(sqrt(v*pi)*gamma(v/2));h=t/N
    s=sum((1 if i in(0,N) else 4 if i%2 else 2)*(1+(i*h)**2/v)**(-(v+1)/2) for i in range(N+1))*h/3*c
    return 1-2*s
def q(v):
    a,b=0,20
    for _ in range(40):
        m=(a+b)/2
        if P(m,v,400)>.05:a=m
        else:b=m
    return a
for t,p in [(2.93,.005),(2.59,.012),(2.13,.037),(2.32,.023),(1.89,.066),(2.97,.004),(2.34,.022)]: print(t,p,round(P(t,70),4),round(P(t,65),4))
for n,t,p in [(15,2.21,.044),(15,3.75,.002),(15,2.58,.022),(15,2.34,.035),(14,3.71,.003),(14,2.61,.022),(14,2.44,.03),(14,2.48,.028),(14,2.21,.046),(8,2.35,.051),(8,3.53,.01),(8,2.39,.049),(8,2.85,.026),(8,2.5,.04),(6,3,.03),(6,3.35,.02),(6,3.26,.022)]: print(n,t,p,round(P(t,n-1),4))
for r in (.273,.296): print(r,[(n,round(P(r*sqrt((n-2)/(1-r*r)),n-2),4)) for n in range(62,73)])
print([(n,round(q(n-1)/sqrt(n),3)) for n in (21,51,15,14,8,6)])
for r,n in[(.625,14),(.598,14),(.63,14),(.637,14),(.674,14),(.677,14),(.949,5),(.9,5),(.615,11),(.64,11),(.646,11),(.627,11),(.615,10),(.627,10),(.64,10),(.646,10),(.672,10),(.672,11),(.716,10),(.734,10),(.774,10)]: print(r,n,round(P(r*sqrt((n-2)/(1-r*r)),n-2),4))
E
```

```
2.93 0.005 0.0046 0.0047
2.59 0.012 0.0117 0.0118
2.13 0.037 0.0367 0.037
2.32 0.023 0.0233 0.0235
1.89 0.066 0.0629 0.0632
2.97 0.004 0.0041 0.0042
2.34 0.022 0.0221 0.0224
15 2.21 0.044 0.0443
15 3.75 0.002 0.0022
15 2.58 0.022 0.0218
15 2.34 0.035 0.0346
14 3.71 0.003 0.0026
14 2.61 0.022 0.0216
14 2.44 0.03 0.0298
14 2.48 0.028 0.0276
14 2.21 0.046 0.0457
8 2.35 0.051 0.0511
8 3.53 0.01 0.0096
8 2.39 0.049 0.0482
8 2.85 0.026 0.0247
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 30 https://trendscenter.org/software/fnc/ -o p.html
python3 -I - p.html <<'E'
import re,sys,html
t=open(sys.argv[1],errors='replace').read()
t=re.sub(r'(?s)<(script|style)\b.*?</\1>',' ',t)
print(set(re.findall(r'href="([^"]*(?:zip|\.pdf|\.m\b|github|nitrc|gift)[^"]*)"',t)))
x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
for m in re.finditer(r'(?i)\blag\b|functional network connectivity|filter',x): print(m.start(),x[max(0,m.start()-150):m.start()+250]);print('--')
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/g; cat > $TMPDIR/g/gen.py <<'E'
import textwrap,sys
HEAD = '''Claims for Bezmaternykh, Melnikov, Savelov et al. (2021), Neural Plasticity, "Brain Networks
Connectivity in Mild to Moderate Depression: Resting State fMRI Study with Implications to
Nonpharmacological Treatment", doi:10.1155/2021/8846097, on OpenNeuro ds002748 and ds003007.
Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
2026-12-31, protocol as stated in docs/protocol.md.
'''
HEAD = '''# Claims for the paper doi:10.1155/2021/8846097, "Brain Networks Connectivity in Mild to Moderate
# Depression: Resting State fMRI Study with Implications to Nonpharmacological Treatment", on
# OpenNeuro ds002748 (study 1) and ds003007 (study 2).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC7822653, open access JATS), in
# paper/10.1155-2021-8846097.txt, with the Methods, the legends of Figures 1 to 4 and Tables 1 to
# 11. The text mentions no supplement. No PDF was supplied and the figures were not seen; every
# number used here is printed in the text or a table. Table numbers below follow the order of the
# tables in the text file, which agrees with the citations in the Results.
#
# Code read. None. The paper links no analysis code. It names SPM12, GIFT 3.0a, the FNC toolbox
# (mialab.mrn.org/software/fnc) and SPSS 21. The FNC address now leads to a page at
# trendscenter.org that describes the toolbox in two sentences, with no code, manual or
# default values (visited 2026-12-31).
#
# Seen of the datasets. The title and readme of each on OpenNeuro, nothing else. ds002748
# (snapshot 1.0.5) is described as 51 subjects with mild depression and 21 healthy controls;
# ds003007 (snapshot 1.0.1) as two sessions in three groups (no treatment, CBT, NFB). Both say 100
# scans a session, TR 2.5 s, 25 slices. The paper cites no version of either (Data Availability).
#
# Data the paper used (Methods 2.1, 2.2, 2.4; Table 1).
# Study 1. 21 healthy controls (HC; 6 M, 15 F; age 33.8 +/- 8.5) and 51 patients with mild or
# moderate depression, one with dysthymia (DEP-51; 13 M, 38 F; age 33.1 +/- 9.5). BDI 4.6 +/- 4.5
# against 20.7 +/- 10.0; ZSRDS 32.1 +/- 5.9 against 46.4 +/- 7.0; MADRS 26.7 +/- 4.4 in patients.
# Study 2. 29 of the 51 patients, scanned twice. No treatment (NT) 15, 2 to 3 months apart;
# treatment (TR) 14, before and after, of whom 8 had cognitive behavioral therapy (CBT) and 6 fMRI
# neurofeedback (NFB). BDI and ZSRDS were taken twice in all groups, MADRS twice in the treatment
# groups only; some post-course scores are missing (Methods 2.4).
# Images. 3 T Philips Ingenia, T2*-weighted EPI, voxel 2 x 2 x 5 mm, TR 2500 ms, TE 35 ms, eyes
# closed, 6 minutes; T1-weighted 3D TFE at 1 mm.
#
# Method fixed by the paper. Criteria refer to these by number.
# M1 Participants. Study 1, 21 HC and 51 DEP. Study 2, both sessions of 15 NT and 14 TR (Table 1).
# M2 Preprocessing (Methods 2.3). First five volumes discarded; SPM12 with default settings, in
#    the order motion correction, slice timing, normalization to MNI at 2 mm, 8 mm Gaussian
#    smoothing.
# M3 ICA (Methods 2.3). Group spatial ICA in GIFT 3.0a, Infomax with ICASSO, intensity
#    normalization, 20 components for study 1 and 17 for study 2, each participant's time
#    courses by GICA back-reconstruction.
# M4 Component selection (Methods 2.3). The spatial correlation of each group map with grey matter,
#    white matter and CSF masks; components correlating with white matter or CSF more than with
#    grey matter are dropped. IC14 of study 1 was dropped on visual inspection (Table 2 note).
# M5 Naming (Methods 2.3; Tables 2 and 5). Spatial correlation with the FMRIB resting state maps
#    (fmrib.ox.ac.uk/datasets/brainmap+rsns), and with the Stanford functional ROIs
#    (findlab.stanford.edu/functional_ROIs.html) where no strong FMRIB match is found. These are
#    outside data, so every claim that needs a named component is `with_inputs`.
# M6 The paper's components, by which a new ICA's components are matched to its IC numbers. The
#    numbers themselves are arbitrary. Values are the template correlations of Tables 2 and 5;
#    anatomy is from the Discussion (4.1 to 4.3).
#    Study 1. IC1 DMN 0.69 (posterior cingulate and precuneus); IC2 right frontoparietal 0.69; IC5
#    medial visual 0.82; IC8 audial 0.62; IC9 left frontoparietal 0.76; IC10 lateral visual 0.46,
#    occipital pole 0.40; IC11 Stanford ventral DMN 0.48 (superior precuneus); IC13 executive
#    control 0.62, Stanford dorsal DMN 0.43 (bilateral, mostly medial, prefrontal); IC16 DMN 0.57
#    (whole DMN, with bilateral temporo-parietal junction and medial prefrontal cortex); IC17
#    Stanford language 0.43; IC20 cerebellum 0.37.
#    Study 2. IC1 medial visual 0.78; IC3 occipital pole 0.36; IC5 audial 0.69; IC7 right
#    frontoparietal 0.71; IC9 lateral visual 0.59; IC10 DMN 0.75 (posterior cingulate and
#    precuneus); IC11 executive control 0.64 (medial prefrontal and anterior cingulate); IC12 DMN
#    0.31, left frontoparietal 0.29 (left frontal, left temporo-parietal, part of posterior
#    cingulate); IC13 sensorimotor 0.66 (paracentral lobule); IC14 no match (supplementary motor
#    area); IC15 left frontoparietal 0.75; IC16 DMN 0.39 (precuneus and temporo-parietal
#    junction); IC17 no match (superior parietal).
#    Which of IC1 and IC16 of study 1 is which follows from Discussion 4.3, paragraph 2 (IC1 is the
#    posterior cingulate/precuneus node, IC16 the whole-DMN component). The places of IC13, IC14
#    and IC17 of study 2 follow from Discussion 4.2, paragraphs 1, 2, 3 and 6, read with Table 6.
# M7 Connectivity (FC) (Methods 2.3). For each participant and pair, the correlation of the two
#    time courses at the time shift that maximizes its absolute value (FNC toolbox, Lag-Shift
#    algorithm), keeping its sign.
# M8 Tests (Methods 2.3). Student's t-test for independent samples between groups (HC minus DEP),
#    for paired samples between sessions (pre minus post), Spearman correlation with depression
#    scores (SPSS 21). Two-tailed (table notes), p < 0.05, no correction (Limitations).
# M9 Motion control, study 1 only (Methods 2.3). The Pearson correlation of each component's time
#    course with each of the 6 rigid-body motion parameters, per participant. A participant's value
#    for a pair is left out when either component correlates at 0.4 or higher with any of them; the
#    t-test is repeated. The paper kept 85.8% of the data units.
#
# Details the paper leaves open, with the readings it allows. The first listed is the one the
# text best supports, where it supports one. An outcome that differs between readings rests on
# an assumption.
# O1 Exclusions. "One patient's data were excluded because of head movement and another's due to
#    prominent MR artifacts" (Methods 2.3). (a) 51 is the number left after this, as Tables 1 and 3
#    print N = 51; (b) 51 is the number before it, 49 analysed. Reading (b) can be run only if the
#    two can be identified. The 2 mm and 2 degree limits may be (a) displacement from the reference
#    volume or (b) the range over the run.
# O2 Preprocessing. SPM12 has no default slice order, and none is given. (a) The order the
#    dataset's own metadata give; if none, (b) sequential ascending and (c) interleaved.
#    Normalization is (a) through the anatomical image, which the paper calls the reference, or
#    (b) of the functional images directly.
# O3 ICA settings. ICASSO's number of runs, the data reduction steps, the version of
#    back-reconstruction and the form of intensity normalization are not given. (a) GIFT 3.0a
#    defaults; no other value has support in the text. Study 2 has one set of 17 components, so
#    both sessions of all 29 patients enter one ICA. The random start is a standard choice, but
#    the result can depend on it, so it is run under the protocol's seeds.
# O4 Tissue rule. Neither the masks nor the treatment of sign is given. (a) Signed correlations,
#    as the words "more than" read; (b) absolute correlations. Neither reproduces Table 2 fully.
#    IC6, IC12 and IC19 were rejected although their signed grey matter value is the largest, and
#    IC17 was accepted although its absolute white matter value (0.19) exceeds its grey matter
#    value (0.15). The components of M6 are used for the pair claims whatever this rule gives.
# O5 Matching. The paper gives no rule for two components that match one description, or one that
#    matches none. (a) The best template correlation, with the anatomy of M6 deciding between
#    candidates; (b) template correlation alone. IC14 and IC17 of study 2 have no template, so
#    only the anatomy can find them.
# O6 Lag and filter. The largest time shift, the step (whole TRs or finer) and any temporal filter
#    or detrending before the correlation are not given. (a) The defaults of the FNC toolbox, if a
#    copy can be had; else (b) shifts up to 1 TR and (c) up to 2 TR, in whole TRs and unfiltered,
#    since the paper mentions neither interpolation nor filtering. The bounds in (b) and (c) are
#    not the paper's. Zero shift is shown as a variant only, as the Methods say a shift was used.
# O7 Scale of FC. (a) Raw coefficients, as the paper speaks of correlation coefficients and never
#    of a transformation; (b) Fisher z.
# O8 Variances. The Methods say Student's t-test. (a) Equal variances; (b) Welch. The printed means
#    and SDs give t = 1.95 under (a) and 2.52 under (b) for pair 1-16 (printed 2.59), and -2.72 and
#    -3.10 for 9-16 (printed -2.97), so unequal variances may have been used where they differed.
# O9 Motion correlation. (a) The absolute correlation with a motion parameter; (b) the signed one.
# O10 Score correlations. Which participants lack scores is not given. (a) All who have both values
#    a test needs. For study 1 the N is not stated; the printed p-values fit about 66
#    (computed here). Changes are post minus pre for FC and score, from "BDI score increase was
#    negatively related to initial FC" (Results, paragraph 5) and the reading of a positive
#    baseline correlation as a negative relation to treatment success (Discussion 4.3, paragraph
#    2). p-values are (a) from the t approximation, which the printed stars fit; (b) exact
#    permutation, shown for the groups of 4 to 6.
#
# Tolerances. The mean FC values carry the half-width of the 95% confidence interval of the mean,
# computed here from the printed SD and N (t quantile x SD / sqrt N), as the paper's own
# uncertainty; 10% of a value near zero would be meaningless. Other values carry 10%.
#
# Places where the paper disagrees with itself (the tables are followed).
# - Table 3 lists eight pairs. Seven are significant with all cases; 5-17 is significant only after
#   the motion exclusion, which the text does not mention.
# - The printed means and SDs of 11-17 with all cases (0.04 +/- 0.30, 0.18 +/- 0.34) give t near
#   -1.7, not the printed -2.13.
# - Discussion 4.2, paragraph 3 says occipital pole to superior parietal FC increased in no
#   treatment; Table 6 (0.16 to -0.01) and the end of the same paragraph say it decreased.
# - Discussion 4.2, paragraph 2 says the intergroup results show decreased DMN-ECN FC in
#   depression; Table 3, Discussion 4.1 and the Conclusions say increased.
# - Discussion 4.1, paragraph 4 calls DMN to left frontoparietal the only pair related to
#   depression score; Table 4 has two such pairs, 1-9 and 9-16, both of that kind.
'''
Q={21:.455,51:.281,15:.554,14:.577,8:.836,6:1.049}
out=[]
def wrap(key,txt,ind=2):
    txt=" ".join(txt.split()); assert ": " not in txt and " #" not in txt,(key,txt); assert '—' not in txt or key=='quote'
    return textwrap.fill(f"{key}: {txt}",98,initial_indent=" "*ind,subsequent_indent=" "*(ind+2),break_long_words=False,break_on_hyphens=False)
def claim(id,statement,source,criterion,quote=None,inferred=None,stats=(),exp=(),dep=(),ds=(1,),data='with_inputs'):
    L=[f"- id: {id}",wrap('statement',statement),wrap('source',source)]
    if quote: L.append(wrap('quote',quote))
    else: L.append(wrap('inferred',inferred))
    if stats:
        L.append("  statistics:")
        for s in stats:
            for i,(k,v) in enumerate(s.items()):
                L.append(("  - " if i==0 else "    ")+(f'{k}: "{v}"' if k=='p_relation' else f"{k}: {v}"))
    if exp:
        L.append("  expected:")
        for q,v,t,*u in exp:
            L+= [f"  - quantity: {q}",f"    value: {v}",f"    tolerance: {t}"]
            if u: L.append(f"    unit: {u[0]}")
    L.append(wrap('criterion',criterion)); L.append(f"  data: {data}")
    if dep: L.append("  depends_on:"); L+=[f"  - {d}" for d in dep]
    L.append("  datasets:"); L+=[f"  - openneuro-{ {1:'ds002748',2:'ds003007'}[d]}" for d in ds]
    out.append("\n".join(L))
NOTIN="Table 3 only; no sentence of the paper states this pair's result."
# study 1
claim('s1-components',
 'In study 1 the minimal description length criterion gave 20 independent components, of which 11 met the criterion of grey matter prevalence, giving 55 pairs.',
 'Methods 2.3, paragraph 2; Results, paragraph 1; Table 2',
 '''M1 to M4 on study 1. The number of components is estimated with the minimal description length criterion (Methods 2.3, paragraph 2), then 20 are extracted whatever the estimate, and the accepted ones are counted; the pairs follow from the count. Reproduced when both numbers are within tolerance under one reading of O2 to O4; partially reproduced when one is. Also reported, without bearing on the outcome, how many of the 11 accepted components of M6 have a counterpart and its template correlation beside the value in Table 2.''',
 quote='In study 1, 11 of 20 components suited criterion of grey matter prevalence (see Table 2 ), which led to 55 pairs.',
 exp=[('number of components by minimal description length, study 1',20,2,'components'),('grey matter components accepted, study 1',11,1.1,'components')])
claim('s1-seven-pairs-five-after-motion',
 'Of the 55 pairs in study 1, seven differ between depressed and healthy participants at p < 0.05 uncorrected, and five of the seven still differ after motion-correlated data are excluded.',
 'Results, paragraph 1; Table 3; Figure 1',
 '''M1 to M9 over all pairs of accepted components. Count the pairs with p < 0.05 with all cases, and those of them that keep p < 0.05 after M9. Reproduced when both counts are within tolerance under one reading of O4 and O6 to O9; partially reproduced when one is. The count expected by chance, 5% of the pairs tested, and the share of data units M9 keeps (85.8% in the paper) are reported beside them.''',
 quote='Seven pairs demonstrated intergroup differences significant at p < 0.05 (see Table 3 ). After exclusion of motion-correlated data, five of them still featured significant differences',
 exp=[('pairs differing at p < 0.05, all cases',7,.7,'pairs'),('of those, pairs still differing after motion exclusion',5,.5,'pairs')],dep=['s1-components'])
S1=[
('1-9','s1-dmn-lfr-ic1-ic9','posterior cingulate/precuneus DMN component (IC1) and the left frontoparietal network (IC9)',-.09,.27,.14,.32,-2.93,.005,-2.88,.005,'posterior cingulate/precuneus and multinode DMN component are overconnected with left fronto-parietal areas','Discussion 4.1, paragraph 3; '),
('1-16','s1-within-dmn-ic1-ic16','two DMN components (IC1 and IC16)',.52,.19,.35,.38,2.59,.012,2.34,.023,'The first result is decreased within-DMN FC in depressed group, with one component of the pair suiting classical DMN topography','Discussion 4.1, paragraph 1; '),
('9-16','s1-dmn-lfr-ic9-ic16','left frontoparietal network (IC9) and the multinode DMN component (IC16)',-.12,.21,.07,.29,-2.97,.004,-3.31,.002,'posterior cingulate/precuneus and multinode DMN component are overconnected with left fronto-parietal areas','Discussion 4.1, paragraph 3; '),
('11-13','s1-dmn-ecn-ic11-ic13','superior precuneus DMN component (IC11) and the bilateral frontal, mostly executive control component (IC13)',.03,.37,.23,.30,-2.34,.022,-2.27,.027,'superior precuneus is hypersynchronized with bilateral frontal component related mostly to ECN','Discussion 4.1, paragraph 3; '),
('5-8','s1-visual-audial-ic5-ic8','medial visual network (IC5) and the audial network (IC8)',.15,.36,.37,.38,-2.32,.023,-2.50,.015,'The last result is an overconnectivity of medial visual cortex with audial cortex in depression.','Discussion 4.1, paragraph 5; '),
('2-20','s1-rfr-cerebellum-ic2-ic20','right frontoparietal network (IC2) and the cerebellar network (IC20)',.04,.32,.21,.30,-2.13,.037,-1.99,.051,None,''),
('11-17','s1-dmn-language-ic11-ic17','superior precuneus DMN component (IC11) and the language network (IC17)',.04,.30,.18,.34,-2.13,.037,-1.97,.055,None,''),
('5-17','s1-visual-language-ic5-ic17','medial visual network (IC5) and the language network (IC17)',.13,.29,-.02,.35,1.89,.066,2.96,.005,None,''),
]
for pr,id,nm,a,s,b,u,t1,p1,t2,p2,q,src in S1:
    d='lower' if a>b else 'higher'
    lo,hi=('HC','DEP') if a<b else ('DEP','HC')
    st=f'FC between the {nm} is {d} in depressed than in healthy participants (mean {b} against {a}'
    if p1<.05 and p2<.05:
        st+='), and the difference remains after motion-correlated data are excluded.'
        cr=f'''Reproduced when the mean is {d} in DEP than in HC with p < 0.05 both with all cases and after M9, and both all-cases means are within tolerance. Partially reproduced when the mean is {d} in DEP with p < 0.05 with all cases but either other part fails.'''
    elif p1<.05:
        st+='), but not significantly so once motion-correlated data are excluded, so the paper counts it as related to motion.'
        cr=f'''Reproduced when the mean is {d} in DEP than in HC with p < 0.05 with all cases, both all-cases means are within tolerance, and the test after M9 gives p of 0.05 or more. Partially reproduced when the mean is {d} in DEP with p < 0.05 with all cases but either other part fails.'''
        if pr=='11-17': cr+=' The printed means and SDs do not give the printed t (see the opening comment), so the notes say which of them the result is nearer to.'
    else:
        st+='), not significantly with all cases but significantly after motion-correlated data are excluded.'
        cr=f'''Reproduced when, after M9, the mean is {d} in DEP than in HC with p < 0.05, the test with all cases gives p of 0.05 or more, and both all-cases means are within tolerance. Partially reproduced when the mean is {d} in DEP with p < 0.05 after M9 but either other part fails.'''
    claim(id,st,src+f'Table 3, row {pr}'+('; Figure 1' if p1<.05 and p2<.05 else ''),
     'M1 to M9 on study 1, with the components matched by M6. '+cr+' Not reproduced otherwise. Readings O1 to O3 and O5 to O9.',
     quote=q,inferred=NOTIN,
     stats=[dict(about='HC against DEP, all cases',test='Student\'s t-test for independent samples',statistic=f't = {t1}',p=p1,n='21 HC and 51 DEP'),
            dict(about='HC against DEP, cases correlated below 0.4 with motion parameters',test='Student\'s t-test for independent samples',statistic=f't = {t2}',p=p2)],
     exp=[('mean FC, HC, all cases',a,round(Q[21]*s,2),'correlation coefficient'),('mean FC, DEP, all cases',b,round(Q[51]*u,2),'correlation coefficient')],dep=['s1-components'])
claim('s1-dmn-lfr-most-discriminating','The pairs of DMN with the left frontoparietal network separate depressed from healthy participants more strongly than any other pair.',
 'Discussion 4.1, paragraph 4; Table 3, rows 1-9 and 9-16; Conclusions',
 '''M1 to M8 over all pairs of accepted components, all cases, ranked by the p-value of the between-group t-test. The sentence speaks of one pair of networks, which two component pairs represent (1-9 and 9-16). Readings are (a) the smallest p-value belongs to 1-9 or 9-16; (b) 1-9 and 9-16 have the two smallest, as in Table 3 (0.004 and 0.005). Reproduced when (a) or (b) holds with FC higher in DEP. Readings O4 to O8.''',
 quote='Note that DMN–left frontoparietal network is the pair discriminating between healthy and depressed people to the highest degree',dep=['s1-dmn-lfr-ic1-ic9','s1-dmn-lfr-ic9-ic16'])
SP='Spearman correlation'
claim('s1-zsrds-dmn-lfr-combined','Over healthy and depressed participants together, FC of both pairs of DMN with the left frontoparietal network (1-9 and 9-16) is weakly and positively correlated with the ZSRDS depression score, while the other three pairs that survive motion control are not.',
 'Results, paragraph 2; Table 4',
 '''M1 to M8 on study 1, HC and DEP together; Spearman correlation of FC with baseline ZSRDS for the five pairs of Table 4. Reproduced when 1-9 and 9-16 are positive with p < 0.05 and within tolerance and 1-16, 5-8 and 11-13 have p of 0.05 or more. Partially reproduced when at least one of 1-9 and 9-16 is positive with p < 0.05 but another part fails. Readings O1 to O3, O5 to O7 and O10. Whether motion-correlated data were left out of this test is not said; (a) all cases, (b) after M9.''',
 quote='FC in two pairs was demonstrated to be slightly positively correlated with ZSRDS scores in combined group of healthy and depressed participants (see Table 4 ).',
 stats=[dict(about='pair 1-9 with ZSRDS',test=SP,statistic='r = 0.273',p=.026),dict(about='pair 9-16 with ZSRDS',test=SP,statistic='r = 0.296',p=.016)],
 exp=[('Spearman r, pair 1-9 with ZSRDS',.273,.027),('Spearman r, pair 9-16 with ZSRDS',.296,.03)],dep=['s1-components'])
claim('s1-no-correlation-within-groups','Within the depressed group alone and within the healthy group alone, FC of these pairs is not significantly correlated with depression scores.',
 'Results, paragraph 2; Table 4 note',
 '''A claim of absence, judged on the paper's test. M1 to M8 on study 1; Spearman correlation of FC with baseline ZSRDS for the five pairs of Table 4, in DEP and in HC separately, threshold p < 0.05 uncorrected (Table 4 note). Reproduced when none of the ten tests is significant, not reproduced when any is; every coefficient is given. Whether BDI and MADRS were also tried is not said, as Table 4 shows ZSRDS only; they are shown as variants.''',
 quote='No significant results were found in separate groups.',dep=['s1-components'])
# study 2
claim('s2-components','In study 2 the minimal description length criterion gave 17 independent components, of which 13 were accepted as grey matter ones, giving 78 pairs.',
 'Methods 2.3, paragraph 2; Results, paragraph 3; Table 5',
 '''M1 to M4 on study 2. The number of components is estimated with the minimal description length criterion, then 17 are extracted whatever the estimate, and the accepted ones are counted; the pairs follow from the count. Reproduced when both numbers are within tolerance under one reading of O2 to O4; partially reproduced when one is. Also reported, without bearing on the outcome, how many of the 13 accepted components of M6 have a counterpart and its template correlation beside the value in Table 5.''',
 quote='In study 2, 13 of 17 components were considered as grey matter ones (see Table 5 ), so 78 pairs were tested.',
 exp=[('number of components by minimal description length, study 2',17,1.7,'components'),('grey matter components accepted, study 2',13,1.3,'components')],ds=(2,))
N={'nt':(15,'no treatment group'),'tr':(14,'combined treatment group'),'cbt':(8,'CBT group'),'nfb':(6,'neurofeedback group')}
P={'3-17':'occipital pole network (IC3) and the superior parietal component (IC17)','7-11':'right frontoparietal network (IC7) and the executive control network (IC11)','7-17':'right frontoparietal network (IC7) and the superior parietal component (IC17)',
'10-12':'DMN component of posterior cingulate and precuneus (IC10) and the mixed DMN and left frontoparietal component (IC12)','10-14':'DMN (IC10) and the supplementary motor component (IC14)',
'1-3':'medial visual network (IC1) and the occipital pole network (IC3)','5-13':'audial network (IC5) and the sensorimotor network (IC13)','11-16':'executive control network (IC11) and the precuneus and temporo-parietal DMN component (IC16)',
'14-16':'supplementary motor component (IC14) and the DMN (IC16)','15-17':'left frontoparietal network (IC15) and the superior parietal component (IC17)','5-11':'audial network (IC5) and the executive control network (IC11)','13-14':'sensorimotor (IC13, paracentral lobule) and supplementary motor (IC14) components'}
D='Discussion 4.2, paragraph '
RF=('Right fronto-parietal network diminishes its coupling with other ECN areas and also with superior parietal region in no treatment group.',D+'1')
VIS=('FC within visual system (between occipital pole and medial visual cortex) grows during any treatment course (marginally significantly in CBT group).',D+'3')
AUD=('Strength of a few connections of auditory system, namely, to SMN and ECN, increases in CBT.',D+'4')
ECN=('FC in this pair grows posttreatment in combined group and in NFB group','Discussion 4.3, paragraph 3')
LF=('Left fronto-parietal network also decreases FC with superior parietal component.',D+'1')
SMA=('In treatment groups, DMN FC increases to supplementary motor area and to frontal ECN, with coupling to SMN driven by CBT and to ECN by NFB.',D+'2')
S2=[('nt','3-17',.16,.30,-.01,.36,2.21,.044,('Occipital pole–superior parietal FC at baseline is related to treatment success of CBT ... coupling in this pair decreases over time',D+'3')),
('nt','7-11',.31,.12,-.02,.33,3.75,.002,RF),('nt','7-17',.31,.16,.09,.26,2.58,.022,RF),
('nt','10-12',.45,.15,.31,.18,2.21,.044,('connectivity in the 10-12 pair even more decreases in no treatment condition','Discussion 4.3, paragraph 2')),
('nt','10-14',-.49,.17,-.34,.22,-2.34,.035,None),
('tr','1-3',.17,.40,.50,.22,-3.71,.003,VIS),('tr','5-13',.43,.33,.55,.27,-2.61,.022,None),('tr','11-16',.14,.36,.37,.22,-2.44,.030,ECN),('tr','14-16',-.01,.34,.19,.25,-2.48,.028,SMA),('tr','15-17',.25,.3,-.01,.35,2.21,.046,LF),
('cbt','1-3',.30,.38,.53,.28,-2.35,.051,VIS),('cbt','5-11',.36,.32,.54,.24,-3.53,.010,AUD),('cbt','5-13',.45,.30,.61,.15,-2.39,.049,AUD),('cbt','14-16',-.07,.39,.22,.26,-2.85,.026,SMA),('cbt','15-17',.28,.35,-.13,.38,2.50,.040,LF),
('nfb','1-3',.01,.39,.47,.14,-3.00,.030,VIS),('nfb','11-16',-.10,.17,.28,.26,-3.35,.020,ECN),('nfb','13-14',.30,.26,-.04,.42,3.26,.022,('a decrease of FC within sensorimotor system is detected after neurofeedback course, namely, between components representing paracentral lobule and supplementary motor cortex',D+'6'))]
for g,pr,a,s,b,u,t,p,q in S2:
    n,gn=N[g]; up=b>a; x,y=pr.split('-')
    v='rises' if up else 'falls'
    when='from the first to the second scan' if g=='nt' else 'from before to after treatment'
    st=f'In the {gn}, FC between the {P[pr]} {v} {when} (mean {a} to {b})'
    if pr=='10-14': st+=', a weakening of a negative correlation'
    st+= ', short of significance (p = 0.051).' if p>.05 else '.'
    w='higher' if up else 'lower'
    if p<.05: cr=f'Reproduced when the second mean is {w} than the first with p < 0.05 in the paired t-test and both means are within tolerance. Partially reproduced when it is {w} with p < 0.05 but a mean is outside tolerance. Not reproduced otherwise.'
    else: cr=f'The paper calls this marginally significant and gives no bound for that. Reproduced when the second mean is {w} than the first, both means are within tolerance and the paired t-test gives p of 0.05 or more. Partially reproduced when it is {w} but another part fails. Not reproduced when it is not {w}.'
    fig='Figure 2' if g=='nt' else 'Figure 3'
    tab=f'Table 6, {gn}, row {pr}'
    claim(f's2-{g}-ic{x}-ic{y}',st,(q[1]+'; ' if q else '')+tab+('; '+fig if p<.05 else ''),
      f'M1 to M8 on study 2, with the components matched by M6; the {n} patients of the group. '+cr+' Readings O2, O3 and O5 to O7.',
      quote=q and q[0],inferred='Table 6 only; no sentence of the paper states this result for this pair and group.',
      stats=[dict(test='Student\'s t-test for paired samples',statistic=f't = {t}',p=p,n=f'{n} patients')],
      exp=[(f'mean FC, first scan',a,round(Q[n]*s,2),'correlation coefficient'),(f'mean FC, second scan',b,round(Q[n]*u,2),'correlation coefficient')],dep=['s2-components'],ds=(2,))
claim('s2-decrease-untreated-increase-treated','FC changes in the no treatment group are mostly decreases and those in the treatment groups mostly increases, and no pair changes in both.',
 D+'7; Table 6',
 '''M1 to M8 on study 2, over all pairs of accepted components, taking the pairs with p < 0.05 in NT and in the combined treatment group ("treatment groups as a whole"). Reproduced when more than half of the NT pairs fall, more than half of the TR pairs rise, and no pair is in both sets. Partially reproduced when one of the first two holds. In Table 6, 4 of 5 fall in NT and 4 of 5 rise in TR. A pair with a negative correlation that weakens, as 10-14, can be read as (a) a rise in the signed coefficient, as in Figure 2's legend, or (b) a fall in strength. "Mostly" is read as more than half, since the paper gives no bound. Readings O2 to O7.''',
 quote='dynamics in a no treatment group are mostly decreasing of FC, and in treatment groups, they are related primarily to the increasing of FC. Certain IC pairs are not crossing over between these conditions.',dep=['s2-components'],ds=(2,))
def corr(id,st,src,q,rows,n,extra='',pn=None):
    # rows: pair, kind, scale, r, stars
    stats=[];exp=[]
    for pr,k,sc,r,stars in rows:
        ab=f'pair {pr}, {k} FC with {sc} change'
        stats.append(dict(about=ab,test=SP,statistic=f'r = {r}',p=.01 if stars==2 else .05,p_relation='<',n=n[sc] if isinstance(n,dict) else n))
        exp.append((f'Spearman r, {ab}',r,round(abs(r)*.1,3)))
    if len(rows)==1: cr='Reproduced when the coefficient has the printed sign with p < 0.05 and is within tolerance. Partially reproduced when it has the sign and p < 0.05 but is outside tolerance. Not reproduced otherwise.'
    else: cr=f'Reproduced when all {len(rows)} coefficients have the printed sign with p < 0.05 and are within tolerance. Partially reproduced when at least one has the printed sign with p < 0.05. Not reproduced when none does.'
    claim(id,st,src,'M1 to M8 on study 2, with the components matched by M6; Spearman correlation over the patients of the group with the scores needed. '+cr+' Readings O2, O3, O5 to O7 and O10.'+extra,quote=q,stats=stats,exp=exp,dep=['s2-components'],ds=(2,))
R4='Results, paragraph 4; ';R5='Results, paragraph 5; '
small=' With so few patients a rank correlation takes few values, so the notes give the N and the exact permutation p-value.'
corr('s2-nt-change-correlations','In the no treatment group, the change in FC of pair 1-3 (medial visual and occipital pole) is positively and that of pair 5-11 (audial and executive control) negatively correlated with the change in ZSRDS score.',
 R4+'Table 7','1-3 and 5-11 changes were correlated with ZSRDS scores\' dynamics in no treatment group positively and negatively, respectively (see Table 7 ).',
 [('1-3','change in','ZSRDS',.625,1),('5-11','change in','ZSRDS',-.674,2)],'14 patients')
corr('s2-nt-baseline-correlations','In the no treatment group, higher baseline FC of pairs 5-11 and 10-12 goes with a larger increase (less improvement) in ZSRDS, and higher baseline FC of pairs 3-17, 7-11 and 14-16 with a smaller increase (more improvement) in BDI.',
 R5+'Table 7','In no treatment group, ZSRDS score change was positively correlated with 5-11 and 10-12 pairs baseline FC, while BDI score increase was negatively related to initial FC in 3-17, 7-11, and 14-16 pairs.',
 [('5-11','baseline','ZSRDS',.701,2),('10-12','baseline','ZSRDS',.63,1),('3-17','baseline','BDI',-.637,1),('7-11','baseline','BDI',-.677,2),('14-16','baseline','BDI',-.598,1)],'14 patients')
corr('s2-cbt-baseline-correlation','In the CBT group, higher baseline FC of pair 3-17 (occipital pole and superior parietal) goes with a smaller increase (more improvement) in ZSRDS.',
 R5+'Table 8','In psychotherapy group, 3-17 initial FC was negatively linked to ZSRDS score change.',[('3-17','baseline','ZSRDS',-.949,1)],'5 patients',small)
claim('s2-cbt-no-change-correlations','In the CBT group, no change in FC is correlated with the change in depression scores.',R4+'Table 8',
 '''A claim of absence, judged on the paper's test. M1 to M8 on study 2, CBT patients with scores at both times (N = 5 in Table 8); Spearman correlation of the change in FC with the change in BDI, ZSRDS and MADRS, p < 0.05. The pairs are "pairs mentioned in dynamic comparisons" (Results, paragraph 4), the 12 pairs of Table 6. Reproduced when none is significant, not reproduced when any is; every coefficient is given, with the N. Table 8 prints one row only, so which scales were tried is not shown.''',
 quote='Psychotherapy group featured no such correlations',dep=['s2-components'],ds=(2,))
nn={'ZSRDS':'4 to 6 patients (Table 9)','MADRS':'4 to 6 patients (Table 9)'}
corr('s2-nfb-change-correlations','In the neurofeedback group, changes in FC of pairs 1-3 and 5-13 are positively correlated with the change in ZSRDS, and those of pairs 3-17 and 7-17 negatively with the change in MADRS.',
 R4+'Table 9','in neurofeedback group, 1-3 and 5-13 FC changes were positively related to ZSRDS score dynamics, and 3-17 and 7-17 were negatively correlated with MADRS score changes (see Tables 8 and 9 ).',
 [('1-3','change in','ZSRDS',1,2),('5-13','change in','ZSRDS',.9,1),('3-17','change in','MADRS',-1,2),('7-17','change in','MADRS',-1,2)],nn,small)
corr('s2-nfb-baseline-correlations','In the neurofeedback group, baseline FC of pair 1-3 is negatively correlated with the change in ZSRDS, and with the change in MADRS baseline FC is correlated negatively for pair 5-11 and positively for pair 10-12.',
 R5+'Table 9','In neurofeedback group, 1-3 start FC was negatively associated with ZSRDS score dynamics, while MADRS change was inversely correlated with 5-11 baseline FC and positively with 10-12 FC.',
 [('1-3','baseline','ZSRDS',-.9,1),('5-11','baseline','MADRS',-1,2),('10-12','baseline','MADRS',1,2)],nn,small)
corr('s2-tr-change-correlations','In the combined treatment group, the change in FC of pair 1-3 is positively correlated with the changes in BDI and ZSRDS, that of pair 5-11 positively with ZSRDS, and that of pair 10-12 (within DMN) negatively with MADRS.',
 R4+'Table 10','1-3 changes were associated positively with BDI and ZSRDS score dynamics, while 5-11 to ZSRDS only; 10-12 changes were related inversely to MADRS scores changes in combined treatment groups (see Table 10 ).',
 [('1-3','change in','BDI',.615,1),('1-3','change in','ZSRDS',.774,2),('5-11','change in','ZSRDS',.64,1),('10-12','change in','MADRS',-.734,1)],'10 to 11 patients (Table 10)')
corr('s2-tr-baseline-correlations','In the combined treatment group, weaker baseline FC of pair 10-12 (within DMN) goes with more improvement on MADRS and ZSRDS, and stronger baseline FC of pair 7-17 with more improvement on MADRS.',
 R5+'Table 10','In combined treatment group, 7-17 coupling was inversely related to MADRS score change and 10-12 was positively correlated to estimates of MADRS and ZSRDS.',
 [('7-17','baseline','MADRS',-.672,1),('10-12','baseline','MADRS',.716,1),('10-12','baseline','ZSRDS',.646,1)],'10 to 11 patients (Table 10)')
claim('s2-dmn-ecn-unrelated-to-outcome','Neither the baseline FC of the DMN and executive control pair 11-16 nor its change is related to clinical change.','Discussion 4.3, paragraph 3; Tables 9 and 10, which list no 11-16 row',
 '''A claim of absence, judged on the paper's test. M1 to M8 on study 2; Spearman correlations of baseline FC and of the change in FC of pair 11-16 with the changes in MADRS, BDI and ZSRDS, in the combined treatment group and the neurofeedback group, where the pair changes, p < 0.05 uncorrected. Reproduced when none is significant, not reproduced when any is; every coefficient is given, with its N. The other two groups are shown as variants.''',
 quote='neither its baseline score, nor its changes predict clinical outcomes',dep=['s2-components'],ds=(2,))
claim('s2-untreated-mostly-improve','Most patients in the no treatment group improved spontaneously on their depression scores.','Discussion 4.3, paragraph 2',
 '''Scores of the NT patients at both times (Methods 2.4, BDI and ZSRDS; 14 patients in Table 7). A patient improves on a scale when the second score is lower. The paper gives no count and no rule. Readings are (a) more than half improve on BDI and more than half on ZSRDS; (b) more than half improve on both scales; (c) more than half improve on at least one. Reproduced when (a) or (b) holds; partially reproduced when only (c) does. No imaging is used.''',
 quote='most people from no treatment group spontaneously improved on their depression estimates',ds=(2,),data='dataset')
claim('s2-symptoms-improve-both-conditions','Depression symptoms improved over time both without treatment and with it.','Discussion 4.3, paragraph 4',
 '''Scores at both times (Methods 2.4), BDI and ZSRDS in NT; BDI, ZSRDS and MADRS in the combined treatment group. The paper reports no test or post-course scores. Reproduced when the mean score over patients with both values is lower at the second time on every scale in both groups; partially reproduced when that holds for some scales in both groups, or for every scale in one. The mean change with its 95% confidence interval is reported for each. No imaging is used.''',
 quote='yet symptoms improved over time, so both no treatment and treatment condition were not deleterious',ds=(2,),data='dataset')
claim('two-pairs-shared-between-studies','Matched by the spatial correlation of their maps, only two component pairs differ between groups in study 1 and also change over time in study 2; pair 1-16 matches 10-12 (within DMN) and pair 11-13 matches 11-16 (DMN and executive control).',
 'Results, paragraph 6; Table 11; Figure 4',
 '''Spatial correlation of the group maps of the study 1 components with those of study 2 (Results, paragraph 6), after matching each to its IC number by M6. Significant pairs are those with p < 0.05 with all cases and after M9 in study 1, and with p < 0.05 in any group of study 2 (Table 6). Reproduced when the pairs in both sets are exactly 1-16 with 10-12 and 11-13 with 11-16, and the four map correlations are within tolerance. Partially reproduced when at least one of the two is in both sets. IC16 of study 1 matches IC12 and IC16 of study 2 equally in Table 11 (r = 0.41 each); the paper takes IC12, and the other is shown as a variant. Whether the maps were thresholded before correlating is not said; (a) unthresholded, (b) at t = 2, the threshold the Methods use for component composition. Readings O2, O3 and O5 to O9.''',
 quote='Only two pairs of components were identified both in first and second parts of study: 1-16 (10-12 in dynamics test) and 11-13 (11-16 in dynamics test)'.replace(': ',' ... '),
 exp=[('map correlation, study 1 IC1 with study 2 IC10',.85,.085),('map correlation, study 1 IC16 with study 2 IC12',.41,.041),('map correlation, study 1 IC11 with study 2 IC16',.57,.057),('map correlation, study 1 IC13 with study 2 IC11',.63,.063)],
 dep=['s1-components','s2-components'],ds=(1,2))
claim('no-result-survives-correction','None of the FC results of either study would reach significance after correction for multiple comparisons.','Limitations; Conclusions; Methods 2.1, paragraph 2',
 '''A claim of absence. The paper applied no correction; the one it names is Bonferroni, p < 0.0009 uncorrected in study 1 (Methods 2.1, paragraph 2), which is 0.05/55. M1 to M8 over all pairs of accepted components. Reproduced when no between-group test in study 1 has p < 0.05/55, no paired test in study 2 has p < 0.05/78 within a group, and no correlation of Tables 4 and 7 to 10 has a p-value below the same bound for its study; not reproduced when any does. The smallest p-value of each family is given. Rank correlations of exactly 1 or -1 in groups of 4 to 6 are judged on the exact permutation p-value, since the t approximation gives them p = 0, and are reported apart. With another number of accepted pairs the bound is 0.05 over that number.''',
 quote='Corrections for multiple comparisons were not implemented, and none of the results mentioned would reach corrected significance level.',dep=['s1-components','s2-components'],ds=(1,2))
open(sys.argv[1],'w').write(HEAD+"schema_version: 2\npaper: doi:10.1155/2021/8846097\nclaims:\n"+"\n".join(out)+"\n")
E
python3 $TMPDIR/g/gen.py claims/bezmaternykh-2021.yaml && python tools/claims_check.py claims/bezmaternykh-2021.yaml paper/10.1155-2021-8846097.txt
grep -n -i "rather\|—" claims/bezmaternykh-2021.yaml; sed -n 165,330p claims/bezmaternykh-2021.yaml; git status --short
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))['claims']
ids={c['id'] for c in d}
print(len(d),[sum(k in c for c in d) for k in('quote','inferred','statistics','expected','criterion')],[x for c in d for x in c.get('depends_on',[]) if x not in ids],[c['id'] for c in d if 'inferred' in c])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/g && python3 - <<'E'
s=open('gen.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("supplementary motor cortex',D+'6')","supplementary motor cortex',D+'5')")
r("D+'7; Table 6'","D+'6; Table 6'")
r("4.2, paragraphs 1, 2, 3 and 6,","4.2, paragraphs 1, 2, 3 and 5,")
r("'Methods 2.3, paragraph 2; Results, paragraph 1; Table 2'","'Methods 2.3, paragraphs 2 and 3; Results, paragraph 1; Table 2'")
r("'Methods 2.3, paragraph 2; Results, paragraph 3; Table 5'","'Methods 2.3, paragraphs 2 and 3; Results, paragraph 3; Table 5'")
r("which is 0.05/55. M1","which is 0.05/55. It gives no bound for study 2 or for the correlations, so the same rule, 0.05 over the number of pairs, is applied to them here. M1")
open('gen.py','w').write(s)
E
cd 
python3 $TMPDIR/g/gen.py claims/bezmaternykh-2021.yaml && python tools/claims_check.py claims/bezmaternykh-2021.yaml paper/10.1155-2021-8846097.txt
awk 'length>99' claims/bezmaternykh-2021.yaml; grep -n -A45 "id: s2-nt-ic3-ic17\|id: s2-cbt-ic1-ic3\|id: s2-nfb-change" claims/bezmaternykh-2021.yaml; tail -75 claims/bezmaternykh-2021.yaml; rm -r $TMPDIR/g $TMPDIR/p.html
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/bezmaternykh-2021.yaml` with 46 claims. The quote checker reports 0 problems across 41 quotes and 58 statistical values. Nothing is committed.

## Text read
- **Paper:** I read the PubMed Central full text (PMC7822653), including the Methods, all figure legends and Tables 1 to 11. The text mentions no supplement. No PDF was supplied, so I did not see the figures, but every number used is printed in the text or a table.
- **Code:** the paper links no analysis code. The FNC toolbox address now leads to a short description with no code, manual or default values.
- **Datasets:** I read only the title and readme of each on OpenNeuro. Study 1 is ds002748 and study 2 is ds003007.

## Claims

| | Count |
|---|---|
| Claims | 46 |
| With a quote | 41 |
| Marked `inferred` (table only) | 5 |
| With statistics | 34 |
| With expected values | 38 |
| With a criterion | 46 |

- **Datasets:** 14 claims rest on ds002748, 30 on ds003007 and 2 on both.
- **Outside data:** 44 claims are `with_inputs`, because naming components needs the FMRIB and Stanford network maps. The two on symptom improvement use the dataset alone.
- **Tolerances:** mean connectivity values carry the 95% half-width I computed from the printed SD and N, because 10% of a value near zero is meaningless. Everything else carries 10%.

## Details the paper leaves open
The file lists these as O1 to O10, and the criteria cite them by number.

| | Open detail | Readings named |
|---|---|---|
| O1 | Two excluded patients | 51 is the count after exclusion, or before it (49 analysed); head movement as displacement or range |
| O2 | Slice order and normalization | Dataset metadata, else ascending and interleaved; normalization through the T1 image or directly |
| O3 | ICA settings | GIFT 3.0a defaults only |
| O4 | Tissue rule | Signed or absolute correlation; neither fully reproduces Table 2 |
| O5 | Matching components to the paper's numbers | Template plus anatomy, or template alone |
| O6 | Maximum lag and filtering | Toolbox defaults if a copy is found, else up to 1 or 2 TR unfiltered (these two bounds are mine, and the file says so) |
| O7 | Connectivity scale | Raw coefficients or Fisher z |
| O8 | t-test variances | Equal or Welch; the printed t for pair 1-16 fits Welch better |
| O9 | Motion correlation at 0.4 | Absolute or signed |
| O10 | Score correlations | All patients with both values; p from the t approximation or exact permutation |

Some criteria name further readings of their own, such as what "most patients improved" means.

## Missing from the paper
- **Component maps:** the text gives no link to them. IC14 and IC17 of study 2 match no template, so only the Discussion's anatomy can identify them.
- **Score data:** post-course scores, the patients who lack them, and the N for the study 1 score correlation are not given. The printed p-values fit about 66 participants.
- **Dataset version:** none is cited for either dataset.

## Where the paper disagrees with itself
I followed the tables, and the file's opening comment lists each case:
- Pair 5-17 becomes significant only after the motion exclusion, which the text does not mention.
- The printed means and SDs for pair 11-17 give t near -1.7, not the printed -2.13.
- The Discussion contradicts the tables on the direction of the occipital to superior parietal change and of the DMN to ECN group difference.
- The Discussion calls one pair the only one related to depression score, while Table 4 has two.

## End of run

13 turns, 5 minutes, $1.76 at API prices, result: success.
