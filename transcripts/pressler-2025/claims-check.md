# pressler-2025 · claims-check · run 51779985566

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims; wc paper/*; python tools/claims_check.py claims/pressler-2025.yaml paper/*.txt; grep -n -i "reader" docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/pressler-2025.yaml"
}
```

```
1	# Claims for Pressler & Strowbridge (2025), "Early and Late Phases of Sensory-Evoked Olfactory
2	# Bulb Inhibition Are Mediated by Parallel Local Circuits", on dandiset 001789.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. paper/10.1523-jneurosci.1198-25.2025.txt, the version of record (J Neurosci,
7	# doi:10.1523/jneurosci.1198-25.2025) from the PubMed Central web page, with Introduction,
8	# Materials and Methods, all figure legends, Results and Discussion. The text cites no supplement.
9	# No PDF was supplied, so the figures themselves were not seen; values shown only as bars or
10	# points in a figure are not given here. Two results are described as data not shown or without a
11	# figure. The dataset's data and files were not looked at, only its title and description, which
12	# say it is the dataset of this paper and do not list the experiments it holds.
13	#
14	# Code. The only code the paper links is the two-photon imaging control software
15	# (github.com/StrowbridgeLab/Toronado-Laser-Scanning, commit 6f00193). Its file list and part of
16	# its ReadMe were read: it operates the microscope and holds no electrophysiology analysis. The
17	# "custom Python programs" that detected EPSPs and computed the measures are not linked. The
18	# papers cited for the detection algorithm (Larimer and Strowbridge 2008, 2010; Hyde and
19	# Strowbridge 2012) were not read.
20	#
[... 1094 more lines not kept]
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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; python tools/claims_check.py claims/pressler-2025.yaml paper/*.txt | tail -30; grep -l "^checks:" claims/*.yaml | head -3; grep -h -A25 "^checks:" claims/adams-2017.yaml claims/aimon-2019.yaml | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 400 paper/*.txt | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 400 paper/*.txt | tail -c +48001 | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 400 paper/*.txt | head -c 25000 | tail -c +1900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 400 paper/*.txt | head -c 48600 | tail -c +24900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -o ".\{60\}\(leak\|supplement\|not shown\).\{40\}" paper/*.txt
cat > $TMPDIR/s.py <<'E'
from scipy import stats as s
for n,t,d,p in [("1b",3.84,3,.015),("1e",4.62,10,.00095),("1f",4.05,10,.0023),("1h",2.973,10,.014),("1i",3.144,8,.014),("2c",3.53,9,.0064),("4b",4.856,9,.0009),("prel",4.671,8,.0016),("psb",3.36,6,.015),("4d",4.426,7,.0031),("4e",2.929,9,.017),("4f",3.092,4,.036),("5b",3.42,5,.019),("5c",4.10,5,.0094),("5e",7.89,4,.0014),("7c",2.466,16,.025),("7c2",2.544,18,.020),("7g",2.289,12,.041),("8g",5.182,6,.0021),("8h",3.223,11,.0081),("8apv",6.022,5,.0018),("9c",4.983,5,.0042),("9d",3.08,5,.027),("9f",4.205,5,.0084)]:
    print(n,p,"%.5f"%(2*s.t.sf(t,d)))
import numpy as np
def mw(U,a,b,m):
    # build data-free: exact/asymptotic
    from scipy.stats import norm
    mu=a*b/2; sd=(a*b*(a+b+1)/12)**.5
    if m=='exact':
        c=np.array([1.])
        # count dist via recursion
        from functools import lru_cache
        return None
    z=(abs(U-mu)-(.5 if m=='cc' else 0))/sd
    return 2*norm.sf(z)
def dist(a,b):
    from math import comb
    P=np.zeros((a+1,a*b+a*(a+1)//2+1));P[0,0]=1
    for r in range(1,a+b+1):
        for k in range(min(a,r),0,-1):
            P[k,r:]+=P[k-1,:P.shape[1]-r]
    q=P[a,a*(a+1)//2:]; return q/comb(a+b,a)
for U,p,dg in [(52,.00094,5),(21,.041,3),(None,.016,3)]:
  for a in range(2,15):
    for b in range(a,16):
      if U is None and (a>5 or b>5): continue
      q=dist(a,b)
      for u in ([U] if U else range(a*b//2,a*b+1)):
        if u>a*b: continue
        v=max(u,a*b-u)
        e=min(1,2*q[v:].sum())
        for nm,x in (("ex2",e),("ex1",e/2),("as2cc",mw(u,a,b,'cc')),("as1cc",mw(u,a,b,'cc')/2)):
          if abs(x-p)<=.51*10**-dg: print(U,p,nm,"n",a,b,"U",u,"%.6f"%x)
q=dist(6,13);print("3e exact2",2*q[78])
E
python $TMPDIR/s.py; git ls-remote https://github.com/StrowbridgeLab/Toronado-Laser-Scanning 2>&1 | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install scipy 2>&1 | tail -2; $TMPDIR/v/bin/python $TMPDIR/s.py
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python -m pip install --upgrade pip
1b 0.015 0.03115
1e 0.00095 0.00095
1f 0.0023 0.00232
1h 0.014 0.01397
1i 0.014 0.01372
2c 0.0064 0.00641
4b 0.0009 0.00090
prel 0.0016 0.00160
psb 0.015 0.01523
4d 0.0031 0.00306
4e 0.017 0.01678
4f 0.036 0.03650
5b 0.019 0.01884
5c 0.0094 0.00935
5e 0.0014 0.00140
7c 0.025 0.02535
7c2 0.02 0.02035
7g 0.041 0.04101
[... 13 more lines not kept]
```

**Agent**

The 24 t-test p-values recompute correctly, apart from the one-sided value the file already flags. I'm applying the corrections now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
f='claims/pressler-2025.yaml'; t=open(f).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("""points in a figure are not given here. Two results are described as data not shown or without a
# figure. The dataset's""","""points in a figure are not given here. The 5 ms step result is "data not shown"; several others
# are given in the Results with no panel of their own (GC resting potential, preladenant, PSB-603,
# spontaneous EPSP amplitude, GCL-evoked latency, tufted share of spikes). The dataset's""")
r("""#   Mann-Whitney U otherwise, SciPy 1.4.1. All tests are taken as two-sided, the SciPy default for
#   t tests. Recomputed from the printed T and df, the printed p-values are the two-sided ones,
#   except in fig1b-adenosine-peak (see there).
""","""#   Mann-Whitney U otherwise, SciPy 1.4.1. All tests are taken as two-sided, the SciPy default for
#   t tests. Recomputed from the printed T and df, the printed p-values are the two-sided ones,
#   except in fig1b-adenosine-peak (see there). The paper does not say whether its Mann-Whitney
#   tests are two-sided or exact; the printed p of Figure 3E is the exact two-sided value for U = 78
#   with 13 and 6 values, so the exact two-sided test is used for all of them.
""")
r("""  statement: Glomerular layer stimulation evokes depolarizations in granule cells with a long
    latency (3.49 ms on average), which the paper takes as a sign that they are disynaptic.""",
"""  statement: Glomerular layer stimulation evokes depolarizations (or inward currents under voltage
    clamp) in granule cells with a long latency (3.49 ms on average), which the paper takes as a
    sign that they are disynaptic.""")
r("""internal), control against CCPA. The test of CCPA against control is not named; the paper's
    test for the same cells before and after a drug is the paired t test (TEST INPUT readings).
""","""internal), control against CCPA. The test of CCPA against control is not named; readings are
    (a) the paired t test, the paper's test elsewhere for the same cells before and after a drug
    (TEST INPUT readings), (b) the unpaired t test on the integrals, the only test the Figure 2C
    legend names. The paper best supports (a), since the same cells are compared.
""")
r("""  - about: CCPA against CCPA + APV
    test: unpaired t test""","""  - about: comparison not stated in the legend; CCPA against CCPA + APV is one reading
    test: unpaired t test""")
r("""    test compares; the reading is percent of control in CCPA against percent of control in CCPA +
    APV, the two groups plotted. Unpaired t test. Reproduced when CCPA + APV is lower with
    p < 0.05.""","""    test compares; readings are (a) CCPA against CCPA + APV, as percent of control, (b) control
    against CCPA + APV, on the integrals. Unpaired t test. Reproduced when CCPA + APV is lower with
    p < 0.05.""")
r("""  - about: CCPA against CCPA + APV
    test: Mann–Whitney U test
    p: 0.016
    n: 5 mTCs""","""  - about: comparison not stated in the legend; CCPA against CCPA + APV is one reading
    test: Mann–Whitney U test
    p: 0.016
    n: 5 mTCs in the legend; the number of values per group is not given""")
r("""criterion: As fig2c-apv-mc-reduces, in mTCs, with the Mann-Whitney U test the legend names.
""","""criterion: As fig2c-apv-mc-reduces, with both of its readings, in mTCs, with the Mann-Whitney U
    test the legend names.
""")
r("""or test is printed for CCPA against control; the reading is the paired t test, as for
    MCs. Reproduced""","""or test is printed for CCPA against control; readings are (a) the paired t test, as for MCs,
    (b) the Mann-Whitney U test, the only test the Figure 2E legend names. The paper best
    supports (a), since the same cells are compared. Reproduced""")
r("""    value: 1.23
    tolerance: 0.123""","""    value: 1.23
    tolerance: 0.065""")
r("""    tolerance is 10%, wider than the SEM of 0.065, since the way the second response is measured is
    open. Reproduced""","""    tolerance is the paper's SEM; how the second response is measured is open and is covered by the
    two readings. Reproduced""")
r("""    value: 1.2
    tolerance: 0.12
""","""    value: 1.2
    tolerance: 0.09
""")
r("""    The two means are compared with the expected values and reported either way.""",
"""    The two means are compared with the expected values, with the paper's SEMs as tolerances, and
    reported either way.""")
r("""    test (TEST INPUT readings); percent under the PERCENT readings. Reproduced when the rate falls
    with p < 0.05 and the percent is within tolerance under one reading; partially""",
"""    test (TEST INPUT readings); percent under the PERCENT readings. The legend's 43% is used; the
    Results round the same reduction to "∼50%". Reproduced when the rate falls
    with p < 0.05 and the percent is within tolerance under one reading; partially""")
r("""slopes > 750 mV/s and no dendrodendritic EPSPs (Results, paragraph 8).""",
"""slopes > 750 mV/s and no dendrodendritic EPSPs (Results, paragraph 8; Figure 5E legend).""")
r("""criterion: Total length of primary axon and collaterals per cell. Mann""",
"""criterion: Total length of primary axon and collaterals within the GCL per cell (Results,
    paragraph 3). Mann""")
r("""    gabazine. "Abolishes" is given no threshold; the reading used here is that no IPSC is detected
    in gabazine in more than 5% of the control number. Reproduced when this holds in every MC with
    gabazine.""","""    gabazine. "Abolishes all inhibitory responses" (Figure 8B legend) is read literally, as no IPSC
    detected in gabazine. Reproduced when this holds in every MC with gabazine; partially
    reproduced when the number falls in every such MC but some IPSCs remain. The percent of
    control is reported.""")
r("""    reduced by more than half but remains, since the Results say "greatly reduced" where the legend
    says "abolishes".""","""    reduced by more than half but remains, since the Results say "greatly reduced" where the legend
    says "abolishes". The paper gives no threshold for "greatly"; one half is a choice made here.""")
t=t.rstrip('\n')+'''
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, text read. It said two results lack a figure; more do (preladenant, PSB-603, spontaneous EPSP amplitude, GCL-evoked latency, tufted share of spikes, GC resting potential). Now listed.
  - Header, tests. The side of the Mann-Whitney tests was covered only by the t test default. The Figure 3E p-value (7.37e-5) is the exact two-sided value for U = 78 with 13 and 6 values, so the exact two-sided test is now named.
  - fig1a-gc-epsp-latency. The statement left out "or inward currents under voltage-clamp conditions" (Results, Adenosine modulation, paragraph 1); added.
  - fig2c-ccpa-mc-no-change, fig2e-ccpa-mtc-no-change. The criteria used only the paired t test although the Figure 2C and 2E legends name an unpaired t test and a Mann-Whitney U test; these are added as second readings, with the paired test as the better supported.
  - fig2c-apv-mc-reduces, fig2e-apv-mtc-reduces. The statistics stated the comparison as CCPA against CCPA + APV as if printed; the legends do not say. Marked as a reading, and control against CCPA + APV added as the other. For mTCs, n now says that the values per group are not given.
  - fig3e-landd-ppr. Tolerance changed from 0.123 to the paper's SEM, 0.065. The reason for the wider one (an open measure) is already covered by running both readings.
  - fig4-adenosine-amplitude-ns. Control tolerance changed from 0.12 to the paper's SEM, 0.09, as for the adenosine mean.
  - fig4d-ccpa-spontaneous-rate. Added that the Results give "∼50%" where the legend gives 43%.
  - fig5e-glomerular-probability. The selection of experiments with both failures and EPSPs is from the Figure 5E legend, now cited.
  - fig6d-axon-length. Added that the length is measured within the GCL (Results, Which olfactory bulb principal cell axons, paragraph 3).
  - fig8b-gabazine-block. The 5% threshold was not from the paper and its wording was unclear. "Abolishes" is now read literally as no IPSC detected, with a partial outcome when some remain.
  - fig8c-glutamate-block. The one-half threshold for "greatly reduced" is now marked as a choice made here.
  - Checked. All 24 t test p-values were recomputed from the printed T and df and agree two-sided, except fig1b-adenosine-peak, which is one-sided as its criterion says.
  - Open. fig1e-ccpa-initial-integral. The checker does not find 0.00095 because the text prints "p = 00095"; T = 4.62 with df = 10 gives 0.00095, so the value stays.
  - Open. fig6d-axon-length. Which comparison has U = 52 and which U = 21 cannot be told from the text, and the numbers of mTCs and eTCs are not given.
  - Open. fig7c-etc-larger-than-mc-mtc, fig7g-osn-spike-count. The legends print paired t tests between different cells; the unpaired reading rests on the printed df, and Figure 7G does not name the two types compared.
  - Open. fig8h-ccpa-late-frequency. The legend gives 4 to 24 ms and the Results 24 to 200 ms for the same plot; both are readings.
  - Open. The detection settings, the sweeps averaged, the baseline period and the success rule are not in the paper. The header lists readings, some with values chosen there (10 ms baseline, last half of sweeps), so outcomes that depend on them rest on assumptions.
  - Open. Some criteria use cutoffs chosen in this file and labelled so, because the paper gives none (fig6b-step-firing-patterns, fig7c-etc-hyperpolarized reading b, fig8c-glutamate-block, fig8d-ccpa-late-variable).
  - Open. No PDF was supplied, so values shown only in figures could not be checked.
'''
open(f,'w').write(t)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/pressler-2025.yaml paper/*.txt
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/pressler-2025.yaml'));print(len(d['claims']),d['checks'][0]['date'],all(isinstance(x,str) for x in d['checks'][0]['changes']))
E
grep -n -i "—\|rather" claims/pressler-2025.yaml; git status --short; git diff --stat; awk 'length>100' claims/pressler-2025.yaml | grep -v '^  - ' | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file is ready for an attempt: I corrected it against the paper and set `ready: true`.

**Checker:** `62 claims, 62 quotes, 37 statistical values, 1 problems`. The one problem is the p-value in `fig1e-ccpa-initial-integral`. The paper prints "p = 00095", and T = 4.62 with df = 10 gives 0.00095, so I kept the value.

I also recomputed all 24 t-test p-values from the printed T and df. All agree as two-sided except `fig1b-adenosine-peak`, which is one-sided, as the file already said.

**Changes, by claim**
- **Header:** it now lists all the results that have no figure panel; it had said there were only two. It also names the exact two-sided Mann-Whitney test, which matches the printed p-value for Figure 3E.
- **`fig1a-gc-epsp-latency`:** the statement now includes "inward currents under voltage clamp", as in the paper.
- **`fig2c-ccpa-mc-no-change`, `fig2e-ccpa-mtc-no-change`:** the tests named in the legends are added as second readings. The paired test stays preferred.
- **`fig2c-apv-mc-reduces`, `fig2e-apv-mtc-reduces`:** the comparison tested was given as if the paper stated it, but the legends do not say. It is now marked as a reading, with control against CCPA + APV as the alternative.
- **`fig3e-landd-ppr`, `fig4-adenosine-amplitude-ns`:** tolerances now use the paper's SEMs (0.123 to 0.065, and 0.12 to 0.09 for the control mean).
- **`fig4d-ccpa-spontaneous-rate`:** it now notes that the Results say "∼50%" where the legend says 43%.
- **`fig5e-glomerular-probability`, `fig6d-axon-length`:** I added the missing legend citation to the first and "within the GCL" to the second.
- **`fig8b-gabazine-block`:** I removed an invented 5% threshold. "Abolishes" now means no IPSC detected, with a partial outcome if some remain.
- **`fig8c-glutamate-block`:** the one-half cutoff is now labelled as the file's own choice.

**Coverage:** each main finding has a claim, and no claim comes from outside this paper.

**Still open (recorded under `checks`)**
- **Figure 6D:** the text does not say which comparison has U = 52 and which has U = 21, or how many tufted cells there were.
- **Figures 7C and 7G:** the legends print paired t tests between different cells, and 7G does not name the two cell types compared.
- **Figure 8H:** the legend gives a 4 to 24 ms window, but the Results give 24 to 200 ms.
- **Methods the paper leaves out:** event detection settings, which sweeps were averaged, the baseline period and what counts as a success. Outcomes that depend on these rest on assumptions.
- **Cutoffs chosen in the file:** a few criteria use cutoffs the paper does not give, and they are labelled as such.
- **Figures not seen:** no PDF was supplied, so values shown only in figures were not checked.

Only `claims/pressler-2025.yaml` was changed, and nothing was committed.

## End of run

12 turns, 2 minutes, $1.18 at API prices, result: success.
