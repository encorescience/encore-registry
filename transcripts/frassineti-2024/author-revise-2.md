# frassineti-2024 · author-revise-2 · run 52179200933

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/frassineti-2024/verifier-2-report.md; ls -la entries/frassineti-2024 transcripts/frassineti-2024 paper questions; wc docs/protocol.md; git status --short | head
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

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/61d53d31-4edf-4932-9ea0-977ecc26ec3a/tool-results/b4glf4mwg.txt

Preview (first 2KB):
Sun Dec 27 22:37:50 UTC 2026
**Round 2 verification: doi:10.1162/netn_a_00367 on PHYSIONET:siena-scalp-eeg 1.0.0**

I read the printed outputs, checked the record, summary and README against each other by script, and read `siena.py`. I re-ran nothing.

## 1. Outcomes and assumptions

The claims file and the attempt record both hold the same 26 claims: 14 not reproduced, 4 partially reproduced, 8 reproduced. 19 are marked `assumed: true`. The outcomes and assumption flags agree across the record, the summary (cell 112) and the README.

**I agree with all 26 outcomes.** Each follows from its criterion under the adopted reading (model A, cluster rule i).

**Assumptions.** Each of the 19 has at least one stated assumption, and each is reasonable. The main ones are:
- **Model A:** the claims file calls it the best supported.
- **60 s smoothing of heart rate variability (HRV) power:** this is MATLAB's default.
- **Power computed after cutting the windows:** the quoted Methods sentence is in the paper.

[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p transcripts/frassineti-2024/verifier-2-report.md | tail -c +1900 | head -c 29000 | head -c 24000
```

```
from.

2. **Cell 111, the figs4b note and the matching response:** "so the outcome holds for the 2019 code only."
   - Cell 110 shows Bii reproducing the claim under rule (i) when the far window starts 1 h before onset, with both event counts (3 and 4 pairs).
   - It is true only for the adopted far window. The summary's "in most combinations" is correct.

3. **Cell 112:** "Its direction shows in some channels (at most 16 of 29 for a pair) only when 2 s EEG band power is combined with HRV power smoothed over 30 s or less."
   - **README:** "Heart-to-brain differences from LF appear, at a few channels, only with 2 s EEG power and lightly smoothed HRV power."
   - Cells 23 and 35 show LF to beta higher before seizures at 2 channels in Bi and 6 in Bii, both with default smoothing. "Only" holds for model A, or for delta, theta and alpha.
   - The README's "a few channels" also understates 16 of 29 for alpha.

4. **README:** "The outcomes marked as resting on an assumption change with the version of the model or with how the power series are computed."
   - This is false for two of the 19.
   - fig1-right-lateralization is reproduced under every model and power variant (cell 71). It rests on the choice of maps.
   - figs1-short-windows-weaker is partial under every model and power variant shown (cell 79). It changes only when parts of the 10-min estimates are used.

5. **Cell 112:** "The effect comes mainly from the heartbeat term of the model, which all channels share, and not from EEG amplitude."
   - This is too strong. Cell 27 itself says amplitude "adds to the effect" in delta (p 3.7e-5 with the level, 5.6e-4 without, cell 26).
   - "Not from EEG amplitude alone", as in the fig1-bth-hf-central note, is supported.

[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/frassineti-2024 transcripts/frassineti-2024 paper questions executed executed/frassineti-2024 attempts; wc entries/frassineti-2024/* attempts/frassineti-2024-01.yaml claims/frassineti-2024.yaml; cat questions/frassineti-2024.yaml; nproc; free -g
```

```
<persisted-output>
Output too large (72.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/61d53d31-4edf-4932-9ea0-977ecc26ec3a/tool-results/bshk9gmlt.txt

Preview (first 2KB):
attempts:
total 49780
drwxr-xr-x  2 runner runner  36864 Dec 27 22:24 .
drwxr-xr-x 21 runner runner   4096 Dec 27 22:37 ..
-rw-r--r--  1 runner runner  46589 Dec 27 22:23 adams-2017-01.yaml
-rw-r--r--  1 runner runner  53064 Dec 27 22:23 agarwal-2018-01.yaml
-rw-r--r--  1 runner runner  54157 Dec 27 22:23 aimon-2019-01.yaml
-rw-r--r--  1 runner runner 178059 Dec 27 22:23 alasfour-2024-01.yaml
-rw-r--r--  1 runner runner 120044 Dec 27 22:23 ali-2023-01.yaml
-rw-r--r--  1 runner runner  66568 Dec 27 22:23 allen-2026-01.yaml
-rw-r--r--  1 runner runner  59056 Dec 27 22:23 alonso-2020-01.yaml
-rw-r--r--  1 runner runner  43070 Dec 27 22:23 alvarez-estevez-2022-01.yaml
-rw-r--r--  1 runner runner  36003 Dec 27 22:23 amjad-2025-01.yaml
-rw-r--r--  1 runner runner  43703 Dec 27 22:23 amjad-2025-02.yaml
-rw-r--r--  1 runner runner  53075 Dec 27 22:23 ammann-2025-01.yaml
-rw-r--r--  1 runner runner  55634 Dec 27 22:23 anderson-2025-01.yaml
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls -la entries/frassineti-2024 transcripts/frassineti-2024 paper executed executed/frassineti-2024 attempts/frass*; ls questions | grep frass; wc entries/frassineti-2024/* attempts/frassineti-2024-01.yaml claims/frassineti-2024.yaml; nproc; free -g; cat entries/frassineti-2024/README.md entries/frassineti-2024/entry.yaml; cat executed/frassineti-2024/*.json | head -c 1500
```

```
Sun Dec 27 22:37:59 UTC 2026
-rw-r--r-- 1 runner runner 86352 Dec 27 22:24 attempts/frassineti-2024-01.yaml

entries/frassineti-2024:
total 248
drwxr-xr-x   2 runner runner   4096 Dec 27 22:24 .
drwxr-xr-x 644 runner runner  20480 Dec 27 22:24 ..
-rw-r--r--   1 runner runner   6411 Dec 27 22:24 README.md
-rw-r--r--   1 runner runner    933 Dec 27 22:24 entry.yaml
-rw-r--r--   1 runner runner 102568 Dec 27 22:24 reproduce_frassineti_2024.ipynb
-rw-r--r--   1 runner runner     39 Dec 27 22:24 requirements.in
-rw-r--r--   1 runner runner  67874 Dec 27 22:24 requirements.lock.txt
-rw-r--r--   1 runner runner  34230 Dec 27 22:24 siena.py

executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 27 22:37 .
drwxr-xr-x 21 runner runner 4096 Dec 27 22:37 ..
drwxr-xr-x  3 runner runner 4096 Dec 27 21:54 frassineti-2024

[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/frassineti-2024-01.yaml | head -c 28000
```

```
schema_version: 3
id: frassineti-2024-01
datasets:
- archive: physionet
  id: siena-scalp-eeg
  version: 1.0.0
  doi: 10.13026/5d4a-j060
  relation: primary
paper: doi:10.1162/netn_a_00367
date: '2026-12-27'
entry: frassineti-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/frassineti-2024-01.yaml | tail -c +28001 | head -c 29000
```

```
.
  - R peaks come from an own detector on the best of the ECG leads, with a rule equivalent to the Kubios
    medium correction, in place of Kubios 2.2 and visual editing (Methods, Signal Preprocessing). The
    model is a Python port of the authors' MATLAB code, with beat times in place of the cumulative sum
    of corrected intervals.
  - Standard choices where the paper and the criterion name none. FIR filter of 1691 taps, EEG resampled
    to 128 Hz, recorded reference, no EEG artifact rejection, MATLAB wvd default smoothing windows (a
    time window of a tenth of the signal and lags up to half of it), and a printed list of neighbouring
    channels. Two flat channels in each of PN09-2 and PN09-3 are left out.
- claim: fig1-htb-more-than-bth
  outcome: not_reproduced
  notebook: reproduce_frassineti_2024.ipynb
  output: claim:fig1-htb-more-than-bth
  notes: The order is the reverse under every reading. Heart-to-brain against brain-to-heart is 0 against
    107 channels in reading A, 2 against 66 in Bi and 15 against 65 in Bii. In the variants of reading
    A heart-to-brain has at most 28 channels, against 100. The outcome of the adopted reading has no random
    draws. The permutation rule gives the same outcome under all five seeds in reading A.
  deviations:
  - 40 seizures of 13 subjects, where the paper used 38 and does not list them. 41 have both 10-min windows;
    one is left out because more than half of its postictal beats are artifacts. All 41, and the 38 with
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/frassineti-2024-01.yaml | tail -c +57001 | head -c 29000
```

```
e
    z-score uses the sample standard deviation. Both are standard choices.
- claim: figs3-surrogate-none
  outcome: reproduced
  notebook: reproduce_frassineti_2024.ipynb
  output: claim:figs3-surrogate-none
  assumed: true
  notes: 'No channel is significant after the cluster rule for any pair, named model, position of the
    far window or way of counting events. In the adopted reading (30 recordings, window ending 1 h before
    onset) the smallest p is 0.0132, and over the named readings it is 0.0060. One variant of reading
    A differs: with 2 s EEG power and the HRV power smoothed over 10 s, 2 or 4 channels are significant
    when the far window starts 1 h before onset, and none when it ends there. The outcome of the adopted
    reading has no random draws. The permutation rule gives the same outcome under all five seeds in reading
    A. Question for the authors, see the first finding about the paper. How were the EEG and HRV power
    computed and smoothed, and on which stretch of signal?'
  deviations:
  - Assumption. The HRV power is smoothed over a tenth of the window, 60 s for 10 min. This is the default
    of MATLAB's wvd, which the authors' code calls without naming a window (SDGM_LFHF.m, line 54), and
    the paper gives no setting. The EEG power is Wigner-Ville power too, as reading A of the criterion
    says. Other smoothing of the HRV power, and 2 s EEG band power, are shown as variants, and some change
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/frassineti-2024-01.yaml | tail -c +86001 | head -c 29000
```

```
six pairs recur. Bi and Bii mostly give partial or not_reproduced (cell 80).
      (Problem 2) Models A and B often give opposite answers. Adopting A is justified by the claims file,
      but the outcome holds for the 2019 code only.
    response: Outcome unchanged. The conclusion and the summary now say that it holds for the 2019 code
      only.
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); 
want=range(len(nb['cells'])) if len(sys.argv)<3 else [int(x) for x in sys.argv[2].split(',')]
for i in want:
    c=nb['cells'][i]; print(f"=== {i} {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags',[])}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); print(''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain','')))
E
python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb > $TMPDIR/all.txt; wc $TMPDIR/all.txt
python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb 0,1,2,3,4,5,6,7,9,10,11 | cut -c1-600
```

```
2522  35790 251672 /tmp/claude-1001/all.txt
=== 0 markdown id=c000 []
# Brain-heart interplay before and after focal seizures (Frassineti et al. 2024)

**Paper.** Frassineti, Catrambone, Lanata and Valenza (2024), "Impaired brain-heart axis in focal epilepsy: Alterations in information flow and implications for seizure dynamics", Network Neuroscience 8(2), doi:10.1162/netn_a_00367. The claims file was written from the version of record as served by PubMed Central, with the supplement.

**Dataset.** Siena Scalp EEG Database, physionet:siena-scalp-eeg/1.0.0 (doi:10.13026/5d4a-j060). Version 1.0.0 is the only published version, so it is the one pinned; the paper cites the database without a version. The SHA-256 of each file read whole is printed in the first cell and checked. The EDF recordings (21.8 GB) are read in part, by byte range, so their checksums cannot be checked here.

**Outside code.** The brain-heart model is a port of github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indexes at commits f538e7a (2019) and 99069a5 (2025), as the claims file says. The address the paper prints returns 404.

**Readings.** The paper leaves open how the interplay values were computed. The claims file names the readings, all run here:

- model A: the 2019 code at 1 Hz with smoothed pseudo Wigner-Ville power of EEG and HRV, median over the window. The power is computed on each window, since the Methods (Signal Preprocessing, paragraph 2) extract the 10-min windows "for both the EEG and HRV signals" before the interplay is computed. The claims file calls it the best supported by the paper, and it is the one adopted when readings disagree.
- model Bi: the 2025 code as shipped, time-resolved at 4 Hz, median over the window. Model Bii: its single estimate over the window.
- cluster rule (i): a channel needs a significant neighbour with the same sign. It is adopted when the rules disagree, because the paper gives a cluster size of 2 and no cluster level. Rule (ii) also compares the
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb 17,18,19,20,21,22,23,24,25,26,27,28 | cut -c1-700
```

```
=== 17 code id=c015 ['finding-lists']
# The lists against the files: names, start times, lengths, and second values
seen = set()
for l, e in zip(LISTS, EVENTS):
    h = HEAD[e["path"]]
    if e["path"] not in seen:
        a, b = l["reg0"] - h["start"], h["n"] - (l["reg1"] - l["reg0"]) % 86400
        if a or b or l["file"] != e["path"][5:]:
            print(f"{e['path']:20s} listed as {l['file']:18s} start differs by {a:6d} s, the file is {b:6d} s longer than listed")
    seen.add(e["path"])
print([x.strip() for x in S.fetch("PN10/Seizures-list-PN10.txt").decode("latin1").splitlines() if "opure" in x or ":1 6" in x])
--- out
PN00/PN00-1.edf      listed as PN00-1.edf         start differs by      0 s, the file is     20 s longer than listed
PN00/PN00-2.edf      listed as PN00-2.edf         start differs by      0 s, the file is     20 s longer than listed
PN00/PN00-3.edf      listed as PN00-3.edf         start differs by      0 s, the file is     20 s longer than listed
PN00/PN00-4.edf      listed as PN00-4.edf         start differs by      0 s, the file is     20 s longer than listed
PN00/PN00-5.edf      listed as PN00-5.edf         start differs by      0 s, the file is     20 s longer than listed
PN01/PN01-1.edf      listed as PN01.edf           start differs by      0 s, the file is     20 s longer than listed
PN03/PN03-1.edf      listed as PN03-1.edf         start differs by      0 s, the file is     20 s longer than listed
PN03/PN03-2.edf      listed as PN03-2.edf         start differs by      0 s, the file is     20 s longer than listed
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb 52,53,54,70,71,72,79,80,109,110,111,112 | cut -c1-1500
```

```
<persisted-output>
Output too large (34.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/61d53d31-4edf-4932-9ea0-977ecc26ec3a/tool-results/b23gf9z4q.txt

Preview (first 2KB):
=== 52 markdown id=c047 []
### fig1-bth-hf-central

> Brain-to-heart interplay from delta and from theta activity to HRV HF power is higher before than after seizures, concentrated over central regions.

Results, paragraph 3; Figure 1, second row, first and second maps.
=== 53 code id=c048 ['claim:fig1-bth-hf-central']
CID = "fig1-bth-hf-central"
CENTRAL, NARROW = idx("C3 Cz C4 Fc1 Fc2 Fc5 Fc6 Cp1 Cp2 Cp5 Cp6"), idx("C3 Cz C4")
def judge(q, lev, r=CENTRAL):
    ok, txt = [], []
    for b, name in ((0, "delta"), (1, "theta")):
        M = q[lev][ROW["BtH-HF"], b]
        inside, outside = (M[r] != 0).mean(), np.delete(M != 0, r).mean()
        ok.append(((M[r] > 0).sum() >= 2 and inside > outside, (M > 0).any()))
        txt.append(f"{name}: {int((M > 0).sum())} up {int((M < 0).sum())} down, share {inside:.2f} in {outside:.2f} out")
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/frassineti-2024/siena.py
```

```
<persisted-output>
Output too large (33.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/61d53d31-4edf-4932-9ea0-977ecc26ec3a/tool-results/b7f95sfr7.txt

Preview (first 2KB):
"""Read the Siena Scalp EEG Database (physionet:siena-scalp-eeg/1.0.0) and compute brain-heart interplay (BHI)
with the synthetic data generation (SDG) model, for Frassineti et al. (2024), doi:10.1162/netn_a_00367.

Where each parameter comes from:
- windows, bands, 1 to 32 Hz FIR filter, 4 Hz cubic RR interpolation, medium artifact correction: the criterion of
  claim fig1-htb-lf-widespread, which cites the paper's Methods (Signal Preprocessing; Directional Brain-Heart
  Interplay Assessment).
- the SDG model: ports of BHImodel.m (commit f538e7a, 2019; reading A) and of SDGM_LFHF.m, BHImodel_wT.m and
  BHI_InsideModel.m (commit 99069a5, 2025; reading B) of
  github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indexes, as the same criterion says.
- smoothing windows of the smoothed pseudo Wigner-Ville distribution: the defaults of MATLAB's wvd, from its
  documentation (mathworks.com/help/signal/ref/wvd.html, twin and fwin). Both are Kaiser windows with beta 20. For N
  samples twin has round(2N/10) points on a time grid of 2N points, a tenth of the signal. fwin has N/2 points where the
  longest one allowed, N - 1, spans every lag from -N to N, so the default spans lags up to half the signal's length.
  The page does not give the spacing of fwin's points in words; a window half as long is run as a variant (Aq).
- standard choices, which the paper leaves open and the criterion says to set to a standard: the FIR length (Hamming,
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 540,600p $TMPDIR/all.txt >/dev/null; D="python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb"; $D 27,33,34,35,36,54,70,71,72 | cut -c1-1500
```

```
=== 27 markdown id=c022c []
EEG amplitude does rise after seizures, by 32% in delta (28 channels significant) and 22% in theta (27 channels), and by 8% and 4% in alpha and beta, where no channel forms a cluster. The brain-to-HF effect does not come from that rise alone. With the level of the EEG removed it is still significant at all 29 channels in all four bands, and the heartbeat term by itself, one number per seizure with no EEG in it, is lower after seizures for HF (0.80 against 0.46, p = 0.0022) and not for LF (p = 0.71). In delta the smallest p is larger without the level (5.6e-4 against 3.7e-5), so amplitude adds to the effect there. The heartbeat term is the same for every channel and band, which explains why the effect covers the whole scalp in all four bands. In this model a scalp-wide drop from the brain to HF is thus mainly a change in heart rate variability after the seizure, and not evidence of a change specific to a brain region or rhythm.
=== 33 markdown id=c028 []
**Result: not reproduced.** 0 of 29 channels are significant for LF to theta under every named reading, so all 29 are the channels that miss. Of the 18 variants of reading A, two have any: 3 and 5 channels, with 2 s EEG power and the HRV power smoothed over 10 and 5 s.
=== 34 markdown id=c029 []
### fig1-htb-lf-beta-regions

> The LF-to-beta heart-to-brain difference lies mainly over the right central and occipital regions and the left frontal area.

Results, paragraph 2 (HtB interplay); Figure 1, third row, fourth map.
=== 35 code id=c030 ['claim:fig1-htb-lf-beta-regions']
CID = "fig1-htb-lf-beta-regions"
RC = {"narrow": (idx("C4 O2"), idx("Fp1 F3 F7 F9")), "broad": (idx("C4 Fc2 Fc6 Cp2 Cp6 O2"), idx("Fp1 F3 F7 F9 Fc1 Fc5"))}
def judge(q, lev):
    M, outs, txt = q[lev][ROW["HtB-LF"], 3], [], []
    for name, (r, l) in RC.items():
        ins = np.r_[r, l]
        a, b = (M[r] > 0).sum(), (M[l] > 0).sum()
        inside, outside = (M[ins] != 0).mean(), np.delete(M != 0, ins).mean()
      
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
D="python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb"; $D 73,74,75,79,80,107,108,109,110,111 | cut -c1-1800
```

```
<persisted-output>
Output too large (38.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/61d53d31-4edf-4932-9ea0-977ecc26ec3a/tool-results/b9r2gqy2g.txt

Preview (first 2KB):
=== 73 markdown id=c068 []
## Window lengths

The standard test at 10, 7, 5, 3, 2 and 1 min, each window ending at onset or starting at offset. The model is run anew on each window, since the paper says that shorter windows "were assessed" (Results, paragraph 3). A variant takes the median over the same minutes of the 10-min estimates.
=== 74 code id=c069 []
LEN = S.LENGTHS
at = lambda m, s=None, rs=None: {L: diff_test(rs or MAIN, m, ("pre", L), ("post", L), s) for L in LEN}
has = lambda r, L: ("A", "pre", L) in r and ("A", "post", L) in r and worst(r) <= .5
newly = {L: diff_test([r for r in RES if has(r, L)], "A", ("pre", L), ("post", L)) for L in LEN}
part = {L: diff_test(MAIN, "A" if L == 600 else "Asub", ("pre", L), ("post", L)) for L in LEN}
LVAR = {"A, HRV 10 s": at("W10"), "A, 2 s EEG, HRV 10 s": at("A10"), "A, half the lag window": at("Aq"), "A, 20 seizures 20 s later": at("Alater"), "A, newly qualifying added": newly, "A, part of the 10-min estimates": part, "A, clean ECG": at("A", rs=CLEAN), "A, 41 seizures": at("A", rs=full)}
print("seizures at each length with the newly qualifying ones:", {L // 60: sum(has(r, L) for r in RES) for L in LEN}, "(10-min set:", len(MAIN), ")")
for name, q in {**{m: at(m) for m in S.MODELS}, **LVAR}.items():
    print(f"\n{name}: significant channels, preictal higher/lower, cluster (i)")
    print(pd.DataFrame([counts(q[L]["i"]).to_numpy().ravel() for L in LEN], index=[f"{L // 60} min" for L in LEN], columns=PAIRS).to_string())
--- out
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
D="python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb"; $D 112 | cut -c1-5000; $D 85,86,87,88,89,90,91,92 | cut -c1-1500
```

```
=== 112 markdown id=c107 []
## Summary

| Claim | Status | Outcome | Rests on an assumption |
|---|---|---|---|
| fig1-htb-lf-widespread | tested | not reproduced | yes |
| fig1-htb-lf-theta-almost-all | tested | not reproduced | no |
| fig1-htb-lf-beta-regions | tested | not reproduced | yes |
| fig1-htb-lf-minimum-p | tested | not reproduced | no |
| fig1-htb-hf-less-spread | tested | not reproduced | yes |
| fig1-htb-hf-theta-right-posterior | tested | not reproduced | yes |
| fig1-htb-hf-alpha-frontal | tested | not reproduced | yes |
| fig1-htb-hf-delta-small-cluster | tested | not reproduced | no |
| fig1-bth-hf-central | tested | partially reproduced | yes |
| fig1-bth-alpha-beta-hf-none | tested | not reproduced | yes |
| fig1-bth-lf-none | tested | reproduced | yes |
| fig1-beta-only-htb-lf | tested | not reproduced | no |
| fig1-htb-more-than-bth | tested | not reproduced | no |
| fig1-postictal-lower | tested | reproduced | yes |
| fig1-right-lateralization | tested | reproduced | yes |
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 28,330p entries/frassineti-2024/siena.py
```

```
from scipy.interpolate import CubicSpline, PchipInterpolator

DATASET = "siena-scalp-eeg"
VERSION = "1.0.0"
BASE = f"https://physionet.org/files/{DATASET}/{VERSION}/"
FS = 512            # Hz, sampling rate stated by the lists and by every EDF header
FE = 128            # Hz, rate of the filtered EEG
SUBJECTS = ["PN00", "PN01", "PN03", "PN05", "PN06", "PN07", "PN09", "PN10", "PN11", "PN12", "PN13", "PN14", "PN16", "PN17"]
CHANNELS = ("Fp1 F3 C3 P3 O1 F7 T3 T5 Fc1 Fc5 Cp1 Cp5 F9 Fz Cz Pz Fp2 F4 C4 P4 O2 F8 T4 T6 Fc2 Fc6 Cp2 Cp6 F10").split()
PN10_LACKS = "Fc1 Fc5 Cp1 Cp5 F9 Fc2 Fc6 Cp2 Cp6 F10".split()   # Methods, Siena Scalp EEG Database
BANDS = {"delta": (1, 4), "theta": (4, 8), "alpha": (8, 12), "beta": (12, 30)}
HRV = {"LF": (0.04, 0.15), "HF": (0.15, 0.40)}

# ---------------------------------------------------------------- reading


def fetch(path, start=None, stop=None, tries=6):
    """Bytes of a file of the pinned version; PhysioNet redirects to its public S3 bucket."""
    headers = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
    for k in range(tries):
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,632p entries/frassineti-2024/siena.py
```

```
"""CS and CP of the IPFM model in 15 s windows moved by 1 s (the loop shared by BHImodel.m and BHImodel_wT.m).
    t is the time of each beat in the window; the code takes the cumulative sum of the intervals, which is the same
    when no interval was corrected."""
    wl, wh = 2 * np.pi * .1, 2 * np.pi * .25
    n = int(t[-1] - win)
    out = np.empty((2, n))
    for i in range(n):
        a = np.searchsorted(t, i, "right")
        b = np.searchsorted(t, max(i, 1 if i == 0 else 0) + win, "right") - 1
        r = rr[a:b + 1]
        HR = 1 / r[1:].mean()
        sl, sh = np.sin(wl / (2 * HR)), np.sin(wh / (2 * HR))
        Lp, W = r.max() - r.min(), np.sqrt(2) * np.abs(np.diff(r)).max()
        out[0, i] = (sh * wl * HR / (sl * 4) * Lp - np.sqrt(2) * wl * HR / (8 * sl) * W) / (sh - sl)
        out[1, i] = (-sl * wh * HR / (sh * 4) * Lp + np.sqrt(2) * wh * HR / (8 * sh) * W) / (sh - sl)
    return out


def median_window(Y, w):
    return np.median(np.lib.stride_tricks.sliding_window_view(Y, w, axis=-1), -1)
[... 283 more lines not kept]
```

**Agent**

The verifier agrees with all 26 outcomes. What remains is nine wording points and a few places where the record paraphrases it loosely. I'm checking the last cells involved before editing.

**Agent calls Bash**

```bash
D="python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb"; $D 78,79,80,83 | cut -c1-1300 | cut -c1-420
```

**Agent calls Bash**

```bash
D="python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb"; $D 109,110,111 | cut -c1-900; $D 102,103 | cut -c1-1800 | head -60
```

```
=== 78 markdown id=c073 []
### figs1-short-windows-weaker

> Differences in brain-heart interplay are less pronounced with windows shorter than 5 min (3, 2 and 1 min).

Results, paragraph 3; Figure S1b to S1d.
=== 79 code id=c074 ['claim:figs1-short-windows-weaker']
CID = "figs1-short-windows-weaker"
def judge(q, lev):
    n = {L: int((q[L][lev] != 0).sum()) for L in LEN}
    k = sum(n[L] < min(n[600], n[420], n[300]) for L in (180, 120, 60))
    return "reproduced" if k == 3 else "partially" if k else "not", "channels at 10, 7, 5, 3, 2, 1 min " + str(list(n.values()))
res = by_readings(CID, judge, at, LVAR)
--- out
                          model cluster              outcome                                                        detail               five seeds
                              A       i partially_reproduced  channels at 10, 7, 5, 3, 2, 1 min [107, 89, 82, 85, 112, 34]                         
                              A   ii.01 partially_reproduced  channels at 10, 7, 5, 3, 2, 1 min [107, 86, 69, 63, 112, 28] part part part part part
                              A   ii.05 partially_reproduced  channels at 10, 7, 5, 3, 2, 1 min [107, 89, 82, 85, 112, 34] part part part part part
                             Bi       i partially_reproduced    channels at 10, 7, 5, 3, 2, 1 min [68, 84, 91, 115, 49, 3]                         
                             Bi   ii.01 partially_reproduced    channels at 10, 7, 5, 3, 2, 1 min [61, 78, 87, 102, 39, 3] part part part part part
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
D="python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb"; $D 12,13,14,15,16 | cut -c1-500; $D 94,97,100 | cut -c1-2500; cat transcripts/frassineti-2024/verifier-1-report.md; cat claims/frassineti-2024.yaml | sed -n '/figs1-short/,/figs1-direction/p;/figs4b-far/,$p'; ls docs schema* tools | head -80
```

```
=== 109 markdown id=c104 []
### figs4b-far-vs-postictal-several

> Interplay in a 10-min interictal window 1 hour before the first seizure is higher than in the postictal window for several pairs.

Results, paragraph 6; Figure S4b.
=== 110 code id=c105 ['claim:figs4b-far-vs-postictal-several']
def judge(q, lev):
    up = (q[1][lev] > 0).sum(-1).ravel()
    down, a = (q[1][lev] < 0).sum(-1).ravel(), (q[0][lev] != 0).sum()
    k = int((up > 0).sum())
    more = up.sum() + down.sum() > a
    out = "reproduced" if k >= 3 and more else "partially" if k and more else "not"
    return out, f"far higher {({PAIRS[i]: int(up[i]) for i in np.where(up)[0]})}, lower {({PAIRS[i]: int(down[i]) for i in np.where(down)[0]})}; far against preictal {a}"
by_far("figs4b-far-vs-postictal-several", judge, tests4)
q = tests4("ends", "a", "A", None)[1]["i"]
six = ("delta>LF", "delta>HF", "theta>HF", "LF>delta", "LF>alpha", "LF>beta")
print("of the paper's six pairs, those with a cluster here (adopted reading):", [p for p in six if (q.reshape(16, 29)[PAIRS.index(p)] > 0).any()])
--- out
far window events model cluster              outcome                                                                                                                                                  detail               five seeds
[... 100 more lines not kept]
```

```
=== 12 code id=c010 ['finding-pn14-3-start']
# PN14 seizure 3: the list's start of the recording is 3 h before the EDF header's
h = S.edf_header("PN14/PN14-3.edf")
on = 21 * 3600 + 10 * 60 + 5                                                  # listed onset, 21.10.05
print("header start", hms(h["start"]), "length", hms(h["n"]), "end", hms((h["start"] + h["n"]) % 86400), "| list: start 16.17.45, end 06.57.40")
for name, start in (("header", h["start"]), ("list", 16 * 3600 + 17 * 60 + 45)):
    t0 = on - start
    seg = S.segment(h, t0 - 60, t0 + 90)
    b = S.heartbeats(seg)
    sd = np.median(seg["eeg"].reshape(29, 15, -1).std(2), 0)
    print(f"onset at {t0} s using the {name} start: EEG sd per 10 s from -60 s", sd.round(0).astype(int), "beats per 10 s", np.histogram(b["t"], np.arange(t0 - 60, t0 + 91, 10))[0])
--- out
header start 19:17:45 length 11:39:55 end 06:57:40 | list: start 16.17.45, end 06.57.40

--- out
onset at 6740 s using the header start: EEG sd per 10 s from -60 s [10 13 13 11 12 11 13 14 23 41 19 11 12 15 11] beats per 10 s [14 13 16 14 14 13 14 13 16 17 17 16 15 15 14]

--- out
onset at 17540 s using the list start: EEG sd per 10 s from -60 s [ 9  7  7 10  6 10  9  9 10  9  8  8  8 10 10] beats per 10 s [11 11 11 11 11 11 11 11 10 11 12 11 11 11 11]

[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/pf.py <<'E'
import sys; sys.path.insert(0,'entries/frassineti-2024')
import siena as S, numpy as np, time
from scipy import signal
from concurrent.futures import ThreadPoolExecutor
R=S.fetch("RECORDS").decode().split()
t=time.time()
def f1(p):
    h=S.edf_header(p); i=S.channel_index(h)
    f,P=signal.welch(S.read(h,600,660,i),512,nperseg=2048); P=np.median(P,0)
    b=lambda a,c:P[(f>=a)&(f<c)].mean()
    return p,sorted({h['prefilter'][k] for k in i}),b(.3,.7),b(2,4),b(16,24),b(35,45),b(44,48),b(49,51),b(52,56),b(60,90)
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(f1,R): print(r[0],r[1],*['%.3g'%v for v in r[2:]],'notch ratio %.2f'%(r[7]/((r[6]+r[8])/2)),'40/20 %.2f'%(r[5]/r[4]))
print(time.time()-t)
E
entries= ; ls executed/frassineti-2024/.venv/bin | head -5; executed/frassineti-2024/.venv/bin/python $TMPDIR/pf.py
```

**Agent calls Bash**

```bash
D="python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb"; $D 74 | cut -c1-260 | sed -n 14,120p; $D 82 | cut -c1-330; grep -n "2019 code only\|mainly\|EEG amplitude\|whole recording" $TMPDIR/all.txt | cut -c1-260; for f in $(grep -ln "protocol: pilot-20" attempts/*.yaml | head -60); do python3 - $f <<'E'
import yaml,sys
d=yaml.safe_load(open(sys.argv[1])); v=d.get('verifications') or []
if len(v)>1 and not any(f.get('severity')=='critical' for f in d['findings']): print(sys.argv[1], {k:(x if k!='results' else len(x)) for k,x in v[1].items()}, v[1]['results'][0])
E
done | head -4; grep -n "hemisphere\|functional direction" paper/*.txt | cut -c1-600
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
PN00/PN00-1.edf ['HP:1.591549Hz LP:30Hz N:50Hz'] 96.7 15.2 0.328 0.107 0.0895 0.34 0.0796 0.0641 notch ratio 4.02 40/20 0.33
PN00/PN00-2.edf ['HP:1.591549Hz LP:30Hz N:50Hz'] 79.4 8.81 0.28 0.0458 0.0363 0.31 0.0396 0.0371 notch ratio 8.17 40/20 0.16
PN00/PN00-3.edf ['HP:1.591549Hz LP:30Hz N:50Hz'] 113 17.5 0.338 0.147 0.128 0.255 0.118 0.0886 notch ratio 2.08 40/20 0.44
PN00/PN00-4.edf ['HP:1.591549Hz LP:30Hz N:50Hz'] 60.7 20.8 0.351 0.132 0.12 0.428 0.112 0.0926 notch ratio 3.67 40/20 0.37
PN00/PN00-5.edf ['HP:5.305165Hz LP:30Hz N:50Hz'] 132 5.11 0.348 0.0449 0.0286 0.256 0.0206 0.0124 notch ratio 10.42 40/20 0.13
PN01/PN01-1.edf ['HP:5.305165Hz LP:30Hz N:50Hz'] 1.55e+03 63.3 1.52 1.28 1.01 0.864 0.922 0.621 notch ratio 0.89 40/20 0.84
PN03/PN03-1.edf ['HP:0.5305164Hz LP:30Hz N:50Hz'] 193 41.8 6.52 12.8 13.3 14 11.3 11.6 notch ratio 1.14 40/20 1.96
PN03/PN03-2.edf ['HP:1.591549Hz LP:30Hz N:50Hz'] 348 28.5 0.972 0.909 1.03 1.13 0.995 1.02 notch ratio 1.11 40/20 0.94
PN05/PN05-2.edf ['HP:1.591549Hz LP:30Hz N:50Hz'] 87.9 5.98 1.68 0.593 0.632 1.11 0.804 0.512 notch ratio 1.54 40/20 0.35
PN05/PN05-3.edf ['HP:1.591549Hz LP:15Hz N:50Hz'] 26.6 5.04 0.868 0.0868 0.0508 74.6 0.0333 0.02 notch ratio 1774.52 40/20 0.10
PN05/PN05-4.edf ['HP:1.591549Hz LP:15Hz N:50Hz'] 530 31 5.91 7.75 8.28 11.3 8.66 6.04 notch ratio 1.33 40/20 1.31
PN06/PN06-1.edf ['HP:1.591549Hz LP:15Hz N:50Hz'] 38.7 9.36 0.644 0.0748 0.0501 0.208 0.0257 0.00836 notch ratio 5.50 40/20 0.12
PN06/PN06-2.edf ['HP:0.5305164Hz LP:30Hz N:50Hz'] 36.7 6.18 1.29 0.125 0.0787 2.54 0.0698 0.0411 notch ratio 34.25 40/20 0.10
PN06/PN06-3.edf ['HP:1.591549Hz LP:30Hz N:50Hz'] 62.6 9.86 0.455 0.0677 0.0428 1.58 0.0283 0.00894 notch ratio 44.51 40/20 0.15
PN06/PN06-4.edf ['HP:1.591549Hz LP:30Hz N:50Hz'] 77.1 7.78 1.17 0.14 0.109 0.59 0.101 0.0604 notch ratio 5.63 40/20 0.12
[... 27 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
D="python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb"; $D 74 | cut -c1-170 | sed -n 29,50p; $D 82 | cut -c1-250
```

```
3 min       0/0     0/14     0/29    0/29      0/0      0/0      0/4     0/8      0/0      0/0      6/0    20/0      0/3      0/0      0/0     2/0
2 min       0/0      0/7     0/12    0/15      0/0      0/2      0/4     0/0      0/0      0/0      0/0     4/0      0/5      0/0      0/0     0/0
1 min       0/0      0/0      0/0     0/3      0/0      0/0      0/0     0/0      0/0      0/0      0/0     0/0      0/0      0/0      0/0     0/0

Bii: significant channels, preictal higher/lower, cluster (i)
       delta>LF theta>LF alpha>LF beta>LF delta>HF theta>HF alpha>HF beta>HF LF>delta LF>theta LF>alpha LF>beta HF>delta HF>theta HF>alpha HF>beta
10 min      0/0      0/9     0/25    0/29      2/0      0/0      0/0     0/0      0/0      0/0      0/0     6/0      0/0      0/0      0/0     9/0
7 min       0/2     0/21     0/28    0/29      0/0      0/0      0/0     0/0      0/0      2/0      0/0    16/0      0/0      8/0     17/0    22/0
5 min       0/0     0/16     0/28    0/29      6/0      0/0      0/0     0/0      0/0      0/0      0/0     2/0      0/0      3/0      9/0     6/0
3 min       0/0     0/14     0/28    0/29      0/0      0/0      0/4     0/9      0/0      0/0      4/0    17/0      0/0      0/0      2/0    14/0
2 min       0/0      0/7     0/12    0/17      0/0      0/2      0/4     0/4      0/0      0/0      0/0     0/0      0/0      0/0      0/0     0/0
1 min       0/0      0/0      0/0     0/0      0/0      0/0      0/0     0/0      0/0      0/0      0/0     0/0      0/0      0/0      0/0     0/0

A, HRV 10 s: significant channels, preictal higher/lower, cluster (i)
       delta>LF theta>LF alpha>LF beta>LF delta>HF theta>HF alpha>HF beta>HF LF>delta LF>theta LF>alpha LF>beta HF>delta HF>theta HF>alpha HF>beta
10 min      0/0      0/0      0/0     0/0     29/0     29/0     25/0    24/0      0/0      0/0      0/0     0/0      0/0      0/0      0/0     0/0
7 min       0/0      0/0      0/0     0/0     29/0     28/0     16/0    13/0      0/0      0/0      0/
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "2019 code only\|mainly\|not from EEG\|whole recording" $TMPDIR/all.txt | cut -c1-330;  grep -n "hemisphere\|functional direction\|lateraliz" paper/*.txt | cut -c1-500; grep -n -i "notch\|filter" entries/frassineti-2024/README.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
executed/frassineti-2024/.venv/bin/python - <<'E'
import glob,json
try: import yaml
except ImportError: raise SystemExit("noyaml")
E
python3 - <<'E'
import yaml,glob
n=0
for p in sorted(glob.glob('attempts/*.yaml')):
    s=open(p).read()
    if 'verifier-2-report' not in s and s.count('reviewed:')<2: continue
    d=yaml.safe_load(s); v=d.get('verifications') or []
    if len(v)>1 and 'findings' not in v[1]:
        r=v[1]; print(p); print({k:x for k,x in r.items() if k!='results'}); print(r['results'][:2]); n+=1
    if n>2: break
E
python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d['properties']['verifications'])[:3500])"
```

```
noyaml
attempts/adams-2017-01.yaml
{'date': '2026-12-03', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': 'Round 2. The full executed notebook after the round-1 revision, with its conclusion cells and summary, the helper module tappy.py, the claims file, the attempt record, the README and the paper\'s full text. Its report is transcripts/adams-2017/verifier-2-report.md. No finding in the record is rated critical, so the round has no findings to record. The verifier also said of the two findings rated major that finding 1 (repeated rows) describes exact repeats, visible from the values and easily dropped, with outcomes that do not change under clean, so that minor fits better than major; and that major is defensible for finding 2 (timing columns that disagree), as it is detectable by comparing the columns. In reply finding 1 is now rated minor and finding 2 is kept as major. The verifier listed eight sentences the printed outputs do not support (cells 8, 12, 30, the table7 notes, finding 1, the table8 deviations and the README); each is corrected below under the claim it concerns, or here. Cell 8 and finding 4 now give 209 of the 217 users for the UPDRS field. Cell 12, the summary and finding 2 now give the printed share within 20 ms (38%), the quartiles (-32 and +27 ms) and the 5th and 95th percentiles (-165 and +86 ms) in place of "30 ms or more in half the rows", and 5 hold times near minus one day in place of four. Finding 1 named a participant and a count that no output printed and that were wrong; a new cell tagged finding-repeated-rows prints the repeats among the 53 (32 participants, the most 7,552 rows in COK8G1W7JY), and the finding now gives these. The README now gives the run time printed by the notebook (about 24 minutes). The tappy.py docstring said one or more rows per Group B file had a non-positive time; it now says 819 rows in 78 of the 116 files, as printed. T
[... 8 more lines not kept]
```

**Agent**

Next I'll run the three new outputs on their own. Then the text can be written against real numbers and one full notebook run will do.

**Agent calls Bash**

```bash
cat > $TMPDIR/hr.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys; sys.path.insert(0,'entries/frassineti-2024')
import siena as S, numpy as np
from concurrent.futures import ThreadPoolExecutor
R=S.fetch("RECORDS").decode().split()
with ThreadPoolExecutor(8) as ex: HEAD=dict(zip(R,ex.map(S.edf_header,R)))
EV=S.events(S.seizure_lists(),HEAD)
def around(e):
    h,a=HEAD[e["path"]],e["on"]-120
    seg=S.segment(h,a,a+240)
    x=seg["eeg"][:28].reshape(28,48,-1).std(2); b=S.heartbeats(seg)
    return np.median(x/np.median(x[:,:18],1,keepdims=True),0),60/np.interp(np.arange(a,a+240,5)+2.5,b["t"],b["rr"])
with ThreadPoolExecutor(3) as ex: AR=list(ex.map(around,EV))
first=lambda y: next((5*(i-6) for i in range(48-18) if y[18+i]),None)
rise=[(first(x>2),first(hr-np.median(hr[:18])>10)) for x,hr in AR]
ok=lambda v: v is not None and v<=60
print(sum(ok(a) for a,b in rise),sum(ok(b) for a,b in rise),sum(ok(a) and ok(b) for a,b in rise),sum(ok(a) or ok(b) for a,b in rise),len(rise))
print([(e["path"],e["n"],r) for e,r in zip(EV,rise) if not(ok(r[0]) and ok(r[1]))])
E
cat > $TMPDIR/lat.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys; sys.path.insert(0,'entries/frassineti-2024')
import siena as S, numpy as np, time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
def one(j):
    h,e=j; out=dict(subject=e["subject"])
    for side in("pre","post"):
        a=e["on"]-600 if side=="pre" else e["off"]
        seg=S.segment(h,a,a+600); b=S.heartbeats(seg)
        r=S.interplay(seg["eeg"],b,a,600,minutes=True,only_a=True)
        out["A",side]=r["A"]; out["L",side]=np.concatenate([r["A"][:2]*r["amplitude"],r["A"][2:]/r["amplitude"]])
        for m in("A","L"): out[m,side]=out[m,side].copy()
    if e["subject"]=="PN10":
        lack=[S.CHANNELS.index(c) for c in S.PN10_LACKS]
        for k,v in out.items():
            if k!="subject": v[...,lack]=np.nan
    return out
if __name__=="__main__":
    t=time.time(); R=S.fetch("RECORDS").decode().split()
    with ThreadPoolExecutor(8) as ex: HEAD=dict(zip(R,ex.map(S.edf_header,R)))
    EV=S.events(S.seizure_lists(),HEAD)
    J=[(HEAD[e["path"]],e) for e in EV if e["subject"]!="PN12" and e["on"]>=600 and e["length"]-e["off"]>=600 and e["path"]!="PN03/PN03-1.edf"]
    with ProcessPoolExecutor(3) as ex: M=list(ex.map(one,J))
    CH=S.CHANNELS; RT=np.array([c[-1].isdigit() and int("".join(x for x in c if x.isdigit()))%2==0 for c in CH]); LT=np.array([c[-1].isdigit() for c in CH])&~RT
    print(len(M),time.time()-t)
    for m in("A","L"):
        X,Y=(np.stack([r[m,s] for r in M]) for s in("pre","post"))
        for a in(.01,.005,.002,.001,.0005):
            q=S.test(X,Y,alpha=a)["i"]!=0; print(m,a,q[...,RT].sum(),q[...,LT].sum())
        q=S.test(X,Y); print(m,"median z BtH-HF by band right/left",[(round(float(np.median(q["z"][1,b,RT])),2),round(float(np.median(q["z"][1,b,LT])),2)) for b in range(4)])
E
P=executed/frassineti-2024/.venv/bin/python
($P $TMPDIR/hr.py > $TMPDIR/hr.txt 2>&1 &  $P $TMPDIR/lat.py > $TMPDIR/lat.txt 2>&1 & wait); cat $TMPDIR/hr.txt $TMPDIR/lat.txt; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/frassineti-2024/reproduce_frassineti_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    if i in(10,11,18,27,51,69,54,57,60,63,66,69,72,80,83,105,108): print('==',i,c['id'],c['cell_type'],type(c['source']).__name__); print(''.join(c['source'])[:1800] if c['cell_type']=='markdown' else '')
E
sed -n 55,60p paper/*.txt | cut -c1-3000; sed -n 71,75p paper/*.txt
```

```
45 44 42 47 47
[('PN06/PN06-1.edf', 1, (None, 5)), ('PN10/PN10-3.edf', 3, (5, 110)), ('PN10/PN10-4.5.6.edf', 6, (20, 95)), ('PN10/PN10-7.8.9.edf', 7, (0, None)), ('PN14/PN14-1.edf', 1, (95, 35))]
40 94.64056515693665
A 0.01 51 45
A 0.005 46 35
A 0.002 30 25
A 0.001 17 15
A 0.0005 8 4
A median z BtH-HF by band right/left [(3.59, 3.39), (3.36, 3.21), (2.92, 2.77), (3.05, 2.73)]
L 0.01 52 52
L 0.005 52 51
L 0.002 39 28
L 0.001 15 10
L 0.0005 0 0
L median z BtH-HF by band right/left [(3.14, 3.05), (3.21, 3.17), (3.2, 3.08), (3.25, 3.12)]
Sun Dec 27 22:41:41 UTC 2026
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_nb.py <<'E'
import json
p='entries/frassineti-2024/reproduce_frassineti_2024.ipynb'
raw=open(p).read(); nb=json.loads(raw); C={c['id']:c for c in nb['cells']}
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a)); C[i]['source']=s.replace(a,b).splitlines(True)
sub('c008','print("EEG doubles between -30 and +60 s in", sum(r[0] is not None and r[0] <= 60 for r in rise), "of", len(rise), "seizures")',
'''within = np.array([[v is not None and v <= 60 for v in r] for r in rise])
print("between -30 and +60 s from the listed onset, of", len(rise), "seizures: EEG doubles in", within[:, 0].sum(), "; heart rate rises by 10 bpm in", within[:, 1].sum(),
      "; both in", within.all(1).sum(), "; at least one in", within.any(1).sum())''')
sub('c009','The EEG surge and the rise in heart rate come within a minute of the listed onset in 45 of 47 seizures, so','Between 30 s before and 60 s after the listed onset the EEG amplitude doubles in 45 of 47 seizures and the heart rate rises by 10 bpm in 44; both do in 42, and at least one in all 47. So')
sub('c009','Each cell below can be run on its own after the first one.','Each cell below needs only the first one, and in places the tables `info` and `ecg` of the data check.')
s=''.join(C['c016']['source'])
new='''def notch(p):
    """EEG power at 49 to 51 Hz over that at 44 to 48 and 52 to 56 Hz: far below 1 where a 50 Hz notch filter was applied."""
    h = S.edf_header(p)
    f, P = signal.welch(S.read(h, 600, 660, S.channel_index(h)), 512, nperseg=2048)
    P = np.median(P, 0)
    band = lambda a, b: P[(f >= a) & (f < b)].mean()
    return band(49, 51) / ((band(44, 48) + band(52, 56)) / 2)
with ThreadPoolExecutor(4) as ex:
    ratio = np.array(list(ex.map(notch, RECORDS)))
print("recordings whose header states a 50 Hz notch for every EEG channel:", sum(all("N:50Hz" in h["prefilter"][k] for k in S.channel_index(h)) for h in HEAD.values()), "of", len(HEAD))
print(f"power at 50 Hz over that beside it: lowest {ratio.min():.2f}, median {np.median(ratio):.2f}, highest {ratio.max():.0f}; above 1 in {(ratio > 1).sum()}, below 0.5 in {(ratio < .5).sum()} of {len(ratio)} recordings")
'''
k=s.index('print("ECG leads'); s=s[:k]+new+s[k:]
s=s.replace("# The prefilter field of the headers is not what was applied to the stored signals","# The prefilter field of the headers against the stored signals: three recordings in detail, and the 50 Hz notch in all 41")
C['c016']['source']=s.splitlines(True)
# 27
sub('c022c',"In this model a scalp-wide drop from the brain to HF is thus mainly a change in heart rate variability after the seizure, and not evidence of a change specific to a brain region or rhythm.",
"A scalp-wide drop from the brain to HF can thus follow in this model from a change in heart rate variability alone, and is not evidence of a change specific to a brain region or rhythm.")
sub('c064','and they come mainly from one heartbeat measure per seizure that all channels share (see the test of EEG amplitude above)','and they do not come from EEG amplitude alone: they stay when the level of the EEG is removed, and the heartbeat term, one number per seizure that all channels share, is lower after seizures by itself (p = 0.0022, see the test of EEG amplitude above)')
# 71/72
s=''.join(C['c066']['source'])
s=s.rstrip('\n')+'''
print("\\nright/left channels, (a), as the threshold gets stricter (13 channels a side, so the four brain-to-HF pairs are full at 52/52), and median z of those pairs:")
for name, m in (("A", "A"), ("A, EEG level removed", "Alevel")):
    X, Y = (np.stack([r[(m,) + w] for r in MAIN]) for w in (PRE, POST))
    k = {a: S.test(X, Y, alpha=a)["i"] != 0 for a in (.01, .005, .002, .001)}
    z = S.test(X, Y)["z"][ROW["BtH-HF"]]
    print(f"{name:22s}", {a: f"{v[..., RIGHT].sum()}/{v[..., LEFT].sum()}" for a, v in k.items()}, {b: f"{np.median(z[j, RIGHT]):.2f}/{np.median(z[j, LEFT]):.2f}" for j, b in enumerate(S.BANDS)})'''
C['c066']['source']=s.splitlines(True)
LAT="When the level of the EEG is taken out of reading A both sides are full at p < 0.01 (52 and 52, the most four pairs can give), so that count cannot show a margin. At stricter thresholds, where the sides are not full, the right side is ahead with the level removed as well (39 against 28 at p < 0.002 and 15 against 10 at p < 0.001), so the margin does not come from the level of the EEG alone."
sub('c067','When the level of the EEG is taken out of reading A the two sides are equal (52 and 52), so the margin there comes from EEG amplitude.',LAT)
sub('c106','The 2025 code gives between none and four pairs, depending on the far window and the way events are counted, so the outcome holds for the 2019 code only.',
'The 2025 code gives between none and four pairs, depending on the far window, the way events are counted and the cluster rule. With the adopted far window, which ends 1 h before onset, it does not reproduce the claim (none in Bi, two in Bii). With the window starting 1 h before onset Bii reproduces it under the minimum cluster rule, with three pairs or four by the way of counting, and Bi is partial with one.')
# summary
S_='c107'
sub(S_,'The effect comes mainly from the heartbeat term of the model, which all channels share, and not from EEG amplitude.',
'The effect does not come from EEG amplitude alone. It stays when the level of the EEG is removed, and the heartbeat term of the model, which all channels share, is lower after seizures by itself. In delta the rise of EEG amplitude after seizures adds to it.')
sub(S_,"Its direction shows in some channels (at most 16 of 29 for a pair) only when 2 s EEG band power is combined with HRV power smoothed over 30 s or less. Shorter smoothing of the HRV power alone gives nothing.",
"In 10-min windows its direction shows for LF to delta, theta or alpha only in the 2019 model with 2 s EEG band power and HRV power smoothed over 30 s or less, at up to 16 of 29 channels (LF to alpha). Shorter smoothing of the HRV power alone gives nothing. LF to beta is higher before seizures at a few channels in the 2025 model too, with the default smoothing (2 in Bi, 6 in Bii).")
sub(S_,"The paper states neither the version nor the settings.",
"In the same case fig1-bth-hf-central would be reproduced in full. That variant smooths over a tenth of the recording (12 min for 2 h), which reaches across the seizure and mixes the two periods being compared. Two outcomes rest on other choices: fig1-right-lateralization on which maps the sentence describes, and figs1-short-windows-weaker on running the model anew for each window. The paper states neither the version nor the settings.")
sub(S_,"and the filter settings in the headers were not applied to the signals.","and the 50 Hz notch filter that every header states has left no dip in the signals of any recording.")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n' if raw.endswith('\n') else '')
E
cp entries/frassineti-2024/reproduce_frassineti_2024.ipynb $TMPDIR/orig.ipynb
python3 $TMPDIR/edit_nb.py && git diff --stat && git diff entries | grep '^[+-]' | cut -c1-200 | head -70
python3 - <<'E'
import yaml
s=open('attempts/frassineti-2024-01.yaml').read(); d=yaml.safe_load(s)
for w in(98,99,100,101,102,105,110):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==s)
E
(time python tools/entry.py all entries/frassineti-2024) > $TMPDIR/run.txt 2>&1; tail -20 $TMPDIR/run.txt; date -u
```

```
.../reproduce_frassineti_2024.ipynb                | 43 ++++++++++++++++------
 1 file changed, 31 insertions(+), 12 deletions(-)
--- a/entries/frassineti-2024/reproduce_frassineti_2024.ipynb
+++ b/entries/frassineti-2024/reproduce_frassineti_2024.ipynb
-    "print(\"EEG doubles between -30 and +60 s in\", sum(r[0] is not None and r[0] <= 60 for r in rise), \"of\", len(rise), \"seizures\")"
+    "within = np.array([[v is not None and v <= 60 for v in r] for r in rise])\n",
+    "print(\"between -30 and +60 s from the listed onset, of\", len(rise), \"seizures: EEG doubles in\", within[:, 0].sum(), \"; heart rate rises by 10 bpm in\", within[:, 1].sum(),\n",
+    "      \"; both in\", within.all(1).sum(), \"; at least one in\", within.any(1).sum())"
-    "The EEG surge and the rise in heart rate come within a minute of the listed onset in 45 of 47 seizures, so the lists and the signals share a clock, and EEG and ECG are interleaved in one file. T
+    "Between 30 s before and 60 s after the listed onset the EEG amplitude doubles in 45 of 47 seizures and the heart rate rises by 10 bpm in 44; both do in 42, and at least one in all 47. So the lis
-    "Each cell below can be run on its own after the first one."
+    "Each cell below needs only the first one, and in places the tables `info` and `ecg` of the data check."
-    "# The prefilter field of the headers is not what was applied to the stored signals\n",
+    "# The prefilter field of the headers against the stored signals: three recordings in detail, and the 50 Hz notch in all 41\n",
+    "def notch(p):\n",
+    "    \"\"\"EEG power at 49 to 51 Hz over that at 44 to 48 and 52 to 56 Hz: far below 1 where a 50 Hz notch filter was applied.\"\"\"\n",
+    "    h = S.edf_header(p)\n",
+    "    f, P = signal.welch(S.read(h, 600, 660, S.channel_index(h)), 512, nperseg=2048)\n",
+    "    P = np.median(P, 0)\n",
+    "    band = lambda a, b: P[(f >= a) & (f < b)].mean()\n",
[... 42 more lines not kept]
```

**Agent**

The run passes in 10 minutes. I'll diff its outputs against the previous run and confirm the new numbers.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,re
T=os.environ['TMPDIR']
def o(c): return re.sub(r'\n+','\n',''.join(''.join(x.get('text',[])) for x in c.get('outputs',[])))
import subprocess
new={c['id']:c for c in json.load(open('executed/frassineti-2024/reproduce_frassineti_2024.ipynb'))['cells']}
# old outputs are in all.txt dump
old=open(T+'/all.txt').read()
oldlines=set(l.strip() for l in old.splitlines())
for i,c in new.items():
    if c['cell_type']=='code':
        d=[l for l in o(c).splitlines() if l.strip() and l.strip() not in oldlines]
        if d: print('##',i); print('\n'.join(x[:330] for x in d))
E
```

```
## c005
43 seizures outside PN12 in 422 s; 20 of them are also run 20 s later than listed (variant)
## c008
between -30 and +60 s from the listed onset, of 47 seizures: EEG doubles in 45 ; heart rate rises by 10 bpm in 44 ; both in 42 ; at least one in 47
## c016
recordings whose header states a 50 Hz notch for every EEG channel: 41 of 41
power at 50 Hz over that beside it: lowest 0.85, median 1.94, highest 1775; above 1 in 38, below 0.5 in 0 of 41 recordings
## c066
right/left channels, (a), as the threshold gets stricter (13 channels a side, so the four brain-to-HF pairs are full at 52/52), and median z of those pairs:
A                      {0.01: '51/45', 0.005: '46/35', 0.002: '30/25', 0.001: '17/15'} {'delta': '3.59/3.39', 'theta': '3.36/3.21', 'alpha': '2.92/2.77', 'beta': '3.05/2.73'}
A, EEG level removed   {0.01: '52/52', 0.005: '52/51', 0.002: '39/28', 0.001: '15/10'} {'delta': '3.14/3.05', 'theta': '3.21/3.17', 'alpha': '3.20/3.08', 'beta': '3.25/3.12'}
## c091
HF>theta           Aq       a right post. narrow        not near -0.13 far +0.06 +0.15 -0.00 +0.01 -0.07 -0.20 +0.13 -0.05 +0.12 -0.14 +0.07
## c108
run time 9.7 min
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_rec.py <<'E'
import yaml
p='attempts/frassineti-2024-01.yaml'; d=yaml.safe_load(open(p))
O={o['claim']:o for o in d['outcomes']}; R1={r['claim']:r for r in d['verifications'][0]['results']}; F=d['findings']
def sub(o,k,a,b):
    assert o[k].count(a)==1,(a,o[k].count(a)); o[k]=o[k].replace(a,b)
# --- notes
L=O['fig1-right-lateralization']
sub(L,'notes','When the level of the EEG is taken out of reading A the two sides are equal (52 and 52), so the margin there comes from EEG amplitude.',
 'When the level of the EEG is taken out of reading A both sides are full at p < 0.01 (52 and 52, the most four pairs can give), so that count cannot show a margin. At stricter thresholds the right side is ahead with the level removed as well (39 against 28 at p < 0.002, 15 against 10 at p < 0.001), so the margin does not come from the level of the EEG alone.')
Q='Question for the authors, see the first finding about the paper. Which version of the model, which value per window and which cluster rule were used?'
sub(L,'notes',Q,'Question for the authors, see the last finding. Which maps does the sentence on the right hemisphere describe?')
W=O['figs1-short-windows-weaker']
sub(W,'notes',Q,'The outcome does not depend on the named readings, only on how the short windows are analysed. Question for the authors, see the third finding about the paper. Was the model run anew on each shorter window, or was part of the 10-min estimates used?')
assert W['deviations'][0].startswith('Assumption. When the readings of the criterion disagree'); W['deviations'].pop(0)
sub(O['figs1-direction-consistent'],'notes',Q,Q+' And is the main functional direction the sign of the change or the direction that has more differences (see the last finding)?')
PL=O['fig1-postictal-lower']
sub(PL,'notes','and they come mainly from one heartbeat measure per seizure that all channels share (the notebook tests EEG amplitude apart)','and they do not come from EEG amplitude alone (they stay when the level of the EEG is removed, and the heartbeat term, which all channels share, is lower after seizures by itself, p = 0.0022)')
S4=O['figs4b-far-vs-postictal-several']
sub(S4,'notes','The 2025 code gives between none and four pairs, depending on the far window and the way events are counted, so the outcome holds for the 2019 code only.',
 'The 2025 code gives between none and four pairs, depending on the far window, the way events are counted and the cluster rule. With the adopted far window, which ends 1 h before onset, it does not reproduce the claim (none in Bi, two in Bii). With the window starting 1 h before onset Bii reproduces it under the minimum cluster rule (three pairs with one event per recording, four with one per seizure), and Bi is partial with one.')
MIX=' That variant smooths over a tenth of the recording (12 min for 2 h), which reaches across the seizure and mixes the two periods.'
for c,a in (('fig1-bth-hf-central','which would meet the criterion in full.'),('fig3-theta-hf-time-course','and with 20 seizures moved by 20 s four of six do.'),('fig3-lf-delta-time-course','which would reproduce the claim. With Wigner'),('fig3-hf-theta-near-seizure','in all six combinations, which would reproduce the claim.'),('fig3-hf-theta-recovery','and partial with the twenty-minute one.')):
    if c=='fig3-lf-delta-time-course': sub(O[c],'notes',a,'which would reproduce the claim.'+MIX+' With Wigner')
    elif c in('fig3-theta-hf-time-course','fig3-hf-theta-recovery'): sub(O[c],'notes',a,a+MIX.replace('That variant','The variant with whole-recording power'))
    else: sub(O[c],'notes',a,a+MIX)
# --- findings
assert 'prefilter' in F[7]['statement'] and 'PN03-1' in F[8]['statement']
F[7]['statement']='The prefilter fields of the EDF headers do not describe the stored signals. All 41 state a 50 Hz notch filter for every EEG channel, and in none is the EEG power at 49 to 51 Hz as low as half that beside it (lowest ratio 0.85, above 1 in 38). The high-pass and low-pass they state were looked at in three recordings only. PN01-1, for example, states a 5.3 Hz high-pass and a 30 Hz low-pass, and its power below 1 Hz and above 35 Hz is not reduced accordingly. The ECG channels named in the lists as EKG 1 and EKG 2 are labelled only 1 and 2 in the files.'
sub(F[8],'statement','and after it at least 48% of the intervals of the best lead need correction.','and after it no lead is usable. In the lead with the fewest artifacts overall (lead 2) 48% of the intervals need correction and 15% of the beats have another shape. In lead 1 these are 34% and 44%.')
F.append(dict(kind='methods_unavailable',about='paper',statement='Two sentences of the Results do not say which maps they describe. One says that differences in brain-heart interplay "were primarily located on the right hemisphere" (paragraph 5), which can mean the significant channels of all pairs or the HF to theta map just discussed. The other says that "the main functional direction of BHI remained consistent across varying time windows" (paragraph 3), which can mean that preictal values stay above postictal ones or that heart-to-brain keeps more differences than brain-to-heart. All pairs, and preictal above postictal, are assumed here. Could the authors say what was meant?'))
# --- round 1 record
v=d['verifications'][0]
sub(v,'reviewed','MATLAB could not be run and the paper does not list its events, so those two checks stay open.',
 'MATLAB could not be run and the paper does not list its events, so those two checks stay open. The verifier also could not check the rule for readings that disagree, as docs/protocol.md was not in its materials, nor what was read from the images of Figures 1 to 3, which it was not given.')
P1='(Problem 1) The HRV smoothing window decides several outcomes. These negatives should be described as dependent on this choice, and the printed line "the named readings agree" does not cover it. The shorter windows were run only with 2 s EEG band power, not with Wigner-Ville EEG power.'
sub(R1['fig3-hf-theta-recovery'],'reason',P1,'(Problem 1) The HRV smoothing window decides several outcomes. This one is not_reproduced or partial at 10 s.')
sub(R1['fig1-htb-lf-beta-regions'],'reason','(Problem 1) The HRV smoothing window decides several outcomes.','(Problem 1) The HRV smoothing window decides several outcomes. This one is partial at 15 s only.')
sub(R1['figs4b-far-vs-postictal-several'],'response','The conclusion and the summary now say that it holds for the 2019 code only.','The conclusion and the summary were changed to say that it depends on the version of the model. The conclusion said that it holds for the 2019 code only, which was too strong and is corrected after round 2.')
sub(R1['fig1-right-lateralization'],'response','It adds that the two sides are equal (52 and 52) when the level of the EEG is removed.','It adds that the two sides are equal (52 and 52) when the level of the EEG is removed. What it concluded from that was wrong and is corrected after round 2.')
sub(R1['fig1-postictal-lower'],'response','and that the drop comes mainly from a heartbeat measure all channels share.','and that the drop comes mainly from a heartbeat measure all channels share. The word "mainly" is taken out after round 2.')
# --- round 2
AG='I agree with all 26 outcomes. Each follows from its criterion under the adopted reading (model A, cluster rule i).'
AS=' Each of the 19 outcomes marked as assumed has at least one stated assumption, and each is reasonable.'
UN=' The seven unmarked outcomes are the same under every named reading and every variant shown, so leaving them unmarked is right.'
WH=' The whole-recording variant changes five outcomes: fig1-bth-hf-central and four Figure 3 claims. Its smoothing window (12 min for a 2 h recording) reaches across the seizure, so it mixes the periods being compared. Cell 21 says this, but the summary and README do not.'
WR=' The notes, the summary and the README now say that the window of the whole-recording variant reaches across the seizure and mixes the two periods.'
X={
'fig1-htb-lf-widespread':(' (Item 3) Of the summary\'s "Its direction shows in some channels (at most 16 of 29 for a pair) only when 2 s EEG band power is combined with HRV power smoothed over 30 s or less": "only" holds for model A, or for delta, theta and alpha. The README\'s "a few channels" also understates 16 of 29 for alpha.',
  'No change of outcome. The summary and the README now limit the sentence to delta, theta and alpha in 10-min windows, give the 16 of 29 channels, and name the LF to beta channels of the 2025 model.'),
'fig1-htb-lf-beta-regions':(' (Item 3) Cells 23 and 35 show LF to beta higher before seizures at 2 channels in Bi and 6 in Bii, both with default smoothing. In the round-1 record of this claim the specific point (partial at 15 s only) is left out.',
  'No change of outcome. The summary and the README now name these channels, and the round-1 reason has the point.'),
'fig1-bth-hf-central':(WH+' (Item 6) The summary and README list the Figure 3 changes but omit that fig1-bth-hf-central would become reproduced (cell 53). (Item 5) "The effect comes mainly from the heartbeat term of the model, which all channels share, and not from EEG amplitude" is too strong. Cell 27 itself says amplitude "adds to the effect" in delta. "Not from EEG amplitude alone", as in the fig1-bth-hf-central note, is supported.',
  'No change of outcome. The summary and the README now list this claim among those the whole-recording variant changes.'+WR+' The summary now says "not from EEG amplitude alone" and that amplitude adds to the effect in delta, and "mainly" is taken out of cell 27.'),
'fig1-postictal-lower':('','No change of outcome. The conclusion and the note had the same wording as the sentence of the summary the verifier found too strong (item 5, under fig1-bth-hf-central). They now say that the effect does not come from EEG amplitude alone.'),
'fig1-right-lateralization':(' (Item 1) "The two sides are equal (52 and 52), so the margin there comes from EEG amplitude": with the EEG level removed, all 29 channels are significant in all four pairs (cells 23 and 26). Both sides are therefore full (13 × 4 = 52). The equality is a ceiling effect and does not show where the margin comes from. (Item 4) It is reproduced under every model and power variant (cell 71). It rests on the choice of maps.',
  'No change of outcome. The sentence is withdrawn. Cell 71 now also counts the sides at stricter thresholds, where they are not full. With the EEG level removed the right side is still ahead (39 against 28 at p < 0.002, 15 against 10 at p < 0.001), so the margin does not come from the level of the EEG alone. The README and the summary say that the outcome rests on the choice of maps, and a finding asks the authors about it.'),
'figs1-short-windows-weaker':(' One assumption is misplaced. The first listed assumption is "When the readings of the criterion disagree…". Cell 79 prints that the named readings agree. The outcome rests only on the second assumption, running the model anew on each window. (Item 4) It is partial under every model and power variant shown (cell 79). It changes only when parts of the 10-min estimates are used.',
  'No change of outcome. The misplaced assumption is removed, the question for the authors in the note is now about how the short windows were analysed, and the README and the summary say what the outcome rests on.'),
'fig3-theta-hf-time-course':(WH,'No change of outcome.'+WR),
'fig3-lf-delta-time-course':(WH,'No change of outcome.'+WR),
'fig3-hf-theta-near-seizure':(WH,'No change of outcome.'+WR),
'fig3-hf-theta-recovery':(WH+' The Problem 1 text "These negatives should be described as dependent…" is attached to fig3-hf-theta-recovery, which is a reproduced outcome. My specific point there was that it becomes not reproduced or partial at 10 s.','No change of outcome.'+WR+' The round-1 reason is corrected.'),
'figs4b-far-vs-postictal-several':(' (Item 2) "So the outcome holds for the 2019 code only": cell 110 shows Bii reproducing the claim under rule (i) when the far window starts 1 h before onset, with both event counts (3 and 4 pairs). It is true only for the adopted far window. The summary\'s "in most combinations" is correct.',
  'No change of outcome. The conclusion, the note and the round-1 response are corrected, and give what each version of the 2025 code finds with each far window.'),
}
res=[]
for o in d['outcomes']:
    x,r=X.get(o['claim'],('','No change.'))
    res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=AG+(AS if o.get('assumed') else UN)+x,response=r))
assert sum(bool(o.get('assumed')) for o in d['outcomes'])==19 and len(res)==26
d['verifications'].append(dict(date='2026-12-27',kind='agent',by=v['by'],
 reviewed='Round 2. The full executed notebook of the round-1 revision with its conclusion cells and summary, the helper module, the claims file, the attempt record and the README. The verifier read the printed outputs and re-ran nothing. Its report is transcripts/frassineti-2024/verifier-2-report.md. It agreed with all 26 outcomes and found no misreading of the paper in the claims file, so no question was added and no change of outcome is proposed. No finding is rated critical, and it agreed that none should be, so the round has no findings to record. It found "major" right for finding 1 and the "minor" ratings acceptable. '
 'Its points that belong to no single claim were answered as follows. Item 4, the README said that every outcome resting on an assumption changes with the model or the power series, which is false for two of the 19; it now names those two and what they rest on. Item 7, cell 11 gave 45 of 47 seizures for both the EEG surge and the rise in heart rate, where only the EEG was counted; cell 10 now counts both (EEG 45, heart rate 44, both 42, at least one 47). Item 8, three recordings were behind a general statement on the header filters; cell 18 now tests the 50 Hz notch in all 41, and finding 8 and the summary state only that in general. Item 9, "at least" is removed from finding 9, which now gives leads 1 and 2. Its three points on the round-1 record are corrected there. '
 'The model version, the power settings and the 38 seizures stay open, as only the authors can settle them. The cell numbers are the same in the revised notebook.',
 results=res))
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
# README
p='entries/frassineti-2024/README.md'; s=open(p).read()
def rs(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rs('''readings the claims file names. The outcomes marked as resting on an assumption change with the version of the model or
with how the power series are computed. They follow''','''readings the claims file names. Most of the outcomes marked as resting on an assumption change with the version of the
model or with how the power series are computed. Two do not: the one on the right hemisphere rests on which maps the
sentence describes, and the one on windows shorter than 5 min on running the model anew for each window. The outcomes
follow''')
rs('''alpha and beta to HF, on brain to LF and on whether postictal values are lower. Heart-to-brain differences from LF
appear, at a few channels, only with 2 s EEG power and lightly smoothed HRV power. Computing the power on whole
recordings before cutting the windows would reproduce three more of the Figure 3 claims and lose one.''','''alpha and beta to HF, on brain to LF and on whether postictal values are lower. In 10-min windows, heart-to-brain
differences from LF to delta, theta or alpha appear only in the 2019 version with 2 s EEG power and HRV power smoothed
over 30 s or less, at up to 16 of 29 channels (alpha). LF to beta also differs at 2 to 6 channels in the 2025 version.
Computing the power on whole recordings before cutting the windows would reproduce three more of the Figure 3 claims and
the central brain-to-HF claim in full, and lose one Figure 3 claim. Its smoothing window (12 min for a 2 h recording)
reaches across the seizure, so it mixes the two periods being compared.''')
open(p,'w').write(s)
E
cp attempts/frassineti-2024-01.yaml $TMPDIR/rec_orig.yaml; cp entries/frassineti-2024/README.md $TMPDIR/README_orig.md
python3 $TMPDIR/edit_rec.py && git diff --stat; grep -n "—\|–" entries/frassineti-2024/README.md | head; grep -c -w rather attempts/frassineti-2024-01.yaml entries/frassineti-2024/*.md entries/frassineti-2024/*.ipynb entries/frassineti-2024/siena.py; git diff | grep '^+' | grep -n "—" | cut -c1-200
```

```
attempts/frassineti-2024-01.yaml                   | 412 +++++++++++++++++----
 entries/frassineti-2024/README.md                  |  15 +-
 .../reproduce_frassineti_2024.ipynb                |  43 ++-
 3 files changed, 390 insertions(+), 80 deletions(-)
attempts/frassineti-2024-01.yaml:0
entries/frassineti-2024/README.md:0
entries/frassineti-2024/reproduce_frassineti_2024.ipynb:0
entries/frassineti-2024/siena.py:0
```

**Agent**

Outcomes and all earlier numbers are unchanged, and the new lines match the text I wrote. One small README fix, then the checks.

**Agent calls Bash**

```bash
sed -i 's/LF to beta also differs at 2 to 6 channels in the 2025 version\./LF to beta also differs at 2 or 6 channels in the 2025 version./' entries/frassineti-2024/README.md
python3 - <<'E'
import json
nb={c['id']:''.join(c['source']) for c in json.load(open('entries/frassineti-2024/reproduce_frassineti_2024.ipynb'))['cells']}
ex={c['id']:''.join(c['source']) for c in json.load(open('executed/frassineti-2024/reproduce_frassineti_2024.ipynb'))['cells']}
print("same source:",all(ex.get(k)==v for k,v in nb.items()))
print(nb['c107'][nb['c107'].index('**What the data'):])
E
sed -n 38,62p entries/frassineti-2024/README.md
grep -n "def stamp\|def _stamp\|clean-run\|README" tools/entry.py | head -20
python tools/entry.py check entries/frassineti-2024; python tools/entry.py --help | head -20
git status --short
python3 - <<'E'
import yaml,os
a=yaml.safe_load(open(os.environ['TMPDIR']+'/rec_orig.yaml')); b=yaml.safe_load(open('attempts/frassineti-2024-01.yaml'))
print([ (x['claim']) for x,y in zip(a['outcomes'],b['outcomes']) if x['outcome']!=y['outcome'] or x.get('assumed')!=y.get('assumed')], len(b['findings']), [len(v['results']) for v in b['verifications']])
E
```

```
same source: True
**What the data show.** With the 2019 model the interplay from the brain to HRV HF power is lower after seizures for all four EEG bands, at 24 to 29 of 29 channels. Clusters in all four bands are also there at window lengths of 2 to 7 min and against a window 1 h before the seizure. The effect does not come from EEG amplitude alone. It stays when the level of the EEG is removed, and the heartbeat term of the model, which all channels share, is lower after seizures by itself. In delta the rise of EEG amplitude after seizures adds to it. Brain-to-LF shows no difference in 10-min windows. The paper's main result, a wide drop in the heart-to-brain direction from LF power, does not appear under any named reading. In 10-min windows its direction shows for LF to delta, theta or alpha only in the 2019 model with 2 s EEG band power and HRV power smoothed over 30 s or less, at up to 16 of 29 channels (LF to alpha). Shorter smoothing of the HRV power alone gives nothing. LF to beta is higher before seizures at a few channels in the 2025 model too, with the default smoothing (2 in Bi, 6 in Bii). With the 2025 model the picture is different again: brain-to-LF is higher after seizures for theta, alpha and beta.

**What the outcomes depend on.** Four depend on the version of the model, with the 2019 and 2025 code giving opposite answers: fig1-bth-alpha-beta-hf-none, fig1-bth-lf-none, fig1-postictal-lower and, in most combinations, figs4b-far-vs-postictal-several. Those on heart-to-brain interplay depend on how the power series are computed: fig1-htb-lf-widespread, fig1-htb-lf-beta-regions, fig1-htb-hf-less-spread, fig1-htb-hf-theta-right-posterior, fig1-htb-hf-alpha-frontal, fig2-long-windows-comparable and the claims on LF to delta and HF to theta in Figure 3. If the authors computed the power on whole recordings before cutting the windows, which their Methods do not suggest, fig3-theta-hf-time-course, fig3-lf-delta-time-course and fig3-hf-theta-near-seizure wou
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def entry_hash" -A25 tools/entry.py; python tools/entry.py hash entries/frassineti-2024; cat executed/frassineti-2024/.clean-run.json
```

```
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
619-        stamp = json.loads((output_dir / STAMP).read_text())
620-        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/frassineti-2024/reproduce_frassineti_2024.ipynb'))
print("outputs in source:",sum(bool(c.get('outputs')) for c in nb['cells']))
E
git diff attempts | grep '^[-+]' | head -150 | cut -c1-220
```

```
outputs in source: 0
--- a/attempts/frassineti-2024-01.yaml
+++ b/attempts/frassineti-2024-01.yaml
-    against 0.89 for delta, 1.00 against 0.83 for theta), which would meet the criterion in full. The
-    other 17 variants of reading A are partial. With one value per subject (n = 13) delta to HF is significant
-    at 14 channels and theta to HF at 2. The effect does not come from EEG amplitude alone. With the level
-    of the EEG removed both bands are still significant at all 29 channels, and the heartbeat term, which
-    all channels share, is lower after seizures by itself (p = 0.0022). The outcome of the adopted reading
-    has no random draws. The permutation rule gives the same outcome under all five seeds in reading A.
-    Question for the authors, see the first finding about the paper. Which version of the model, which
-    value per window and which cluster rule were used?
+    against 0.89 for delta, 1.00 against 0.83 for theta), which would meet the criterion in full. That
+    variant smooths over a tenth of the recording (12 min for 2 h), which reaches across the seizure and
+    mixes the two periods. The other 17 variants of reading A are partial. With one value per subject
+    (n = 13) delta to HF is significant at 14 channels and theta to HF at 2. The effect does not come
+    from EEG amplitude alone. With the level of the EEG removed both bands are still significant at all
+    29 channels, and the heartbeat term, which all channels share, is lower after seizures by itself (p
+    = 0.0022). The outcome of the adopted reading has no random draws. The permutation rule gives the
+    same outcome under all five seeds in reading A. Question for the authors, see the first finding about
+    the paper. Which version of the model, which value per window and which cluster rule were used?
[... 131 more lines not kept]
```

**Agent**

The README is part of what the run stamp covers, so the executed copy needs one last run on the final files. I'll fix the README line wrap first.

**Agent calls Bash**

```bash
python3 - <<'E'
import textwrap
p='entries/frassineti-2024/README.md'; s=open(p).read()
a=s.index("The paper's code is no longer"); b=s.index("\n\n",a)
s=s[:a]+textwrap.fill(' '.join(s[a:b].split()),118,break_on_hyphens=False,break_long_words=False)+s[b:]
open(p,'w').write(s)
E
(time python tools/entry.py all entries/frassineti-2024) > $TMPDIR/run.txt 2>&1; tail -6 $TMPDIR/run.txt; python tools/entry.py hash entries/frassineti-2024; grep hash executed/frassineti-2024/.clean-run.json; date -u
python3 $TMPDIR/dump.py executed/frassineti-2024/reproduce_frassineti_2024.ipynb > $TMPDIR/new.txt
diff <(grep -v '^$\|^--- out' $TMPDIR/all.txt) <(grep -v '^$\|^--- out' $TMPDIR/new.txt) | grep '^>' | grep -v "Result:\|print(\|^> *f\|band\|\*\*" | cut -c1-220 | head -40
```

```
0 error(s)
pass  reproduce_frassineti_2024.ipynb  (575 s)

real	9m50.025s
user	22m27.526s
sys	1m5.911s
ee8c7850ef23cdba9d0095f663316ba3af1fd5784e6fb04c95ad05c548b33999
 "hash": "ee8c7850ef23cdba9d0095f663316ba3af1fd5784e6fb04c95ad05c548b33999",
Sun Dec 27 23:03:41 UTC 2026
> 43 seizures outside PN12 in 418 s; 20 of them are also run 20 s later than listed (variant)
> within = np.array([[v is not None and v <= 60 for v in r] for r in rise])
>       "; both in", within.all(1).sum(), "; at least one in", within.any(1).sum())
> between -30 and +60 s from the listed onset, of 47 seizures: EEG doubles in 45 ; heart rate rises by 10 bpm in 44 ; both in 42 ; at least one in 47
> Between 30 s before and 60 s after the listed onset the EEG amplitude doubles in 45 of 47 seizures and the heart rate rises by 10 bpm in 44; both do in 42, and at least one in all 47. So the lists and the signals share
> Each cell below needs only the first one, and in places the tables `info` and `ecg` of the data check.
> # The prefilter field of the headers against the stored signals: three recordings in detail, and the 50 Hz notch in all 41
> def notch(p):
>     """EEG power at 49 to 51 Hz over that at 44 to 48 and 52 to 56 Hz: far below 1 where a 50 Hz notch filter was applied."""
>     h = S.edf_header(p)
>     P = np.median(P, 0)
[... 12 more lines not kept]
```

**Agent**

**No outcome changed, and I propose no changes.** The round-2 verifier agreed with all 26: 8 reproduced, 4 partially reproduced and 14 not reproduced. The final re-run passed with 0 errors in about 10 minutes. Earlier numbers came out the same, apart from the sign of one value that rounds to zero.

**Outputs added**
- **Right hemisphere claim (cell 71):** left and right channels are now also counted at stricter thresholds. The verifier was right that the equal 52 and 52 was a ceiling effect. With the EEG level removed, the right side is still ahead (39 against 28 at p < 0.002), so I withdrew the sentence that credited the margin to EEG amplitude.
- **Seizure timing (cell 10):** heart rate is now counted as well as EEG. The EEG doubles near the listed onset in 45 of 47 seizures and heart rate rises in 44. Both happen in 42, and at least one in all 47.
- **Header filters (cell 18):** the 50 Hz notch filter that every header states is now tested in all 41 recordings, and none shows its dip. The general statement now covers only the notch; the other filters were checked in three recordings.

**Text corrected**
- **`figs4b-far-vs-postictal-several`:** it no longer says the result holds "for the 2019 code only". One form of the 2025 model also reproduces it when the far window starts 1 h before onset.
- **Heart-to-brain differences from LF power:** the summary and README now say where these appear and at how many channels.
- **EEG amplitude:** the brain-to-HF effect is now described as "not from EEG amplitude alone".
- **What the assumed outcomes rest on:** the README names the two that do not depend on the model version or power settings.
- **Whole-recording power:** the text now says this variant would also fully reproduce `fig1-bth-hf-central`, and that it mixes the periods before and after the seizure.
- **Attempt record:** I removed a misplaced assumption from `figs1-short-windows-weaker`, reworded finding 9 and fixed the round-1 paraphrases. New finding 16 asks the authors what two ambiguous sentences mean.

Round 2 is recorded under `verifications` for all 26 claims. No finding is rated critical, so that round has no `findings` entry. The verifier found no misreading in the claims file, so I added no reader question.

**Not done**
- **For the authors:** the model version, the power settings and the paper's list of 38 seizures can only come from them.
- **MATLAB:** its exact behaviour is still unconfirmed, because it could not be run here.

Nothing is committed or pushed.

## End of run

36 turns, 26 minutes, $2.57 at API prices, result: success.
