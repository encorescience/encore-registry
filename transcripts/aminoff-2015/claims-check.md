# aminoff-2015 · claims-check · run 52820964523

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims docs; python tools/claims_check.py claims/aminoff-2015.yaml paper/*.txt; wc paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/aminoff-2015.yaml"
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
1	# Claims for Aminoff & Tarr (2015), "Associative Processing Is Inherent in Scene Perception",
2	# PLOS ONE, doi:10.1371/journal.pone.0128840, on OpenNeuro dataset ds000149.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC4467091, JATS XML flattened to
7	# text), with the main text, figure legends and Methods, and S1 Supporting Methods (PDF: excluded
8	# participants, data selection, Tables S2 and S3, Figure S2). Not supplied: the images of Figures 1
9	# to 3, S1 Fig (right hemisphere gradient, JPG), S1 Table (list of overlapping clusters, JPG) and the
10	# reference list. The findings they show are stated in the Results, from which the claims are
11	# written; no value was read from those figures.
12	# Code: the paper links no analysis code. It names SPM8, MarsBaR, CARET, a robust weighted least
13	# squares (rWLS) method and Psychophysics Toolbox, which are general tools. So no open detail is
14	# settled by code.
15	# Seen of the dataset: no data and no listing of its files. The registry's record of the match
16	# between paper and dataset (papers/match/openneuro-ds000149.yaml) was read. It says that the file
17	# list shows fifteen subjects with two experimental runs and one localizer run each, and that runs 3
18	# to 6 and the learning tests are not evident. No criterion was changed for that.
19	#
20	# Data the paper used (Methods; S1 Supporting Methods).
[... 828 more lines not kept]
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
ls -la paper; wc paper/*.txt; python tools/claims_check.py claims/aminoff-2015.yaml $(ls paper/*.txt | grep -v data-desc); grep -n -A12 '^checks:' claims/aimon-2019.yaml | cut -c1-600; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0128840.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  which pdftotext; P=paper/10.1371-journal.pone.0128840.supp-pone.0128840.s002.pdf; pdftotext -layout $P $TMPDIR/s2.txt || python -c "
import sys
try:
    import pypdf as m
except ImportError:
    import fitz as m
print(m)"; cat $TMPDIR/s2.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0128840.supp-pone.0128840.s002.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement reads fine as a PDF. I'll recompute the printed statistics and check the four supplement quotes against the PDF text.

**Agent calls Bash**

```bash
which mutool gs qpdf pdf2txt.py; python -c "import pdfminer" 2>&1|tail -1; python -c "import scipy" 2>&1 | tail -1
cat > $TMPDIR/s2.txt <<'E'
In part, guided by our behavioral data, we chose to use only the first two runs of the study in that these runs were the only ones in which all the participants performed at high levels, missing less than 10% of the task trials (see range values in Row 1, Table S2). Reinforcing our assumption that Runs 1 and 2 reflect better data quality relative to Runs 3-6, the cumulative movement across Runs 1 and 2 was relatively small for all participants, whereas across all six runs, some participants showed unsatisfactory levels of movement.
This is illustrated in Figure S2: in both the associative processing contrast (the average of SPID, SP, and ID versus NA) and the scene processing contrast (Scenes versus Objects and Scrambled) the magnitude of the effect decreased. The reduction was not significantly different between these contrasts, except in the LH OPA where the reduction was more pronounced in the associative processing condition.
E
python tools/claims_check.py claims/aminoff-2015.yaml paper/10.1371-journal.pone.0128840.txt $TMPDIR/s2.txt
cat > $TMPDIR/p.py <<'E'
import math
def betacf(a,b,x):
    c=1;d=1-(a+b)*x/(a+1);d=1/d;h=d
    for m in range(1,500):
        aa=m*(b-m)*x/((a+2*m-1)*(a+2*m));d=1/(1+aa*d);c=1+aa/c;h*=d*c
        aa=-(a+m)*(a+b+m)*x/((a+2*m)*(a+2*m+1));d=1/(1+aa*d);c=1+aa/c;h*=d*c
        if abs(d*c-1)<1e-14:break
    return h
def I(a,b,x):
    bt=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log(1-x))
    return bt*betacf(a,b,x)/a if x<(a+1)/(a+b+2) else 1-bt*betacf(b,a,1-x)/b
def F(f,m,n): return I(n/2,m/2,n/(n+m*f))
for f,m,n,p in [(5.13,3,42,.004),(6,3,42,.002),(3.58,3,42,.021),(3.33,3,42,.03),(2.16,3,42,.11),(1.95,3,42,.14),(5.01,1,13,.04),(3.97,1,13,.07),(3.25,3,39,.03),(9.4,3,15,.001),(3.69,3,15,.04),(3.37,3,15,.05),(4.38,1,14,.055),(8.88,1,14,.01),(8.21,1,14,.01),(5.29,1,14,.04),(3.69,1,14,.08),(1.46,1,14,'ns'),(5.85,4,56,.001),(8.05,1,14,.01),(2.69,4,56,.04),(7.57,1,14,.016),(1.22,1,14,'ns'),(8.89,4,56,1.2e-5),(19.85,4,56,1e-7)]: print('F',f,m,n,'%.3g'%F(f,m,n),p)
for t,p in [(4.13,.001),(3.05,.009),(3.06,.008),(1.88,.08),(4.29,.001),(7.38,3e-6),(2.24,.04)]: print('t',t,'%.3g'%F(t*t,1,14),p)
for r,p in [(.55,.03),(.57,.02),(.61,.02),(.62,.015)]: print('r',r,'%.3g'%F(r*r*13/(1-r*r),1,13),p)
print(sum(math.comb(15,k) for k in range(12,16))/2**15,sum(math.comb(15,k) for k in range(11,16))/2**15)
print(24+18*16+17*10, 24+18*16+17*8, 224*2, 7*60+32)
E
python $TMPDIR/p.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The statistics and supplement quotes hold. I found a few text errors and will correct those.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/aminoff-2015.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""#   phase-scrambled images. Task: press when the fixation cross turns red, twice per block. Only
#   runs 1 and 2 are analysed, except in Figure S2 and Tables S2 and S3.
""","""#   phase-scrambled images. Task: press when the fixation cross turns red, twice per block. Only
#   runs 1 and 2 are analysed, except in Figure S2 and Tables S2 and S3.
#   The printed timings disagree. With 10 s fixation blocks a run lasts 482 s, the Methods give 7 min
#   32 s (452 s), and 224 volumes last 448 s, which 8 s fixation blocks would fill exactly. Block
#   onsets are therefore to be taken from the dataset and not built from the printed 10 s.
""")
r("""The reported degrees of freedom, such as
#    F(3,42), are uncorrected, so no sphericity correction is applied.
""","""The reported degrees of freedom, such as
#    F(3,42), are uncorrected, and the printed p-values are the ones these give (F(3,42) = 5.13 gives
#    .0041, printed as p < .004), so no sphericity correction is applied.
""")
r("They are recorded as printed, and the criteria use .05.\n","""They are recorded as printed, and the criteria use .05, except
# for the left PPA in pattern-scenes-over-objects, as explained there.
""")
r("""The posterior to anterior gradient is reliable in individual participants and is not a
    product of group averaging.""","""The posterior to anterior gradient remains highly reliable in individual participants and
    so does not appear to be a by-product of group averaging.""")
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-30
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, experimental runs. Added that the printed timings disagree (10 s fixation blocks give 482 s, the Methods say 452 s, 224 volumes last 448 s), because block onsets built from the printed 10 s would be wrong.
  - Header, M5. The reason for applying no sphericity correction now also cites the printed p-values, which match the uncorrected degrees of freedom when recomputed. Degrees of freedom alone do not show this.
  - Header, printed p-values. It said the criteria use .05 throughout, but pattern-scenes-over-objects uses .0555 for the left PPA, so the exception is now named.
  - gradient-individual-participants. The statement said the gradient "is not a product of group averaging". The paper says it "does not appear to be a by-product", so the statement now says that.
  - No change to the four supplement quotes (tables2-, tables3- and the two figs2-). The checker does not find them in the main text. They were read in the S1 Supporting Methods PDF, and the checker finds them in a transcription of those passages made by hand for this check, as no PDF text extractor was available.
  - Not settled. The ROI threshold used where FWE p < .01 was not, the ROI borders, the FDR variant, the PHC labelling procedure and the extent of the lingual section are not in the paper (O1, O2, O3, O7, O8). The readings are listed in the header.
  - Not settled. The rule for above chance learning in one participant, and the number of test trials, are not given (group-effect-rsc-opa, fig2b-above-chance-group). Only a rule that gives groups of 6 and 9 fits the paper.
  - Not settled. The paper gives no test or number for gradient-individual-participants, fig3b-cumulative-extent, fig3a-gradient-within-halves and s1fig-rh-spatial-gradient. Their criteria are this file's rules for the pattern described, and each says that no test is given.
  - Not settled. The images of Figures 1 to 3, S1 Fig and S1 Table were not supplied, so the claims from them were checked against the text and legends only.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py
python tools/claims_check.py claims/aminoff-2015.yaml paper/10.1371-journal.pone.0128840.txt
python tools/claims_check.py claims/aminoff-2015.yaml paper/10.1371-journal.pone.0128840.txt $TMPDIR/s2.txt
python -c "
import yaml;d=yaml.safe_load(open('claims/aminoff-2015.yaml'));print(all(isinstance(c,str) for c in d['checks'][0]['changes']),d['checks'][0]['date'])"
grep -nP '—|\brather\b' claims/aminoff-2015.yaml; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

**The file is ready for an attempt (`ready: true`).** I made four small corrections and changed no criterion, expected value or id.

**Checker result**
- **Against the main text:** `claims/aminoff-2015.yaml: 30 claims, 30 quotes, 42 statistical values, 4 problems`. All four are "QUOTE NOT FOUND", for `tables2-missed-trials-runs-1-2`, `tables3-movement-runs`, `figs2-adaptation-decrease` and `figs2-adaptation-lh-opa`.
- **With the supplement added:** 0 problems. Those four quotes come from the S1 Supporting Methods PDF. I had no PDF text extractor, so I read the PDF and typed out the passages by hand for the checker.

I also recomputed the p-values from the printed F, t and r values. They match the printed bounds or fall close to them.

**Changes**
- **`gradient-individual-participants`:** the statement said the gradient "is not a product of group averaging". The paper says only that it "does not appear to be a by-product", so the statement now says that.
- **Header, run timing:** added that the printed timings disagree. Fixation blocks of 10 s give 482 s, the Methods say 452 s, and 224 volumes last 448 s. Block onsets should come from the dataset.
- **Header, M5:** the reason for no sphericity correction now also cites the printed p-values, which match the uncorrected degrees of freedom.
- **Header, thresholds:** it said every criterion uses .05. It now names the exception, .0555 for the left PPA in `pattern-scenes-over-objects`.

**Coverage:** each main finding has a claim, and no claim comes from outside this paper.

**What remains open**
- **ROI and map methods:** the paper does not give the looser ROI threshold, the ROI borders, the FDR variant, the parahippocampal labelling procedure or the extent of the lingual section. The header lists the readings, except for the looser threshold's level, which it notes is not given.
- **Learning groups:** the rule for "above chance" in one participant and the number of test trials are not given. This affects `group-effect-rsc-opa` and `fig2b-above-chance-group`. Only a rule that gives groups of 6 and 9 fits the paper.
- **Claims with no test in the paper:** the criteria for `gradient-individual-participants`, `fig3b-cumulative-extent`, `fig3a-gradient-within-halves` and `s1fig-rh-spatial-gradient` are the file's own rules, and each says so.
- **Figures not supplied:** the images of Figures 1 to 3, S1 Fig and S1 Table were missing, so I checked those claims against the text and legends only.

## End of run

10 turns, 2 minutes, $1.01 at API prices, result: success.
