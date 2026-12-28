# shindou-2018 · claims · run 51904991152

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la . paper claims | head -80; cat docs/protocol.md; wc paper/*.txt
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
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; ls schemas; ls claims | grep -i shin; ls entries registry 2>/dev/null | head; grep -rIl "6121766" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

**Agent calls Bash**

```bash
awk '/^## .*Reader|^### .*Reader/{f=1} f' docs/protocol.md | head -c 24000; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (34.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/01cc4b9a-6226-4306-8b26-887a44577f15/tool-results/bzehzu8g6.txt

Preview (first 2KB):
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

[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,198p docs/protocol.md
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
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/datasets/shindou-2018.yaml; sed -n 1,60p papers/match/figshare-6121766.yaml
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
[... 370 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1111-ejn.13921.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1111-ejn.13921.supp-EJN-49-726-s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/s.py <<'E'
from math import sqrt
try:
    from scipy.stats import t as T,f as F
except ImportError:
    raise SystemExit("no scipy")
p=lambda t,d:2*T.sf(abs(t),d)
for n,t,d,r in [("d1prepost",6.49,9,.00011),("d2",1.82,5,.13),("d1pp",.32,7,.76),("d2pp",.61,5,.57),("nimo",.34,7,.74),("apv",5.81,7,.00066),("c-skf",3.81,15,.002),("c-nimo",4.448,17,.00035),("c-sn",5.23,15,.0001),("s-sn",3.34,12,.006),("n-sn",2.96,14,.01),("sn-nas",2.23,12,.046),("sn",3.31,6,.016),("apvltp",.36,9,.73),("nas",1.34,6,.23),("ca nimo",2.57,11,.026),("ca apv",1.008,10,.34),("ri2",2.51,7,.04),("ri4",4.11,7,.005),("sulp",5.30,12,.00019),("4e",2.16,12,.009),("f-2",.38,12,.71),("f0",.24,14,.82),("f4",.05,13,.96),("f2",3.38,14,.004),("g-2",.48,10,.64),("g0",.58,9,.58),("g4",.46,9,.65)]:
    print(n,t,d,"two-sided",round(p(t,d),5),"printed",r)
print("F2,6",F.sf(18.39,2,6),"F2,14",F.sf(18.39,2,14),"F1,20",F.sf(20.17,1,20))
print("t for p=.009 df12",T.isf(.0045,12))
def st(a,b):
    (m1,s1,n1),(m2,s2,n2)=a,b
    v=((n1-1)*s1*s1*n1+(n2-1)*s2*s2*n2)/(n1+n2-2);t=(m1-m2)/sqrt(v*(1/n1+1/n2));return round(t,2),n1+n2-2,round(p(t,n1+n2-2),4)
g=dict(c=(-32.3,4.6,10),nimo=(-4.2,7.1,8),skf=(-12.1,3.1,7),sn=(53.2,17.1,7),nas=(16,12,7),apv=(70.2,56.2,4),da2=(27.2,8.81,7),cn=(1.25,.05,6),cnn=(1.03,.07,7),ca=(1.36,.09,6),h=(-14.8,2,9),su=(-.22,.54,5),m2=(-8.2,20.4,5),z=(6,15.2,4),p4=(4.7,14.1,4))
for a,b in ["c skf","c nimo","c sn","skf sn","nimo sn","sn nas","sn apv","nimo da2","cn cnn","cn ca","h su","nimo m2","nimo z","nimo p4"] and [x.split() for x in ["c skf","c nimo","c sn","skf sn","nimo sn","sn nas","sn apv","nimo da2","cn cnn","cn ca","h su","nimo m2","nimo z","nimo p4"]]: print(a,b,st(g[a],g[b]))
print("one-sample mean/SEM",{k:round(v[0]/v[1],2) for k,v in g.items()})
E
python3 $TMPDIR/s.py
grep -n -i -A8 "claim of absence\|absence" claims/*.yaml | head -90; ls paper docs; grep -c . claims/shin-2025.yaml
```

```
no scipy
claims/aimon-2019.yaml:342:    spontaneously active in the absence of odor, but some of them became more active when the odor
claims/aimon-2019.yaml-343-    was presented
claims/aimon-2019.yaml-344-  depends_on:
claims/aimon-2019.yaml-345-  - s14-stimulus-components
claims/aimon-2019.yaml-346-  criterion: Components whose thresholded maps lie in all three of AL, MB calyx and LH (S14 Fig C
claims/aimon-2019.yaml-347-    legend), correlated with odor onset convolved with the GCaMP6 kernel. Reproduced when such
claims/aimon-2019.yaml-348-    components exist, at least one has correlation above 0.1 (the threshold of S14 Fig B), and
claims/aimon-2019.yaml-349-    their variance outside odor periods is at least half their variance overall (fixed here as
claims/aimon-2019.yaml-350-    the measure of spontaneous activity, which the paper does not define). The paper's per-fly
--
claims/aksenov-2026.yaml:273:  criterion: A claim of absence, judged on the paper's test as in lfp-delta-exceeds-chance.
claims/aksenov-2026.yaml-274-    Reproduced when the binomial p is not below 0.05/7; not reproduced when it is. The
claims/aksenov-2026.yaml-275-    counts and the MAP are reported either way. Table 1 prints a MAP of 0.110 for theta,
claims/aksenov-2026.yaml-276-    which does not equal 4.25/43 (0.0988, the alpha row's value). The MAP 0.110 gives p =
claims/aksenov-2026.yaml-277-    0.094, the printed p; 4.25/43 gives p = 0.057. The theta mean, identical to the alpha
claims/aksenov-2026.yaml-278-    row, may be a copy error (0.110 x 43 = 4.73, inside the tolerance of 4.25 +/- 1.75). The
claims/aksenov-2026.yaml-279-    MAP is reported and not used as a target.
claims/aksenov-2026.yaml-280-- id: lfp-alpha-not-above-chance
claims/aksenov-2026.yaml-281-  statement: For the alpha band (8 to 15 Hz), 7 of 43 recorded experiments are
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('s.py').read()
i=s.index("p=lambda")
head='''from math import sqrt,gamma,pi
def sfT(x,d,N=20000):
    c=gamma((d+1)/2)/(sqrt(d*pi)*gamma(d/2));h=x/N
    f=lambda u:c*(1+u*u/d)**(-(d+1)/2)
    return .5-h/3*(f(0)+f(x)+sum((4 if k%2 else 2)*f(k*h) for k in range(1,N)))
class T:
    sf=staticmethod(sfT)
'''
s=head+s[i:]
s='\n'.join(l for l in s.split('\n') if 'F2,6' not in l and 'isf' not in l)
s+='''
# F(2,d2) closed form; F(1,20)=t^2
print("F2,6",(1+2*18.39/6)**-3,"F2,14",(1+2*18.39/14)**-7,"F1,20",p(sqrt(20.17),20),"t12=3.12",p(3.12,12))
'''
open('s2.py','w').write(s)
E
python3 s2.py
```

```
d1prepost 6.49 9 two-sided 0.00011 printed 0.00011
d2 1.82 5 two-sided 0.12841 printed 0.13
d1pp 0.32 7 two-sided 0.75831 printed 0.76
d2pp 0.61 5 two-sided 0.56852 printed 0.57
nimo 0.34 7 two-sided 0.74383 printed 0.74
apv 5.81 7 two-sided 0.00066 printed 0.00066
c-skf 3.81 15 two-sided 0.00171 printed 0.002
c-nimo 4.448 17 two-sided 0.00035 printed 0.00035
c-sn 5.23 15 two-sided 0.0001 printed 0.0001
s-sn 3.34 12 two-sided 0.00589 printed 0.006
n-sn 2.96 14 two-sided 0.01034 printed 0.01
sn-nas 2.23 12 two-sided 0.04561 printed 0.046
sn 3.31 6 two-sided 0.0162 printed 0.016
apvltp 0.36 9 two-sided 0.72715 printed 0.73
nas 1.34 6 two-sided 0.22876 printed 0.23
ca nimo 2.57 11 two-sided 0.02605 printed 0.026
ca apv 1.008 10 two-sided 0.33722 printed 0.34
ri2 2.51 7 two-sided 0.0404 printed 0.04
ri4 4.11 7 two-sided 0.00452 printed 0.005
sulp 5.3 12 two-sided 0.00019 printed 0.00019
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/shindou-2018.yaml <<'E'
# Claims for Shindou, Shindou, Watanabe & Wickens, "A silent eligibility trace enables
# dopamine-dependent synaptic plasticity for reinforcement learning in the mouse striatum",
# Eur J Neurosci, doi:10.1111/ejn.13921.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the open access full text of the published article (PMC6585681, Europe PMC JATS,
# flattened), with Materials and methods, Results and all figure legends, and the one
# supplement supplied, EJN-49-726-s001.pdf. That supplement is the peer review history
# (decision letter, reviews, authors' response); it holds no extra methods or results beyond
# what the article prints. The article lists two supporting files and only this one was
# supplied. No PDF of the article was supplied, so the figures themselves were not seen; no
# claim rests on a value read off a plot. The paper links no analysis code. It says only
# "Data files were uploaded with manuscript". The dataset's data were not looked at; its title,
# its description and the file names quoted in papers/match/figshare-6121766.yaml were seen.
#
# Data the paper used. Male drd1a-EGFP and drd2-EGFP mice, 2 to 4 months; oblique striatal
# slices; 132 whole-cell recorded neurons, each in its own slice, from 71 mice, identified as
# D1 or D2 medium spiny neurons (MSNs) by EGFP; voltammetry in 29 slices from 7 mice.
#   Plasticity (Figures 1, 3, 4): EPSPs of about 3 mV evoked from the corpus callosum in current
#     clamp; 10 min baseline at 0.05 Hz; 60 pairings at 10 s intervals of one EPSP with three
#     action potentials at 100 Hz. Pre-post: first action potential 10 ms after EPSP onset.
#     Post-pre: EPSP 10 ms after the last action potential.
#     Groups without uncaging (cells): D1 pre-post 10; D2 pre-post 6; D1 post-pre 8;
#     D2 post-pre 6; then D1 pre-post with nimodipine 8, APV 8, SKF 81297 7, SKF + nimodipine 7,
#     SKF + nimodipine + APV 4, SKF + nimodipine + NAS 7.
#     Groups with dopamine uncaged at -2, 0, +2, +4 s from pairing: with nimodipine 5, 4, 7, 4;
#     without nimodipine no n is printed, and the degrees of freedom against the 10 control
#     cells give 4, 6, 6, 5.
#   Calcium imaging (Figures 2 and 3e): one spine per cell, 6 D1 and 6 D2 cells, signals for
#     uEPSP alone, spikes alone, post-pre and pre-post, as delta R / R max; D1 with nimodipine 7
#     and with APV 6.
#   Rectification index (Figure 4a): 8 D1 cells at -2, +2 and +4 s.
#   Uncaged dopamine (Figure 4b, 4c): voltammetry, and dopamine neurons of the substantia nigra
#     (9 control, 5 with sulpiride).
#   Dopamine release by stimulation protocols (Figure 5): intrastriatal theta stimulation 5 to
#     30 uA (n = 10 at 20 uA); cortical stimulation in control, bicuculline (7) and bicuculline
#     + APV (7).
#
# Methods fixed by the paper and used throughout (Experimental design and statistical analysis):
#   M1 change in EPSP: the average EPSP amplitude from 10 to 20 min after the end of the pairing
#      period relative to baseline, one value per cell, as percentage change; group mean and SEM.
#   M2 within-cell test: paired t-test of the EPSPs before and after pairing.
#   M3 between-group test: independent samples t-test. The printed degrees of freedom are
#      n1 + n2 - 2 (equal variances) and, except in fig4e (see that claim), the printed P is the
#      two-sided P of the printed t. So tests are two-sided Student's tests.
#   M4 significance at P < 0.05; no correction for multiple comparisons is mentioned.
#
# Details the paper leaves open, with the readings its text allows:
#   O1 values entering the paired t-test. (a) EPSP amplitudes in mV, baseline average against 10
#      to 20 min average ("to compare EPSPs before and after pairing"); (b) the same normalised
#      to baseline, against 100%. (a) is the reading the text best supports, and the printed t
#      values are not mean / SEM of the printed percentages (6.49 against 7.02 for D1 pre-post).
#   O2 values entering the independent t-test. (a) each cell's percentage change (M1); (b) each
#      cell's change in mV. (a) is best supported, as group averages are percentage changes. The
#      printed means, SEMs and n do not give back several printed t values under (a): 3.31
#      against 3.81 (control vs. SKF), 5.64 against 5.23 (control vs. SKF + nimo), 3.76 against
#      3.34, 1.78 against 2.23 (SKF + nimo vs. NAS).
#   O3 the baseline average. The paper records 10 min of baseline and names no subset, so all of
#      it is used. How the EPSP amplitude is measured from a trace is not described; this
#      matters only if the dataset holds traces and no amplitudes.
#   O4 the nimodipine control group. Text n = 8 (paired test, t(7)); the Figure 3d legend's
#      t(17) and t(14) imply 9 cells; the Figure 4e and 4g tests imply 7. Whether these are the
#      same cells is not said. Readings: the group the dataset gives with the figure concerned,
#      or the 8 cells of Figure 3a.
# Where O1 or O2 apply, both readings are run; the outcome is the one both give, or that of (a),
# marked as resting on an assumption, when they differ.
# Expected values take the printed SEM as tolerance unless the claim says otherwise.
#
# Also noted: the Discussion says APV reduced dopamine release evoked by theta glass stimulation;
# the Results and Figure 5 report the APV test only for cortical stimulation in bicuculline, and
# the claim here follows the Results.
schema_version: 2
paper: doi:10.1111/ejn.13921
claims:
- id: fig1c-d1-prepost-ltd
  statement: Pre-post pairing causes spike-timing-dependent long-term depression of EPSPs in D1
    MSNs (-32.3 +/- 4.6%, n = 10).
  source: Results, paragraph 2; Figure 1c, top
  quote: >-
    Pre–post spike pairing caused spike‐timing‐dependent depression (t‐LTD, Fig. 1 c) of EPSPs in
    D1 MSNs (−32.3 ± 4.6%, n = 10, t (9) = 6.49, P = 0.00011, paired t ‐test)
  statistics:
  - test: paired t-test
    statistic: t(9) = 6.49
    p: 0.00011
    n: 10 D1 MSNs
  expected:
    quantity: change in EPSP amplitude, D1 pre-post
    value: -32.3
    tolerance: 4.6
    unit: "%"
  criterion: Change in EPSP as M1 and paired t-test as M2, under both readings of O1 (Methods,
    Experimental design and statistical analysis). Reproduced when the mean change is within
    tolerance and the test gives P < 0.05 with EPSPs smaller after pairing; partially reproduced
    when the depression is significant but the mean is outside tolerance; not reproduced
    otherwise.
- id: fig1c-d2-prepost-no-change
  statement: Pre-post pairing does not cause significant depression in D2 MSNs (-12.8 +/- 7.4%,
    n = 6, P = 0.13).
  source: Results, paragraph 2; Figure 1c, bottom
  quote: >-
    but not in D2 MSNs (−12.8 ± 7.4%, n = 6, t (5) = 1.82, P = 0.13, paired t ‐test)
  statistics:
  - test: paired t-test
    statistic: t(5) = 1.82
    p: 0.13
    n: 6 D2 MSNs
  expected:
    quantity: change in EPSP amplitude, D2 pre-post
    value: -12.8
    tolerance: 7.4
    unit: "%"
  criterion: A claim of absence, judged on the paper's test, the paired t-test of M2 on the EPSPs
    in mV (O1 a); O1 b is shown as a variant. Not reproduced when P < 0.05. When P >= 0.05,
    reproduced if the mean change (M1) is within tolerance and partially reproduced if it is not.
    The paper compares D1 and D2 only through these separate tests and reports no direct test
    between them.
- id: fig1c-d1-postpre-no-change
  statement: Post-pre pairing induces no change of EPSPs in D1 MSNs (-3.9 +/- 13.7%, n = 8, P =
    0.76).
  source: Results, paragraph 2; Figure 1c, top
  quote: >-
    Conversely, post–pre protocols induced no change in either D1 (−3.9 ± 13.7%, n = 8, t (7) =
    0.32, P = 0.76, paired t ‐test)
  statistics:
  - test: paired t-test
    statistic: t(7) = 0.32
    p: 0.76
    n: 8 D1 MSNs
  expected:
    quantity: change in EPSP amplitude, D1 post-pre
    value: -3.9
    tolerance: 13.7
    unit: "%"
  criterion: A claim of absence, judged on the paper's test, the paired t-test of M2 on the EPSPs
    in mV (O1 a); O1 b is shown as a variant. Not reproduced when P < 0.05. When P >= 0.05,
    reproduced if the mean change (M1) is within tolerance and partially reproduced if it is not.
- id: fig1c-d2-postpre-no-change
  statement: Post-pre pairing induces no change of EPSPs in D2 MSNs (-3.8 +/- 9.8%, n = 6, P =
    0.57).
  source: Results, paragraph 2; Figure 1c, bottom
  quote: >-
    Conversely, post–pre protocols induced no change in either D1 ... or D2 (−3.8 ± 9.8%, n = 6,
    t (5) = 0.61, P = 0.57, paired t ‐test) MSNs
  statistics:
  - test: paired t-test
    statistic: t(5) = 0.61
    p: 0.57
    n: 6 D2 MSNs
  expected:
    quantity: change in EPSP amplitude, D2 post-pre
    value: -3.8
    tolerance: 9.8
    unit: "%"
  criterion: A claim of absence, judged on the paper's test, the paired t-test of M2 on the EPSPs
    in mV (O1 a); O1 b is shown as a variant. Not reproduced when P < 0.05. When P >= 0.05,
    reproduced if the mean change (M1) is within tolerance and partially reproduced if it is not.
- id: fig2b-d1-supralinear-calcium
  statement: In dendritic spines of D1 MSNs the calcium signal evoked by pre-post pairing (0.39)
    exceeds the sum of the signals evoked by the uEPSP (0.13) and by spikes (0.18) alone, and
    that evoked by post-pre pairing (0.25) does not.
  source: Results, paragraph 3; Figure 2b
  quote: >-
    Supralinear increases in [Ca 2+ ] i in dendritic spines (Fig. 2 b) of D1 MSNs occurred
    uniquely with pre–post pairing (uEPSP = 0.13 ± 0.04; spikes = 0.18 ± 0.02; post–pre uEPSP +
    spikes, 0.25 ± 0.04; pre–post spikes + uEPSP, 0.39 ± 0.04, n = 6)
  expected:
  - quantity: spine calcium signal, D1, uEPSP alone
    value: 0.13
    tolerance: 0.04
    unit: delta R / R max
  - quantity: spine calcium signal, D1, spikes alone
    value: 0.18
    tolerance: 0.02
    unit: delta R / R max
  - quantity: spine calcium signal, D1, post-pre pairing
    value: 0.25
    tolerance: 0.04
    unit: delta R / R max
  - quantity: spine calcium signal, D1, pre-post pairing
    value: 0.39
    tolerance: 0.04
    unit: delta R / R max
  criterion: The signal is the peak amplitude of the fluorescence transient as delta R / R max
    (Methods, Calcium imaging; the Results print no unit). Supralinear means that the pairing
    signal exceeds the algebraic sum of the uEPSP and spike signals evoked separately (Results,
    paragraph 3). The paper reports no test of this within D1 cells and does not say whether the
    comparison is made on (a) the group means or (b) each spine's own values, all protocols
    having been applied to each spine; both are shown. Reproduced when the four means are within
    tolerance and, under (a) and for the mean difference under (b), pre-post exceeds the sum and
    post-pre does not. Partially reproduced when that pattern holds but a mean is outside
    tolerance.
- id: fig2b-d2-no-supralinear-calcium
  statement: In spines of D2 MSNs neither pairing order gives a supralinear calcium increase
    (uEPSP 0.09, spikes 0.34, post-pre 0.41, pre-post 0.42).
  source: Results, paragraph 3; Figure 2
  quote: >-
    Supralinear increases did not occur with either protocol in D2 MSNs (uEPSP, 0.09 ± 0.01;
    spikes 0.34 ± 0.06; post–pre uEPSP + spikes, 0.41 ± 0.07; pre–post spikes + uEPSP, 0.42 ±
    0.05; n = 6)
  expected:
  - quantity: spine calcium signal, D2, uEPSP alone
    value: 0.09
    tolerance: 0.01
    unit: delta R / R max
  - quantity: spine calcium signal, D2, spikes alone
    value: 0.34
    tolerance: 0.06
    unit: delta R / R max
  - quantity: spine calcium signal, D2, post-pre pairing
    value: 0.41
    tolerance: 0.07
    unit: delta R / R max
  - quantity: spine calcium signal, D2, pre-post pairing
    value: 0.42
    tolerance: 0.05
    unit: delta R / R max
  criterion: Signals, definition of supralinearity and readings (a) and (b) as in
    fig2b-d1-supralinear-calcium. The paper names no test for this absence, only the definition
    that a supralinear signal exceeds the algebraic sum (Results, paragraph 3). Reproduced when
    the four means are within tolerance and the mean pre-post and post-pre signals do not exceed
    the sum of the uEPSP and spike signals; partially reproduced when that pattern holds but a
    mean is outside tolerance. The size of any excess is reported.
- id: fig2c-nonlinearity-anova
  statement: The nonlinearity of the pre-post calcium increase in D1 MSNs is greater than that of
    post-pre pairing in D1 or D2 MSNs and of pre-post pairing in D2 MSNs (two-way ANOVA, F(1,20)
    = 20.17, P = 0.00022).
  source: Figure 2c legend; Results, paragraph 3
  quote: >-
    Plot shows significantly greater nonlinearity of pre–post [Ca 2+ ] i increase in D1 MSN s,
    relative to post–pre in D1 or D2 MSN s, of pre–post in D2 MSN s ( F 1,20 = 20.17, P =
    0.00022, two‐way anova )
  statistics:
  - test: two-way ANOVA
    statistic: F(1,20) = 20.17
    p: 0.00022
    n: 6 D1 and 6 D2 cells, two pairing orders
  criterion: Nonlinearity is the pairing signal over the algebraic sum of the uEPSP and spike
    signals, per spine. The paper gives no formula; the ratio is inferred from the D1 group means
    (0.39 / 0.31 = 1.26) and the control nonlinearity of 1.25 in Results, paragraph 8. A two-way
    ANOVA (Figure 2c legend) with factors cell type and pairing order, 6 values per cell treated
    as independent, as the 20 error degrees of freedom require although both orders were applied
    to each spine. The legend does not say which effect F(1,20) is. The readings are (a) the
    interaction, best supported as the finding is that one of four groups stands out, (b) the
    main effect of cell type and (c) the main effect of pairing order; all are shown, with the
    one that equals 20.17 named. Reproduced when D1 pre-post has the highest mean of the four
    groups and the interaction has P < 0.05; partially reproduced when D1 pre-post is highest
    and only a main effect has P < 0.05. The Methods mention post hoc tests "where appropriate"
    without naming one for this figure; pairwise LSD comparisons, the only post hoc test the
    paper names (Results, paragraph 9), are shown as a variant.
- id: fig3a-nimodipine-blocks-ltd
  statement: The L-type calcium channel antagonist nimodipine blocks t-LTD in D1 MSNs (-4.2 +/-
    7.1%, P = 0.74), a significant difference from control (P = 0.00035).
  source: Results, paragraph 4; Figure 3a and Figure 3d legend
  quote: >-
    in D1 MSNs the L‐type voltage‐sensitive calcium (VSCC) antagonist nimodipine (10 μ m )
    blocked t‐LTD (−4.2 ± 7.1%, n = 8, t (7) = 0.34, P = 0.74, paired t ‐test) ... control vs.
    nimo: t (17) = 4.448, P = 0.00035
  statistics:
  - about: EPSPs before against after pairing, with nimodipine
    test: paired t-test
    statistic: t(7) = 0.34
    p: 0.74
    n: 8 D1 MSNs
  - about: control against nimodipine
    test: independent samples t-test
    statistic: t(17) = 4.448
    p: 0.00035
    n: 10 control and, from the degrees of freedom, 9 nimodipine cells
  expected:
    quantity: change in EPSP amplitude, D1 pre-post with nimodipine
    value: -4.2
    tolerance: 7.1
    unit: "%"
  criterion: Two parts. (i) No change with nimodipine, judged on the paired t-test of M2 on the
    EPSPs in mV (O1 a), P >= 0.05. (ii) The change (M1) is less negative than in the D1 pre-post
    control group of Figure 1c by the independent samples t-test of M3, P < 0.05, under both
    readings of O2. The nimodipine group is 8 cells in the text and 9 by the degrees of freedom
    of (ii) (O4); both groupings are run if the dataset gives both. Reproduced when both parts
    hold and the mean is within tolerance; partially reproduced when only one part holds, or
    both hold with the mean outside tolerance.
- id: fig3a-apv-spares-ltd
  statement: The NMDA receptor antagonist APV does not block t-LTD in D1 MSNs (-24.8 +/- 4.3%, n
    = 8, P = 0.00066).
  source: Results, paragraph 4; Figure 3a
  quote: >-
    In contrast, the NMDAR antagonist APV (50 μ m ) did not block t‐LTD (−24.8 ± 4.3%, n = 8, t
    (7) = 5.81, P = 0.00066, paired t ‐test)
  statistics:
  - test: paired t-test
    statistic: t(7) = 5.81
    p: 0.00066
    n: 8 D1 MSNs
  expected:
    quantity: change in EPSP amplitude, D1 pre-post with APV
    value: -24.8
    tolerance: 4.3
    unit: "%"
  criterion: The paper shows that t-LTD persists by a significant depression in APV. Change as M1,
    paired t-test as M2, under both readings of O1. Reproduced when the mean is within tolerance
    and P < 0.05 with EPSPs smaller after pairing; partially reproduced when the depression is
    significant but the mean is outside tolerance.
- id: fig3b-skf-reduces-ltd
  statement: The D1 agonist SKF 81297 applied during pre-post pairing reduces t-LTD relative to
    control (-12.1 +/- 3.1%, n = 7, P = 0.002) but does not turn it into potentiation.
  source: Results, paragraph 5; Figure 3b and 3d
  quote: >-
    The D1 agonist reversed t‐LTD (−12.1 ± 3.1%, n = 7, t (15) = 3.81, P = 0.002, independent
    samples t ‐test, SKF vs. control, Fig. 3 b, d) but did not switch LTD into LTP
  statistics:
  - about: SKF 81297 against control
    test: independent samples t-test
    statistic: t(15) = 3.81
    p: 0.002
    n: 7 SKF and 10 control D1 MSNs
  expected:
    quantity: change in EPSP amplitude, D1 pre-post with SKF 81297
    value: -12.1
    tolerance: 3.1
    unit: "%"
  criterion: Change as M1; SKF group against the D1 pre-post control group of Figure 1c by the
    independent samples t-test of M3, under both readings of O2. Reproduced when the mean is
    within tolerance, so still below zero, and the SKF group is less depressed than control at
    P < 0.05; partially reproduced when the difference is significant in that direction, the
    mean is not above zero and it lies outside tolerance. The paper says "reversed", but its
    mean remains negative, so the claim is of a reduction.
- id: fig3b-skf-nimodipine-ltp
  statement: With t-LTD blocked by nimodipine, pre-post pairing in the presence of SKF 81297
    causes t-LTP in D1 MSNs (+53.2 +/- 17.1%, n = 7, P = 0.016), greater than control, SKF alone
    and nimodipine alone.
  source: Results, paragraph 5; Figure 3b and Figure 3d legend
  quote: >-
    Under these conditions, t‐LTP induction was observed in D1 MSNs (+53.2 ± 17.1%, n = 7, t (6)
    = 3.31, P = 0.016, paired t ‐test, Fig. 3 b, d)
  statistics:
  - about: EPSPs before against after pairing
    test: paired t-test
    statistic: t(6) = 3.31
    p: 0.016
    n: 7 D1 MSNs
  - about: control against SKF + nimodipine
    test: independent samples t-test
    statistic: t(15) = 5.23
    p: 0.0001
    n: 10 and 7 cells
  - about: SKF against SKF + nimodipine
    test: independent samples t-test
    statistic: t(12) = 3.34
    p: 0.006
    n: 7 and 7 cells
  - about: nimodipine against SKF + nimodipine
    test: independent samples t-test
    statistic: t(14) = 2.96
    p: 0.01
    n: 7 SKF + nimodipine and, from the degrees of freedom, 9 nimodipine cells
  expected:
    quantity: change in EPSP amplitude, D1 pre-post with SKF 81297 and nimodipine
    value: 53.2
    tolerance: 17.1
    unit: "%"
  criterion: Change as M1. The paired t-test of M2, under both readings of O1, and the three
    independent samples t-tests of the Figure 3d legend (M3), under both readings of O2, with the
    nimodipine group as in O4. Reproduced when the mean is within tolerance, the paired test has
    P < 0.05 with larger EPSPs after pairing, and the group exceeds each of the other three at P
    < 0.05. Partially reproduced when the paired test holds but a group comparison or the
    tolerance does not. SKF 81297 was 1 uM alone and 0.5 uM with nimodipine (Results, paragraph
    5), which the comparison of those two groups does not separate.
- id: fig3c-apv-spares-ltp
  statement: The NMDA receptor antagonist APV does not block the t-LTP seen with SKF 81297 and
    nimodipine (+70.2 +/- 56.2%, n = 4, P = 0.73 against the group without APV).
  source: Results, paragraph 6; Figure 3c and 3d
  quote: >-
    the NMDA receptor antagonist APV (50 μM) did not block t‐LTP (+70.2 ± 56.2%, n = 4, t (9) =
    0.36, P = 0.73, independent samples t ‐test, vs. nimodipine & SKF 81297 condition, Fig. 3 c,
    d)
  statistics:
  - about: APV + SKF + nimodipine against SKF + nimodipine
    test: independent samples t-test
    statistic: t(9) = 0.36
    p: 0.73
    n: 4 and 7 D1 MSNs
  expected:
    quantity: change in EPSP amplitude, D1 pre-post with APV, SKF 81297 and nimodipine
    value: 70.2
    tolerance: 56.2
    unit: "%"
  criterion: A claim of absence, judged on the paper's test, the independent samples t-test of M3
    against the SKF + nimodipine group on percentage changes (O2 a); O2 b is shown as a variant.
    Not reproduced when P < 0.05. When P >= 0.05, reproduced if the mean change (M1) is within
    tolerance and partially reproduced if it is not. The paper reports no test that the APV group
    is itself potentiated; the paired t-test of M2 on its 4 cells is reported for information.
- id: fig3c-nas-blocks-ltp
  statement: The Ca2+-permeable AMPA receptor antagonist NAS blocks the t-LTP seen with SKF 81297
    and nimodipine (16.0 +/- 12.0%, n = 7, P = 0.23), a significant difference from the group
    without NAS (P = 0.046).
  source: Results, paragraph 7; Figure 3c and Figure 3d legend
  quote: >-
    We found that t‐LTP was blocked by the Ca 2+ ‐permeable AMPA receptor antagonist,
    1‐naphthylacetyl spermine (NAS, 16.0 ± 12.0%, n = 7, t (6) = 1.34, P = 0.23, paired t ‐test,
    Fig. 3 c, d)
  statistics:
  - about: EPSPs before against after pairing, with NAS
    test: paired t-test
    statistic: t(6) = 1.34
    p: 0.23
    n: 7 D1 MSNs
  - about: SKF + nimodipine against NAS + SKF + nimodipine
    test: independent samples t-test
    statistic: t(12) = 2.23
    p: 0.046
    n: 7 and 7 cells
  expected:
    quantity: change in EPSP amplitude, D1 pre-post with NAS, SKF 81297 and nimodipine
    value: 16.0
    tolerance: 12.0
    unit: "%"
  criterion: Two parts. (i) No significant potentiation with NAS, judged on the paired t-test of
    M2 on the EPSPs in mV (O1 a), P >= 0.05. (ii) Smaller change than in the SKF + nimodipine
    group by the independent samples t-test of M3, P < 0.05, under both readings of O2. Reproduced
    when both hold and the mean is within tolerance; partially reproduced when only one part
    holds, or both hold with the mean outside tolerance. The printed means and SEMs give t(12) =
    1.78 (P = 0.10) for (ii) on percentage changes, not the printed 2.23, so the two readings of
    O2 may differ.
- id: fig3e-nimodipine-blocks-supralinearity
  statement: Nimodipine blocks the supralinear spine calcium increase with pre-post pairing in D1
    MSNs (nonlinearity 1.25 +/- 0.05 in control, 1.03 +/- 0.07 with nimodipine, P = 0.026).
  source: Results, paragraph 8; Figure 3e
  quote: >-
    Supralinear spine [Ca 2+ ] i increases (nonlinearity 1.25 ± 0.05 in control, n = 6) were
    blocked by the L‐type voltage‐sensitive calcium (VSCC) antagonist nimodipine (10 μ m )
    (decreased to 1.03 ± 0.07 with nimodipine, n = 7, t (11) = 2.57, P = 0.026, independent
    samples t ‐test vs. control)
  statistics:
  - about: nimodipine against control
    test: independent samples t-test
    statistic: t(11) = 2.57
    p: 0.026
    n: 7 nimodipine and 6 control D1 cells
  expected:
  - quantity: nonlinearity, D1 pre-post, control
    value: 1.25
    tolerance: 0.05
  - quantity: nonlinearity, D1 pre-post, nimodipine
    value: 1.03
    tolerance: 0.07
  criterion: Nonlinearity as in fig2c-nonlinearity-anova, the ratio of the pre-post signal to the
    sum of the uEPSP and spike signals, (a) averaged over the spines' own ratios, which the
    printed SEM and t-test require. Independent samples t-test as M3. Reproduced when both means
    are within tolerance and nimodipine is lower at P < 0.05; partially reproduced when the test
    holds but a mean is outside tolerance.
- id: fig3e-apv-spares-supralinearity
  statement: APV does not block the supralinear spine calcium increase with pre-post pairing in D1
    MSNs (nonlinearity 1.36 +/- 0.09, n = 6, P = 0.34 against control).
  source: Results, paragraph 8; Figure 3e
  quote: >-
    The NMDA receptor antagonist, APV (50 μ m ), did not block the supralinear [Ca 2+ ] i increase
    (1.36 ± 0.09, n = 6) seen with pre–post pairing in D1 MSNs ( t (10) = 1.008, P = 0.34,
    independent samples t ‐test, vs. control, Fig. 3 e)
  statistics:
  - about: APV against control
    test: independent samples t-test
    statistic: t(10) = 1.008
    p: 0.34
    n: 6 APV and 6 control D1 cells
  expected:
    quantity: nonlinearity, D1 pre-post, APV
    value: 1.36
    tolerance: 0.09
  criterion: A claim of absence, judged on the paper's test, the independent samples t-test of M3
    on the nonlinearity (as in fig3e-nimodipine-blocks-supralinearity) of APV against control
    spines. Not reproduced when P < 0.05. When P >= 0.05, reproduced if the mean is within
    tolerance and partially reproduced if it is not.
- id: fig4a-rectification-increase
  statement: The inward rectification index of EPSCs in D1 MSNs increases at 2 s (122.2% of
    baseline) and 4 s (109.7%) after pre-post stimulation.
  source: Results, paragraph 9; Figure 4a
  quote: >-
    We found a significant increase in inward rectification index at 2s and 4s after pre–post
    stimulation ( F 2,6 = 18.39, P = 0.003, repeated measures anova baseline vs +2s, 122.2 ±
    31.5%, n = 8, t (7) = 2.51, P = 0.04, pairwise comparison with LSD; baseline vs +4s, 109.7 ±
    6.8%, n = 8, t (7) = 4.11, P = 0.005, pairwise comparison with LSD, Fig. 4 a)
  statistics:
  - about: effect of time (-2, +2, +4 s)
    test: repeated measures ANOVA
    statistic: F(2,6) = 18.39
    p: 0.003
    n: 8 D1 MSNs
  - about: baseline against +2 s
    test: pairwise comparison with LSD
    statistic: t(7) = 2.51
    p: 0.04
    n: 8 D1 MSNs
  - about: baseline against +4 s
    test: pairwise comparison with LSD
    statistic: t(7) = 4.11
    p: 0.005
    n: 8 D1 MSNs
  expected:
  - quantity: rectification index at +2 s, normalized to baseline
    value: 122.2
    tolerance: 11.1
    unit: "%"
  - quantity: rectification index at +4 s, normalized to baseline
    value: 109.7
    tolerance: 2.4
    unit: "%"
  criterion: The index is the peak EPSC amplitude at -80 mV over that at +40 mV, at -2, +2 and +4 s
    (Methods, Electrophysiology); -2 s is the baseline. The Methods give data as mean +/- SEM, but
    the printed spreads fit t(7) only as standard deviations (9.7 / (6.8 / sqrt 8) = 4.03 against
    the printed 4.11; read as an SEM it would give 1.43), so the tolerance is the spread over
    sqrt 8. Open is what the tests were run on, (a) the index normalized to each cell's baseline,
    as plotted, or (b) its absolute values, as the authors' response in the supplement describes
    for the original figure. Open too is the form of the ANOVA. F(2,6) with 8 cells and 3 times
    is (c) the multivariate test of the repeated measures procedure in SPSS, the software the
    Methods name; the univariate test (d) would have F(2,14). LSD comparisons are paired t-tests
    with 7 degrees of freedom. All are run. Reproduced when both normalized means are within
    tolerance and, under (a) or (b), the ANOVA in form (c) and both comparisons have P < 0.05
    with the index higher than baseline. Partially reproduced when only one time point is
    significantly raised, or a mean is outside tolerance.
- id: fig4b-uncaged-dopamine-profile
  statement: UV flash photolysis of caged dopamine produces a phasic dopamine signal in the slice
    with a peak of about 0.5 uM at 400 ms after the flash.
  source: Results, paragraph 11; Figure 4b
  quote: >-
    peak concentration approximately 0.5 μ m occurred 400 ms after the UV flash, Fig. 4 b, d
  expected:
  - quantity: peak concentration of uncaged dopamine
    value: 0.5
    tolerance: 0.05
    unit: uM
  - quantity: time of the peak after the UV flash
    value: 400
    tolerance: 100
    unit: ms
  criterion: Dopamine by background-subtracted voltammetry at 10 Hz, the dopamine component
    isolated by principal components regression (Methods, Voltammetry). The tolerance on the time
    is one voltammetry sample, 100 ms. The paper gives no n and does not say whether the values
    are (a) of the trace shown in Figure 4b or (b) an average over flashes or slices. Reproduced
    when both values are within tolerance under one of these readings; partially reproduced when
    only one value is.
- id: fig4c-uncaged-dopamine-hyperpolarizes
  statement: Uncaged dopamine hyperpolarizes dopamine neurons of the substantia nigra (-14.8 +/-
    2.0 mV, n = 9), and the D2 receptor antagonist sulpiride blocks this (-0.22 +/- 0.54 mV, n =
    5, P = 0.00019).
  source: Results, paragraph 11; Figure 4c
  quote: >-
    Phasic dopamine release by evoked by UV flash uncaging of caged dopamine elicited
    hyperpolarizations (−14.8 ± 2.0 mV amplitude, n = 9), which were blocked by the application
    of D2R antagonist, sulpiride (0.5 μ m , −0.22 ± 0.54 mV, n = 5, t (12) = 5.30, P = 0.00019,
    independent samples t ‐test vs. control)
  statistics:
  - about: sulpiride against control
    test: independent samples t-test
    statistic: t(12) = 5.30
    p: 0.00019
    n: 5 sulpiride and 9 control dopamine neurons
  expected:
  - quantity: membrane potential change after uncaging, control
    value: -14.8
    tolerance: 2.0
    unit: mV
  - quantity: membrane potential change after uncaging, sulpiride
    value: -0.22
    tolerance: 0.54
    unit: mV
  criterion: Amplitude of the hyperpolarization per neuron, and the independent samples t-test of
    M3. Reproduced when both means are within tolerance and the control response is more negative
    at P < 0.05; partially reproduced when the test holds but a mean is outside tolerance. How the
    amplitude is measured from the trace is not described, which matters only if the dataset
    holds traces and no amplitudes.
- id: fig4e-dopamine-2s-ltp
  statement: With t-LTD blocked by nimodipine, dopamine uncaged 2 s after pre-post activity causes
    t-LTP in D1 MSNs (27.2 +/- 8.81%, n = 7), a significant difference from the nimodipine
    control without uncaging.
  source: Results, paragraphs 13 and 16; Figure 4e and 4g
  quote: >-
    phasic dopamine release by uncaging 2s after pre–post conjunction of activity caused t‐LTP in
    D1 MSNs, in the presence of nimodipine, in contrast to control conditions (no uncaging) in
    which no change is seen (27.2 ± 8.81%, n = 7, t (12) = 2.16, P = 0.009)
  statistics:
  - about: uncaging at +2 s against no uncaging, both with nimodipine
    test: t-test; the between-groups test of the Methods is the independent samples t-test
    statistic: t(12) = 2.16
    p: 0.009
    n: 7 cells and, from the degrees of freedom, 7 control cells
  expected:
    quantity: change in EPSP amplitude, D1 pre-post with nimodipine, dopamine at +2 s
    value: 27.2
    tolerance: 8.81
    unit: "%"
  criterion: Change as M1, against the nimodipine control without uncaging (O4) by the two-sided
    independent samples t-test of M3, under both readings of O2. The printed t and P disagree,
    as t(12) = 2.16 has a two-sided P of 0.052 and P = 0.009 needs t(12) of about 3.12; the paper
    does not say which is right, and names no one-sided test. Reproduced when the mean is within
    tolerance and the group exceeds control at two-sided P < 0.05. Partially reproduced when the
    group mean exceeds control but the test does not reach P < 0.05, or the test holds with the
    mean outside tolerance. The t and P found are set beside the printed pair and the
    disagreement is recorded as a deviation. The one-sided P and the paired t-test of M2 are
    shown as variants, as is the control group's own change, which the paper states as none
    without a number for this group.
- id: fig4f-dopamine-2s-reverses-ltd
  statement: Without nimodipine, dopamine uncaged 2 s after pre-post activity abolishes the t-LTD
    seen in control cells (P = 0.004 against control), leaving no change.
  source: Results, paragraph 14; Figure 4f
  quote: >-
    However, when dopamine was uncaged at +2s, there was a significant difference from control (
    t (14) = 3.38, P = 0.004) and instead of t‐LTD normally seen in these conditions, there was
    no change
  statistics:
  - about: uncaging at +2 s against control, both without nimodipine
    test: t-test; the between-groups test of the Methods is the independent samples t-test
    statistic: t(14) = 3.38
    p: 0.004
    n: 10 control and, from the degrees of freedom, 6 uncaging cells
  criterion: Two parts. (i) The change (M1) at +2 s is less negative than in the D1 pre-post
    no-nimodipine control group (Results, paragraph 14) by the independent samples t-test of M3,
    P < 0.05, under both readings of O2. (ii) No change at +2 s itself. The paper reports neither
    a mean nor a test for this; the Methods' within-cell test, the paired t-test of M2 on the
    EPSPs in mV (O1 a), P >= 0.05, is used. Reproduced when both hold; partially reproduced when
    only (i) holds; not reproduced when (i) fails. The legend calls the result t-LTP relative to
    control, which is part (i).
- id: fig4f-dopamine-other-times-no-effect
  statement: Without nimodipine, dopamine uncaged at -2 s, 0 s or +4 s from pre-post activity does
    not change the outcome relative to control (P = 0.71, 0.82 and 0.96).
  source: Results, paragraph 14; Figure 4f
  quote: >-
    there was no significant difference in the changes in EPSPs between control (D1 pre–post
    no‐nimodipine) and uncaging of dopamine at −2s, 0s or +4s (−2s, t (12) = 0.38, P = 0.71; 0s,
    t (14) = 0.24, P = 0.82; 4s, t (13) = 0.05, P = 0.96)
  statistics:
  - about: uncaging at -2 s against control
    test: t-test; the between-groups test of the Methods is the independent samples t-test
    statistic: t(12) = 0.38
    p: 0.71
    n: 10 control and, from the degrees of freedom, 4 uncaging cells
  - about: uncaging at 0 s against control
    test: t-test; the between-groups test of the Methods is the independent samples t-test
    statistic: t(14) = 0.24
    p: 0.82
    n: 10 control and, from the degrees of freedom, 6 uncaging cells
  - about: uncaging at +4 s against control
    test: t-test; the between-groups test of the Methods is the independent samples t-test
    statistic: t(13) = 0.05
    p: 0.96
    n: 10 control and, from the degrees of freedom, 5 uncaging cells
  criterion: A claim of absence, judged on the paper's test, the independent samples t-test of M3
    on the changes in EPSP (O2 a, with O2 b as a variant), each time point against the D1
    pre-post no-nimodipine control group. Reproduced when all three have P >= 0.05; partially
    reproduced when one or two do; not reproduced when none does. The group means, for which the
    paper prints no numbers, are reported.
- id: fig4g-dopamine-other-times-no-ltp
  statement: With nimodipine, dopamine uncaged at -2 s (-8.2%), 0 s (6.0%) or +4 s (4.7%) from
    pre-post activity causes no t-LTP relative to the nimodipine control (P = 0.64, 0.58 and
    0.65).
  source: Results, paragraph 16; Figure 4g
  quote: >-
    but no t‐LTP when dopamine release was induced at earlier or later time points (−2 s: −8.2 ±
    20.4%, n = 5, t (10) = 0.48, P = 0.64; 0s: 6.0 ± 15.2%, n = 4, t (9) = 0.58, P = 0.58; ... +4
    s: 4.7 ± 14.1%, n = 4, t (9) = 0.46, P = 0.65, Fig. 4 g)
  statistics:
  - about: uncaging at -2 s against nimodipine control
    test: t-test; the between-groups test of the Methods is the independent samples t-test
    statistic: t(10) = 0.48
    p: 0.64
    n: 5 cells and, from the degrees of freedom, 7 control cells
  - about: uncaging at 0 s against nimodipine control
    test: t-test; the between-groups test of the Methods is the independent samples t-test
    statistic: t(9) = 0.58
    p: 0.58
    n: 4 cells and, from the degrees of freedom, 7 control cells
  - about: uncaging at +4 s against nimodipine control
    test: t-test; the between-groups test of the Methods is the independent samples t-test
    statistic: t(9) = 0.46
    p: 0.65
    n: 4 cells and, from the degrees of freedom, 7 control cells
  expected:
  - quantity: change in EPSP amplitude, nimodipine, dopamine at -2 s
    value: -8.2
    tolerance: 20.4
    unit: "%"
  - quantity: change in EPSP amplitude, nimodipine, dopamine at 0 s
    value: 6.0
    tolerance: 15.2
    unit: "%"
  - quantity: change in EPSP amplitude, nimodipine, dopamine at +4 s
    value: 4.7
    tolerance: 14.1
    unit: "%"
  criterion: A claim of absence, judged on the paper's test, the independent samples t-test of M3
    on the changes in EPSP (O2 a, with O2 b as a variant), each time point against the nimodipine
    control without uncaging (Figure 4g legend; O4). Reproduced when all three have P >= 0.05 and
    the means are within tolerance; partially reproduced when all three have P >= 0.05 but a mean
    is outside tolerance, or when only one or two have P >= 0.05; not reproduced when none does.
- id: fig5d-theta-stimulation-releases-dopamine
  statement: Intrastriatal theta burst stimulation through a theta glass electrode, as used by
    Shen et al. (2008), causes phasic dopamine release (peak 138.4 +/- 30.0 nM at 20 uA, n = 10).
  source: Results, paragraph 17; Figure 5a to 5d
  quote: >-
    Intrastriatal stimulation via theta glass electrodes, at an intensity which induced
    NMDA‐dependent t‐LTD in previous studies (Shen et al ., 2008 ), caused phasic dopamine
    release ([DA]peak = 138.4 ± 30.0 n m at 20 μA, n = 10; Fig. 5 a–d)
  expected:
    quantity: peak dopamine concentration, theta stimulation at 20 uA
    value: 138.4
    tolerance: 30.0
    unit: nM
- id: fig5f-cortical-stimulation-bicuculline
  statement: Cortical stimulation in bicuculline, as used by Pawlak & Kerr (2008), induces
    dopamine release in the striatum (peak 11.6 +/- 9.2 nM at 0.5 mA, n = 7).
  source: Results, paragraph 17; Figure 5e and 5f
  quote: >-
    cortical stimulation with a bipolar stimulating electrode (Fig. 5 e) at an intensity reported
    to induce NMDA‐dependent t‐LTD in the presence of bicuculline (Pawlak & Kerr, 2008 ) also
    induced dopamine release ([DA]peak = 11.6 ± 9.2 n m at 0.5 mA, n = 7)
  expected:
    quantity: peak dopamine concentration, cortical stimulation at 0.5 mA in bicuculline
    value: 11.6
    tolerance: 9.2
    unit: nM
  criterion: Peak concentration per recording from voltammetry with principal components regression
    (Methods, Voltammetry), averaged over the 7 recordings. The paper reports no test and no
    detection limit. Reproduced when the mean is within tolerance and above zero. The number of
    recordings with any release is reported, since the SEM is close to the mean.
- id: fig5f-apv-reduces-dopamine
  statement: APV reduces the dopamine release evoked by cortical stimulation in bicuculline by
    53.3% (to 5.4 +/- 5.4 nM, n = 7).
  source: Results, paragraph 17; Figure 5f
  quote: >-
    Conversely, the NMDA receptor antagonist APV reduced dopamine release by 53.3% ([DA] peak =
    5.4 ± 5.4 n m at 0.5 mA, n = 7, Fig. 5 f)
  expected:
  - quantity: peak dopamine concentration, cortical stimulation at 0.5 mA in bicuculline and APV
    value: 5.4
    tolerance: 5.4
    unit: nM
  - quantity: reduction of peak dopamine by APV
    value: 53.3
    tolerance: 5.33
    unit: "%"
  criterion: The reduction can be read as (a) one minus the ratio of the group means, which the
    printed means give (1 - 5.4 / 11.6 = 53.4%), or (b) the mean of each recording's own
    reduction, if the same slices were used, which the paper does not say. Reproduced when the
    mean in APV and the reduction, under one reading, are within tolerance; partially reproduced
    when the mean in APV is lower than in bicuculline but a value is outside tolerance. The paper
    reports no test of the reduction, so none is required.
- id: fig5f-own-protocol-no-dopamine
  statement: No dopamine release is detected with the cortical stimulation used in the paper's own
    plasticity experiments (0.01 to 0.5 mA, 0.2 ms, no bicuculline).
  source: Results, paragraph 17; Figure 5f; Methods, Synaptic plasticity
  quote: >-
    In contrast, no‐dopamine release was detected during stimulation with the protocol used in the
    present experiments (cortical stimulation, 0.01–0.5 mA, 0.2 ms, no bicuculline, Fig. 5 f)
  criterion: A claim of absence for which the paper names no test, no detection limit and no n.
    Peak dopamine per recording in the control condition of Figure 5f, by voltammetry with
    principal components regression (Methods, Voltammetry). "No release was detected" can be read
    as (a) a peak of zero in every recording, or (b) a mean peak that does not differ from zero,
    taken here as zero lying within the mean +/- SEM, the spread the Methods report. Both are
    shown. Reproduced when (a) holds; if only (b) holds the outcome is reproduced on an
    assumption; not reproduced when neither holds. If the control values cover only part of the
    current range, the currents covered are stated.
E
python tools/claims_check.py claims/shindou-2018.yaml paper/10.1111-ejn.13921.txt
grep -nE "—|–|rather" claims/shindou-2018.yaml | grep -i "rather\|—"; git status --short | head
python3 -c "
import yaml;c=yaml.safe_load(open('claims/shindou-2018.yaml'))['claims']
for k in('quote','statistics','expected','criterion'):print(k,sum(k in x for x in c))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/sum of the uEPSP and spike signals, (a) averaged over/sum of the uEPSP and spike signals, averaged over/' claims/shindou-2018.yaml
python tools/claims_check.py claims/shindou-2018.yaml paper/10.1111-ejn.13921.txt; git status --short claims; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/shindou-2018.yaml` with 26 claims covering Figures 1 to 5. The quote checker reports 0 problems. Nothing is committed.

**Text read**
- **Article:** the published open access article (PMC6585681, Europe PMC), with full Methods, Results and legends.
- **Supplement:** EJN-49-726-s001.pdf, which is the peer review history. It adds no methods or results.
- **Code and data:** the paper links no code. I did not open the dataset; I saw only its title, description extracts and one file name, as quoted in the repository's match file.

**Counts**

| Field | Claims |
|---|---|
| Quote | 26 |
| Statistics | 19 (30 tests) |
| Expected values | 22 |
| Criterion | 25 |

The claim without a criterion (theta stimulation, Figure 5d) is settled by its expected value.

**Details left open, with the readings named**
- **Paired t-tests:** run on EPSPs in mV (best supported) or on normalised values.
- **Between-group t-tests:** run on percentage change (best supported) or on change in mV. Several printed t values do not follow from the printed means and SEMs. For example, NAS gives 1.78 where 2.23 is printed.
- **Nimodipine control group:** the text gives n = 8, but the degrees of freedom imply 9 in Figure 3d and 7 in Figure 4e and 4g. The readings are the group the dataset gives with each figure, or the 8 cells of Figure 3a.
- **Supralinearity (Fig 2b):** judged on group means or per spine.
- **Nonlinearity (Fig 2c):** no formula is given. A ratio is inferred from the printed means.
- **ANOVA (Fig 2c):** the effect behind F(1,20) is not named. The readings are the interaction (best supported) or either main effect.
- **Rectification index (Fig 4a):** tested on normalised or absolute values, with a multivariate ANOVA (which fits F(2,6)) or a univariate one. The printed spreads fit standard deviations, not SEMs, so I set the tolerances at spread/√8.
- **Uncaged dopamine profile (Fig 4b):** from a single trace or an average.
- **APV reduction of dopamine (Fig 5f):** a ratio of group means or a mean of per-recording reductions.
- **"No dopamine release was detected" (Fig 5f):** zero in every recording, or a mean within one SEM of zero. The second rule is my operational choice and is marked as an assumption.
- **EPSP amplitude:** how it is measured from traces is not described. This matters only if the dataset holds traces without amplitudes.

**Main result to watch:** for dopamine at +2 s with nimodipine (Fig 4e), the paper prints t(12) = 2.16 with P = 0.009. The two-sided P for that t is 0.052. The criterion fixes the two-sided test at 0.05 in advance and records the disagreement.

**Missing from the paper or the files supplied**
- The article lists two supporting files, and only one was supplied.
- There was no PDF of the article, so I did not see the figures. No claim uses a value read from a plot.
- Figure 4f has no printed means or group sizes. I inferred the sizes from the degrees of freedom.
- The "no change" at +2 s in Figure 4f has no reported test, so the criterion uses the paired t-test from the Methods.
- The dopamine release measurements in Figure 5 have no reported tests. The control condition also has no group size or detection limit.

## End of run

13 turns, 4 minutes, $1.70 at API prices, result: success.
