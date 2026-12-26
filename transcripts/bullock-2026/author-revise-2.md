# bullock-2026 · author-revise-2 · run 51936910095

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/bullock-2026/verifier-2-report.md; ls -R entries/bullock-2026 | head -80; ls paper transcripts/bullock-2026 questions; git log --stat -3 | head -60
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results/br6nrxnp6.txt

Preview (first 2KB):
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
[... 19 more lines not kept]
```

```
Sat Dec 26 10:55:40 UTC 2026
# Verifier report, round 2: bullock-2026-01 (figshare 32209947 v1)

The claims file has 52 claims and the attempt record has 52 outcomes with matching ids: 9 reproduced, 5 partially reproduced, 10 not reproduced and 28 blocked (27 data_missing, 1 other). The Summary (cell 90) and README give the same counts. Cell numbers count from 0 and include markdown cells. I did not download the data or re-run the notebook. `docs/protocol.md` was not among my materials, so I take its rules as the record and the task quote them.

## 1. Outcomes and assumptions

I agree with all 52 outcomes. One of them, `fig2c-su-inc-dec-counts`, rests on an assumption that is not fully stated.

**Tested claims, no assumption flagged**

| Claim | Outcome | Basis |
|---|---|---|
| participant-target-link | reproduced, agree | All LFP counts match (cell 12). |
| fig1d-lombard-intensity | reproduced, agree | p = 0.0138, n = 3 (cell 15). |
| fig1e-lombard-every-participant | reproduced, agree | 3 of 3 participants and 4 of 4 runs (cell 18). |
| figs1-f0-increase | reproduced, agree | p = 0.0179 (cell 21). |
| epoch-durations | reproduced, agree | All three are within tolerance (cell 24). Speech is one unbroken mark per trial (cell 3). |
| fig1f-warping-aligns-intensity | reproduced, agree | Steeper in every line of cell 27. |
| fig2b-lfp-positive-only | reproduced, agree | 0 DEC sites under every reading and seed (cell 33). |
[... 497 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p docs/protocol.md
```

```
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

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/bullock-2026-01.yaml entries/bullock-2026/*; cat entries/bullock-2026/README.md entries/bullock-2026/entry.yaml; cat transcripts/bullock-2026/author-revise-1-report.md
```

```
1070  10128  65436 attempts/bullock-2026-01.yaml
    57    802   4714 entries/bullock-2026/README.md
    21    110    815 entries/bullock-2026/entry.yaml
   493   3249  24806 entries/bullock-2026/lombard.py
  1940  15347 113743 entries/bullock-2026/reproduce_bullock_2026.ipynb
     7      7     53 entries/bullock-2026/requirements.in
  1448   2915 118986 entries/bullock-2026/requirements.lock.txt
  5036  32558 328553 total
# Bullock, Vissani, Bush et al. (2026) from figshare 32209947

Tests the findings of [Bullock et al. (2026)](https://doi.org/10.1038/s41467-026-77937-8) that can be
tested on [figshare 32209947, version 1](https://doi.org/10.6084/m9.figshare.32209947.v1), which holds
high-gamma LFP power and unit firing rates of 3 of the paper's 23 participants.

| Claim | Outcome |
|---|---|
| Participants spoke louder in NOISE than in QUIET | Reproduced |
| Every participant showed the increase | Reproduced |
| F0 was higher in NOISE | Reproduced |
| STIMULUS 1.97 s, reaction time 0.97 s, SPEECH 2.3 s | Reproduced |
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/bullock-2026-01.yaml | sed -n 1,560p
```

```
<persisted-output>
Output too large (34.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results/bnehpkoj3.txt

Preview (first 2KB):
schema_version: 3
id: bullock-2026-01
datasets:
- archive: figshare
  id: '32209947'
  version: '1'
  doi: 10.6084/m9.figshare.32209947.v1
  relation: primary
paper: doi:10.1038/s41467-026-77937-8
date: 2026-12-26
entry: bullock-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/bullock-2026-01.yaml | sed -n 561,1070p
```

```
- The paper's lambda values and the code's drift removal are shown as variants. The number of lambda
    values in the search (28) is a standard choice.
  - The variance explained is computed as in A06, which passes no noise covariance to dpca. The Methods
    say only "standard parameters".
  - With 4 units at most 8 components exist, not 10.
  - The number of repetitions of the cross-validation is not in the Methods ("standard parameters"). A06
    uses 100. 100 leave the choice for LFP to chance (0.215 or 0.464 by seed), so 2000 are used, at which
    all five seeds agree. 100 under the claim's seed is a variant.
  notes: The majority sign holds in 68 of 100 bins in LFP and 60 in units at every seed (69 and 61 with
    the code's drift removal, 63 and 59 with the paper's lambda). Standard deviation over time divided
    by the mean 1.9 in LFP and 89 in units. NOISE minus QUIET in units is negative from the gap to PREP
    and positive in speech, and rests on unit982, which has nearly all the weight of this component.
- claim: fig4-su-noise-decoding
  outcome: not_reproduced
  notebook: reproduce_bullock_2026.ipynb
  output: claim:fig4-su-noise-decoding
  measured: 52.5
  deviations:
  - Three of the paper's 23 participants (10 LFP site-runs of its 100, 4 units of its 58), the ones deposited.
  - Lambda is the one found for the whole data set, as in A06.
[... 490 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bullock-2026; python3 - <<'E'
import json
nb=json.load(open('reproduce_bullock_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if i<48: print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (47.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results/bgg2ibzjz.txt

Preview (first 2KB):
##### 0 markdown 
# Reproducing Bullock, Vissani, Bush et al. (2026) from figshare 32209947

Paper. Bullock, Vissani, Bush et al. (2026). Independent basal ganglia neural populations encode speech production and ambient-noise levels. *Nature Communications*. [doi:10.1038/s41467-026-77937-8](https://doi.org/10.1038/s41467-026-77937-8). The claims file was written from the full text of the version of record (PubMed Central, PMC13710957), without the supplement.

Dataset. [figshare:32209947](https://doi.org/10.6084/m9.figshare.32209947.v1), version 1. The paper does not name this item, so it cites no version. Version 1 is the most recent published version and the only one seen.

What it holds. High-gamma power (BGA) of LFP contacts and firing rates of single units for 3 of the paper's 23 participants, with trial events, voice intensity and pitch. One participant had a GP target and two had STN. There are 10 LFP site-runs of the paper's 100, and 4 units with data of its 58, all in STN.

Outside input. The DBS target of each participant is not in the deposit. It is read from `A01_00_subject-metadata.tsv` in the paper's [code repository](https://github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN) at commit 5172e0b. Claims marked "with labels" use it and depend on the link claim.

Which claims are tested. With so small a part of the data, some tests can give only one answer. A claim is tested here when the deposited data could in principle both meet its criterion, in full or for the partial outcome it names, and fail it. It is blocked when something it needs is missing, when no result could reach the paper's threshold or tolerance (or, for a claim of absence, fail it) with the participants, sites or units deposited, or when a c
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bullock-2026; python3 - <<'E'
import json
nb=json.load(open('reproduce_bullock_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if i>=48: print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
```

**Agent calls Bash**

```bash
ls -R executed 2>/dev/null | head -20; cat entries/bullock-2026/lombard.py
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results/b9iwfhxbm.txt

Preview (first 2KB):
/bin/bash: line 1: cd: entries/bullock-2026: No such file or directory

##### 48 code ['claim:fig2d-lfp-peak-times']
def peaks(q, k, off, h="methods"):
    return {r: np.array([SL[s.id, h, q]["peak"] for s in ss]) for r, ss in inc(q, k, off, h).items()}

def boot_peaks(p, off, reading):
    """(a) one site per sample (Methods). (b) the mean of as many sites as the region has, drawn with replacement: A04v5
    notes that its number "should be set according number of channels in each group". (b_20), A04v5's own number, 20,
    set for the paper's larger groups."""
    rng = L.rng_for("fig2d-lfp-peak-times", off)
    size = {"a": lambda n: 1, "b": lambda n: n, "b_20": lambda n: 20}[reading]
    return {r: v[rng.integers(0, len(v), (500, size(len(v))))].mean(1) for r, v in p.items()}

def ci(v):
    return f"{v.mean():.2f} [{np.quantile(v, .025):.2f}, {np.quantile(v, .975):.2f}]"
[... 18 more lines not kept]
```

```
Exit code 1
cat: entries/bullock-2026/lombard.py: No such file or directory
```

**Agent calls Bash**

```bash
cd  && ls; ls -R executed | head -20; T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results; head -c 28000 $T/bgg2ibzjz.txt
```

```
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
protocol.lock
[... 435 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results; tail -c +28001 $T/bgg2ibzjz.txt
```

```
for("fig3e-lfp-proportions", off)
    CM[off] = pd.DataFrame([L.channel_model(s, rng) for s in lfp]).set_index("site")
cols = ["region", "n_quiet", "n_noise", "NOISE_coef", "NOISE_F", "NOISE_pF", "NOISE_a", "NOISE_b", "SPEECH_coef", "SPEECH_F", "SPEECH_pF", "SPEECH_a", "SPEECH_b"]
print(CM[0][cols].round(4).to_string())
print("\nPercent of", len(lfp), "LFP sites (paper: SPEECH 44 +/- 4.4, NOISE 10 +/- 1; 5% expected by chance for each factor)")
for off in OFFSETS:
    print(f"seed +{off:<5d}", "; ".join(f"reading ({k}) SPEECH {100 * CM[off]['SPEECH_' + k].mean():.0f}, NOISE {100 * CM[off]['NOISE_' + k].mean():.0f}" for k in "ab"))
print("By participant, reading (b), seed +0:", CM[0].groupby("subject")[["SPEECH_b", "NOISE_b"]].sum().astype(int).to_dict("index"))
for off in OFFSETS:
    rng = L.rng_for("fig3e-lfp-proportions", off)
    v = pd.DataFrame([L.channel_model(s, rng, merge=True) for s in lfp])
    print(f"Variant, neighbouring blocks of one condition merged, seed +{off:<5d}", "; ".join(f"({k}) SPEECH {100 * v['SPEECH_' + k].mean():.0f}, NOISE {100 * v['NOISE_' + k].mean():.0f}" for k in "ab"))
rng = L.rng_for("fig3e-lfp-proportions", 1)
V = pd.DataFrame([L.channel_model(s.code_selection(), rng, 500, True) for s in lfp])
print("Variant, A04v5's settings and trial exclusions:", "; ".join(f"({k}) SPEECH {100 * V['SPEECH_' + k].mean():.0f}, NOISE {100 * V['NOISE_' + k].mean():.0f}" for k in "ab"))
n = len(lfp)
print(f"\nIf the paper's rates held at these {n} sites: P(no NOISE site) = {stats.binom.pmf(0, n, .1):.2f}, "
      f"P(at least {CM[0].SPEECH_b.sum()} SPEECH sites) = {stats.binom.sf(CM[0].SPEECH_b.sum() - 1, n, .444):.2f}, "
      f"P(both within tolerance) about {stats.binom.pmf(4, n, .444) * stats.binom.pmf(1, n, .1):.2f} (sites taken as independent)")

[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results; head -c 28000 $T/b9iwfhxbm.txt
```

```
/bin/bash: line 1: cd: entries/bullock-2026: No such file or directory

##### 48 code ['claim:fig2d-lfp-peak-times']
def peaks(q, k, off, h="methods"):
    return {r: np.array([SL[s.id, h, q]["peak"] for s in ss]) for r, ss in inc(q, k, off, h).items()}

def boot_peaks(p, off, reading):
    """(a) one site per sample (Methods). (b) the mean of as many sites as the region has, drawn with replacement: A04v5
    notes that its number "should be set according number of channels in each group". (b_20), A04v5's own number, 20,
    set for the paper's larger groups."""
    rng = L.rng_for("fig2d-lfp-peak-times", off)
    size = {"a": lambda n: 1, "b": lambda n: n, "b_20": lambda n: 20}[reading]
    return {r: v[rng.integers(0, len(v), (500, size(len(v))))].mean(1) for r, v in p.items()}

def ci(v):
    return f"{v.mean():.2f} [{np.quantile(v, .025):.2f}, {np.quantile(v, .975):.2f}]"

print("Paper: STN 0.85 [0.58, 1.13], GP 1.3 [1.18, 1.54] s")
PK = {}
for k in "ab":
[... 378 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results; tail -c +28001 $T/b9iwfhxbm.txt
```

```
nsignificant relationship the two encoding vectors (Fig. 4E ; Kendall correlation, p = 0.01)

(Results, Population analysis demixes and decodes, paragraph 8; Figure 4E)

##### 84 code ['claim:fig4e-lfp-encoding-independent']
def encoding(kind):
    for how in ("methods", "code"):
        for off in OFFSETS + ("100 reps", "paper"):
            d = D[kind, how, off]
            a, b = d["V"][:, d["which"] == CI][:, 0], d["V"][:, d["which"] == NO][:, 0]
            tau = stats.kendalltau(a, b)
            print(f"drift {how:7s} {off!s:8s} Kendall tau {tau.statistic:+.2f}, p = {tau.pvalue:.4f}; angle {np.degrees(np.arccos(np.clip(a @ b, -1, 1))):.0f} degrees")
encoding("LFP")

##### 85 markdown 
**Result: reproduced.** Kendall p = 0.073, above the paper's threshold of 0.001 and, unlike the paper's 0.01, also above 0.05. With A04v5's drift removal p = 0.047. This does not show independence. The two weight vectors lie at 156 degrees, or 24 from opposite, where the paper has 67 (or 113), so they are closer to parallel than in the paper. With 10 sites the test has little power.

##### 86 markdown 
## Blocked claims

[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results; tail -c +2000 $T/bnehpkoj3.txt | head -c 29000
```

```
icipants (p = 9e-40, 3e-24, 1e-30), single runs
    4 of 4.
- claim: lombard-spl-increase
  outcome: blocked
  blocked_by: data_missing
  notes: The echo-cancelled audio and its calibration beeps are not in the deposit. Its intensity column
    is normalized (0.01 to 0.99), with no dB scale. Looked for in the deposit the paper names (DABI U01NS117836),
    which gives an anonymous request an empty page, and in the paper's code repository, which does not
    hold these data.
- claim: figs1-f0-increase
  outcome: reproduced
  notebook: reproduce_bullock_2026.ipynb
  output: claim:figs1-f0-increase
  deviations:
  - Three of the paper's 23 participants (10 LFP site-runs of its 100, 4 units of its 58), the ones deposited.
  - Vowel onsets are not deposited, so F0 is averaged over every speech sample with a pitch above 0, voiced
    consonants included, and not over vowels (criterion, B01).
  notes: One-sided paired t-test t = 5.15, p = 0.0179, n = 3. Means 127.5 and 134.3, 82.6 and 87.7, 112.5
    and 122.5 Hz. 62% to 84% of speech samples have a pitch value.
- claim: figs1-vowel-duration-increase
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/bullock-2026/result.json | head -30; python3 - <<'E'
import json
nb=json.load(open('executed/bullock-2026/reproduce_bullock_2026.ipynb'))
for i in (3,6,10,30,33,36,48,51,54,57,63,75,78,81,87,88):
    print("#####",i)
    for o in nb['cells'][i].get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(''.join(t)[:6500])
E
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results/bbz2rpslk.txt

Preview (first 2KB):
{
 "entry": "bullock-2026",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_bullock_2026.ipynb",
   "ok": true,
   "seconds": 231,
   "error": null
  }
 ]
}
##### 3
Trial windows by participant, run and condition (0 QUIET, 1 NOISE):
noise              0   1
kind subject run        
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/bullock-2026/lombard.py | head -c 25500
```

```
"""Loading and measures for the figshare deposit of Bullock, Vissani, Bush et al. (2026), item 32209947, version 1.

The deposit holds six parquet files of three participants, DM1015, DM1033 and DM1037: one table of LFP broadband
gamma power per participant and one table of unit firing rates per participant and run, all at 100 Hz. Each table is
a stack of windows of 882 (LFP) or 900 (firing rate) samples around each stimulus onset, so neighbouring windows
overlap and one sample can be in the table twice. A trial is one such window here.

Where each parameter comes from. "Methods", "Results" and "legend" are the paper's (doi:10.1038/s41467-026-77937-8).
"A04v5" is A04v5_analyze_all_trials_bandpower_table.R and "A06" is A06_dpca.m, in the folder
20230524-subctx-lfp-group-PLB of github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit
5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320. "Criterion" is the claim's criterion in claims/bullock-2026.yaml.
"""
import hashlib
import io
import json
import re
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor
[... 473 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/bullock-2026.yaml'))
for x in c['claims']:
    if x['id'] in ('fig2c-su-inc-dec-counts','fig3f-su-anticorrelated','fig3f-su-proportions','noise-coding-more-common-in-units','fig4-su-noise-decoding','fig4c-lfp-noise-decoding-weak','fig3e-lfp-proportions','figs9-su-noise-both-signs'): print(yaml.dump(x,sort_keys=False,width=160))
E
cat questions/README.md | head -40; ls questions/bullock-2026.yaml; grep -n "findings" -A25 schemas/*attempt* | head -150; which python; git status --short | head
```

```
id: fig2c-su-inc-dec-counts
statement: Of 58 single units, 26 increased and 12 decreased their firing rate around speech, and 20 were not significantly modulated.
source: Results, STN and GP are modulated by speech production, paragraph 6; Figure 2C and 2E
quote: There were 26/58 INC SUs and 12/58 DEC SUs, leaving 20/58 SUs that were not significantly task-modulated
expected:
- quantity: units of increasing type
  value: 44.8
  tolerance: 4.5
  unit: percent
- quantity: units of decreasing type
  value: 20.7
  tolerance: 2.1
  unit: percent
- quantity: units not modulated
  value: 34.5
  tolerance: 3.4
  unit: percent
criterion: Units are typed by the sign of the largest absolute coefficient in the -2 to 2 s window around speech onset (Results, same paragraph). Two readings of
  the test. (a) The sliding-window unpaired t-tests of the Methods with A04v5's settings, each of (s1) and (s2) of the opening comment. (b) The "sliding-window bootstrapped
  mean differences" of the Results, with the same windows and 500 draws, a window being significant when its 95% interval excludes 0. Reproduced when all three percentages
[... 275 more lines not kept]
```

**Agent**

The report has no disagreements on outcomes, so this round is text corrections and a few extra outputs. I'm checking the executed numbers behind each point before editing.

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results/bbz2rpslk.txt; head -c 24000 $T | tail -c +2000
```

```
3_unit3217    STN unit    True            58     12     10  1.761  40.645  86.064
DM1015_2_micro_m_run03_unit1057     GP unit   False            80      0      0    NaN     NaN     NaN
 DM1015_2_micro_m_run03_unit481     GP unit   False            80      0      0    NaN     NaN     NaN
 DM1037_1_micro_c_run01_unit982    STN unit    True            60     10     10  0.000  12.331 138.471
 DM1037_1_micro_m_run01_unit907    STN unit    True            32     22     26  0.000   6.050  69.149
LFP values are log10 of power, in units the deposit does not give; unit values are spikes/s if the column holds a rate.

Sampling step from time_GTC: 0.0100 to 0.0100 s (Methods: 100 Hz)
acousticspectrum_intensity range over files: [(np.float64(0.017), np.float64(0.993)), (np.float64(0.009), np.float64(0.674)), (np.float64(0.011), np.float64(0.965)), (np.float64(0.01), np.float64(0.656)), (np.float64(0.017), np.float64(0.993)), (np.float64(0.011), np.float64(0.957))]
acousticspectrum_pitch range over files: [(np.float64(0.0), np.float64(297.668)), (np.float64(0.0), np.float64(298.68)), (np.float64(0.0), np.float64(292.593)), (np.float64(0.0), np.float64(299.102)), (np.float64(0.0), np.float64(296.399)), (np.float64(0.0), np.float64(293.612))]
Samples marked as more than one of gap, stimulus and speech: 79

Events by file. Gap start and share of the 1 s before the stimulus that is marked as gap; unbroken speech marks per trial;
condition of each block of 10 trials, by run; and whether every such block holds one condition:
  DM1015 LFP  gap starts -1.05 to -1.02 s (2 trials without a mark), share marked median 0.99, below 0.9 in 2 trials; speech marks per trial {1: 160}; blocks {2: 'QNNQNQQN', 3: 'QNNQQNQN'}, True
  DM1033 LFP  gap starts -1.05 to -1.01 s (1 trials without a mark), share marked median 0.99, below 0.9 in 1 trials; speech marks per trial {0: 1, 1: 79}; blocks {3: 'QNQNQNNQ'}, True
  DM1037 LFP  gap starts -1.05 to -1.02 s (1 trials without a mark), share marked median 
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results/bbz2rpslk.txt; tail -c +24001 $T
```

```
5      ns           0.000            0.318    -6.347      ns           0.233            0.305
              DM1015_2_macro_Lc  LFP    -0.650      ns           0.000            0.993    -2.964      ns           0.353            0.993
              DM1015_3_macro_Lc  LFP    -1.602      ns           0.000            0.285    -6.583      ns           0.300            0.258
              DM1033_3_macro_Ll  LFP     2.092      ns           0.007            0.384     5.387      ns           0.160            0.351
              DM1033_3_macro_Lc  LFP     3.167      ns           0.000            0.033     7.779     INC           0.107            0.053
              DM1033_3_macro_Lp  LFP     2.034      ns           0.000            0.311     4.766      ns           0.073            0.371
              DM1037_1_macro_Lm  LFP     2.028      ns           0.000            0.377     5.048      ns           0.087            0.397
              DM1037_1_macro_Lc  LFP     1.784      ns           0.000            0.543     4.356      ns           0.113            0.563
              DM1037_1_macro_Lp  LFP    -2.105      ns           0.000            0.371    -5.492     DEC           0.120            0.311
DM1033_3_micro_l_run03_unit3251 unit     2.036      ns           0.000            0.291     9.263      ns           0.420            0.278
DM1033_3_micro_l_run03_unit3217 unit     2.436      ns           0.000            0.073    10.526     INC           0.240            0.099
 DM1037_1_micro_c_run01_unit982 unit    -0.857      ns           0.000            0.921    -4.266      ns           0.287            0.927
 DM1037_1_micro_m_run01_unit907 unit    -1.558      ns           0.000            0.199    -6.702     DEC           0.187            0.265

##### 57
Units in order: ['DM1033_3_micro_l_run03_unit3251', 'DM1033_3_micro_l_run03_unit3217', 'DM1037_1_micro_c_run01_unit982', 'DM1037_1_micro_m_run01_unit907']
(a) t-test, s1, drift methods: 1 INC, 0 DEC, 3 ns; both types and more IN
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "bootstrapped mean differences\|average activity within a 250\|bootstrap" paper/*.txt | cut -c1-900; grep -n -i "s1)\|s2)\|(a)\|(b)" claims/bullock-2026.yaml | head -20; grep -rln "verifications" attempts | head -0; grep -n -A12 "^- date" attempts/alasfour-2024-01.yaml | grep -A12 "reviewed: Round 2" | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "dispute\|misread\|noise-coding\|room for" transcripts/bullock-2026/verifier-1-report.md | cut -c1-900; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/bullock-2026.yaml'))
for x in c['claims']:
    if x['id'] in ('fig2c-su-stimulus-modulation','fig2b-lfp-positive-only'): print(yaml.dump(x,sort_keys=False,width=160))
E
sed -n 60,100p claims/bullock-2026.yaml; grep -n "A04v5_analyze" -r claims/bullock-2026.yaml | head -3; grep -n "proposed" -A12 schemas/*attempt* | head -40; sed -n 1,40p tools/entry.py
```

```
50:| noise-coding-more-common-in-units | blocked only through its dependency | It is testable by its own criterion (B5). |
80:   - noise-coding-more-common-in-units compares two percentages, and the data could have gone either way. The result is 25% against 0% under both readings, which meets "reproduced", though it rests on one unit.
104:**Claims file.** Every quote is verbatim in the paper text, and I found no misreading that changes a test. Three criteria leave room for dispute: fig2d-gp-lfp-peaks-later fixes 20 draws whatever the group size, fig2c-su-stimulus-modulation does not say what happens when s1 and s2 disagree, and fig4-secondary-components does not say how to treat seeds that disagree.
id: fig2b-lfp-positive-only
statement: Speech-related deflections of LFP broadband gamma activity were positive, with no decreases, at the task-active sites.
source: Discussion, Single unit-LFP relationship, paragraph 4; Figure 2B
quote: we observed exclusively positive speech-related deflections in LFP-BGA
depends_on:
- fig3e-lfp-proportions
criterion: Each task-active LFP site is typed by the sliding-window test of the opening comment, under its readings (s1) and (s2), as INC or DEC by the sign of the
  largest absolute coefficient among the windows that count (A04v5). Reproduced when no task-active site is DEC. The legend of Fig. 2D speaks of DEC channels, so
  the count and size of any is reported.

id: fig2c-su-stimulus-modulation
statement: Unlike broadband gamma activity, single-unit firing rates changed during the stimulus, some units decreasing and some increasing.
source: Results, STN and GP are modulated by speech production, paragraph 6; Figure 2C
quote: Unlike LFP-BGA responses, SU-FR displayed a clear STIMULUS epoch modulation, with SUs decreasing or increasing firing rate coincident with stimulus presentation
criterion: The paper shows this in a raster and names no test for the STIMULUS epoch. The paper's sliding-window test (opening comment, with A04v5's 
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
C=5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320; mkdir -p $TMPDIR/s; curl -s --max-time 60 https://raw.githubusercontent.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN/$C/20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R -o $TMPDIR/s/a.R; wc $TMPDIR/s/a.R; grep -n -i "t.test\|find_first_sig\|boot" $TMPDIR/s/a.R | cut -c1-200 | head -50
```

Result: the fetched text is not kept.

**Agent**

The paper's own script bears on the verifier's main point: its bootstrap is commented out and a t-test types the channels. I'm reading that section before I cite it.

**Agent calls Bash**

```bash
sed -n 1974,2150p $TMPDIR/s/a.R; sed -n 2190,2200p $TMPDIR/s/a.R; sed -n 1758,1766p $TMPDIR/s/a.R
```

```
# v1 Fit sliding window t-tests for each channel ---- 
# df <- lmtime_results_channelwise$data[[27]] # 93=DM1033 macro_Lc
winsize <- 0.250 # window size of data for the t-test
stride <- 0.1

# ----- option 1
tlock <- 'time_t0_SPEECH'
t_centers <- (seq(-2, 2, by = stride))
# # ----- option 2
# tlock <- 'timewarp_t0'
# t_centers <- (seq(2, 5, by = stride))

num_permutations <- 500
alpha = 0.01
min_cluster_size <- 5

apply_window_ttest <- function(t_center, df) {
  df2 <- 
    df %>%
    mutate(epoch = if_else(epoch!="BSLN", "SPEECH", epoch)) %>%
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import json
P='entries/bullock-2026/reproduce_bullock_2026.ipynb'
nb=json.load(open(P)); C=nb['cells']
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a[:70])
    C[i]['source']=s.replace(a,b).splitlines(keepends=True)
# 6: description, audio columns
rep(6,'''print(sorted({c for d in files.values() for c in d.columns if "macro_" not in c and "micro_" not in c}))''',
'''print(sorted({c for d in files.values() for c in d.columns if "macro_" not in c and "micro_" not in c}))
print("\\nColumns named after audio or ECoG, 100 Hz series without a description, by file (minimum, median, maximum):")
for n, d in files.items():
    print(" ", n[4:10], "LFP" if "TFR" in n else "rate", {c: [float(f"{v:.3g}") for v in d[c].quantile([0, 0.5, 1])] for c in d.columns if "audio" in c and c != "beh_audio" or c.startswith("ecog")})
print("\\nDescription on the archive:", L.description())''')
s=''.join(C[8]['source']).rstrip('\n')
C[8]['source']=(s+'''
print("The paper's subject table for DM1015, units: channels, runs, trials:", targets.loc["DM1015", ["nc_SU", "nr_SU", "nt_SU"]].tolist())''').splitlines(keepends=True)
# 33
rep(33,'''print("Most negative coefficient of any task-active site, significant or not:",
      round(min(np.nanmin(SL[s.id, "methods", "s2"]["beta"]) for s in active("b")), 4), "log10 units")''',
'''print("\\nMost negative coefficient of any site that is task-active at any seed, significant or not, log10 units:")
for k in "ab":
    act = {s.id for off in OFFSETS for s in active(k, off)}
    print(f"  model ({k}), {len(act)} sites:", "; ".join(f"{q}, drift {h}: {min((np.nanmin(SL[i, h, q]['beta']), i) for i in act)[0]:.4f} at {min((np.nanmin(SL[i, h, q]['beta']), i) for i in act)[1]}"
          for q in ("s1", "s2") for h in ("methods", "code")))''')
# 78
rep(78,'''    d = D[kind, how, off]
    claim = {''','''    d = setting(kind, how, off)
    claim = {''')
rep(78,'''def shuffled(job):''','''HOWS = {"methods": "drift methods", "code": "drift code", "paper": "drift methods, paper's lambda"}
def setting(kind, how, off):
    """The decomposition whose data and lambda the decoding uses. The paper's lambda is one value, the same for every seed."""
    return D[kind, "methods", "paper"] if how == "paper" else D[kind, how, off]

def shuffled(job):''')
rep(78,'for how in ("methods", "code") for off in OFFSETS for k in range(123)','for how in HOWS for off in OFFSETS for k in range(123)')
rep(78,'reshape(2, 2, len(OFFSETS), 123, 100)','reshape(2, len(HOWS), len(OFFSETS), 123, 100)')
rep(78,'for j, how in enumerate(("methods", "code")):','for j, how in enumerate(HOWS):')
rep(78,'            d = D[kind, how, off]\n            DEC','            d = setting(kind, how, off)\n            DEC')
rep(78,'print(f"drift {how:7s} seed +{off:<5d} mean','print(f"{HOWS[how]:30s} seed +{off:<5d} mean')
# 88
rep(88,'''print("Unit types around speech:"''','''for k in "ab":
    n, sp = U["NOISE_" + k], U["SPEECH_" + k]
    a, b, c, e = (int(x.sum()) for x in (sp & n, ~sp & n, sp & ~n, ~sp & ~n))
    print(f"Reading ({k}): NOISE-modulated {a} of {a + c} SPEECH-modulated units and {b} of {b + e} others; Barnard p one-sided, two-sided: {np.round(L.barnard(a, b, c, e), 3).tolist()}")
print("Unit types around speech:"''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
git show HEAD:entries/bullock-2026/reproduce_bullock_2026.ipynb | head -c 300; python3 $TMPDIR/edit1.py && git diff --stat && time python tools/entry.py all entries/bullock-2026 2>&1 | tail -20; date -u
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "0f5f89d6",
   "metadata": {},
   "source": [
    "# Reproducing Bullock, Vissani, Bush et al. (2026) from figshare 32209947\n",
    "\n",
    "Paper. Bullock, Vissani, Bush et al. (2026). Independent basal ganglia neural populations encode spee entries/bullock-2026/reproduce_bullock_2026.ipynb | 37 +++++++++++++++++------
 1 file changed, 27 insertions(+), 10 deletions(-)
Installed kernelspec registry-bullock-2026 in executed/bullock-2026/.venv/share/jupyter/kernels/registry-bullock-2026
0 error(s)
pass  reproduce_bullock_2026.ipynb  (349 s)

real	6m7.049s
user	19m52.231s
sys	0m8.166s
Sat Dec 26 11:03:19 UTC 2026
```

**Agent**

The run passes. Next I'm reading the new outputs and comparing every other cell with the previous run. After that I'll batch all the text edits so that only one more full run is needed.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/bullock-2026/reproduce_bullock_2026.ipynb'))
for i in (6,8,33,78,81,88):
    print("#####",i)
    t=''.join(''.join(o.get('text') or '') for o in nb['cells'][i].get('outputs',[]))
    print(t[-5200:] if i in(6,33,78) else t[:5000] if i!=88 else t[:1500])
E
sed -n '/^##### 57/,/^##### 63/p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results/bbz2rpslk.txt > $TMPDIR/old.txt
python3 - <<'E'
import json,re,os
old=open('/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca35582c-049a-475c-a886-6d5418e337d5/tool-results/bbz2rpslk.txt').read()
nb=json.load(open('executed/bullock-2026/reproduce_bullock_2026.ipynb'))
for i in (3,10,30,33,36,48,51,54,57,63,75,78,81,87,88):
    t=''.join(''.join(o.get('text') or '') for o in nb['cells'][i].get('outputs',[]))
    miss=[l for l in t.splitlines() if l.strip() and l not in old]
    print(i,len(miss),miss[:12] if i not in(78,81) else [re.sub(' +',' ',l) for l in miss if re.sub(' +',' ',l) not in re.sub(' +',' ',old)])
E
```

```
##### 6
Participants in the deposit: ['DM1015', 'DM1033', 'DM1037'] ; the paper has 23.
LFP sites by run: 10 of the paper's 100 (90 in its channel models); usable units: 4 of 58 (55).
col_0  LFP  unit
row_0           
GP       4     0
STN      6     4
Files:
  sub-DM1015_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet
  sub-DM1033_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet
  sub-DM1037_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet
  sub-DM1033_ses-intraop_task-lombard_run-3_tlock-stimulus_FR.parquet
  sub-DM1015_ses-intraop_task-lombard_run-2_tlock-stimulus_FR.parquet
  sub-DM1037_ses-intraop_task-lombard_run-1_tlock-stimulus_FR.parquet

Columns other than the signals of contacts and units:
['acousticspectrum_intensity', 'acousticspectrum_pitch', 'audioAEC_p', 'audioAO_s', 'audioR_a', 'audioR_p', 'audioR_s', 'audio_p', 'audio_s', 'beh_acoustic_edge_rising', 'beh_audio', 'beh_itg', 'beh_noise_type', 'beh_sentence', 'beh_sentence_on', 'cfg_tfr_id', 'ecog_L163', 'ecog_L233', 'ecog_L234', 'envaudioAEC_p', 'envaudio_p', 'envaudio_s', 'run_id', 'subject_id', 'time_GTC', 'time_t0', 'trial_id']

Columns named after audio or ECoG, 100 Hz series without a description, by file (minimum, median, maximum):
  DM1015 LFP {'audioR_s': [0.00573, 365.0, 14600.0], 'audioR_p': [0.646, 80.3, 3570.0], 'audioR_a': [0.738, 73.2, 3820.0], 'audioAO_s': [293.0, 64800000.0, 1610000000.0], 'audio_p': [167.0, 25500.0, 1200000.0], 'envaudio_p': [0.221, 262.0, 29900.0], 'audioAEC_p': [600.0, 7860.0, 5940000.0], 'envaudioAEC_p': [0.821, 165.0, 251000.0], 'audio_s': [503.0, 464000000.0, 18800000000.0], 'envaudio_s': [10.8, 4080000.0, 928000000.0]}
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json
P='entries/bullock-2026/reproduce_bullock_2026.ipynb'
nb=json.load(open(P)); C=nb['cells']
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a[:70])
    C[i]['source']=s.replace(a,b).splitlines(keepends=True)
rep(0,"is used, and the claim's result says what that costs.","is used, and the claim's result says what that costs. For the types of units (`fig2c-su-inc-dec-counts`) the claims file names one more pair of readings, the t-test and a bootstrap of mean differences. The t-test is adopted there, for the reasons given with the result.")
rep(31,"With A04v5's own settings reading (b) gives 90% and 20%.","With A04v5's own settings reading (b) gives 90% and 20%. Both kinds then occur with speech the more common, which the criterion would call partial. The criterion names those settings as a variant, so they do not decide.")
rep(34,"The most negative coefficient of any task-active site, significant or not, is -0.026 log10 units, against significant increases of 0.033 to 0.168.","Taking every site that is task-active under either model at any seed, the most negative coefficient, significant or not, is -0.035 log10 units under s1 (DM1037 Lc) and -0.026 under s2 (DM1015 Lm, run 3). The significant increases are 0.033 to 0.168, so the largest dips are about the size of the smallest increase, and none is significant.")
rep(43,"It rests on 2 to 5 sites of two participants.","It rests on 4 or 5 sites of two participants under s2, and under s1 on 2 sites of one participant, DM1033.")
rep(47,"Reading (b) averages 20 drawn sites (A04v5). A variant, `b_group`, draws as many as the region has.","Reading (b) averages as many drawn sites as the region has. A variant, `b_20`, averages 20, the number in A04v5.")
S2=("This rests on s2, the only reading that leaves two GP sites. s2 types 41% of LFP surrogates without a response as responding, and 76% and 57% of those of the two GP site-runs. Against the surrogates the response of the GP contact in run 3, whose peak is the one at 0.3 s, is not significant (p = 0.10), so {}")
rep(49," DM1037's neural clock"," "+S2.format("that peak time may be noise.")+" DM1037's neural clock")
rep(52," DM1037's neural clock"," "+S2.format("the difference depends on a peak that may be noise.")+" DM1037's neural clock")
rep(55,"So s1 is adopted.","So s1 is adopted. The neural clock of DM1037 could not be confirmed (Data check), and it gives unit907 and one other of the 4 units.")
C[58]['source']="""**Result: not reproduced.** Under the reading adopted, the t-test (a) with s1, one unit increases (DM1033 unit3251) and none decreases. The readings disagree, and the outcome rests on two choices.

- One mean per trial (s1) and not every sample (s2), as in the sections above. s2 types 69% of unit surrogates as responding around speech.
- The t-test (a) and not the bootstrap (b). The Results name "sliding-window bootstrapped mean differences" for this very count, and refer to the Methods for them. The Methods describe only "sliding window unpaired t-tests", and A04v5 types channels by the t-test, with a bootstrap of the mean difference left in the script as a comment. The bootstrap types 42% to 70% of unit surrogates as responding, the t-test with s1 at most 1%.

The second choice decides the outcome as much as the first. With the Methods' drift removal the bootstrap with one mean per trial gives 2 INC and 1 DEC at all five seeds, which would be partial. So would s2 with the t-test (2 and 1) and with the bootstrap (3 and 1). With A04v5's drift removal none of these would be: 1 INC and 2 DEC, 1 and 2, and 2 and 2.

DM1033 unit3217 changes sign with the drift removal, and against the surrogates it does not respond (p = 0.30 and 0.25). Judged that way there is one increasing unit (unit3251, p = 0.007) and one decreasing (DM1037 unit907, p = 0.007 and 0.026), and INC does not outnumber DEC. DM1037's neural clock could not be confirmed (Data check), so the time and sign of unit907's response are uncertain. At the paper's shares, 4 units would show both types with more INC with probability 0.25 only, so this does not contradict the paper.""".splitlines(keepends=True)
rep(64,"Fewer sites leave less variance for other components, so higher percentages are expected.","The deposit has fewer sites than the paper, which may be why, but this is not tested here.")
rep(76,"and its standard deviation over time is 1.9 times its mean in LFP and more than 80 times in units.","and its standard deviation over time is 1.9 times its mean in LFP and 89 times in units. The figure for units depends on the drift removal, as the mean is close to 0. With A04v5's it is 2.9, and the majority sign holds in 61 bins.")
rep(79,"in 5 of 100 bins and their 95th in 11, little more than the 2.5 and 5 that chance gives. The shuffles average 49.6%. Four units are far fewer than the paper's 55, and decoding generally improves with more units.","in 5 of 100 bins and their 95th in 11. That is about twice the 2.5 and 5 that chance gives, and at most 8 and 18 at another seed (+2000), where the claim needs all 100 or, for a partial result, most. The paper's lambda gives 52.4% to 53.1%, with 2 to 9 and 5 to 16 bins. The shuffles average 49.6%. The test has 4 units where the paper has 55. Whether more units would decode better cannot be tested here.")
rep(82,"The mean is 50.9%, close to chance.","The mean is 50.9%, close to chance. The paper's lambda gives 63 to 75 bins above 50% and 3 to 6 past the 97.5th percentile.")
rep(89,"The echo-cancelled audio and its calibration beeps are not in the deposit. Its intensity column is normalized (0.01 to 0.99), with no dB scale.","The audio recording and its calibration beeps are not in the deposit. Its intensity column is normalized (0.01 to 0.99), with no dB scale. The LFP files also have 100 Hz columns named after audio channels, such as `audio_p` and `audioAEC_p`, with no description, unit or calibration, so no dB SPL can be derived from them.")
rep(89,"4 units are too few: the smallest one-sided Barnard p is 0.0625. |","4 units are too few for the full outcome: the smallest one-sided Barnard p is 0.0625. The partial outcome, on direction alone, is within reach, and the data would meet it: the one NOISE-modulated unit (unit3217) is not SPEECH-modulated under either reading (0 of 1 SPEECH units against 1 of 3 others, or 0 of 2 against 1 of 2). That rests on one unit. |")
rep(90,"where s1 leaves too few sites. s2 finds responses in 41% of LFP surrogates that have none.","where s1 leaves too few sites. s2 finds responses in 41% of LFP surrogates that have none.\n- Units are typed by the t-test of the Methods and A04v5, and not by the bootstrap the Results name, which finds responses in 42% to 70% of unit surrogates that have none. With the Methods' drift removal the bootstrap would make `fig2c-su-inc-dec-counts` partial.")
rep(90,"or audio. The archive description","or audio recording. The LFP files have 100 Hz columns named after audio channels (`audio_p`, `audio_s`, `audioAEC_p` and others), which have no description. The archive description")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

def frep(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
frep('entries/bullock-2026/README.md','It takes about four minutes.','It takes about six minutes.')
frep('entries/bullock-2026/README.md','where it can.\n','where it can. For the types of units the paper\'s Results name a bootstrap, which finds responses in 42% to\n70% of such units, and the notebook uses the t-test of the Methods and the code. That choice decides the\noutcome of the unit counts.\n')
frep('entries/bullock-2026/entry.yaml','runtime_minutes: 4','runtime_minutes: 6')
E
cat > $TMPDIR/edit3.py <<'E'
import yaml
P='attempts/bullock-2026-01.yaml'
raw=open(P).read(); r=yaml.safe_load(raw)
dump=lambda x: yaml.safe_dump(x,sort_keys=False,width=100,allow_unicode=True)
print('roundtrip identical', dump(r)==raw)
O={o['claim']:o for o in r['outcomes']}
def sub(o,k,a,b):
    assert o[k].count(a)==1,(k,a); o[k]=o[k].replace(a,b)
o=O['fig2c-su-inc-dec-counts']
i=next(i for i,d in enumerate(o['deviations']) if d.startswith('The false alarm'))
o['deviations'].insert(i,'Assumption on the test that types the units. The Results name "sliding-window bootstrapped mean differences" for this count and refer to the Methods (Results, STN and GP are modulated, paragraph 6). The Methods describe only "sliding window unpaired t-tests" (Determining significant activation), and A04v5 (apply_window_ttest) types channels by a t-test, with the bootstrap left as a comment. The t-test (reading a) is adopted, also because the bootstrap (reading b) types 42% to 70% of unit surrogates without a response as responding. With the Methods\' drift removal reading (b) would give a partial outcome.')
sub(o,'notes','Question for the authors, what one observation of the test is (see findings).',"DM1037's neural clock could not be confirmed, and unit907, one of the two units that respond against the surrogates, is DM1037's. Questions for the authors, what one observation of the test is and whether the units were typed by the t-test or by the bootstrap (see findings).")
o=O['fig2b-lfp-positive-only']
sub(o,'notes','The most negative coefficient is -0.026 log10 units.','The most negative coefficient of any site task-active under either model at any seed, significant or not, is -0.035 log10 units under s1 (DM1037 Lc) and -0.026 under s2, against significant increases of 0.033 to 0.168.')
o=O['fig2d-stimulus-no-lfp-response']
sub(o,'notes','from 2 to 5 sites of two participants.','from 4 or 5 sites of two participants under s2 and 2 sites of one (DM1033) under s1.')
for c in ('fig2d-lfp-peak-times','fig2d-gp-lfp-peaks-later'):
    o=O[c]; a="DM1037's neural clock"
    sub(o,'notes',a,"s2 types 76% and 57% of the surrogates of these two site-runs as responding, and in run 3, which peaks at 0.3 s, the response is not significant against them (p = 0.10). "+a)
o=O['fig3e-lfp-proportions']
sub(o,'notes','Code settings (a) 50% and 0%, (b) 90% and 20%.','Code settings, a variant, (a) 50% and 0%, (b) 90% and 20%, where both kinds occur with SPEECH the more common, which would be partial.')
o=O['fig4-noise-component-stable']
sub(o,'notes','1.9 in LFP and 89 in units.',"1.9 in LFP and 89 in units (1.9 and 2.9 with the code's drift removal).")
o=O['fig4-su-noise-decoding']
sub(o,'notes','Code drift removal 51.8 to 52.6%.',"Code drift removal 51.8 to 52.6%. Paper's lambda 52.4 to 53.1%, with 2 to 9 bins above the 97.5th percentile and 5 to 16 above the 95th.")
o=O['fig4c-lfp-noise-decoding-weak']
o['deviations'].insert(2,"The paper's lambda and the code's drift removal are shown as variants.")
o['notes']=o['notes'].rstrip()+" Paper's lambda 63 to 75 bins above 50% and 3 to 6 significant."
o=O['fig3f-su-anticorrelated']
sub(o,'notes','4 units are too few for the test, whose smallest one-sided p is 0.0625.','4 units are too few for the full outcome, as the smallest one-sided p is 0.0625. The partial outcome, on direction alone, is within reach and the data would meet it. The one NOISE-modulated unit (unit3217) is not SPEECH-modulated under either reading, 0 of 1 SPEECH units against 1 of 3 others (a) or 0 of 2 against 1 of 2 (b). That rests on one unit.')
o=O['lombard-spl-increase']
sub(o,'notes','The echo-cancelled audio and its calibration beeps are not in the deposit.','The audio recording and its calibration beeps are not in the deposit. The LFP files have 100 Hz columns named after audio channels (audio_p, audioAEC_p and others) with no description, unit or calibration, from which no dB SPL can be derived.')
sub(o,'notes','Its intensity column',"The deposit's intensity column")
f=r['findings']
sub(f[0],'statement','raw LFP or audio.','raw LFP or audio recording. The LFP files have 100 Hz columns named after audio channels (audio_p, audio_s, audioAEC_p and others), which have no description.')
f.append({'kind':'methods_unavailable','statement':'Question for the authors. Were units typed as increasing or decreasing by the t-test of the Methods and A04v5, or by the "sliding-window bootstrapped mean differences" the Results name, which A04v5 holds only as a comment? The t-test was assumed. With the Methods\' drift removal and one mean per trial, the bootstrap gives 2 increasing and 1 decreasing of 4 units here and the t-test 1 and 0. The bootstrap types 42% to 70% of units from which the response was removed as responding.'})
v1=r['verifications'][0]
sub(v1,'reviewed','It found no misreading in the claims file that changes a test.','It found no misreading in the claims file that changes a test, and said that three criteria leave room for dispute. fig2d-gp-lfp-peaks-later fixes 20 draws whatever the group size, fig2c-su-stimulus-modulation does not say what happens when s1 and s2 disagree, and fig4-secondary-components does not say how to treat seeds that disagree.')
N='No change.'
R={
'participant-target-link':('All LFP counts match.',N),
'fig1d-lombard-intensity':('p = 0.0138, n = 3.',N),
'fig1e-lombard-every-participant':('3 of 3 participants and 4 of 4 runs.',N),
'figs1-f0-increase':('p = 0.0179.',N),
'epoch-durations':('All three are within tolerance. Speech is one unbroken mark per trial.',N),
'fig1f-warping-aligns-intensity':('Steeper in every line.',N),
'fig2b-lfp-positive-only':('0 DEC sites under every reading and seed. The -0.026 given as the most negative coefficient of any task-active site is computed for model (b), s2, seed +0 only. DM1037 Lp, active under model (a), is not covered.','Corrected. The minimum is now taken over both models, all seeds, s1 and s2 and both drift removals. It is -0.035 under s1 (DM1037 Lc) and -0.026 under s2, none significant.'),
'fig2d-lfp-speech-activation':('Reading (b), PREP p = 0.61, middle 0.017, last 0.030.',N),
'fig2d-stimulus-no-lfp-response':('STN runs of 5 to 10 bins under every reading. Weak evidence, and now worded so. The two s1 sites are both DM1033, so that reading rests on one participant.','The result and the notes now say that s1 rests on one participant.'),
'fig3a-gp-inverted-u':('The order is middle, soft, loud in all eight lines.',N),
'fig3e-lfp-proportions':('50/0% (a) and 70/0% (b) at the claim\'s seed. seed_sensitive is right. With A04v5\'s own settings both kinds occur with SPEECH the more common, which the criterion calls partial. The notebook and the record do not say this for that variant.','The result and the notes now say that the variant would be partial.'),
'fig4-first-component-condition-independent':('The ranking holds. 61.7% and 57.7%. "Higher percentages are expected" is an argument, not a result shown here.','The sentence now says that the number of sites may be the reason and that this is not tested.'),
'fig4a-lfp-component-time-course':('Parts 1 and 4 hold in every line.',N),
'fig4-noise-component-variance':('Units are lower in every line.',N),
'fig4-noise-component-stable':('68 and 60 of 100 bins. "More than 80 times in units" holds for the Methods\' drift removal only. With the code\'s it is 2.9.','Both values are now given.'),
'fig4-su-noise-decoding':('52.5%. The counts of 5 and 11 bins are about twice chance, not "little more", and up to 8 and 18 at seed +2000. No decoding was run at the paper\'s lambda, although the record says so. That decoding generally improves with more units is an argument, not a result shown here.','The decoding is now run at the paper\'s lambda for all five seeds (52.4 to 53.1%). The comparison with chance is corrected and the argument about more units is removed.'),
'fig4c-lfp-noise-decoding-weak':('69 bins above 50%, 6 significant.','Outcome unchanged. The variant at the paper\'s lambda is added here too (63 to 75 bins above 50%, 3 to 6 significant).'),
'fig4e-lfp-encoding-independent':('p = 0.073, and at least 0.0047 in every variant. It does not show independence, and the notebook says so.','No change. The smallest p printed in the executed notebook is 0.0091, and 0.0047 is not among its values.'),
'fig2d-stn-gp-divergence':('Low weight. Model (b) and s2. Stated and reasonable, because no other combination leaves two GP sites.',N),
'fig2d-lfp-peak-times':('Model (b) and s2. Stated in the record. The outcome is the same for all three sample sizes. The result in the notebook mentions neither s2 nor its 41% false alarm rate.','The result now says that it rests on s2 and what that costs, with the false alarm rates of the two GP site-runs.'),
'fig2d-gp-lfp-peaks-later':('Model (b), s2 and group-size draws. Stated and reasonable. 20 draws would give "reproduced". The result in the notebook mentions neither s2 nor its 41% false alarm rate.','The result now says that it rests on s2 and what that costs, with the false alarm rates of the two GP site-runs.'),
'fig2c-su-stimulus-modulation':('s1 over s2. Stated and reasonable. I said partial in round 1, but the criterion names no partial outcome, and neither unit passes the surrogate test (p = 0.07 to 0.27). The caveat on DM1037\'s clock is in the record and not in the notebook\'s result.','The caveat is added to the result.'),
'fig4-secondary-components':('2000 repetitions instead of A06\'s 100. Stated and reasonable. All five seeds then agree.',N),
'fig2c-su-inc-dec-counts':('Agree with a reservation. The assumption is incompletely stated. The record states the choice of s1 over s2 and not that of the t-test (a) over the bootstrap (b), which also decides the outcome. With the Methods\' drift removal, the bootstrap with one mean per trial gives 2 INC and 1 DEC at all five seeds, which is partial, and it is the test the Results name for this very count. Rejecting it is defensible. It types 42-70% of surrogates as responding, and the calibrated count is 1 INC and 1 DEC. It should be listed as an assumption with that reason. The caveat on DM1037\'s clock is missing, where one of the two responding units is DM1037\'s.','Outcome unchanged. The choice is now stated as an assumption in the record, the result and the summary, with the reason the verifier gives and one more, that the Methods describe only the t-test and A04v5 holds the bootstrap as a comment. A question for the authors is added as finding 11. The caveat on DM1037\'s clock is added.'),
}
dep='I agree with all 28 blocks. The block rests on the dependency on fig3f-su-proportions.'
B={
'noise-coding-more-common-in-units':(dep+' The notes disclose that the claim is testable by its own criterion. In round 1 the claim is marked agrees true, and the reason correctly keeps my objection that it is testable by its own criterion.','No change. The round 1 entry stays as recorded.'),
'figs9-su-noise-both-signs':(dep,N),
'fig3f-su-anticorrelated':(dep+' It also has a partial outcome on direction alone, which 4 units can reach. The one NOISE unit (unit3217) is not SPEECH-modulated under either reading, so the direction holds. Neither the notes nor the table of blocked claims say this.','Kept blocked, as the verifier agrees. The notes and the table now say it, and the notebook prints the two tables of counts.'),
'lombard-spl-increase':('I agree with all 28 blocks. The files list audio_p, audio_s, audioAEC_p and similar columns. They are undescribed 100 Hz series, not usable audio, but the text should say they exist. The claim stays blocked.','The notes, the table of blocked claims, the summary and finding 1 now name these columns, and the notebook prints their ranges.'),
}
res=[]
for o in r['outcomes']:
    c=o['claim']
    a,b=R.get(c) or B.get(c) or ('I agree with all 28 blocks.',N)
    assert (c in R)==(o['outcome']!='blocked'),c
    res.append({'claim':c,'agrees':True,'outcome':o['outcome'],'reason':a,'response':b})
r['verifications'].append({'date':'2026-12-26','kind':'agent','by':v1['by'],
'reviewed':'Round 2. The full executed notebook with its conclusions and summary, the README, the claims file and this record, with the paper\'s text. The verifier did not download the data or re-run the notebook, and did not have docs/protocol.md or the authors\' scripts, so it could not check what the findings say of those scripts. It agreed with all 52 outcomes and found no misreading in the claims file that changes a test. No finding is rated critical, and it would not raise any to critical. It agreed with the severity of findings 1 to 5. Its report is transcripts/bullock-2026/verifier-2-report.md. Other points of the report, with the reply. Finding 1 rests on the archive description and finding 2 on the count of 31 trials, which other cells printed, and the cells named now print them. The first round\'s text left out three criteria the verifier had called open to dispute, and they are added there. No outcome changed and none is proposed for change.',
'results':res})
open(P,'w').write(dump(r))
E
python3 $TMPDIR/edit2.py && python3 $TMPDIR/edit3.py; git diff --stat; python3 - <<'E'
import json,re
nb=json.load(open('executed/bullock-2026/reproduce_bullock_2026.ipynb'))
t=''.join(''.join(o.get('text') or '') for o in nb['cells'][84]['outputs']); print(t)
t=''.join(''.join(o.get('text') or '') for o in nb['cells'][42]['outputs']); print(t[:1500])
E
```

```
roundtrip identical True
 attempts/bullock-2026-01.yaml                     | 410 ++++++++++++++++++++--
 entries/bullock-2026/README.md                    |   6 +-
 entries/bullock-2026/entry.yaml                   |   2 +-
 entries/bullock-2026/reproduce_bullock_2026.ipynb |  77 ++--
 4 files changed, 434 insertions(+), 61 deletions(-)
drift methods 0        Kendall tau -0.47, p = 0.0726; angle 156 degrees
drift methods 1000     Kendall tau -0.47, p = 0.0726; angle 156 degrees
drift methods 2000     Kendall tau -0.47, p = 0.0726; angle 156 degrees
drift methods 3000     Kendall tau -0.47, p = 0.0726; angle 156 degrees
drift methods 4000     Kendall tau -0.47, p = 0.0726; angle 156 degrees
drift methods 100 reps Kendall tau +0.64, p = 0.0091; angle 17 degrees
drift methods paper    Kendall tau -0.16, p = 0.6007; angle 138 degrees
drift code    0        Kendall tau -0.51, p = 0.0466; angle 156 degrees
drift code    1000     Kendall tau -0.51, p = 0.0466; angle 156 degrees
drift code    2000     Kendall tau -0.51, p = 0.0466; angle 156 degrees
drift code    3000     Kendall tau -0.51, p = 0.0466; angle 156 degrees
drift code    4000     Kendall tau -0.51, p = 0.0466; angle 156 degrees
drift code    100 reps Kendall tau +0.69, p = 0.0047; angle 17 degrees
drift code    paper    Kendall tau -0.11, p = 0.7275; angle 138 degrees
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e4.py <<'E'
import json,yaml
P='attempts/bullock-2026-01.yaml'; r=yaml.safe_load(open(P))
x=next(x for x in r['verifications'][1]['results'] if x['claim']=='fig4e-lfp-encoding-independent')
x['response']='Outcome unchanged. The result and the notes now also give the smallest p, 0.0047.'
o=next(o for o in r['outcomes'] if o['claim']=='fig4e-lfp-encoding-independent')
a='tau 0.64, p = 0.0091, angle 17.'; assert o['notes'].count(a)==1
o['notes']=o['notes'].replace(a,a+" With both that and the code drift removal p = 0.0047, the smallest of all.")
open(P,'w').write(yaml.safe_dump(r,sort_keys=False,width=100,allow_unicode=True))
P='entries/bullock-2026/reproduce_bullock_2026.ipynb'; nb=json.load(open(P)); c=nb['cells'][85]
s=''.join(c['source']); a="With A04v5's drift removal p = 0.047."; assert s.count(a)==1
c['source']=s.replace(a,a+" The smallest p of any variant is 0.0047, with A06's 100 repetitions and A04v5's drift removal.").splitlines(keepends=True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/e4.py
git diff -U0 | grep '^+' | grep -n -i "—\|–\|\brather\b" 
python tools/entry.py check entries/bullock-2026 2>&1 | tail -5
(python tools/entry.py run entries/bullock-2026 2>&1 | tail -4) & 
git diff attempts/bullock-2026-01.yaml | head -330
wait; date -u
```

```
0 error(s)
diff --git a/attempts/bullock-2026-01.yaml b/attempts/bullock-2026-01.yaml
index 9d0fbf5b..27eed6b7 100644
--- a/attempts/bullock-2026-01.yaml
+++ b/attempts/bullock-2026-01.yaml
@@ -50,10 +50,12 @@ outcomes:
 - claim: lombard-spl-increase
   outcome: blocked
   blocked_by: data_missing
-  notes: The echo-cancelled audio and its calibration beeps are not in the deposit. Its intensity column
-    is normalized (0.01 to 0.99), with no dB scale. Looked for in the deposit the paper names (DABI U01NS117836),
-    which gives an anonymous request an empty page, and in the paper's code repository, which does not
-    hold these data.
+  notes: The audio recording and its calibration beeps are not in the deposit. The LFP files have 100
+    Hz columns named after audio channels (audio_p, audioAEC_p and others) with no description, unit or
+    calibration, from which no dB SPL can be derived. The deposit's intensity column is normalized (0.01
+    to 0.99), with no dB scale. Looked for in the deposit the paper names (DABI U01NS117836), which gives
+    an anonymous request an empty page, and in the paper's code repository, which does not hold these
+    data.
 - claim: figs1-f0-increase
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk.py <<'E'
import sys,warnings; warnings.filterwarnings("ignore")
sys.path.insert(0,'entries/bullock-2026')
import numpy as np, lombard as L
f,_=L.load_files(); S=[s for s in L.load_sites(f,L.load_targets()) if s.usable and s.kind=="LFP"]
for h in("methods","code"):
  for s in S:
    R=s.drift_free(h)
    for q in("s1","s2"):
      x=L.sliding(s,R,q); k=x["sig"]<0
      print(h,q,s.id,x["type"],"min %.4f"%np.nanmin(x["beta"]),"neg windows",int(k.sum()),[(float(L.CENTERS[i]),round(float(x["beta"][i]),4)) for i in np.flatnonzero(k)][:12])
E
date -u; time OPENBLAS_NUM_THREADS=2 executed/bullock-2026/.venv/bin/python $TMPDIR/chk.py
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/bullock-2026/reproduce_bullock_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown' and i in (31,34,43,49,52,55,58,64,76,79,82,85): print(i,''.join(c['source']),'\n')
print([o for c in nb['cells'] for o in c.get('outputs',[]) if o.get('output_type')=='error'])
E
```

```
Sat Dec 26 11:11:11 UTC 2026
methods s1 DM1015_2_macro_Lm INC min -0.0396 neg windows 0 []
methods s2 DM1015_2_macro_Lm INC min -0.0396 neg windows 7 [(-0.8, -0.0199), (-0.7, -0.03), (-0.6, -0.0254), (-0.5, -0.0287), (-0.4, -0.0396), (-0.3, -0.0396), (-0.2, -0.0269)]
methods s1 DM1015_3_macro_Lm ns min -0.0265 neg windows 0 []
methods s2 DM1015_3_macro_Lm INC min -0.0265 neg windows 0 []
methods s1 DM1015_2_macro_Lc INC min -0.0208 neg windows 0 []
methods s2 DM1015_2_macro_Lc INC min -0.0208 neg windows 0 []
methods s1 DM1015_3_macro_Lc ns min -0.0256 neg windows 0 []
methods s2 DM1015_3_macro_Lc INC min -0.0256 neg windows 0 []
methods s1 DM1033_3_macro_Ll INC min 0.0054 neg windows 0 []
methods s2 DM1033_3_macro_Ll INC min 0.0054 neg windows 0 []
methods s1 DM1033_3_macro_Lc INC min 0.0009 neg windows 0 []
methods s2 DM1033_3_macro_Lc INC min 0.0009 neg windows 0 []
methods s1 DM1033_3_macro_Lp ns min -0.0023 neg windows 0 []
methods s2 DM1033_3_macro_Lp INC min -0.0023 neg windows 0 []
methods s1 DM1037_1_macro_Lm ns min -0.0170 neg windows 0 []
methods s2 DM1037_1_macro_Lm INC min -0.0126 neg windows 0 []
methods s1 DM1037_1_macro_Lc ns min -0.0351 neg windows 0 []
methods s2 DM1037_1_macro_Lc INC min -0.0236 neg windows 11 [(1.0, -0.0103), (1.1, -0.0111), (1.2, -0.0112), (1.3, -0.0182), (1.4, -0.0158), (1.5, -0.0124), (1.6, -0.018), (1.7, -0.0172), (1.8, -0.0117), (1.9, -0.0144), (2.0, -0.0219)]
methods s1 DM1037_1_macro_Lp ns min -0.0254 neg windows 0 []
[... 25 more lines not kept]
```

```
31 **Result: not reproduced.** Speech modulates 5 of 10 site-runs under reading (a) and 7 of 10 under (b), and noise none under either. Over the five seeds speech is 40% to 50% (a) and 70% to 80% (b), noise always 0%. Under the claim's seed neither percentage is within tolerance. At seed +2000 reading (a) gives 40%, inside the tolerance for speech, which would be a partial result. The sample is small: at the paper's rates, 10 sites would hold no noise site with probability 0.35, so this does not contradict the paper's rates. Merging neighbouring blocks of one condition in the permutation gives 50% to 60% (a) and 60% to 80% (b). With A04v5's own settings reading (b) gives 90% and 20%. Both kinds then occur with speech the more common, which the criterion would call partial. The criterion names those settings as a variant, so they do not decide. 

34 **Result: reproduced.** No task-active site is of decreasing type under any reading or seed. Under model (b) and s2, 7 of 7 are increasing. Under s1 most active sites have no significant run of windows (4 of 7), so that reading tests the claim weakly. Taking every site that is task-active under either model at any seed, the most negative coefficient, significant or not, is -0.035 log10 units under s1 (DM1037 Lc) and -0.026 under s2 (DM1015 Lm, run 3). The significant increases are 0.033 to 0.168, so the largest dips are about the size of the smallest increase, and none is significant. 

43 **Result: not reproduced.** The STN interval lies above 0 for 6 consecutive bins from 0.20 s under model (b) and s2 (18 of 40 bins, 5 sites), and for 5 to 10 bins under every other reading and seed, so the criterion's test finds a response. GP reaches at most 2 bins in a row where two or more sites allow a bootstrap.

This is weak evidence against the paper. The response is small, 0.004 to 0.012 log10 units over the epoch, against 0.034 in the first third of speech in STN. It rests on 4 or 5 sites of two participants under s2, and under
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e5.py <<'E'
import json,yaml
P='entries/bullock-2026/reproduce_bullock_2026.ipynb'; nb=json.load(open(P)); C=nb['cells']
s=''.join(C[33]['source']).rstrip('\n')
C[33]['source']=(s+'''
print("Significant windows with a negative coefficient at those sites, whatever the site's type:")
for i in sorted({s.id for k in "ab" for off in OFFSETS for s in active(k, off)}):
    for q in ("s1", "s2"):
        for h in ("methods", "code"):
            x = SL[i, h, q]
            j = np.flatnonzero(x["sig"] < 0)
            if len(j):
                print(f"  {i}, {q}, drift {h}: {len(j)} windows, {L.CENTERS[j[0]]:+.1f} to {L.CENTERS[j[-1]]:+.1f} s from speech onset, coefficients {x['beta'][j].min():.4f} to {x['beta'][j].max():.4f}; type {x['type']}")''').splitlines(keepends=True)
t=''.join(C[34]['source']); k=t.index('Taking every site')
C[34]['source']=(t[:k]+"""

The type of a site is set by its largest coefficient, so it can hide a smaller decrease. Among all sites that are task-active under either model at any seed there is one: DM1037 Lc, of increasing type, is significantly below baseline under s2 from 1.0 to 2.0 s after speech onset (-0.010 to -0.022 log10 units, against its increase of 0.048). Under s1 no window of any of these sites is significantly negative. This does not count against the claim under its criterion, and s2 gives many false alarms (next section), but under s2 the deflections are not exclusively positive. The most negative coefficient, significant or not, is -0.0351 under s1 and -0.0265 under s2. The significant increases that set the types are 0.033 to 0.168.""").replace("weakly. \n","weakly.\n").splitlines(keepends=True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
P='attempts/bullock-2026-01.yaml'; r=yaml.safe_load(open(P))
o=next(o for o in r['outcomes'] if o['claim']=='fig2b-lfp-positive-only'); n=o['notes']; k=n.index('The most negative')
o['notes']=n[:k]+"The type is set by the largest coefficient and can hide a smaller decrease. DM1037 Lc, typed INC, is significantly below baseline under s2 from 1.0 to 2.0 s after speech onset (-0.010 to -0.022 log10 units, against its increase of 0.048). Under s1 no window of a task-active site is significantly negative. The most negative coefficient of any site task-active under either model at any seed, significant or not, is -0.0351 under s1 (DM1037 Lc) and -0.0265 under s2 (DM1015 Lm, run 3)."
x=next(x for x in r['verifications'][1]['results'] if x['claim']=='fig2b-lfp-positive-only')
x['response']="Outcome unchanged, sentence corrected. The minimum is now taken over both models, all seeds, s1 and s2 and both drift removals. It is -0.0351 under s1 and -0.0265 under s2. Significant windows with a negative coefficient are now printed too, which the round did not ask for. Under s2 DM1037 Lc, typed INC, has them from 1.0 to 2.0 s after speech onset. No site is DEC, so the criterion is still met, and the result and the notes report it."
open(P,'w').write(yaml.safe_dump(r,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/e5.py
cat > $TMPDIR/post.py <<'E'
import json
nb=json.load(open('executed/bullock-2026/reproduce_bullock_2026.ipynb'))
t=''.join(''.join(o.get('text') or '') for o in nb['cells'][33]['outputs']); print(t[t.index('Most negative'):]); print(''.join(nb['cells'][34]['source']))
print('outputs in committed nb:',sum(len(c.get('outputs',[])) for c in json.load(open('entries/bullock-2026/reproduce_bullock_2026.ipynb'))['cells']))
print('errors',[o for c in nb['cells'] for o in c.get('outputs',[]) if o.get('output_type')=='error'])
for i in (57,63,78): 
  t=''.join(''.join(o.get('text') or '') for o in nb['cells'][i]['outputs']); print([l for l in t.splitlines() if 'seed +0' in l][:4])
E
cp executed/bullock-2026/reproduce_bullock_2026.ipynb $TMPDIR/prev.ipynb
python tools/entry.py all entries/bullock-2026 2>&1 | tail -3; python3 $TMPDIR/post.py
python3 - <<'E'
import json,os
a,b=[json.load(open(p)) for p in (os.environ['TMPDIR']+'/prev.ipynb','executed/bullock-2026/reproduce_bullock_2026.ipynb')]
f=lambda c:''.join(''.join(o.get('text') or '') for o in c.get('outputs',[]))
print('cells whose text output differs from previous run:',[i for i,(x,y) in enumerate(zip(a['cells'],b['cells'])) if f(x).split()!=f(y).split()])
E
git diff -U0 | grep '^+' | grep -n -i "—\|\brather\b"; git status --short | grep -v '^??'; ls questions/bullock-2026.yaml 2>&1; date -u
```

```
Installed kernelspec registry-bullock-2026 in executed/bullock-2026/.venv/share/jupyter/kernels/registry-bullock-2026
0 error(s)
pass  reproduce_bullock_2026.ipynb  (344 s)
Most negative coefficient of any site that is task-active at any seed, significant or not, log10 units:
  model (a), 5 sites: s1, drift methods: -0.0351 at DM1037_1_macro_Lc; s1, drift code: -0.0351 at DM1037_1_macro_Lc; s2, drift methods: -0.0254 at DM1037_1_macro_Lp; s2, drift code: -0.0254 at DM1037_1_macro_Lp
  model (b), 8 sites: s1, drift methods: -0.0351 at DM1037_1_macro_Lc; s1, drift code: -0.0351 at DM1037_1_macro_Lc; s2, drift methods: -0.0265 at DM1015_3_macro_Lm; s2, drift code: -0.0265 at DM1015_3_macro_Lm
Significant windows with a negative coefficient at those sites, whatever the site's type:
  DM1037_1_macro_Lc, s2, drift methods: 11 windows, +1.0 to +2.0 s from speech onset, coefficients -0.0219 to -0.0103; type INC
  DM1037_1_macro_Lc, s2, drift code: 11 windows, +1.0 to +2.0 s from speech onset, coefficients -0.0219 to -0.0103; type INC

**Result: reproduced.** No task-active site is of decreasing type under any reading or seed. Under model (b) and s2, 7 of 7 are increasing. Under s1 most active sites have no significant run of windows (4 of 7), so that reading tests the claim weakly.

The type of a site is set by its largest coefficient, so it can hide a smaller decrease. Among all sites that are task-active under either model at any seed there is one: DM1037 Lc, of increasing type, is significantly below baseline under s2 from 1.0 to 2.0 s after speech onset (-0.010 to -0.022 log10 units, against its increase of 0.048). Under s1 no window of any of these sites is significantly negative. This does not count against the claim under its criterion, and s2 gives many false alarms (next section), but under s2 the deflections are not exclusively positive. The most negative coefficient, significant or not, is -0.0351 under s1 and -0.0265 under s2. The significant increases that set 
[... 12 more lines not kept]
```

**Agent**

The round-2 revision of `bullock-2026-01` is finished. The final `entry.py all` run gave 0 errors and took 344 s. Nothing is committed.

## Outcomes
No outcome changed and none is proposed for change. The verifier agreed with all 52: 9 reproduced, 5 partially reproduced, 10 not reproduced and 28 blocked. No finding is rated `critical`, so the round has no `findings` entries.

## Corrected
- **`fig2c-su-inc-dec-counts`:** using the t-test and not the bootstrap is now listed as an assumption.
  - With the Methods' drift removal, the bootstrap would give a partial result.
  - The Methods describe only the t-test, and in the authors' script the bootstrap is commented out. The bootstrap also types 42% to 70% of units with no response as responding.
  - I added a question for the paper's authors as finding 11.
- **LFP peak-time claims:** both results now say that they rest on the published code's version of the sliding-window test, and what its false alarms cost.
- **`fig2b-lfp-positive-only`:** the lowest coefficient is -0.035, not -0.026.
- **`fig4-su-noise-decoding`:** the comparison with chance is corrected.
- **Other wording:** I fixed the remaining sentences the verifier flagged, and the caveat about DM1037's unconfirmed clock now covers both unit claims. The round-1 text now names the three criteria the verifier called open to dispute.

## Added
- **Decoding at the paper's lambda:** the record claimed this had been run, but it had not. It is now run for units and LFP at five seeds, and it supports the same outcomes.
- **Printed checks:** the ranges of the undescribed audio columns, the counts behind `fig3f-su-anticorrelated`, and the evidence for findings 1 and 2 in their own cells.
- **A result the verifier did not ask for:** under the published code's test, one LFP site typed as increasing (DM1037 Lc) also falls significantly below baseline 1 to 2 s after speech onset. `fig2b-lfp-positive-only` still meets its criterion, and the notebook and record now report the dip.

## Not done
- **Blocked claims:** `fig3f-su-anticorrelated` and `noise-coding-more-common-in-units` stay blocked because they depend on a blocked claim. The verifier agrees. Their notes say what the data would show.
- **Reader questions:** I added none, because the verifier found no misreading of the paper that changes a test.
- **DM1037's clock:** it still cannot be confirmed from the deposited data.

## End of run

32 turns, 22 minutes, $2.55 at API prices, result: success.
