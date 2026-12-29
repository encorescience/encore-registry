# mizuseki-2009 · author-revise-2 · run 52218775100

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/mizuseki-2009/verifier-2-report.md; ls -la entries/mizuseki-2009 entries/mizuseki-2009/* questions/mizuseki* paper transcripts/mizuseki-2009; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Mon Dec 28 04:00:45 UTC 2026
## 1. Outcomes and assumptions

The attempt record covers all 37 claims: 5 reproduced, 5 partially reproduced, 2 not reproduced and 25 blocked. I agree with all 37 outcomes. For two of them (`fig5-rate-phase-shift`, `fig5b-burst-double-peak`) this changes my round-1 view.

| Claim | Record | Agree | Reason |
|---|---|---|---|
| fig3-interneurons-min-ascending | reproduced | yes | The minima are at 335° (pyramidal) and 325° (interneurons), inside both readings, in every rat and variant (cell 21). |
| figs9-phase-method | reproduced | yes | The three methods differ by at most 0.6° (cell 24). |
| figs12b-burst-single-phase | reproduced | yes | 69 of 235 cells pass under (a) and 186 under (b). With one value per theta cycle, 184 pass (cell 36). |
| figs19-fast-firing-minority | reproduced | yes | Low against high rates is 0.549 vs 0.048 under (a) and 0.663 vs 0.337 under (b) (cell 39). |
| figs7-individual-rats | reproduced | yes | The largest differences are 7.3° and 56.6°. The deciding bound is 90°. Interneurons fail the reported 45° reading, and the record says so (cell 42). |
| fig3d-hippocampal-modulation | partial | yes | R is 0.197, inside tolerance. The modulated share is 93.1%, above 92.4%. With a theta ratio above 3, both values pass (cells 17, 18). |
| figs11-phase-time-agreement | partial | yes | Pyramidal–interneuron pairs give r = 0.674 and pass. Pyramidal pairs give 0.107 and fail (cell 48). |
| fig5-rate-phase-shift | partial | yes, changed | The advance is 133.1°, so the criterion for "reproduced" (more than 135°) is not met. The claim also says the shift is progressive, and every step is an advance. The 95% interval (127.8 to 138.2°) includes the bound (cell 27). |
| fig5b-burst-double-peak | partial | yes, changed | The claim has two parts. The double peak holds under both readings and in every rat. The shared phase fails at 162° (cell 30). |
| figs6-identified-cells | partial | yes | Principal cells differ by 3.4°. Intern
[... 108 more lines not kept]
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a9064dea-8b43-4995-b06b-e8cfd2c43ed3/tool-results/bn920xdx6.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-14`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 38
}
```

```
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
[... 592 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/mizuseki-2009/README.md entries/mizuseki-2009/entry.yaml transcripts/mizuseki-2009/author-revise-1-report.md; git ls-files | grep mizuseki; wc $(git ls-files | grep mizuseki | grep yaml); ls data ~/.cache 2>/dev/null | head -30; grep -n "def \|argparse\|add_argument" tools/entry.py
```

```
# Mizuseki, Sirota, Pastalkova & Buzsaki (2009) on CRCNS hc-2

Tests the findings of [Mizuseki et al. (2009)](https://doi.org/10.1016/j.neuron.2009.08.037) that
can be tested on [CRCNS hc-2](https://doi.org/10.6080/K0Z60KZ9), which holds 21 open-field
sessions of CA1 recordings from three rats (ec13, ec14, ec16). The entorhinal, CA3 and dentate
recordings, the other tasks and two of the five rats of the paper are not in it, so the claims
are tested on CA1 alone, with theta referred to the CA1 pyramidal layer in place of EC3.

| Claim | Outcome |
|---|---|
| CA1 pyramidal cells: mean R 0.19, 84% theta modulated (Figure 3D) | Partially reproduced (assumed) |
| CA1 cells least active on the ascending theta phase | Reproduced (assumed) |
| Preferred phases agree across three phase methods | Reproduced (assumed) |
| CA1 pyramidal cells advance with firing rate | Partially reproduced (assumed) |
| Burst spikes share the phase of fast spikes, with a double peak | Partially reproduced (assumed) |
| Interneuron phase changes little with rate (< 30 degrees) | Not reproduced (assumed) |
| Burst and single spikes differ in phase in many CA1 cells | Reproduced (assumed) |
| Most CA1 spikes are at low rates | Reproduced (assumed) |
| Phase preferences consistent across rats | Reproduced (assumed) |
| Pair time offsets agree with phase differences | Partially reproduced (assumed) |
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/mizuseki-2009/hc2.py
```

```
<persisted-output>
Output too large (32.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a9064dea-8b43-4995-b06b-e8cfd2c43ed3/tool-results/bvi8srrgf.txt

Preview (first 2KB):
"""Loading and theta measures for CRCNS hc-2 (Mizuseki, Sirota, Pastalkova & Buzsaki 2009).

The data set hc-2 (doi:10.6080/K0Z60KZ9) holds 21 open-field sessions of three rats (ec13, ec14,
ec16) with a silicon probe in CA1. It is not versioned on CRCNS; the files read are pinned by the
MD5 sums of the data set's ``checksums.md5`` (``session_md5``).

Each session is one ``<session>.tar.gz`` in the public bucket ``crcnsarchive`` (all files but the
wideband ``.dat`` and the video). The tarball is streamed once over HTTP with ``fsspec`` and
``tarfile`` in stream mode, nothing written to disk, and reduced as it is read
(``load_session``): spike times and cluster ids of isolated units (cluster 2 and above, data
descriptor 2b), each unit's mean waveform from the ``.spk`` files, the head position from the
``.whl`` file, and one LFP channel (the CA1 pyramidal layer channel, below).

Where each parameter comes from:

- Theta band 5-11 Hz, maxima method for the phase (peak 0 and 360 degrees, trough 180), Hilbert
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,75p entries/mizuseki-2009/hc2.py; grep -n -A75 "def pick_pyramidal_channel" entries/mizuseki-2009/hc2.py; ls executed executed/mizuseki-2009 2>&1|head; python -c "import nbformat,sys;print(nbformat.__version__)"
```

**Agent calls Bash**

```bash
sed -n 1,330p attempts/mizuseki-2009-01.yaml
```

```
assumptions, varied in the notebook.
- CA1 pyramidal layer channel: the channel with the largest ripple-band (140-230 Hz, SEP ripple
  detection) power, agreeing with its neighbours, among sound channels where the sharp wave is
  not negative (an assumption; the files do not say which channel is in the layer). See
  ``pick_pyramidal_channel``.
- Ripples: SEP, CA1 pyramidal LFP in non-theta periods, 140-230 Hz, RMS in 17 ms windows,
  threshold 7 SD above the mean.
- Cell inclusion for circular statistics: at least 50 spikes and rate > 0.1 Hz in theta epochs,
  Rayleigh test p < 0.01 (SEP). Preferred phase = circular mean, modulation depth = mean
  resultant length.
- Instantaneous rate of a spike: the neuron's spikes in a 250 ms window centred on it,
  categories 1 to >= 10 (4 to >= 40 Hz; SEP and Figure 5 legend). Burst spikes: an ISI before or
  after < 6 ms; single spikes: both > 20 ms (SEP).
- Cell types: the paper separates hippocampal principal cells and interneurons "on the basis of
  their autocorrelograms, waveforms and mean firing rates (Skaggs et al., 1996; Csicsvari et al.,
  1999)" (SEP, Cell Type Classification) without thresholds. ``classify`` uses the
  trough-to-peak latency of the mean filtered waveform and the mean rate together; its thresholds
  are an assumption (see its docstring).
- Monosynaptic pairs (``monosynaptic_pairs``): the jitter test of the SEP, Cell Type
  Classification. Unit-LFP frequency shift (``frequency_shift``): SEP, Phase precession analysis,
[... 114 more lines not kept]
```

```
schema_version: 3
id: mizuseki-2009-01
datasets:
- archive: crcns
  id: hc-2
  version: unversioned
  doi: 10.6080/K0Z60KZ9
  relation: primary
paper: doi:10.1016/j.neuron.2009.08.037
date: '2026-11-09'
entry: mizuseki-2009
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-14
  runner:
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,867p attempts/mizuseki-2009-01.yaml
```

```
<persisted-output>
Output too large (33.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a9064dea-8b43-4995-b06b-e8cfd2c43ed3/tool-results/bxqhe0a2x.txt

Preview (first 2KB):
    that is not negative; hc-2 does not say which channel is in the layer, so this is an assumption. The
    channel of round 1 (largest single-site power) is run as a variant.
  - Theta epochs are windows (2 s, 1 s step) where the ratio of 5-11 Hz power to the 1-4 and 12-14 Hz
    power exceeds 2 and running speed exceeds 3 cm/s. The paper gives the ratio (Supplemental Experimental
    Procedures) but no threshold, adjusts epochs by hand, and says only walking/running; the threshold
    and speed are assumptions, varied (ratio 1.5 or 3, speed 5 cm/s or none).
  - Putative interneurons are units with a trough-to-peak latency below 0.4 ms and a mean rate above 1
    Hz, or a mean rate above 10 Hz. The paper separates hippocampal cells by autocorrelograms, waveforms
    and mean rates (Supplemental Experimental Procedures, Cell Type Classification) without thresholds,
    and hc-2 has no labels; the rule is an assumption that uses waveform and rate together. Three variants
    are shown (narrow or above 10 Hz, the rule of round 1; narrow alone; narrow and above 5 Hz, or above
    10 Hz).
- claim: fig6-hippocampal-precession
  outcome: blocked
  blocked_by: data_missing
  notes: hc-2 holds no linear track sessions.
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb'))
for i,c in enumerate(nb['cells']):
    if i in (0,1,2,3,4,5,6,7,8,9,10,11,12,13): print(f"\n##### {i} {c['cell_type']} {c['id']} {c['metadata']}\n"+''.join(c['source']))
E
```

```
##### 0 markdown 3739da3e {}
# Mizuseki, Sirota, Pastalkova & Buzsaki (2009) on CRCNS hc-2

Tests the claims of Mizuseki K, Sirota A, Pastalkova E, Buzsaki G (2009), "Theta Oscillations
Provide Temporal Windows for Local Circuit Computation in the Entorhinal-Hippocampal Loop",
Neuron 64, 267-280, doi:10.1016/j.neuron.2009.08.037, on the CRCNS data set hc-2
(doi:10.6080/K0Z60KZ9). The claims file `claims/mizuseki-2009.yaml` was written from the version
of record and its Supplemental Data (main text, legends, Supplemental Experimental Procedures,
Table S1).

**Data set and version.** CRCNS data sets are not versioned; hc-2 is recorded as `unversioned`
and the files read are pinned by their MD5 sums from the data set's `checksums.md5`, printed
below. This is the only published form of hc-2 (data descriptor version 1.2, 18 January 2012), so
there is no version to choose; the paper cites none. Each session's `<session>.tar.gz` (spike
times, clusters, waveforms, LFP, positions, .xml) is streamed from the public bucket; the
wideband `.dat` and the video are not read.

**What hc-2 holds.** 21 open-field sessions (180 or 120 cm square platform) of three rats (ec13,
ec14, ec16) with a 4- or 8-shank silicon probe in CA1, the CA1 part of the open-field data of the
paper. It holds no entorhinal, CA3 or dentate recordings, no linear track, T-maze or wheel
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb'))
for i,c in enumerate(nb['cells']):
    if 14<=i<=40 : print(f"\n##### {i} {c['cell_type']} {c['id']} {c['metadata']}\n"+''.join(c['source']))
E
```

```
##### 14 code 4cdbcd48 {'tags': ['claim:tables1-cell-counts']}
U["uid"] = U.rat + "|" + U.day + "|" + U.shank.astype(str) + "|" + U.cluster.astype(str)
def counts(col):
    a = U.groupby(["rat", col]).size().unstack(fill_value=0)
    b = U.drop_duplicates("uid").groupby(["rat", col]).size().unstack(fill_value=0)
    return a, b
a, b = counts("type")
print("session by session (O2 a):"); print(a, "\n total", a.sum().to_dict())
print("\nonce per unit (O2 b):"); print(b, "\n total", b.sum().to_dict())
exp = {("ec13", "pyr"): 940, ("ec13", "int"): 205, ("ec14", "pyr"): 832, ("ec14", "int"): 80,
       ("ec16", "pyr"): 528, ("ec16", "int"): 44}
rows = []
for (rat, ty), v in exp.items():
    rows.append({"count": f"{rat} {ty} (all tasks)", "paper": v, "hc-2 session by session": a.loc[rat, ty],
                 "hc-2 once per unit": b.loc[rat, ty]})
rows.append({"count": "CA1 pyr, open field (paper: rats not stated)", "paper": 1083,
             "hc-2 session by session": a["pyr"].sum(), "hc-2 once per unit": b["pyr"].sum()})
rows.append({"count": "CA1 int, open field (paper: rats not stated)", "paper": 188,
             "hc-2 session by session": a["int"].sum(), "hc-2 once per unit": b["int"].sum()})
CNT = pd.DataFrame(rows)
[... 449 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb'))
for i,c in enumerate(nb['cells']):
    if i>40 : print(f"\n##### {i} {c['cell_type']} {c['id']} {c['metadata']}\n"+''.join(c['source']))
E
```

```
##### 41 markdown be4af11c {}
## figs7-individual-rats

> The theta phase preferences of the neuron groups are consistent across individual rats.

Significantly modulated CA1 pyramidal cells and interneurons per rat; circular mean preferred
phase; reproduced when every pair of rats agrees within 90 degrees (b); 45 degrees (a) reported.
The paper references EC3 theta except in i01; here CA1 pyramidal layer theta in every rat.

##### 42 code 30321f61 {'tags': ['claim:figs7-individual-rats']}
for ty in ["pyr", "int"]:
    gm = {}
    for rat in ["ec13", "ec14", "ec16"]:
        m = U[(U.type == ty) & U.modulated & (U.rat == rat)]
        gm[rat] = hc2.circ_stats(m.phase.values)
        print(f"{ty} {rat}: {len(m)} modulated cells, group mean {gm[rat][0]:.1f} deg, R of preferred phases {gm[rat][1]:.2f}")
    d = {f"{a}-{b}": abs(hc2.circ_diff(gm[a][0], gm[b][0])) for a, b in [("ec13", "ec14"), ("ec13", "ec16"), ("ec14", "ec16")]}
    print(f"  pairwise differences {np.round(list(d.values()), 1).tolist()}; largest {max(d.values()):.1f}; "
          f"within 90: {max(d.values()) < 90}; within 45: {max(d.values()) < 45}")
for k in KT:
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a9064dea-8b43-4995-b06b-e8cfd2c43ed3/tool-results/bxqhe0a2x.txt; grep -n "^- claim\|^[a-z]" $F; sed -n 343,365p attempts/mizuseki-2009-01.yaml; L=$(grep -n '^verifications' attempts/mizuseki-2009-01.yaml|cut -d: -f1); echo $L; sed -n "365,480p" attempts/mizuseki-2009-01.yaml
```

**Agent calls Bash**

```bash
sed -n 480,680p attempts/mizuseki-2009-01.yaml
```

```
Mon Dec 28 04:01:00 UTC 2026
13:- claim: fig6-hippocampal-precession
17:- claim: fig7a-precession-strength
21:- claim: figs15-ec3-no-precession
25:- claim: fig7b-frequency-shift
29:- claim: figs16-open-field-smallest-shift
40:- claim: figs18-spike-phase-spectrum
44:- claim: fig7-ca1-highest-precession
49:- claim: fig8-ec-population-predicts-sinks
55:- claim: figs2-ripple-sequence
92:- claim: figs19-fast-firing-minority
118:- claim: figs6-identified-cells
158:- claim: figs7-individual-rats
187:- claim: figs12b-burst-single-phase
214:- claim: discussion-ec-interneurons-with-ec2
219:findings:
266:verifications:
  outcome: blocked
  blocked_by: data_missing
  notes: hc-2 holds no linear track sessions.
[... 137 more lines not kept]
```

```
- Monosynaptic pairs by the jitter test of the Supplemental Experimental Procedures, Cell Type Classification
    (jitter of [-5, +5] ms, 1000 surrogates, 99% global bands over [-20, +20] ms, a bin outside the band
    at [1, 5] ms, the 0-1 ms bin left out for pairs on one shank). Pairs that 100 surrogates already show
    to be far from significant are not carried to 1000.
  - The paper inspected the significant pairs by eye and removed spurious ones; that cannot be repeated.
  - The paper does not say how a cell with both exciting and inhibiting interactions is counted; such
    cells are left out, with a variant that counts them as inhibiting.
- claim: figs7-individual-rats
  outcome: reproduced
  assumed: true
  notebook: reproduce_mizuseki_2009.ipynb
  output: claim:figs7-individual-rats
  notes: CA1 groups in rats ec13, ec14 and ec16. Pyramidal cells (211, 138, 110 modulated) have group
    mean phases 213.9, 206.6 and 210.5 degrees, at most 7.3 apart, within 45 and 90 degrees; interneurons
    (43, 15, 18) 198.5, 161.3 and 141.9, at most 56.6 apart, within 90 (reading b, which decides) but
    not within 45 (a). Under the rule of round 1 the interneuron means are 194.0, 186.6 and 162.9. One
    CA1 reference in every rat may make rats look more alike than the paper's EC3 reference would. EC
    groups are not in hc-2.
  deviations:
  - Theta phase is referred to the CA1 pyramidal layer LFP, as hc-2 has no EC3 LFP; the paper uses EC3
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 680,870p attempts/mizuseki-2009-01.yaml; cat executed/mizuseki-2009/result.json | head -c 1500
```

```
92.4), so just outside. Two of the four theta-epoch variants fall inside (91.1%, 92.0%). The CA1-vs-CA3/DG
      comparisons cannot be tested.
    response: No change of outcome. With the revised cell-type rule and reference channel the values are
      0.197 and 93.1%, and one of the variants (ratio above 3) puts both in tolerance.
  - claim: figs8-task-invariance
    agrees: true
    outcome: blocked
    reason: Needs several tasks, linear-track sessions, EC groups, or results that depend on those. The
      archive holds only open-field sessions.
    response: No change.
  - claim: figs9-phase-method
    agrees: true
    outcome: reproduced
    reason: Maxima, minima and Hilbert methods differ by at most 0.7 degrees.
    response: No change of outcome. The largest difference is now 0.6 degrees.
  - claim: figs10-ca1-reference
    agrees: true
    outcome: blocked
    reason: Needs EC units or EC LFP, or CA3/DG units. The archive has none, no EC probe and only CA1
      shanks in the shank maps.
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "verification\|proposed\|agrees\|verifier_outcome" tools/entry.py | head -60; cat schemas/attempt.schema.json | python3 -c "
import json,sys;s=json.load(sys.stdin);print(json.dumps(s['properties']['verifications'],indent=1)); print(json.dumps(s.get('\$defs',{}),indent=0)[:6000])"
```

```
416:        # A verification round's review of a finding points at the finding by its number in the record.
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
420:                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
425:        for rnd in (attempt.get("verifications") or [])[1:]:
427:                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/mizuseki-2009/reproduce_mizuseki_2009.ipynb'))
for i in (6,12,18,30,36,39,45,51,57):
    c=nb['cells'][i]
    print('#####',i)
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(''.join(t)[:9000])
E
```

```
##### 6
Sessions, rats and duration (s) from the LFP, the .whl file and the last spike:
      session   rat         day  maze_cm reward  n_channels  shanks    lfp_s    whl_s  last_spike_s  units  units_unsorted_times  noise_spikes  lfp_channel  theta_s  theta_hz  cm_per_px  load_s
0   ec013.527  ec13  2006-02-02      180   food          31       4  1060.10  1060.12       1060.09     37                     0        303962           24   701.73      7.96       1.04   10.87
1   ec013.528  ec13  2006-02-02      180   food          31       4  1604.40  1604.43       1604.40     37                     0        476265           24  1035.75      7.96       1.05   14.53
2   ec013.529  ec13  2006-02-02      180  water          31       4  1849.75  1849.78       1849.75     30                     0        414138           24  1071.57      8.01       1.09   15.40
3   ec013.713  ec13  2006-02-10      180  water          31       4  2270.41  2270.44       2270.36     48                     0        180471           26  1367.23      8.06       1.04   13.00
4   ec013.714  ec13  2006-02-10      180  water          31       4  2278.10  2278.12       2278.07     47                     0        189984           27  1351.47      8.17       1.05   13.78
5   ec013.754  ec13  2006-02-13      180  water          31       4  3234.40  3234.41       3234.35     37                     0        307082           26  2025.62      8.12       1.06   15.41
6   ec013.755  ec13  2006-02-13      180   food          31       4  1968.54  1968.56       1968.53     36                     0        379997           27  1431.20      8.17       1.03   11.73
7   ec013.756  ec13  2006-02-13      180  water          31       4  2423.60  2423.63       2423.59     33                     0        159751           28  1760.81      8.28       1.07   11.33
8   ec013.757  ec13  2006-02-13      180  water          31       4  2418.28  2418.30       2418.18     34                     0        157784           28  1520.57  
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/mizuseki-2009/verifier-1-report.md; grep -n -A75 "def monosynaptic_pairs" entries/mizuseki-2009/hc2.py; sed -n 150,206p entries/mizuseki-2009/hc2.py; grep -n -A25 "def detect_ripples\|def classify\|^THETA_RATIO\|^CLASS_VAR" entries/mizuseki-2009/hc2.py
```

```
I checked all 37 claims in the claims file. The notebook tests 11 of them on CA1 alone. It treats `tables1-cell-counts` and the other 25 claims as blocked. The archive's own file list (`checksums.md5`, `filelist.txt`, shank maps) confirms that hc-2 holds only 21 open-field sessions with CA1 probes, from rats ec13, ec14 and ec16.

My outcomes: 5 reproduced, 2 partially reproduced, 4 not reproduced and 26 blocked. One of the blocked claims, `figs6-identified-cells`, could be partly tested on CA1 but was not attempted.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| tables1-cell-counts | blocked (metadata_insufficient) | The per-rat counts cover all tasks, and hc-2 holds only the open field. For the open-field totals (paper 1083 principal cells / 188 interneurons; hc-2 739 / 181 counted session by session, cell 14), the notebook asserts the paper's figure "includes i01" but shows nothing to support it. Whether hc-2 holds all of the paper's open-field sessions is also unknown. |
| fig3d-hippocampal-modulation | partially_reproduced | Mean R 0.193 is inside 0.19±0.019. Percent modulated is 93.0% against 84±8.4 (limit 92.4), so just outside (cell 16). Two of the four theta-epoch variants fall inside (91.1%, 92.0%; cell 17). The CA1-vs-CA3/DG comparisons cannot be tested. |
| fig3-interneurons-min-ascending | reproduced (CA1 only) | Minimum bin is 335° for principal cells and 315° for interneurons. Both stay inside reading (a), 180–360°, after converting to EC3 phase with the 0–80° shift (255–335° and 235–315°). The result is stable across rats, cell-type rules and epoch variants (cell 19). |
| figs9-phase-method | reproduced | Maxima, minima and Hilbert methods differ by at most 0.7° (cell 21). |
| fig5-rate-phase-shift | not_reproduced | CA1 principal cells advance by 130.2° from 4 Hz to ≥40 Hz; the criterion needs more than 135° (cell 23). Every variant gives 129–131°. Only the single-cell variant (−137°, which the criterion reports but does not judge o
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "monosynap\|jitter\|spurious\|visual inspection\|inspected" paper/10.1016-j.neuron.2009.08.037.txt | cut -c1-700; grep -n -A45 "id: figs6-identified" claims/mizuseki-2009.yaml; sed -n 400,460p tools/entry.py; which uv; nproc; free -g | head -2; which pdftoppm; python -c "import fitz" 2>&1
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 633,690p tools/entry.py; sed -n 1240,1285p paper/10.1016-j.neuron.2009.08.037.txt; sed -n 1590,1612p paper/10.1016-j.neuron.2009.08.037.txt; git status --short | grep -v tools | head; python3 - <<'E'
import json
nb=json.load(open('executed/mizuseki-2009/reproduce_mizuseki_2009.ipynb'))
c=nb['cells'][6]; print(''.join(''.join(o.get('text','')) for o in c['outputs'])[-5200:])
for i in (21,24,42,48,54):
    print('##',i,nb['cells'][i]['metadata'].get('execution')); 
    for o in nb['cells'][i]['outputs']: print(''.join(o.get('text',''))[:3500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import json
p='entries/mizuseki-2009/hc2.py'; s=open(p).read()
def R(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:80]); return s.replace(a,b)
s=R(s,"""among sound channels where the sharp wave is
  not negative (an assumption; the files do not say which channel is in the layer). See
  ``pick_pyramidal_channel``.""","""among sound channels where the sharp wave is
  not negative, or among all sound channels in a session where it is negative on every one (an
  assumption; the files do not say which channel is in the layer). See
  ``pick_pyramidal_channel``.""")
s=R(s,"""    probability below 1e-6. Returns one dict per significant direction: presynaptic and postsynaptic
    unit index, ``kind`` ("exc" or "inh") and ``same_shank``; and the number of pairs with events.
    \"\"\"""","""    probability below 1e-6. Returns one dict per significant direction: presynaptic and postsynaptic
    unit index, ``kind`` ("exc" or "inh") and ``same_shank``; the number of pairs with events; and
    what the test can show, from the first 100 surrogates of every pair: ``chance_exc`` and
    ``chance_inh``, the number of directions expected to pass by chance (the share of a pair's
    surrogates that leave its own bands at [1, 5] ms, summed over pairs and directions), and
    ``inh_possible``, the number of pairs whose lower band is above zero counts, without which no
    trough can be significant.
    \"\"\"""")
s=R(s,"""    live, out, n_pairs = [], [], 0
""","""    live, out, n_pairs = [], [], 0
    power = {"chance_exc": 0.0, "chance_inh": 0.0, "inh_possible": 0}
""")
s=R(s,""""trough": trough, "mx": [], "mn": []})""",""""trough": trough, "mx": [], "mn": [], "short": []})""")
s=R(s,"""            q["mn"].append(H[:, q["use"]].min(1))
        done += batch
        if done == 100:
""","""            q["mn"].append(H[:, q["use"]].min(1))
            if done < 100:
                q["short"].append(np.c_[H[:, fwd].max(1), H[:, bwd].max(1), H[:, fwd].min(1), H[:, bwd].min(1)])
        done += batch
        if done == 100:
            for q in live:
                up, dn = np.quantile(np.concatenate(q["mx"]), 0.99), np.quantile(np.concatenate(q["mn"]), 0.01)
                sh = np.concatenate(q.pop("short"))
                power["chance_exc"] += float((sh[:, :2] > up).mean(0).sum())
                power["chance_inh"] += float((sh[:, 2:] < dn).mean(0).sum())
                power["inh_possible"] += int(dn > 0)
""")
s=R(s,"                q[\"short\"].append(np.c_","                q[\"short\"].append(np.c_")
s=R(s,"    return out, n_pairs\n","    return out, n_pairs, power\n")
open(p,'w').write(s)

p='entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb'; nb=json.load(open(p)); C=nb['cells']
def E(i,a,b):
    t=''.join(C[i]['source']); t=R(t,a,b); C[i]['source']=t.splitlines(True)
E(6,"""print("ripple-band RMS by site along each shank, sessions""","""neg = [s for s, d in RAW.items() if max(v["sharp_wave"] for v in d["channel_check"].values() if v["ok"]) < 0]
print("sessions where the sharp wave is negative on every sound channel, so that the choice is made among all sound channels:", neg)
print("unsound channels, their correlation with their shank and relative ripple-band RMS; (*) the largest RMS of the session:")
for s, d in RAW.items():
    cc = d["channel_check"]; top = max(cc, key=lambda c: cc[c]["rel_rms"])
    bad = [f"{c}{'*' if c == top else ''} r {v['r_shank']:.2f} rms {v['rel_rms']:.2f}" for c, v in cc.items() if not v["ok"]]
    if bad:
        print(f"  {s}: " + "; ".join(bad))
print("ripple-band RMS by site along each shank, sessions""")
E(12,"sum(n for _, n in MONO.values())","sum(m[1] for m in MONO.values())")
E(12,"sum(len(x) for x, _ in MONO.values())","sum(len(m[0]) for m in MONO.values())")
E(12,"""print(f"time {time.time() - T0:.0f} s")""","""# What the test can show: chance passes, and the pairs in which a trough could be significant at all.
PW = pd.DataFrame([m[2] for m in MONO.values()]).sum()
D = pd.DataFrame([{"session": s, **x} for s, m in MONO.items() for x in m[0]])
print("significant directions by kind and same shank:", D.groupby(["kind", "same_shank"]).size().to_dict())
print(f"directions expected to pass by chance (surrogates against their own bands): exciting {PW.chance_exc:.0f}, inhibiting {PW.chance_inh:.0f}; "
      f"pairs whose lower band is above zero, so that a trough can be significant: {PW.inh_possible:.0f}")
print("ratio of exciting to inhibiting cells here", round((U.ident == "exc").sum() / max((U.ident == "inh").sum(), 1), 1), ", in the paper's Table S1", round(1001 / 220, 1))
print("exciting cells by assigned type, median rate (Hz) and trough-to-peak (ms):",
      {t: (len(g), round(float(g.rate.median()), 2), round(float(g.t2p.median()), 2)) for t, g in U[U.ident == "exc"].groupby("type")})
print("share of exciting cells with an exciting pair on another shank, by assigned type:",
      {t: round(float((g.ident_other == "exc").mean()), 2) for t, g in U[U.ident == "exc"].groupby("type")})
print(f"time {time.time() - T0:.0f} s")""")
# figs9
C[24]['source']='''def method_phases(df, th=TH):
    """Group mean preferred phase by each phase method: (phase, R of the preferred phases, cells)."""
    out = {}
    for key, name in [("ph", "maxima"), ("ph_min", "minima"), ("ph_hil", "Hilbert")]:
        prefs = []
        for _, r in df[df.included].iterrows():
            mu, R, p = hc2.circ_stats(th[r.session]["units"][r.i][key])
            if p < 0.01:
                prefs.append(mu)
        out[name] = (*hc2.circ_stats(np.array(prefs))[:2], len(prefs))
    return out

def largest_diff(m):
    v = [x[0] for x in m.values()]
    return max(abs(hc2.circ_diff(v[a], v[b])) for a, b in [(0, 1), (0, 2), (1, 2)])

rows = []
for ty in ["pyr", "int"]:
    m = method_phases(U[U.type == ty])
    rows += [{"group": ty, "method": n, "modulated": v[2], "group_mean_phase": v[0], "R_of_prefs": v[1]} for n, v in m.items()]
    d = largest_diff(m)
    print(f"{ty}: largest difference between methods {d:.1f} deg; within 90: {d < 90}; within 45: {d < 45}")
print(pd.DataFrame(rows).round(2).to_string())
print("largest difference between methods (deg), pyramidal cells and interneurons:")
for k in KT:
    print(f"  classification {k}:", [round(float(largest_diff(method_phases(U[U[k] == ty]))), 1) for ty in ["pyr", "int"]])
for n, (th, uu) in VAR.items():
    print(f"  theta epochs {n}:", [round(float(largest_diff(method_phases(uu[uu.type == ty], th))), 1) for ty in ["pyr", "int"]])
for rat in ["ec13", "ec14", "ec16"]:
    print(f"  {rat}:", [round(float(largest_diff(method_phases(U[(U.type == ty) & (U.rat == rat)]))), 1) for ty in ["pyr", "int"]])'''.splitlines(True)
# figs12b
E(36,"""rows = []
for _, r in U[U.type == "pyr"].iterrows():
    u = TH[r.session]["units"][r.i]
    a, b = u["ph"][u["burst"]], u["ph"][u["single"]]
    if len(a) < 50 or len(b) < 50:
        continue
    ma, Ra, pa = hc2.circ_stats(a); mb, Rb, pb = hc2.circ_stats(b)
    if pa < 0.01 and pb < 0.01:
        # one value per theta cycle: spikes of one cycle are not independent
        ca, cb = cycle_means(a, u["cycle"][u["burst"]]), cycle_means(b, u["cycle"][u["single"]])
        rows.append({"rat": r.rat, "diff": hc2.circ_diff(ma, mb), "ww_p": watson_williams(a, b)[1],
                     "ww_cycle_p": watson_williams(ca, cb)[1]})
B = pd.DataFrame(rows)
""","""def burst_single(df, th=TH):
    rows = []
    for _, r in df.iterrows():
        u = th[r.session]["units"][r.i]
        a, b = u["ph"][u["burst"]], u["ph"][u["single"]]
        if len(a) < 50 or len(b) < 50:
            continue
        ma, Ra, pa = hc2.circ_stats(a); mb, Rb, pb = hc2.circ_stats(b)
        if pa < 0.01 and pb < 0.01:
            # one value per theta cycle: spikes of one cycle are not independent
            ca, cb = cycle_means(a, u["cycle"][u["burst"]]), cycle_means(b, u["cycle"][u["single"]])
            rows.append({"rat": r.rat, "diff": hc2.circ_diff(ma, mb), "ww_p": watson_williams(a, b)[1],
                         "ww_cycle_p": watson_williams(ca, cb)[1]})
    return pd.DataFrame(rows)
B = burst_single(U[U.type == "pyr"])
""")
C[36]['source'][-1]+="\n"
C[36]['source']+='''def bs_line(b):
    k = [int((b["diff"].abs() > 90).sum()), int((b.ww_p < 0.05).sum()), int((b.ww_cycle_p < 0.05).sum())]
    return (f"{len(b)} cells, (a) {k[0]} ({100 * k[0] / len(b):.1f}%), (b) {k[1]} ({100 * k[1] / len(b):.1f}%), per cycle {k[2]} ({100 * k[2] / len(b):.1f}%); "
            f"largest binomial p {max(stats.binomtest(x, len(b), 0.05, alternative='greater').pvalue for x in k):.2g}")
for k in KT:
    print(f"classification {k}: {bs_line(burst_single(U[U[k] == 'pyr']))}")
for n_, (th, uu) in VAR.items():
    print(f"theta epochs {n_}: {bs_line(burst_single(uu[uu.type == 'pyr'], th))}")'''.splitlines(True)
# figs19
E(39,"inc = U[(U.type","""def low_high(df, th=TH):
    c = pooled(df, key="count", th=th)
    return f"(a) low {(c <= 3).mean():.3f} high {(c == 10).mean():.3f}; (b) low {(c <= 4).mean():.3f} high {(c >= 5).mean():.3f}"
for k in KT:
    print(f"classification {k}: {low_high(U[U[k] == 'pyr'])}")
for n_, (th, uu) in VAR.items():
    print(f"theta epochs {n_}: {low_high(uu[uu.type == 'pyr'], th)}")
inc = U[(U.type""")
# figs7
E(42,"""print("\\nper session, pyramidal cells:")""","""for n_, (th, uu) in VAR.items():
    for ty in ["pyr", "int"]:
        gm = [hc2.circ_stats(uu[(uu.type == ty) & uu.modulated & (uu.rat == rat)].phase.values)[0] for rat in ["ec13", "ec14", "ec16"]]
        d = max(abs(hc2.circ_diff(gm[a], gm[b])) for a, b in [(0, 1), (0, 2), (1, 2)])
        print(f"theta epochs {n_} {ty}: group means {np.round(gm, 1).tolist()}, largest difference {d:.1f}")
print("\\nper session, pyramidal cells:")""")
E(42,"""        print(f"classification {k} {ty}: group means {np.round(gm, 1).tolist()}")""","""        d = max(abs(hc2.circ_diff(gm[a], gm[b])) for a, b in [(0, 1), (0, 2), (1, 2)])
        print(f"classification {k} {ty}: group means {np.round(gm, 1).tolist()}, largest difference {d:.1f}")""")
# figs11
t=''.join(C[48]['source'])
a=t.index("rows = []\nwin ="); b=t.index("# Figure S11 shows principal pairs")
new='''win = np.abs(LAGS) <= 150
def pair_table(U, TH):
    rows = []
    for s in TH:
        m = U[(U.session == s) & U.modulated]
        T = TH[s]["theta_s"]
        recs = list(m.itertuples())
        for x in range(len(recs)):
            for y in range(x + 1, len(recs)):
                ra, rb = recs[x], recs[y]
                a, b = TH[s]["units"][ra.i]["t"], TH[s]["units"][rb.i]["t"]
                h = ccg(a, b, T)
                if h[win].sum() <= 100:
                    continue
                hs = gaussian_filter1d(h, 10, mode="nearest")
                lag = LAGS[win][np.argmax(hs[win])]
                pred = hc2.circ_diff(rb.phase, ra.phase) / 360 * 125
                rows.append({"session": s, "rat": ra.rat, "pair": f"{ra.type}-{rb.type}",
                             **{k: f"{getattr(ra, k)}-{getattr(rb, k)}" for k in KT}, "lag_ms": lag, "phase_ms": pred,
                             "events": h[win].sum()})
    P = pd.DataFrame(rows)
    for k in ["pair"] + KT:
        P[k] = P[k].replace({"int-pyr": "pyr-int"})
    P["lag_wrapped"] = (P.lag_ms + 62.5) % 125 - 62.5  # the lag unwrapped to one theta cycle, used below
    return P
P = pair_table(U, TH)
'''
t=t[:a]+new+t[b:]
t=R(t,"for pr, g in P[P.lag_ms.abs() <= 62.5]","""for n_, (th, uu) in VAR.items():
    q = pair_table(uu, th)
    r_ = lambda g: (len(g), round(float(stats.pearsonr(g.phase_ms, g.lag_wrapped)[0]), 3))
    print(f"theta epochs {n_}, Pearson r (unwrapped lag):", {"S11 A+B": r_(q[q.pair != "int-int"]), **{pr: r_(g) for pr, g in q.groupby("pair")}})
for pr, g in P[P.lag_ms.abs() <= 62.5]""")
C[48]['source']=t.splitlines(True)
# figs6: nothing. figs2
E(51,'def ripple_rates(ref="lfp"):','def ripple_rates(ref="lfp", thr=hc2.THETA_RATIO):')
E(51,"t_, ratio) <= hc2.THETA_RATIO","t_, ratio) <= thr")
E(51,"""for rat in ["ec13", "ec14", "ec16"]:
    line(""","""for thr in [1.5, 3.0]:  # non-theta periods: theta ratio at or below the threshold
    P2, B2, _, N2 = ripple_rates(thr=thr)
    line(f"theta ratio <= {thr:g}, {sum(n for n, _ in N2.values())} ripples", *isp("type"), PR=P2, BASE=B2)
for rat in ["ec13", "ec14", "ec16"]:
    line(""")
E(51,"""    return {"peak (20 ms bins) / (a)\"""","""    zero = pre <= 0
    with np.errstate(divide="ignore", invalid="ignore"):  # a cell with spikes near ripples and none before counts as infinite
        al = {m: x / pre for m, x in [("peak", pk.max(1)), ("mean", pk.mean(1))]}
    PER.append({"zero baseline (a)": int(zero.sum()), "of them silent within 50 ms too": int((zero & (pk.max(1) == 0)).sum()),
                **{f"median {m} / (a), zero baselines as infinite": round(float(np.median(x[~np.isnan(x)])), 2) for m, x in al.items()}})
    return {"peak (20 ms bins) / (a)\"""")
E(51,"def per_cell(M, k):","PER = []\ndef per_cell(M, k):")
E(51,"""        print(f"     {m:26s} ripples {q[m]}   random non-theta times {q0[m]}")""","""        print(f"     {m:26s} ripples {q[m]}   random non-theta times {q0[m]}")
    print("     all cells, ripples:", PER[-2])""")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git show HEAD:entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb | python3 -c "
import json,sys;t=sys.stdin.read();n=json.loads(t);print(json.dumps(n,indent=1,ensure_ascii=False)+'\n'==t, json.dumps(n,indent=1)+'\n'==t)"
python3 $TMPDIR/edit1.py && git diff --stat -- entries
ls -a executed/mizuseki-2009
```

```
True True
 entries/mizuseki-2009/hc2.py                       |  23 ++-
 .../mizuseki-2009/reproduce_mizuseki_2009.ipynb    | 178 +++++++++++++++------
 2 files changed, 145 insertions(+), 56 deletions(-)
.
..
.clean-run.json
.venv
reproduce_mizuseki_2009.ipynb
result.json
```

**Agent calls Bash**

```bash
D=$TMPDIR/sub; rm -rf $D; mkdir -p $D; cp entries/mizuseki-2009/{hc2.py,reproduce_mizuseki_2009.ipynb} $D/
python3 - <<E
import re
p='$D/hc2.py'; s=open(p).read()
s=s.replace('BUCKET = "https','_KEEP = {"ec013.755", "ec013.529", "ec014.800", "ec016.582"}\nBUCKET = "https',1)
i=s.index('def checksums'); s=s[:i]+'SESSIONS = [x for x in SESSIONS if x[0] in _KEEP]\n\n\n'+s[i:]
open(p,'w').write(s)
E
V=$PWD/executed/mizuseki-2009/.venv; ls $V/bin | grep -c .; cd $D && time JUPYTER_PATH=$V/share/jupyter $V/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=registry-mizuseki-2009 --allow-errors --output out.ipynb reproduce_mizuseki_2009.ipynb 2>&1 | tail -5
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i in map(int,sys.argv[2].split(',')):
    print('#####',i)
    for o in nb['cells'][i].get('outputs',[]):
        print(''.join(o.get('text',''))+(('ERR '+'\n'.join(o['traceback'][-3:])) if o['output_type']=='error' else ''))
for i,c in enumerate(nb['cells']):
    if any(o['output_type']=='error' for o in c.get('outputs',[])): print('ERROR in',i)
E
python3 $TMPDIR/show.py out.ipynb 12,24,36,39,42,48,51,57; python3 $TMPDIR/show.py out.ipynb 6 | sed -n '/negative on every/,/by site/p'
```

```
39
[NbConvertApp] Converting notebook reproduce_mizuseki_2009.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 257067 bytes to out.ipynb

real	2m41.313s
user	2m55.463s
sys	0m32.692s
##### 12
trough-to-peak latency (ms) of all units: [0.2  0.25 0.3  0.35 0.4  0.45 0.5  0.55 0.6  0.65 0.7  0.75]
rate            (0.0, 0.1]  (0.1, 0.5]  (0.5, 1.0]  (1.0, 2.0]  (2.0, 5.0]  (5.0, 10.0]  (10.0, 1000.0]  All
t2p                                                                                                         
(0.0, 0.29]              2           0           0           0           0            0               3    5
(0.29, 0.34]             5           0           0           1           1            0               3   10
(0.34, 0.375]           10           2           2           0           2            0               3   19
(0.375, 0.425]          10           9           0           3           1            0               1   24
(0.425, 0.6]            43          31          13          14           6            1               0  108
(0.6, 2.0]              15          10           3           0           0            0               0   28
All                     85          52          18          18          10            1              10  194

[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 $TMPDIR/show.py $TMPDIR/sub/out.ipynb 6 | grep -A3 ERR | tail -5
F=$TMPDIR/full; mkdir -p $F; cp entries/mizuseki-2009/{hc2.py,reproduce_mizuseki_2009.ipynb} $F/; V=$PWD/executed/mizuseki-2009/.venv
(cd $F && JUPYTER_PATH=$V/share/jupyter $V/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=registry-mizuseki-2009 --output out.ipynb reproduce_mizuseki_2009.ipynb 2>&1 | tail -3)
S=$TMPDIR/show.py; python3 $S $F/out.ipynb 24,36,39,42,57; python3 $S $F/out.ipynb 6 | sed -n '/negative on every/,/by site/p'; python3 $S $F/out.ipynb 12 | tail -14; python3 $S $F/out.ipynb 48 | grep -v variant; python3 $S $F/out.ipynb 51 | tail -36; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
t=open('attempts/mizuseki-2009-01.yaml').read(); d=yaml.safe_load(t)
for w in range(96,112):
    o=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)
    if o==t: print('roundtrip width',w)
import difflib
o=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True)
print(sum(1 for l in difflib.ndiff(t.splitlines(),o.splitlines()) if l[0] in '+-'))
E
grep -n "reviewed\|round 2\|date:" attempts/mizuseki-2009-01.yaml; ls attempts | head -5; grep -ln "Round 2\|second round" attempts/*.yaml | head -3
```

```
Mon Dec 28 04:05:31 UTC 2026
[36mCell[39m[36m [39m[32mIn[4][39m[32m, line 55[39m
[32m     51[39m print([33m"ripple-band RMS by site along each shank, sessions whose round 1 channel moved theta by more than 20 degrees:"[39m)
[32m     52[39m [38;5;28;01mfor[39;00m s [38;5;28;01min[39;00m CH[CH.round1_theta_offset.abs() > [32m20[39m].session:
--
ERROR in 6
[NbConvertApp] Converting notebook reproduce_mizuseki_2009.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 285156 bytes to out.ipynb
##### 24
pyr: largest difference between methods 0.6 deg; within 90: True; within 45: True

int: largest difference between methods 0.4 deg; within 90: True; within 45: True
  group   method  modulated  group_mean_phase  R_of_prefs
0   pyr   maxima        459            211.06        0.77
1   pyr   minima        459            210.59        0.77
2   pyr  Hilbert        460            211.17        0.76
3   int   maxima         76            169.44        0.45
4   int   minima         76            169.09        0.45
5   int  Hilbert         76            169.08        0.45
[... 228 more lines not kept]
```

```
roundtrip width 100
0
10:date: '2026-11-09'
596:- date: '2026-11-09'
599:  reviewed: The handover of the first run, the executed notebook with the conclusions and summary removed,
amjad-2025-01.yaml
armstrong-2026-01.yaml
ashworth-2025-01.yaml
athalye-2023-01.yaml
azcorra-2023-01.yaml
attempts/armstrong-2026-01.yaml
attempts/ashworth-2025-01.yaml
attempts/azcorra-2023-01.yaml
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['provenance'],indent=0)[:2500])
E
python3 - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml')):
    d=yaml.safe_load(open(f)); v=d.get('verifications') or []
    if len(v)>1 and n<3:
        n+=1; print(f,{k:x for k,x in v[1].items() if k!='results'}, v[1]['results'][:2])
E
python3 $TMPDIR/show.py $TMPDIR/full/out.ipynb 3 | tail -3
python3 $TMPDIR/show.py $TMPDIR/full/out.ipynb 4,45 | grep -n "done\|different shanks" 
cat docs/agents/author-revise-2.md 2>/dev/null | head -40
```

```
{
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"accountable"
],
"properties": {
"kind": {
"enum": [
"agent",
"person"
]
},
"accountable": {
"description": "The person or organisation responsible for this attempt.",
"type": "object",
"additionalProperties": false,
"required": [
"name"
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,yaml,re
def R(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,b)
# ---- notebook text
p='entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb'; nb=json.load(open(p)); C=nb['cells']
def E(i,a,b):
    C[i]['source']=R(''.join(C[i]['source']),a,b).splitlines(True)
E(0,"""neighbouring sites, where the sharp wave is not negative). Details""","""neighbouring sites, among sound channels where the sharp wave is not negative; in ec013.755 it is
negative on every sound channel, and the choice is made among all of them). Details""")
E(0,"""layer channel (the first version took isolated""","""layer channel (the first version took isolated""")
C[0]['source'][-1]+="\n"
C[0]['source']+="""
**Changed after the second round.** No outcome changed. The variants of the theta epochs, reference
channel and cell-type rule are now run for every tested claim, the data check names the session in
which the channel choice falls back, the section on cell types shows what the jitter test can detect,
and several sentences were corrected.""".splitlines(True)
E(11,"Three other rules are run throughout: narrow or","Three other rules are run for every tested claim: narrow or")
E(19,"only a theta ratio above 3 puts both values in tolerance.","only a theta ratio above 3 puts both values in tolerance, so the outcome depends on a threshold the paper does not give.")
E(25,"within both 45 and 90 degrees.","within both 45 and 90 degrees. Under every classification, theta-epoch and reference variant and in each rat the largest difference is 0.9 degrees.")
E(37,"EC2 is not in hc-2.","Under the classification, theta-epoch and reference variants 24.3 to 32.0% pass (a) and 74.3 to 82.3% pass (b), all above 5%. EC2 is not in hc-2.")
E(40,"the same holds in each rat.","the same holds in each rat and under every classification, theta-epoch and reference variant.")
E(43,"the interneurons are not within 45 (a).","the interneurons are not within 45 (a). Under the classification, theta-epoch and reference variants the largest differences are 6.9 to 10.7 degrees for pyramidal cells and 26.1 to 58.3 for interneurons, so reading (b) always holds.")
E(46,"""3.4 apart (30 by the histogram peak), within both 45 and 90 degrees and under every variant (1.8 to 12.9).""","""3.4 apart, and 1.8 to 12.9 apart under the variants, within both 45 and 90 degrees. By the histogram peak they are 30 degrees apart, and 0 to 80 under the variants: within 90 always, but not within 45 when only pairs on different shanks are used (80).""")
E(46,"Inspecting the pairs by eye,","""The identification itself needs caution. The test finds 210 exciting and 7 inhibiting cells, 30 to 1, against 1001 and 220 (4.5 to 1) in the paper's Table S1; 40 of the 210 exciting cells are classed as interneurons and 2 of the 7 inhibiting cells as pyramidal. This can mean missed inhibition (a trough can be significant in only 2682 of the 8955 pairs), spurious pairs the paper would have removed by eye (234 of the 310 exciting directions are between units of one shank, where spikes can be shared; chance alone would give about 13), or errors of the cell-type rule. The principal-cell result holds when identification and rule must agree (1.8 degrees apart). Inspecting the pairs by eye,""")
E(49,"under every classification rule (0.593 to 0.732 against 0.105 to 0.135)","under every classification rule (0.593 to 0.732 against 0.105 to 0.135) and theta-epoch and reference variant (0.662 to 0.699 against 0.110 to 0.144)")
E(50,"The\nratio taken cell by cell is shown as a variant, with","The\nratio taken cell by cell is shown as a variant (for cells with a nonzero baseline, and for all cells\nwith a zero baseline counted as an infinite ratio), with") if "The\nratio taken" in ''.join(C[50]['source']) else E(50,"ratio taken cell by cell is shown as a variant, with","ratio taken cell by cell is shown as a variant (over cells with a nonzero baseline, and over all cells\nwith a zero baseline counted as an infinite ratio), with")
E(52,"No baseline reading, bin width, classification rule, reference channel or single rat","No baseline reading, bin width, classification rule, theta threshold for the non-theta periods, reference channel or single rat")
E(52,"""Cell by cell, the median peak ratios are 12.0 and 9.95 for pyramidal cells and 4.0 and 1.85 for interneurons, also outside,""","""Cell by cell, the median peak ratios are 12.0 and 9.95 for pyramidal cells and 4.0 and 1.85 for interneurons, also outside (the ratios to the pre-ripple rate use only the 535 of 843 pyramidal cells and 75 of 77 interneurons that fire in that window),""")
E(52,"""the median ratio of the mean rate within 50 ms of the ripple to the pre-ripple rate (6.0 and 2.81); it is not""","""the median ratio of the mean rate within 50 ms of the ripple to the pre-ripple rate (6.0 and 2.81). It leaves out the 308 pyramidal cells without a spike in the pre-ripple window; with those that fire near ripples counted as infinite ratios (138 of the 308 do not fire within 50 ms either and have no ratio), the median is 8.5 for pyramidal cells, outside tolerance, and 2.82 for interneurons. It is also not""")
E(56,"| fig3d-hippocampal-modulation | partially reproduced (assumed) |","| fig3d-hippocampal-modulation | partially reproduced (assumed; depends on the theta threshold) |")
E(56,"principal cells confirm, 7 inhibiting cells are too few)","principal cells confirm, 7 inhibiting cells are too few, against 210 exciting)")
E(56,"given and are varied, and ripples come from the pauses of open-field sessions, while the paper","given and are varied, and ripples come from the periods of open-field sessions with a low theta\nratio, at any speed, while the paper")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

# ---- README, entry.yaml
p='entries/mizuseki-2009/README.md'; s=open(p).read()
s=R(s,"""of the pyramidal layer channel. The notebook shows the results under variants of each; the result
for interneuron phase and firing rate changes with the cell-type rule. The attempt record, with
the reasons and the differences from the paper's method, is
""","""of the pyramidal layer channel. The notebook shows every tested claim under variants of each. Two
results change with them: interneuron phase and firing rate comes inside the bound under the
strictest cell-type rule, and both CA1 modulation values come inside tolerance with a theta ratio
above 3. The attempt record, with the reasons and the differences from the paper's method, is
""")
s=R(s,"It takes about eleven minutes, half of it streaming\n  the","It takes about nine minutes, nearly half of it\n  streaming the")
open(p,'w').write(s)
p='entries/mizuseki-2009/entry.yaml'; s=open(p).read(); open(p,'w').write(R(s,"runtime_minutes: 11","runtime_minutes: 9"))

# ---- record
p='attempts/mizuseki-2009-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
old="among channels that correlate with their shank, are not outliers and have a sharp wave that is not negative; hc-2 does not say"
new=("among sound channels (they correlate with their shank and are not outliers) whose sharp wave is not negative. In ec013.755 "
 "it is negative on every sound channel, and the choice is made among all of them (channel 27, sharp wave -118 A/D units). hc-2 does not say")
k=0
for o in d['outcomes']:
    for i,x in enumerate(o.get('deviations',[])):
        if old in x: o['deviations'][i]=R(x,old,new); k+=1
print('channel deviations',k)
def N(c,a,b): O[c]['notes']=R(O[c]['notes'],a,b)
N('fig3d-hippocampal-modulation',"puts both values in tolerance.","puts both values in tolerance, so the outcome depends on a threshold the paper does not give.")
N('figs9-phase-method',"within both 45 and 90 degrees.","within both 45 and 90 degrees. Under every classification, theta-epoch and reference variant and in each rat the largest difference is 0.9 degrees.")
N('figs12b-burst-single-phase',"It holds in each rat.","It holds in each rat, and under the classification, theta-epoch and reference variants 24.3 to 32.0% pass (a) and 74.3 to 82.3% pass (b).")
N('figs19-fast-firing-minority',"the same in each rat.","the same in each rat and under every classification, theta-epoch and reference variant.")
N('figs7-individual-rats',"Under the rule of round 1 the interneuron means","Under the classification, theta-epoch and reference variants the largest differences are 6.9 to 10.7 for pyramidal cells and 26.1 to 58.3 for interneurons. Under the rule of round 1 the interneuron means")
N('figs11-phase-time-agreement',"(0.593 to 0.732 against 0.105 to 0.135)","(0.593 to 0.732 against 0.105 to 0.135) and theta-epoch and reference variant (0.662 to 0.699 against 0.110 to 0.144)")
N('fig5-rate-phase-shift',"The round 1 verifier would give not_reproduced; the disagreement is recorded.","The verifier gave not_reproduced in round 1 and agreed with partially_reproduced in round 2.")
N('fig5b-burst-double-peak',"The round 1 verifier would give not_reproduced; the disagreement is recorded.","The verifier gave not_reproduced in round 1 and agreed with partially_reproduced in round 2.")
N('figs2-ripple-sequence',"the three classification variants, the round 1 reference channel","the three classification variants, theta-ratio thresholds of 1.5 and 3 for the non-theta periods, the round 1 reference channel")
N('figs2-ripple-sequence',"and 4.0 and 1.85 for interneurons; around","and 4.0 and 1.85 for interneurons, the ratios to baseline (a) over the 535 of 843 pyramidal cells and 75 of 77 interneurons that fire in the baseline window; around")
N('figs2-ripple-sequence',"to baseline (a) (6.0 and 2.81); it is not the peak rate per group the criterion judges and does not decide.","to baseline (a) (6.0 and 2.81). It leaves out the 308 pyramidal cells with a zero baseline; when those that fire within 50 ms of ripples count as infinite ratios (138 of them do not and have no ratio) the median is 8.5, outside tolerance, and 2.82 for interneurons. It is also not the peak rate per group the criterion judges and does not decide.")
for i,x in enumerate(O['figs2-ripple-sequence']['deviations']):
    if x.startswith('Non-theta periods'): O['figs2-ripple-sequence']['deviations'][i]="Non-theta periods are windows where the theta ratio does not exceed 2, at any speed (varied, 1.5 and 3); the paper does not define them beyond non-theta."
N('figs6-identified-cells',"(3.4 apart; 30 by the histogram peak), 1.8 to 12.9 apart under the variants.","(3.4 apart), 1.8 to 12.9 apart under the variants. By the histogram peak they are 30 degrees apart, and 0 to 80 under the variants, within 90 always but not within 45 with pairs on different shanks only (80).")
N('figs6-identified-cells',"The claims file makes this claim depend","The identification needs caution. 210 exciting against 7 inhibiting cells is 30 to 1, where Table S1 has 1001 and 220 (4.5 to 1), and 40 of the 210 exciting cells are classed as interneurons and 2 of the 7 inhibiting cells as pyramidal. This may reflect missed inhibition (a trough can be significant in only 2682 of the 8955 pairs), spurious pairs the paper would have removed by eye (234 of the 310 exciting directions are between units of one shank; about 13 are expected by chance) or errors of the cell-type rule. The principal-cell result holds when both labels must agree (1.8 apart). The claims file makes this claim depend")
F=d['findings']
j=[i for i,f in enumerate(F) if 'ec016.582 the channel' in f['statement']]; assert len(j)==1
F[j[0]]['statement']=R(F[j[0]]['statement'],"in ec016.582 the channel with the largest ripple-band power correlates with its shank at r = 0.52;","in ec016.582 channel 49, with the largest ripple-band power, 2.58 times the median, correlates with its shank at r = 0.52;")
# round 1: the verifier's objection to the cell-type rule was left out of its reasons
V1={r['claim']:r for r in d['verifications'][0]['results']}
obj=(" The main rule (trough-to-peak below 0.4 ms or rate above 10 Hz) labels 104 units firing at or below 1 Hz as interneurons. The \"int\" group's median rate is 0.24 Hz, "
     "which is implausible for CA1 interneurons under the methods the paper cites.")
V1['figs2-ripple-sequence']['reason']+=obj
V1['figs11-phase-time-agreement']['reason']+=obj+" The stricter variant type_v3 (77 interneurons) was not run for this claim."
V1['tables1-cell-counts']['reason']+=obj+" The rule also decides whether hc-2's interneuron count matches Table S1's 188 (181 vs 77)."
V1['tables1-cell-counts']['response']+=" The cell-type rule is revised so that no unit at or below 1 Hz is an interneuron, and the first rule is kept as a variant."
for c in ('figs2-ripple-sequence','figs11-phase-time-agreement'): V1[c]['response']+=" The cell-type rule is revised so that no unit at or below 1 Hz is an interneuron."
# round 2
none="No change."
B="Each needs EC, CA3 or DG data, other tasks, or outside CSD data."
fb=" The record now says that the reference channel of ec013.755 was chosen among all sound channels, as its sharp wave is negative on every one."
ans={
'fig3-interneurons-min-ascending':("The minima are at 335 (pyramidal) and 325 degrees (interneurons), inside both readings, in every rat and variant.","No change of outcome."+fb),
'figs9-phase-method':("The three methods differ by at most 0.6 degrees. The README says the notebook shows the results under variants of the epochs, the cell-type rule and the channel; figs9, figs12b and figs19 have no variants of any of the three.","No change of outcome. The variants of all three are now run for this claim; the largest difference is 0.9 degrees."),
'figs12b-burst-single-phase':("69 of 235 cells pass under (a) and 186 under (b). With one value per theta cycle, 184 pass. figs9, figs12b and figs19 have no variants of the epochs, the cell-type rule or the channel.","No change of outcome. The variants of all three are now run for this claim; 24.3 to 32.0% pass (a) and 74.3 to 82.3% pass (b)."),
'figs19-fast-firing-minority':("Low against high rates is 0.549 vs 0.048 under (a) and 0.663 vs 0.337 under (b). figs9, figs12b and figs19 have no variants of the epochs, the cell-type rule or the channel.","No change of outcome. The variants of all three are now run for this claim, and more spikes fall at low rates in each."),
'figs7-individual-rats':("The largest differences are 7.3 and 56.6 degrees. The deciding bound is 90. Interneurons fail the reported 45 degree reading, and the record says so. figs7 and figs11 have cell-type variants only.","No change of outcome. The theta-epoch and reference variants are now run for this claim; the largest difference is 58.3 degrees."),
'fig3d-hippocampal-modulation':("R is 0.197, inside tolerance. The modulated share is 93.1%, above 92.4%. With a theta ratio above 3, both values pass. The outcome depends on thresholds the paper does not give; the record discloses this and puts it to the authors. The README names only the interneuron result as changing with a rule, which is true but incomplete.","No change of outcome. The README, the conclusion and the notes now say that this result changes with the theta threshold."),
'figs11-phase-time-agreement':("Pyramidal-interneuron pairs give r = 0.674 and pass. Pyramidal pairs give 0.107 and fail. figs7 and figs11 have cell-type variants only.","No change of outcome. The theta-epoch and reference variants are now run for this claim; the two kinds of pairs give 0.662 to 0.699 and 0.110 to 0.144."),
'fig5-rate-phase-shift':("Changed from round 1. The advance is 133.1 degrees, so the criterion for \"reproduced\" (more than 135) is not met. The claim also says the shift is progressive, and every step is an advance. The 95% interval (127.8 to 138.2) includes the bound. The record's sentence that the disagreement is recorded is true of round 1, but the disagreement no longer stands.","No change of outcome. The notes now say that the verifier agreed in round 2."),
'fig5b-burst-double-peak':("Changed from round 1. The claim has two parts. The double peak holds under both readings and in every rat. The shared phase fails at 162 degrees. The record's sentence that the disagreement is recorded is true of round 1, but the disagreement no longer stands.","No change of outcome. The notes now say that the verifier agreed in round 2."),
'figs6-identified-cells':("Principal cells differ by 3.4 degrees. Interneurons rest on 7 cells with an interval of 75 to 306, and the group order is reversed. The jitter test finds 210 exciting and 7 inhibiting cells (30 to 1), against 1001 and 220 in the paper (about 4.5 to 1); 40 of the 210 exciting cells are classed as interneurons, and 2 of the 7 inhibiting cells as pyramidal. These suggest missed inhibition, spurious pairs that the paper would have removed by eye, or classification errors. The principal-cell result survives when both labels must agree (1.8 degrees apart). The outcome stands, but the caveat should be stated. The sentence that principal cells agree within 45 degrees under every variant holds for the circular mean only; by histogram peak, the different-shanks variant is 80 apart.","No change of outcome. The conclusion and the notes now state the caveat. The notebook adds the pairs in which a trough could be significant (2682 of 8955), the exciting directions expected by chance (about 13 of 310) and those on one shank (234). The sentence on the variants is corrected for the histogram peak."),
'figs13-interneuron-rate':("The largest difference is 44.8 degrees, against 33. The strictest cell-type rule gives 32.2, and the record says so. The outcome depends on thresholds the paper does not give; the record discloses this and puts it to the authors.",none),
'figs2-ripple-sequence':("The increases are 10.28 and 7.56 for pyramidal cells, and 4.26 and 2.06 for interneurons. No reading of the criterion puts both in tolerance. The cell-by-cell medians against baseline (a), 12.0 and 6.0, use only the 535 of 843 pyramidal cells with a nonzero baseline, and neither text says so; this includes the one measure reported as in tolerance. \"Ripples come from the pauses of open-field sessions\" is not shown, since the code selects low theta ratio at any speed.","No change of outcome. Both texts now give the 535 cells. A median over all cells is added, with a zero baseline counted as an infinite ratio; it moves the measure that was in tolerance from 6.0 to 8.5, outside. The sentence on pauses is corrected, and theta-ratio thresholds of 1.5 and 3 are run."),
'tables1-cell-counts':("Ten of the twelve expected counts need absent data. data_missing is acceptable, with the metadata gap given as the second reason.",none),
'figs16-open-field-smallest-shift':("There is only one task. The open-field shift is now reported (median 0.30 Hz).",none),
}
res=[]
for o in d['outcomes']:
    a=ans.get(o['claim'],(B,none))
    assert o['claim'] in ans or o['outcome']=='blocked'
    res.append({'claim':o['claim'],'agrees':True,'outcome':o['outcome'],'reason':a[0],'response':a[1]})
print(len(res),sum(1 for o in res if o['reason']==B))
d['verifications'].append({'date':'2026-12-28','kind':'agent','by':d['verifications'][0]['by'],
 'reviewed':("Round 2. The full executed notebook of the first revision with its conclusions and summary, the helper module, the claims file, the README and the attempt record, with the paper. "
 "The verifier agreed with all 37 outcomes, two of them (fig5-rate-phase-shift, fig5b-burst-double-peak) against its round 1 view, and found the assumptions stated and reasonable. It listed eight sentences the outputs do not support or that are too broad, "
 "and noted that its objection to the first cell-type rule was missing from the round 1 reasons; all are corrected, the last in the round 1 entry above. It found no misreading of the paper in the claims file. "
 "No outcome changes and none is proposed. Report in transcripts/mizuseki-2009/verifier-2-report.md."),'results':res})
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/edit2.py && python tools/entry.py check entries/mizuseki-2009; git diff entries attempts | grep '^+' | grep -n "—\|rather" ; git diff entries/mizuseki-2009/README.md entries/mizuseki-2009/entry.yaml | grep '^[+-]'; sed -n '/What the/,$p' entries/mizuseki-2009/README.md | tail -12
```

```
channel deviations 12
37 23
0 error(s)
--- a/entries/mizuseki-2009/README.md
+++ b/entries/mizuseki-2009/README.md
-of the pyramidal layer channel. The notebook shows the results under variants of each; the result
-for interneuron phase and firing rate changes with the cell-type rule. The attempt record, with
-the reasons and the differences from the paper's method, is
+of the pyramidal layer channel. The notebook shows every tested claim under variants of each. Two
+results change with them: interneuron phase and firing rate comes inside the bound under the
+strictest cell-type rule, and both CA1 modulation values come inside tolerance with a theta ratio
+above 3. The attempt record, with the reasons and the differences from the paper's method, is
-- `reproduce_mizuseki_2009.ipynb`: the analysis. It takes about eleven minutes, half of it streaming
-  the 21 session tarballs (about 22 GB) from the CRCNS bucket.
+- `reproduce_mizuseki_2009.ipynb`: the analysis. It takes about nine minutes, nearly half of it
+  streaming the 21 session tarballs (about 22 GB) from the CRCNS bucket.
--- a/entries/mizuseki-2009/entry.yaml
+++ b/entries/mizuseki-2009/entry.yaml
-  runtime_minutes: 11
+  runtime_minutes: 9
```

**Agent**

The check passes with 0 errors. I'll make one wording fix in the README, then do the required clean run and compare it with the numbers the text was written from.

**Agent calls Bash**

```bash
sed -i 's/^of the pyramidal layer channel. The notebook shows every tested claim under variants of each. Two$/of the pyramidal layer channel. The notebook shows every tested claim under variants of each. Two/; s/^results change with them: interneuron phase and firing rate comes inside the bound under the$/outcomes would change with them: interneuron phase and firing rate comes inside the bound under the/' entries/mizuseki-2009/README.md
python tools/entry.py all entries/mizuseki-2009; date -u
cat > $TMPDIR/cmp.py <<'E'
import json,re,sys
a,b=[json.load(open(p))['cells'] for p in sys.argv[1:]]
f=lambda c:''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
print(len(a),len(b))
for i,(x,y) in enumerate(zip(a,b)):
    n=lambda t:sorted(l for l in t.splitlines() if l.strip())
    if n(f(x))!=n(f(y)): print(i,[l for l in n(f(y)) if l not in n(f(x))][:3])
    for o in y.get('outputs',[]):
        if o['output_type']=='error': print('error',i)
E
python3 $TMPDIR/cmp.py $TMPDIR/full/out.ipynb executed/mizuseki-2009/reproduce_mizuseki_2009.ipynb
git status --short | grep -v tools
```

**Agent calls Bash**

```bash
git diff entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb | grep '^+' | grep 'Result\|Changed\|ratio taken\|baseline counted\|negative on' | cut -c1-3000; python3 -c "
import json;print(''.join(json.load(open('entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb'))['cells'][0]['source'])[-1700:])"
```

```
Installed kernelspec registry-mizuseki-2009 in executed/mizuseki-2009/.venv/share/jupyter/kernels/registry-mizuseki-2009
0 error(s)
pass  reproduce_mizuseki_2009.ipynb  (529 s)
Mon Dec 28 04:24:59 UTC 2026
58 58
3 ['loaded 21 sessions in 241 s; peak memory of this process 1.11 GB']
4 ['theta reduction done at 257 s']
6 ['0   ec013.527  ec13  2006-02-02      180   food          31       4  1060.10  1060.12       1060.09     37                     0        303962           24   701.73      7.96       1.04    9.16', '1   ec013.528  ec13  2006-02-02      180   food          31       4  1604.40  1604.43       1604.40     37                     0        476265           24  1035.75      7.96       1.05   11.86', '10  ec013.844  ec13  2006-02-18      180  water          31       4  1833.70  1833.70       1833.66     18                     0        449527           22   892.94      8.22       1.04   10.35']
12 ['time 341 s']
18 ['time 419 s']
54 ['time 521 s']
57 ['notebook run time 8.7 min; peak memory of this process 3.38 GB']
 M attempts/mizuseki-2009-01.yaml
 M entries/mizuseki-2009/README.md
 M entries/mizuseki-2009/entry.yaml
 M entries/mizuseki-2009/hc2.py
 M entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
[... 13 more lines not kept]
```

```
+    "negative on every sound channel, and the choice is made among all of them). Details are in the docstring of `hc2.py`.\n",
+    "**Changed after the second round.** No outcome changed. The variants of the theta epochs, reference\n",
+    "print(\"sessions where the sharp wave is negative on every sound channel, so that the choice is made among all sound channels:\", neg)\n",
+    "**Result: Partially reproduced, resting on assumptions.** Mean R of the 459 significantly modulated CA1 pyramidal cells is 0.197 (expected 0.19 +/- 0.019, inside), and 93.1% of the 493 included cells are modulated (expected 84 +/- 8.4, just above the bound of 92.4). Across the theta-epoch and reference variants the percentage is 91.7 to 95.7 and R 0.174 to 0.202; only a theta ratio above 3 puts both values in tolerance, so the outcome depends on a threshold the paper does not give. The cell-type rules give 93.2 to 93.3% and R 0.192 to 0.198. The CA3 and DG comparisons cannot be tested."
+    "**Result: Reproduced for CA1.** The group mean preferred phases by the maxima, minima and Hilbert methods differ by at most 0.6 degrees for pyramidal cells and 0.4 for interneurons, within both 45 and 90 degrees. Under every classification, theta-epoch and reference variant and in each rat the largest difference is 0.9 degrees."
+    "**Result: Reproduced for CA1.** Of 235 pyramidal cells modulated in both spike groups, 69 (29.4%) have burst and single-spike phases more than 90 degrees apart and 186 (79.1%) differ by Watson-Williams test, both far above 5% (binomial p 1.3e-33 and 9.6e-193). With one mean phase per theta cycle in place of single spikes, 184 (78.3%) differ, so the count does not come from treating spikes of one cycle as independent. Under the classification, theta-epoch and reference variants 24.3 to 32.0% pass (a) and 74.3 to 82.3% pass (b), all above 5%. EC2 is not in hc-2."
+    "**Result: Reproduced for CA1.** Of CA1 pyramidal theta spikes, 0.549 fall at 4 to 12 Hz and 0.048 at
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts; python tools/entry.py check entries/mizuseki-2009; python3 -c "
import yaml,collections
d=yaml.safe_load(open('attempts/mizuseki-2009-01.yaml'));print(collections.Counter(o['outcome'] for o in d['outcomes']),any('proposed' in o for o in d['outcomes']),len(d['verifications'][1]['results']))"; grep -n -A4 "outcomes would" entries/mizuseki-2009/README.md
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 28 03:38 scripts
0 error(s)
Counter({'blocked': 25, 'reproduced': 5, 'partially_reproduced': 5, 'not_reproduced': 2}) False 37
33:outcomes would change with them: interneuron phase and firing rate comes inside the bound under the
34-strictest cell-type rule, and both CA1 modulation values come inside tolerance with a theta ratio
35-above 3. The attempt record, with the reasons and the differences from the paper's method, is
36-[`attempts/mizuseki-2009-01.yaml`](../../attempts/mizuseki-2009-01.yaml).
37-
```

**Agent**

The round 2 revision of `mizuseki-2009-01` is finished, and no outcome changed. The verifier agreed with all 37 outcomes: 5 reproduced, 5 partially reproduced, 2 not reproduced and 25 blocked. Nothing is proposed for a third round.

The entry ran from a clean environment in 529 s with 0 errors. Every result matches the run the text was written from. Nothing is committed.

## Added to the notebook
- **Variants:** the README said every tested claim was shown under variants of the theta epochs, cell-type rule and reference channel, but six claims lacked some. They are now run for `figs9`, `figs12b`, `figs19`, `figs7`, `figs11` and `figs2`, and no outcome depends on them.
- **`figs6-identified-cells`:** the conclusion now says why 210 exciting against 7 inhibiting cells needs caution.
    - Only 2682 of the 8955 pairs could show inhibition at all.
    - 234 of the 310 exciting directions are between units on one shank, where spikes can be shared. About 13 would be expected by chance.
- **`figs2-ripple-sequence`:** the one cell-by-cell measure that fell within tolerance (6.0) left out 308 of the 843 pyramidal cells, which had no spikes before ripples. Counting them moves it to 8.5, outside tolerance, which supports "not reproduced".
- **Reference channel:** the data check now names ec013.755 as the only session where the sharp wave is negative on every sound channel, so the channel was chosen among all of them. It also prints the r = 0.52 for ec016.582 that the record cited without output.

## Corrected
- All eight sentences the verifier listed are fixed, or now have output behind them. The README now also says that the `fig3d` result depends on the theta threshold, and the run time is given as nine minutes.
- The notes on `fig5-rate-phase-shift` and `fig5b-burst-double-peak` now say the verifier disagreed in round 1 and agreed in round 2.
- The verifier's main round 1 objection to the first cell-type rule was missing from the recorded reasons. I added it to the three claims it named.
- Round 2 is recorded for all 37 claims.

## Not done
- The paper's authors checked cell pairs by eye, which can't be repeated here.
- I added no question for a reader, because the verifier found no place where the claims file misreads the paper.
- The record's `provenance` still names the model of the original run (`claude-opus-5-5`). This revision was made by `claude-opus-5-6`, and the record has no field for that.

## End of run

29 turns, 25 minutes, $2.35 at API prices, result: success.
