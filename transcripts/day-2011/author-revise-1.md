# day-2011 · author-revise-1 · run 51192281809

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/day-2011/verifier-1-report.md; ls -R entries/day-2011 paper questions transcripts/day-2011 | head -80; ls attempts* 2>/dev/null | head; grep -rl "day-2011-01" --include=*.y*ml --include=*.json . | head
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a4bf8d25-2bcc-4d97-9006-c8ab4bfbf799/tool-results/b080hxxml.txt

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
Tue Dec 22 23:10:05 UTC 2026
## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| results-antidromic-yield | blocked (data_missing) | The archive listing has 29 session zips from 21 birds, 12 of them adults. All have an identified unit, so the 41 and 35 denominators cannot be obtained. Only a lower bound on the "11 animals" could be counted. |
| results-final-sample | partially_reproduced | On the paper's 12 features: 13 units, 6 HVCX, 7 HVCRA, 9 animals (cell 17). HVCRA and animals match; the total and HVCX do not, at zero tolerance. The exact 12/5/7/9 needs the notebook's 8-feature variant, which drops 6293 T3C1 at L-ratio 0.1026. |
| results-units-and-sessions | partially_reproduced | 127 units, 12 sessions and a maximum of 21 match. The minimum is 4 against 5 ± 0.5, on both feature sets (cell 18). All four values match only for the clusters as deposited (132; 5 to 21), which is not the criterion's count. |
| fig2-hvcx-ensemble | not_reproduced | O-365 has an identified HVCX, but 21 units pass, not 15 (tolerance 0, cell 19). |
| fig3-hvcra-ensemble | not_reproduced | O-236 has an identified HVCRA, but 17 units pass (16 on 8 features), not 15 (cell 19). |
| fig4-hvcra-burst-captured | reproduced | All 4 bursts of at least four spikes are complete at both thresholds (1 of 1 under the 5 ms limit). The burst at 554.65 s has intervals of 3.85, 4.04 and 4.90 ms, like those of Fig. 4 (cell 20). |
| results-hvcra-burst-rate | blocked (methods_underspecified) | None of the 8 named combinations matches (cell 21). Without sub-1-ms intervals, some pooled readings match at limits of 7 to 9 ms but none at 5 or 10 ms. The outcome therefore depends on a burst limit the paper never gives. |
| fig5a-example-latency | reproduced | 8.09 ms and 120 us over 49 trials. Each epoch alone gives 109 to 111 us, also within tolerance (cell 22). |
| fig5b-collision | reproduced | Antidromic spike in 0 of 31 collision trials and 49 of 52 others, under both windows (cell 23). |
| result
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,330p docs/protocol.md
```

```
Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
variant. When more sources disagree (the Methods, the analysis code, the
stimulus software), the Methods come first, then the paper's analysis code,
then other software.

### 3. Write the claims file

Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
says which text was read (the version of record or a preprint version, and the
supplement), and describes the data the paper used: the subjects, sessions,
conditions and measured variables, as the paper reports them, so that the
author can find them in the dataset.

   - One claim per finding, at the level of a figure panel or a reported
     number when the full text is available. Cover the paper's main findings,
     including those the dataset cannot test.
   - `statement`: the finding in words. `source`: where the paper shows it,
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,700p docs/protocol.md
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
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/day-2011-01.yaml | head -c 60000 | sed -n 1,260p
```

```
schema_version: 3
id: day-2011-01
datasets:
- archive: crcns
  id: am-1
  version: unversioned
  doi: 10.6080/K0SF2T3M
  relation: primary
paper: doi:10.1152/jn.00468.2011
date: 2026-12-22
entry: day-2011
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '260,900p' attempts/day-2011-01.yaml; wc attempts/day-2011-01.yaml; wc entries/day-2011/*; ls questions/day-2011* claims/day-2011*
```

```
Exit code 2
  - The measured values are those of the first reading of the criterion.
- claim: fig6c-waveforms-similar
  outcome: reproduced
  notebook: reproduce_day_2011.ipynb
  output: claim:fig6c-waveforms-similar
  notes: The medians of the 49 antidromic, 30 collided and 274 spontaneous spikes have the same shape
    and the same order of channels (1, 3, 2, 4 by trough). Before the trough the antidromic median is
    at -3.3, -5.2, -11.2 and -11.9 mV (amplified) on channels 1 to 4, each with a 95% bootstrap interval
    below zero; the other groups are within 2 mV of zero. Correlation with the spontaneous median 0.94
    (antidromic) and 0.998 (collided). The printed 53 antidromic spikes are the 49 and four earlier ones
    in collision trials.
  deviations:
  - The size of the deflection is measured as the mean of samples 6 to 10; the outcome is judged by eye,
    as the criterion says.
- claim: fig6d-coclustering
  outcome: partially_reproduced
  notebook: reproduce_day_2011.ipynb
  output: claim:fig6d-coclustering
  notes: The cluster that holds the three groups passes the quantitative criteria under every reading
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/day-2011/hvc.py
```

```
"""Loading and measures for the zebra finch HVC tetrode data of CRCNS am-1.

Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, doi:10.1152/jn.00468.2011.
Data set crcns:am-1/unversioned (doi:10.6080/K0SF2T3M).

Each zip holds one session of one bird: the raw recording (a MATLAB Data Acquisition file named
data*.txt), and one folder per tetrode with the detected events, their features, and the authors'
sorted clusters. The zips are opened in place on the public S3 bucket; nothing is written to disk.

What the files hold (the archive describes them in one line each; the rest was found here):

- `<t-file>_<k>.t`: every spike of cluster k, in samples from the start of the recording, big-endian
  uint32 after an MClust text header. The header says tenths of milliseconds; they are samples.
- `cluster<k>.mat`: `spktimesWithStim`, the same spikes, and `spktimes`, the authors' spontaneous
  subset. In some folders the subset covers another period (see `spontaneous`).
- `*_energy.fd`, `*_energyD1.fd`, `*_wavePC1.fd`: the features of every event on 4 channels.
- `stimtimes.mat`: stimulus times in samples, found by the authors in each tetrode's recording.
- `latency<k>.mat`: `lat`, the authors' latency (ms) and stimulus time (s) for each driven spike.
- `twv.mat`, `twvlong.mat`: 22- and 64-point waveforms of every event, in volts, sign inverted
  (Toolbox/prep4Clust.m: `dat=-dat`, "biggest spikes are usually downward deflecting").
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '345,425p' attempts/day-2011-01.yaml; cat entries/day-2011/entry.yaml entries/day-2011/README.md; ls executed executed/day-2011 2>/dev/null; git log --oneline | head -3; nproc
```

```
- The paper does not list its sample. It is sought in the twelve sessions of adults over 130 days recorded
    before the paper was accepted (3 September 2011, title page); the five later adult sessions cannot
    be in it and are a variant.
  - Spontaneous spikes are those of the full spike train between stimulation epochs (stretches of over
    60 s without a stimulus, from 100 ms after it), not the authors' `spktimes`, which cover different
    periods on different tetrodes in some sessions. The 60 s is a choice made here; the longest stretch
    alone is a variant.
  - Intervals are shuffled within each stimulus-free stretch.
  - All deposited clusters are used as other units; leaving out those that fail the criteria (81 pairs)
    changes nothing.
- claim: fig9d-hvcra-conditional-probability
  outcome: reproduced
  notebook: reproduce_day_2011.ipynb
  output: claim:fig9d-hvcra-conditional-probability
  measured: 53
  notes: 53 pairs, against 43 in the paper (outside the tolerance, a difference of sample). Median recorded
    0.0172, shuffled 0.0043 to 0.0058, P from 9.4e-9 to 6.5e-7 over the eight readings; below the paper's
    2.1e-7 in six. Under all five seeds every reading holds (P at most 2.3e-6).
  deviations:
  - The paper does not list its sample. It is sought in the twelve sessions of adults over 130 days recorded
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/day-2011.yaml | head -c 28000
```

```
# Claims for Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, on CRCNS am-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files.
# Its description (paper/am-1.data-description.txt) was read, including the table there that lists
# sessions, birds, ages, identified units and antidromic latencies. No claim, expected value or
# criterion comes from it.
#
# Text read: the version of record, as a text extraction of the publisher's PDF, with the PDF.
# The extraction prints "<", ">", "=", "+/-" and Greek letters as a replacement glyph. They were
# read from rendered PDF pages 2 to 9, and quotes are cut around them. The paper refers to no
# supplement.
#
# Code read: none. The paper links no analysis code of its own. It names MClust 3.5
# (A. D. Redish) and KlustaKwik (K. Harris) for spike sorting and otherwise says "custom software".
#
# Data the paper used. Male zebra finches under urethane anesthesia, head-fixed. HVC of the right
# hemisphere recorded with a 4-tetrode NeuroNexus array (a4x1, shanks 150 um apart, rostrocaudal),
# 15 channels (one site of one tetrode was given up to record sound), 22.05 kHz, 300 to 10,000 Hz,
# in 10- to 15-min sessions. Bipolar electrodes in Area X and RA, one stimulated at a time, single
# 200-us monophasic pulses at 0.5 Hz, 20 to 400 uA, at the beginning and end of each session, with
[... 480 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/day-2011.yaml | tail -c +28001
```

```
example, so one such window is enough. Reproduced when the three latencies match and such a
    window exists; partially reproduced when only the latencies do.
- id: fig8-unit-prefers-bos
  statement: >-
    An unidentified HVC unit recorded with an HVCX responds more to playback of the bird's own song
    than to reversed song, conspecific song or silence (bird R-493, 166 days).
  source: Figure 8, A2 to D2 and A3 to D3; Results, Auditory playback
  quote: >-
    One unidentified unit responds more to BOS (Fig. 8, A2 and A3) than to other songs
  criterion: >-
    Bird R-493, age 166 days (Fig. 8 legend), 15 trials of each of bird's own song (BOS), reversed
    BOS, conspecific song and silence (Methods, Recording and electrical stimulation). Dot rasters
    in 1-ms bins, summed over trials and smoothed with a 5-ms moving average (Methods, Auditory
    analyses). The paper gives no response measure or test. The readings are (a) the highest peak
    of the smoothed histogram, which is what sets A3 apart in the figure, and (b) the mean firing
    rate during the stimulus. Reproduced when the unit's value for BOS exceeds that for each of the
    other three under both; when they disagree, (a) is the reading the figure supports. The paper does not say how the unit is
    numbered. It is a unit not identified as a projection neuron, in the session of the HVCX, and
    its waveform is drawn on four channels (Fig. 8E) where that of the HVCX is drawn on three
    (Fig. 8F). Among the units that fit, it is found by its raster (Fig. 8, A2 to D2). This picks
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/nb.txt
import json,glob
nb=json.load(open('entries/day-2011/reproduce_day_2011.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags')}"); print(''.join(c['source']))
E
wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
1076  9498 66891 /tmp/claude-1001/nb.txt

##### [0] markdown id=cell-00 None
# Reproducing Day et al. (2011) from CRCNS am-1

Paper: Day NF, Kerrigan SJ, Aoki N, Nick TA (2011). Identification of single neurons in a forebrain network.
*J Neurophysiol* 106:3205-3215. [doi:10.1152/jn.00468.2011](https://doi.org/10.1152/jn.00468.2011). The claims file was
written from the version of record; the paper has no supplement and links no analysis code.

Data set: [CRCNS am-1](http://crcns.org/data-sets/aa/am-1), doi:10.6080/K0SF2T3M, version `unversioned`. CRCNS does not
version its data sets and the paper cites none, so there is one version to use. The MD5 sums of its files, printed in the data
check, make a later change detectable. The files are read in place from the public bucket.

What it holds: tetrode recordings of HVC in anesthetized zebra finches, 29 sessions from 21 birds, with the raw traces, the
authors' sorted clusters and features, stimulus times and per-trial antidromic latencies. It holds adults and juveniles; this
paper's quantitative sample is of adults over 130 days.

Random draws (interval shuffles, a bootstrap) use the seed of each claim, `zlib.crc32(b"day-2011/<claim id>")`, and four more.

| Claim | Status |
[... 496 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29000
```

```
180 * c, color="0.25", lw=0.8)
ax.plot((b - b[0]) * 1000, np.full(b.size, 90), "v", ls="", color="tab:red", label="sorted spikes of the HVCRA")
ax.set(xlabel="time (ms)", ylabel="amplified voltage (mV), offset per channel", title=f"Burst at {b[0]:.2f} s, session 6871, three channels of tetrode 4")
ax.legend(loc="upper left", bbox_to_anchor=(0, -0.18), frameon=False)
plt.show()
print("plotted voltage range (mV):", np.round([(seg[keep] - np.median(seg, 0)).min() * 1000, (seg[keep] - np.median(seg, 0)).max() * 1000]))

##### [24] markdown id=cell-24 None
**Result: reproduced, resting on an assumption.** The unit has four bursts of at least four spikes with intervals up to 10 ms, and in all
four every crossing with the unit's waveform is assigned to it, under both thresholds. One of them, at 554.65 s, also has
all intervals under 5 ms (3.85, 4.04 and 4.90 ms), the spacing of the burst drawn in Fig. 4 (3.9 to 4.9 ms, claims file). The rule for "the
unit's waveform" is a choice made here.

## results-hvcra-burst-rate

> The firing rate of spikes within HVCRA bursts was 248 +/- 121 Hz.

##### [25] code id=cell-25 ['claim:results-hvcra-burst-rate']
trains = {u: hvc.spontaneous(data[u[0]])[u[1:]] for u in ident["RA"]}
print("Expected 248 (223.2 to 272.8) and 121 (108.9 to 133.1)\n")
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/nb.txt
```

```
= pairs
            print(f"HVC{target}: {len(pairs)} pairs; other units with no spike: {sum(~np.isfinite(p['rec']).all() for p in pairs)}; the paper has P < {bound:.1e}")
            for (n, r, s, p), good in zip(res, ok):
                print(f"   {n:11s} median recorded {np.median(r):.4f}, shuffled {np.median(s):.4f}; recorded higher in {np.sum(r > s)} of {r.size} pairs; P = {p:.2g} (below the paper's bound: {p < bound}); holds: {good}")
        else:
            print(f"   seed + {k}: P from {min(p for *_, p in res):.1e} to {max(p for *_, p in res):.1e}, holds in {sum(ok)} of {len(ok)} readings")
    print("   all readings hold, by seed:", verdict)
    by = {}
    for p in keep:
        by.setdefault(p["session"], []).append((p["rec"][0], p["many"][0, 0]))
    print("   by session, reading (a)(i)(2), pairs / median recorded / median shuffled / recorded higher:")
    for s, v in by.items():
        v = np.array(v)
        print(f"      {s} {bird[s]:6s} {len(v):3d} {np.median(v[:, 0]):.4f} {np.median(v[:, 1]):.4f} {np.sum(v[:, 0] > v[:, 1])}")
    return keep


def variants(claim, target):
    good = {(r.session, r.tet, r.clu) for r in main[main.pass12].itertuples()}
    seed = hvc.seed(claim)
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/out.txt
import json
nb=json.load(open('executed/day-2011/reproduce_day_2011.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    t=''.join(''.join(o.get('text','')) if o['output_type']=='stream' else str(o.get('ename','')) for o in c['outputs'])
    print(f"\n##### [{i}] {c['metadata'].get('tags')}"); print(t)
E
wc $TMPDIR/out.txt; head -c 29500 $TMPDIR/out.txt
```

```
525  6284 43722 /tmp/claude-1001/out.txt

##### [1] None
29 sessions, 17 of adults over 130 days, loaded in 26 s


##### [3] ['sanity']
session  bird  age   recorded  minutes  clustered_to_s tetrodes  units           identified  stimuli  stim_free_s  stretches
   1636 R-951   66 2011-10-15     15.7             900     1234     30        X:T2C7 X:T3C6       63          693          1
   1649  R-25  336 2010-02-02     18.5            1080      234      5              RA:T4C2       50          832          6
   5804 O-181   51 2009-08-26     12.5             720     1234     23               X:T3C7       80          538          1
   5846 O-491  264 2011-09-29     24.7            1440     1234     16 X:T1C2 X:T3C3 X:T3C4      161          958          4
   6015 O-173   58 2009-09-07     12.5             720     1234     13               X:T3C3       37          624          1
   6035 O-375   61 2010-05-25     16.8             960     1234     26               X:T2C1      128          632          1
   6077 O-379   54 2010-05-14     16.5             960     1234     20               X:T4C1      133          503          5
   6091 O-408  155 2011-01-18     17.0             960     1234     14               X:T3C3       40          864          1
   6216 O-037   49 2009-03-11     13.2             780     1234     21 X:T2C6 X:T2C5 X:T3C4       77          598          2
   6293 O-236  139 2010-12-14     20.3            1200     1234     17       RA:T2C1 X:T3C1       81          974          2
   6399 O-365  155 2010-08-19     16.7             960     1234     21               X:T2C8      124          630          1
   6442 O-173   58 2009-09-07      8.2             480     1234     18        X:T1C1 X:T3C2       35          411          1
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/out.txt; which uv python3; python3 -c "import fsspec,scipy,sys;print(sys.version)"; ls ~/.cache .venv* 2>/dev/null | head; sed -n 1,60p tools/entry.py; ls questions/README.md; grep -l "response:" attempts/*.yaml | head -4
```

```
alse]; means within 10%: True, True
  (b) listed, begin            HVCX 0.0656 +/- 0.0217 (n6), HVCRA 0.0715 +/- 0.0260 (n7); match [True, False, True, True]; means within 10%: False, True
  (b) listed, end              HVCX 0.0897 +/- 0.0411 (n6), HVCRA 0.0706 +/- 0.0272 (n7); match [True, False, True, True]; means within 10%: False, True
  README values, for reference HVCX 0.0785 +/- 0.0354 (n6), HVCRA 0.0727 +/- 0.0270 (n7); match [True, True, True, True]; means within 10%: True, True


##### [35] ['claim:fig6ab-hvcra-cluster-isolated']
504 spikes in the cluster, 20124 other events. Expected L-ratio 0.001 (0.0005 to 0.0015), isolation distance 120.9 (108.81 to 132.99)
  (a) 12 features, component of the waveforms as recorded    L-ratio 0.00006, isolation distance 57.6; both match: False; passes the cut-offs: True
  (b) 12 features, waveforms divided by their energy         L-ratio 0.00004, isolation distance 176.2; both match: False; passes the cut-offs: True
      12 features as deposited (*.fd)                        L-ratio 0.00010, isolation distance 141.6; both match: False; passes the cut-offs: True
Variants, which do not decide the outcome:
  energy and component (8)       L-ratio 0.00097, isolation distance 120.87
  energy and derivative (8)      L-ratio 0.00204, isolation distance 36.12
  derivative and component (8)   L-ratio 0.00019, isolation distance 115.67
  energy (4)                     L-ratio 0.00650, isolation distance 20.25
  component (4)                  L-ratio 0.00179, isolation distance 88.88


##### [37] ['claim:fig6c-waveforms-similar']
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=am-1/" | grep -o "<Key>[^<]*</Key><Last[^>]*>[^<]*</LastModified><ETag>[^<]*</ETag>[^S]*<Size>[0-9]*" | grep -iv "_tet\|[0-9]\{4\}_" ; curl -sI https://crcnsarchive.s3-us-west-2.amazonaws.com/am-1/Toolbox.zip | head -12
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/tb && cd $TMPDIR/tb && curl -s -o ../Toolbox.zip https://crcnsarchive.s3-us-west-2.amazonaws.com/am-1/Toolbox.zip && unzip -qo ../Toolbox.zip && find . -type f | grep -v MACOSX | head -80; grep -rniE "isolation|L_?ratio|mahal" . --include=*.m | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
uv venv -q $TMPDIR/venv --python 3.13 && uv pip install -q --python $TMPDIR/venv/bin/python -r entries/day-2011/requirements.lock.txt 2>&1 | tail -3; $TMPDIR/venv/bin/python -c "import fsspec,scipy;print('ok')"; date -u; grep -n "response" -B12 -A12 attempts/adams-2017-01.yaml | head -90; sed -n 1,40p questions/README.md
```

```
ok
Tue Dec 22 23:10:48 UTC 2026
398-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
399-  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
400-    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
401-    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
402-    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
403-    transcripts/adams-2017/verifier-1-report.md.
404-  results:
405-  - claim: table3-all-participants
406-    agrees: true
407-    outcome: reproduced
408-    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
409-      within tolerance (Mild 64 against 68 +/- 6.8).
410:    response: No change.
411-  - claim: table3-analysis-subset
412-    agrees: true
413-    outcome: reproduced
414-    reason: Cell 18 gives 53 / 20 / 33, 26 M / 27 F, tremors 10, sidedness 7/8/5. This holds under O6 a
415-      and O6 b (after clean), with the stated assumption that an empty Impact field counts as Mild.
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/tb/Toolbox; cat prep4Clust.m; cat README.md; wc -l *.m; grep -niE "\.fd|feature|energy|wavePC|quality|clust" *.m | cut -c1-170 | head -80
```

```
function prep4Clust(filename,timerange,tets)
%form:  prep4Clust(filename,timerange,tets)
%
%example:  prep4Clust('data7332687782.txt',[1 35],4)
%
%This function requires the matlab Signal Processing Toolbox and the Data
%Acquisition Toolbox
%
%This function analyzes data from 4-tetrode array.
%channel 0 = sound
%tetrodes 1-3 are tetrodes, tetrode 4 is actually a triode due to bandwidth
%limitations.
%
%Data are subject to original strict Redish criteria: Lratio<0.05,
%Isolation Distance >16
%
%8-bit waveforms are used (for old LabView data sampled at 44100,
%experimentally determined ideal was 16-bit, but these new data are sampled
%at 22050)
%
[... 603 more lines not kept]
```

**Agent calls Bash**

```bash
grep -niE "L-ratio|isolation distance|MClust|12 dimensions|12 param|dimension" paper/10.1152-jn.00468.2011.txt | cut -c1-300; cat paper/am-1.data-description.txt | head -120; $TMPDIR/venv/bin/python - <<'E'
import sys; sys.path.insert(0,'entries/day-2011')
import hvc
print(hvc.members('7327'))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/insp.py <<'E'
import sys; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np
np.set_printoptions(precision=5, suppress=True, linewidth=180, threshold=60)
def show(s,n):
    d=hvc.read_mat(s,n)
    print('==',n.split('/')[-1])
    for k,v in d.items():
        if k[0]=='_': continue
        print('  ',k,getattr(v,'shape',None),getattr(v,'dtype',None), str(v)[:900])
s='7327'; b='7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/'
for f in ['burst2.mat','clustdat.mat','isidat2.mat','spikedat2.mat','spikewidths2.mat','FinishedFiles.mat','Run-18Jan2010-15-46-11.mat','cluster2.mat']: show(s,b+f)
z=hvc.open_zip(s)
for f in ['Run-18Jan2010-15-46-11.log','dir7341537327_CluRun1_Tet3x.txt','autodflts.mclust']:
    r=z.read(b+f); print('==',f,len(r)); print(r[:2500].decode('latin1'))
for f in hvc.members(s):
    if f.endswith('.xls'): print(f,z.read(f)[:300])
E
$TMPDIR/venv/bin/python $TMPDIR/insp.py
```

```
== burst2.mat
   dat (4, 5) object [[array([[0.2],
         [0.9],
         [0.7],
         [0.4],
         [1. ],
         [0.4],
         [0.6],
         [0.4],
         [0.4],
         [0.6],
         [0.8],
         [0.3],
         [0.1],
         [0.4],
         [0.6],
         [0.3],
         [0.1],
         [0.2],
         [0.6],
[... 269 more lines not kept]
```

**Agent**

The deposit holds the authors' own derived tables (`*x.txt`, `.xls`, `burst<k>.mat`, `spikedat<k>.mat`). I'm decoding what they record.

**Agent calls Bash**

```bash
uv pip install -q --python $TMPDIR/venv/bin/python xlrd olefile 2>&1|tail -1
cat > $TMPDIR/insp2.py <<'E'
import sys; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np, xlrd
np.set_printoptions(precision=5, suppress=True, linewidth=200, threshold=40)
s='7327'; z=hvc.open_zip(s)
for f in hvc.members(s):
    if f.endswith('.xls'):
        w=xlrd.open_workbook(file_contents=z.read(f))
        for sh in w.sheets():
            if sh.nrows==0: continue
            print('==',f.split('/')[-1],sh.name,sh.nrows,sh.ncols)
            for r in range(min(sh.nrows,14)): print([str(c)[:14] for c in sh.row_values(r)[:32]])
b='7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/'
d=hvc.read_mat(s,b+'burst2.mat')['dat']
for i in range(4):
    for j in range(5):
        v=d[i,j].ravel(); print(i,j,d[i,j].shape,v[:12])
E
$TMPDIR/venv/bin/python $TMPDIR/insp2.py
```

```
== dir7341537327_CluRun1_Tet3_012411.xls Sheet1 3 27
['7327.0', '3.0', '1.0', '-0.59411250680', '0.816326530612', '0.498866213151', '1786.555555555', '549.2517006802', '1.546335106715', '647.3790566990', '19.41179662542', '34.83412322274', '1.948878400593', '1.903197387095', '0.169468317690', '940.0', '0.0', '198.3008290400', '-333.776560446', '1.632653061224', '8.144368858654', '16.35104492247', '34.99149659863', '1.622807017543', '1.603508771929', '1.545614035087', '1.431578947368']
['7327.0', '3.0', '2.0', '-0.58688126431', '0.589569160997', '0.317460317460', '7762.804988662', '1019.954648526', '0.461432535816', '2175.102373061', '183.4773349385', '290.1315789473', '0.530745350276', '0.530745350276', '0.003191739584', '274.0', '0.198807157057', '576.4578185815', '-982.239259682', '5.095238095238', '8.630471056347', '9.173091458805', '9.546856994163', '0.491304347826', '0.410869565217', '0.397826086956', '0.395652173913']
['7327.0', '3.0', '3.0', '-0.49168956084', '0.816326530612', '0.453514739229', '14580.51700680', '1538.072562358', '0.314081437763', '3201.005291005', '361.3852823028', '141.0688005886', '0.721573914693', '0.721573914693', '0.0', '187.0', '0.0', '328.7831737337', '-668.680403069', '4.807256235827', '7.128000625537', '10.04622361765', '13.62730806608', '0.464102564102', '0.407692307692', '0.369230769230', '0.353846153846']
== dir7341537327_CluRun1_Tet3_110510x.xls Sheet1 3 26
['7327.0', '3.0', '1.0', '1.0', '-0.59411250680', '0.816326530612', '0.498866213151', '1786.555555555', '549.2517006802', '1.546335106715', '647.3790566990', '19.41179662542', '34.83412322274', '1.948878400593', '1.903197387095', '0.169468317690', '940.0', '1.0', '1.632653061224', '8.144368858654', '16.35104492247', '34.99149659863', '1.622807017543', '1.603508771929', '1.545614035087', '1.431578947368']
['7327.0', '3.0', '2.0', '2.0', '-0.58688126431', '0.589569160997', '0.317460317460', '7762.804988662', '1019.954648526', '0.461432535816', '2175.102373061', '183.4773349385'
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/insp3.py <<'E'
import sys,re,collections; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np
from hvc import FS
np.set_printoptions(precision=4, suppress=True, linewidth=200, threshold=40)
c=collections.defaultdict(set)
for s in sorted(hvc.zip_keys()):
    for n in hvc.members(s):
        c[re.sub(r'\d+','#',n.split('/')[-1])].add(s)
for k,v in sorted(c.items()): print(k,len(v), sorted(v)[:3] if len(v)<6 else '')
for r in hvc.readme_table():
    if r['target']!='RA' or r['age']<=130: continue
    s,t,k=r['session'],r['tet'],r['clu']
    sess=hvc.load_session(s,False); T=sess['tets'][t]
    fs={n:p for n,p in T['files'].items()}
    x=np.sort(T['authors_spont'][k])/FS*1000
    f=fs.get(f'burst{k}.mat')
    print('##',s,t,k,'spktimes',x.size,'burst file',bool(f))
    if not f: continue
    d=hvc.read_mat(s,f)['dat']
    for i in range(d.shape[0]):
        dur=d[i,2].ravel(); rate=d[i,3].ravel(); n=np.round(rate*dur/1000)
        # find limit matching
        best=[]
        for lim in list(range(2,101)):
            b=[v for v in hvc.bursts(x/1000,lim)]
            if len(b)==len(dur) and np.allclose([ (v[-1]-v[0])*1000 for v in b],dur,atol=.06): best.append(lim)
        print(i,'bursts',len(dur),'limits matching',best[:1],best[-1:],'rate mean',np.mean(rate) if rate.size else None,'SD',np.std(rate,ddof=1) if rate.size>1 else None,'nspk',collections.Counter(n.tolist()))
E
$TMPDIR/venv/bin/python $TMPDIR/insp3.py
```

```
Ad_NegativeSpikeWidths.mat 1 ['9306']
Cluster#Antidromic#.eps 1 ['6216']
Cluster#Antidromic.eps 1 ['6216']
FinishedFiles.mat 29 
Juv_NegativeSpikeWidths.mat 1 ['9306']
Run-#Apr#-#-#-#.log 1 ['9616']
Run-#Apr#-#-#-#.mat 1 ['9616']
Run-#Aug#-#-#-#.log 2 ['5804', '6399']
Run-#Aug#-#-#-#.mat 2 ['5804', '6399']
Run-#Dec#-#-#-#.log 5 ['6293', '6741', '6803']
Run-#Dec#-#-#-#.mat 5 ['6293', '6741', '6803']
Run-#Feb#-#-#-#.log 3 ['1649', '6293', '6644']
Run-#Feb#-#-#-#.mat 3 ['1649', '6293', '6644']
Run-#Jan#-#-#-#.log 7 
Run-#Jan#-#-#-#.mat 7 
Run-#Mar#-#-#-#.log 2 ['6216', '6442']
Run-#Mar#-#-#-#.mat 2 ['6216', '6442']
Run-#May#-#-#-#.log 5 ['6035', '6077', '6813']
Run-#May#-#-#-#.mat 5 ['6035', '6077', '6813']
Run-#Oct#-#-#-#.log 1 ['1636']
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cache.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,'entries/day-2011')
import hvc
from concurrent.futures import ProcessPoolExecutor
tab=hvc.readme_table(); age={r['session']:r['age'] for r in tab}
E="1649 6091 6293 6399 6644 6741 6838 6871 7327 7626 8588 9306".split()
def f(s): return s,hvc.load_session(s,False)
if __name__=='__main__':
    t=time.time()
    with ProcessPoolExecutor(4) as p: d=dict(p.map(f,E))
    b={}
    for r in tab:
        if r['session'] in E and r['target']=='RA':
            s,t_,k=r['session'],r['tet'],r['clu']; T=d[s]['tets'][t_]
            b[(s,t_,k)]=hvc.read_mat(s,T['files'][f'burst{k}.mat'])['dat']
    pickle.dump((tab,d,b),open(os.environ['TMPDIR']+'/d.pkl','wb')); print(time.time()-t)
E
cat > $TMPDIR/b.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np
from hvc import FS
tab,d,b=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
hit=lambda m,s:'*' if abs(m-248)<=24.8 and abs(s-121)<=12.1 else ''
ms=lambda v:(np.mean(v),np.std(v,ddof=1))
src={'full':{u:hvc.spontaneous(d[u[0]])[u[1:]] for u in b},'spktimes':{u:np.sort(d[u[0]]['tets'][u[1]]['authors_spont'][u[2]])/FS for u in b}}
for nm,tr in src.items():
  for mn in (0,1):
    for lim in (5,10,20,50):
        R={k:{} for k in('n/T','(n-1)/T','1/isi')}
        for u,x in tr.items():
            if mn: x=x[np.r_[True,np.diff(x)*1000>=1]]
            B=hvc.bursts(x,lim)
            if B:
                R['n/T'][u]=[v.size/(v[-1]-v[0]) for v in B]; R['(n-1)/T'][u]=[(v.size-1)/(v[-1]-v[0]) for v in B]; R['1/isi'][u]=[1/g for v in B for g in np.diff(v)]
        print(nm,'min1ms' if mn else 'all',lim,'; '.join(f"{k} pool {ms(sum(q.values(),[]))[0]:.0f}+-{ms(sum(q.values(),[]))[1]:.0f}{hit(*ms(sum(q.values(),[])))} unit {ms([np.mean(v) for v in q.values()])[0]:.0f}+-{ms([np.mean(v) for v in q.values()])[1]:.0f}{hit(*ms([np.mean(v) for v in q.values()]))} med {np.median(sum(q.values(),[])):.0f} unitmed {ms([np.median(v) for v in q.values()])[0]:.0f}+-{ms([np.median(v) for v in q.values()])[1]:.0f}{hit(*ms([np.median(v) for v in q.values()]))}" for k,q in R.items()))
E
$TMPDIR/venv/bin/python $TMPDIR/cache.py && $TMPDIR/venv/bin/python $TMPDIR/b.py; date -u
```

```
18.134681940078735
full all 5 n/T pool 913+-3343 unit 852+-521 med 501 unitmed 553+-158; (n-1)/T pool 469+-1670 unit 437+-267 med 272 unitmed 285+-78; 1/isi pool 648+-2626 unit 558+-209 med 272 unitmed 282+-67
full all 10 n/T pool 519+-2244 unit 507+-376 med 323 unitmed 297+-45; (n-1)/T pool 273+-1121 unit 268+-201 med 176 unitmed 164+-35; 1/isi pool 350+-1687 unit 288+-140 med 182 unitmed 170+-42
full all 20 n/T pool 364+-1872 unit 427+-348 med 219 unitmed 255+-65; (n-1)/T pool 194+-936 unit 227+-185 med 123 unitmed 141+-43; 1/isi pool 251+-1360 unit 246+-133* med 134 unitmed 147+-50
full all 50 n/T pool 251+-1614 unit 373+-373 med 124 unitmed 221+-100; (n-1)/T pool 136+-807 unit 199+-199 med 71 unitmed 126+-58; 1/isi pool 182+-1129 unit 218+-152 med 84 unitmed 134+-63
full min1ms 5 n/T pool 630+-320 unit 565+-170 med 496 unitmed 528+-109; (n-1)/T pool 326+-154 unit 293+-83 med 266 unitmed 278+-65; 1/isi pool 318+-145 unit 292+-78 med 267 unitmed 276+-55
full min1ms 10 n/T pool 400+-266 unit 339+-81 med 323 unitmed 297+-45; (n-1)/T pool 213+-131 unit 183+-44 med 175 unitmed 163+-35; 1/isi pool 215+-126 unit 188+-45 med 181 unitmed 169+-42
full min1ms 20 n/T pool 281+-226 unit 279+-40 med 219 unitmed 255+-65; (n-1)/T pool 152+-114 unit 153+-30 med 121 unitmed 141+-42; 1/isi pool 164+-122 unit 162+-37 med 132 unitmed 147+-50
full min1ms 50 n/T pool 192+-202 unit 228+-81 med 124 unitmed 220+-100; (n-1)/T pool 106+-104 unit 127+-52 med 71 unitmed 126+-58; 1/isi pool 122+-118 unit 139+-56 med 84 unitmed 134+-63
spktimes all 5 n/T pool 916+-3352 unit 853+-521 med 504 unitmed 554+-157; (n-1)/T pool 470+-1675 unit 437+-267 med 272 unitmed 285+-78; 1/isi pool 652+-2639 unit 561+-211 med 272 unitmed 282+-67
spktimes all 10 n/T pool 522+-2256 unit 510+-374 med 323 unitmed 301+-46; (n-1)/T pool 275+-1127 unit 269+-201 med 178 unitmed 165+-35; 1/isi pool 352+-1695 unit 290+-140 med 182 unitmed 172+-42
spktimes all 20 n/T pool 365+-1882 unit 431+-345 med 219 unitmed 255+-65; (n-
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/old.py <<'E'
import sys; sys.path.insert(0,'entries/day-2011')
import hvc,re,numpy as np
from hvc import FS
np.set_printoptions(precision=3,suppress=True,linewidth=180)
for s,(t,k) in {'6741':(4,4),'6091':(3,3)}.items():
    S=hvc.load_session(s,False); print('##',s)
    for n in hvc.members(s):
        if 'OLD' in n or n.endswith('spikedata.mat'):
            m=hvc.read_mat(s,n); print(n,{a:(b.shape,b.ravel()[:4]) for a,b in m.items() if a[0]!='_'})
            for a,b in m.items():
                if a[0]=='_' or 'OLD' not in n: continue
                o=np.sort(b.ravel().astype(float)); new=S['tets'][t]['stim'].astype(float)
                near=np.array([o[np.abs(o-v).argmin()]-v for v in new])/FS*1000
                print(' n old',o.size,'new',new.size,'old-new ms',np.unique(near.round(2),return_counts=True))
                lat,c=hvc.latencies(S['tets'][t]['clusters'][k],o); v=lat[~np.isnan(lat)]; w=hvc.three_sd(lat,c); w=w[~np.isnan(w)]
                print(' latency from old: mean %.3f sd %.0f n%d; 3SD mean %.3f sd %.0f n%d'%(v.mean(),v.std(ddof=1)*1e3,v.size,w.mean(),w.std(ddof=1)*1e3,w.size))
E
cat > $TMPDIR/logs.py <<'E'
import sys; sys.path.insert(0,'entries/day-2011')
import hvc,re,collections
from concurrent.futures import ProcessPoolExecutor
def f(s):
    o=[]
    for n in hvc.members(s):
        if re.search(r'Run-.*\.log$',n):
            o+=re.findall(r'UseFeatures: (.*)',hvc.open_zip(s).read(n).decode('latin1'))
        if n.endswith('.clusters'):
            r=hvc.open_zip(s).read(n)
            if re.search(rb'(?i)l.?ratio|isolation|quality',r): o.append('Q:'+n)
    return s,o
if __name__=='__main__':
    c=collections.defaultdict(list)
    with ProcessPoolExecutor(3) as p:
        for s,o in p.map(f,sorted(hvc.zip_keys())):
            for x in set(o): c[x].append(s)
    for k,v in c.items(): print(k,v)
E
cat > $TMPDIR/cl.py <<'E'
import sys,io; sys.path.insert(0,'entries/day-2011')
import hvc
from scipy.io import loadmat
b='7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/'
for f in ('t7341537327-3.clusters','autodflts.mclust'):
    m=hvc.read_mat('7327',b+f)
    for k,v in m.items():
        if k[0]!='_': print(f,k,getattr(v,'shape',None),str(v)[:300].replace('\n',' '))
E
P=$TMPDIR/venv/bin/python; $P $TMPDIR/old.py >$TMPDIR/o1 2>&1 & P=$TMPDIR/venv/bin/python; $P $TMPDIR/logs.py >$TMPDIR/o2 2>&1 & $P $TMPDIR/cl.py >$TMPDIR/o3 2>&1 & wait; cat $TMPDIR/o1 $TMPDIR/o2 $TMPDIR/o3
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch"
}
```

```
## 6741
6741_O86_121709_Adult6741_X/dir7341246741_CluRun1_Tet2/stimOLDtimesOLD.mat {'stimtimes': ((49, 1), array([ 56757, 100863, 144969, 189075], dtype=int32))}
 n old 49 new 48 old-new ms (array([0.  , 0.68, 0.73, 0.86]), array([21, 11, 15,  1]))
 latency from old: mean 3.668 sd 366 n44; 3SD mean 3.465 sd 70 n29
## 6091
6091_O408_011811_6091Adult_X/dir7345216091_CluRun1_Tet1/stimOLDtimesOLD.mat {'stimtimes': ((40, 1), array([240745, 284851, 328957, 373063], dtype=int32))}
 n old 40 new 40 old-new ms (array([0.]), array([40]))
 latency from old: mean 3.380 sd 38 n15; 3SD mean 3.380 sd 38 n15
6091_O408_011811_6091Adult_X/dir7345216091_CluRun1_Tet3/spikedata.mat {'j': ((209, 32), array([ -0.564,   0.454,   0.272, 175.102])), 'a': ((172, 35), array([8588.   ,    1.   ,    1.   ,   -0.429]))}
{'energy'  'wavePC1'  'energyD1'}
 ['1636', '5804', '5846', '6015', '6035', '6077', '6091', '6216', '6293', '6399', '6442', '6693', '6722', '6813', '6838', '6978', '6997', '7393', '8588', '8926', '9616']
{'energy'  'wavePC1'  'energyD1'  'peak'}
 ['1649', '6644', '6741', '6871', '7327', '7626', '9306']
{'Energy'  'WavePC1'  'EnergyD1'}
 ['6803']
t7341537327-3.clusters MClust_Clusters (1, 3) [[MatlabObject([[(array(['Keep'], dtype='<U4'), array([], shape=(0, 0), dtype=object), array([], shape=(0, 0), dtype=object), array([], shape=(0, 0), dtype=object), array([], shape=(0, 0), dtype=object), array([], shape=(0, 0), dtype=object), array([], shape=(0, 0), dtype=object), array([], shape=(0
t7341537327-3.clusters MClust_Colors (59, 3) [[0.50196078 0.50196078 0.50196078]  [0.87058824 0.49019608 0.        ]  [0.74901961 0.         0.74901961]  [1.         0.69411765 0.39215686]  [0.54509804 0.82745098 0.99607843]  [0.50196078 0.         0.        ]  [0.         0.         0.        ]  [1.         0.50196078 0.50196078]  [0.        
autodflts.mclust MClust_Colors (64, 3) [[0.         0.         0.        ]  [0.         0.         1.        ]  [1.         0.         0.        ]  [0.       
[... 1 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/am-1/README.txt | grep -n "^6741\|^6091\|^9306\|^Session"
cat > $TMPDIR/o.py <<'E'
import os,pickle,sys; sys.path.insert(0,'entries/day-2011')
import hvc,numpy as np
from hvc import FS
tab,d,b=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
n=next(n for n in hvc.members('6741') if 'OLD' in n)
o=np.sort(hvc.read_mat('6741',n)['stimtimes'].ravel().astype(float))
x=d['6741']['tets'][4]['clusters'][4]
print('members',[n for n in hvc.members('6741') if 'OLD' in n or 'latency' in n])
for t,T in d['6741']['tets'].items():
    print(t,len(T['stim']),'identical to old:',np.isin(o,T['stim']).sum(), 'of',o.size)
for h in (0.5,0.8,1.0,1.3,1.6,2,2.5):
    l,c=hvc.latencies(x,o,centre=3.7,half=h); v=l[~np.isnan(l)]; print(h,v.size,v.mean().round(4),v.std(ddof=1).round(4),v.var(ddof=1).round(4))
E
$TMPDIR/venv/bin/python $TMPDIR/o.py
```

**Agent calls WebSearch**

```json
{
 "query": "Schmitzer-Torbert 2005 Quantitative measures of cluster quality L-ratio isolation distance feature space \"energy\" \"first principal component\" each channel eight-dimensional MClust"
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/st && cd $TMPDIR/st && curl -sL -m 40 -o st.pdf "http://redishlab.neuroscience.umn.edu/Papers/2005%20Schmitzer-Torbert%20et%20al%20Neuroscience%20CQ.pdf"; ls -l st.pdf; file st.pdf; which pdftotext || uv pip install -q --python $TMPDIR/venv/bin/python pymupdf; $TMPDIR/venv/bin/python -I -c "
import pymupdf,re
t=' '.join(p.get_text() for p in pymupdf.open('st.pdf')); t=re.sub(r'\s+',' ',t)
for m in re.finditer(r'eight.dimension|8.dimension|principal component',t): print('...',t[max(0,m.start()-250):m.end()+250],'\n')
" | head -60; cd - >/dev/null; grep -n -A7 "Schmitzer-Torbert N" paper/10.1152-jn.00468.2011.txt; sed -n 208,232p paper/10.1152-jn.00468.2011.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
p='entries/day-2011/reproduce_day_2011.ipynb'
nb=json.load(open(p)); C=nb['cells']
def get(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=get(i); assert s.count(a)==1,(i,s.count(a),a[:60]); put(i,s.replace(a,b))
def add(i,b): put(i,get(i).rstrip('\n')+'\n'+b.strip('\n'))

# README latency of 6741
add(10,'''
old_name = next(n for n in hvc.members("6741") if n.endswith("stimOLDtimesOLD.mat"))
old = np.sort(hvc.read_mat("6741", old_name)["stimtimes"].ravel().astype(float))
v = hvc.latencies(data["6741"]["tets"][4]["clusters"][4], old)[0]
v = v[~np.isnan(v)]
print(f"6741 T4C4 from the superseded stimulus times ({old_name.split('/')[-1]}, {old.size} stimuli, {np.isin(old, data['6741']['tets'][4]['stim']).sum()} of them",
      f"unchanged in stimtimes.mat): mean {v.mean():.3f} ms, SD {v.std(ddof=1) * 1000:.0f} us (n = {v.size}); README 3.67 ms, 37 us")
''')
rep(12,"latencies that the deposited spikes do not give, and stimuli","latencies that the deposited spikes do not give, and stimuli")
rep(12,"## Cluster quality of every unit","""The README's 3.67 ms for the HVCX of session 6741 is the mean from an older set of stimulus times left in the folder
(`stimOLDtimesOLD.mat`), later replaced. The SD from those times is about 366 us, and the README prints 37, so the printed SD looks like
0.366 ms with a misplaced decimal point.

## Cluster quality of every unit""")
rep(12,"It does not say which of them enter the two measures. The variant uses energy and the\ncomponent only (eight, or six).",
"""It does not say which of them enter the two measures; its "12 dimensions" belong to the visual criterion. The variant uses energy and the
component only (eight, or six). It is the feature space of a paper the Methods cite for the measures: Schmitzer-Torbert et al. (2005),
doi:10.1016/j.neuroscience.2004.09.066, compute both on "eight feature quantities (four tetrode channels, two features)", energy and first
component of the energy-normalized waveform, and recommend them for published values. The claims file sets the twelve and
treats a smaller set as a variant, so the twelve decide the outcomes here, and every result that depends on the choice is shown for both. The
deposited `Toolbox.zip` holds no code for the two measures (it calls a modified MClust that is not included).""")
rep(14,"  T4C4 of session 6741 has no list and takes the 3 SD window.","  T4C4 of session 6741 has no list and takes the 3 SD window; it gives 4.19 ms and 51 us, not the README's 3.67 ms and 37 us.")
add(15,'''
def fell_back(us, epoch):
    """Units whose epoch has under ten trials, so that `summary` uses both epochs for them."""
    n = {u: np.isfinite(lat[u][0]["listed"][lat[u][1] if epoch == "begin" else ~lat[u][1]]).sum() for u in us}
    return [u[0] for u, k in n.items() if k < 10]


for t in ident:
    print(f"HVC{t}, sessions whose epoch has under ten listed trials and falls back on both epochs:", {e: fell_back(ident[t], e) for e in ("begin", "end")})
''')
rep(17,'''print("\\nReading (b), a unit above 125 us kept when a collision test succeeds, changes nothing: units with collision")
print("trials are", [(u, lat[u][2]) for us in ident.values() for u in us if lat[u][2]], "(unit, trials)")
''','''print("\\nReading (b), a unit above 125 us kept when its collision test succeeds (no antidromic spike within 1.6 ms of the latency in any collision trial):")
collision_ok = {}
for u in ident["X"] + ident["RA"]:
    if lat[u][2]:
        t = data[u[0]]["tets"][u[1]]
        ref = onsets[u[0]][[np.abs(data[u[0]]["stim"] - v).argmin() for v in t["stim"]]]
        col = hvc.collided(t["clusters"][u[2]], ref, 2.0)
        v, _ = hvc.latencies(t["clusters"][u[2]], t["stim"][col].astype(float), centre=np.nanmedian(lat[u][0]["band"]))
        collision_ok[u] = not np.isfinite(v).any()
        print(f"   {u[0]} T{u[1]}C{u[2]}: {col.sum()} collision trials, antidromic spike in {np.isfinite(v).sum()}")
for feat in ("pass12", "pass8"):
    for reading in READINGS:
        keep = {t: [u for u in us if flag.loc[u, feat] and (summary([u], reading)[0, 1] * 1000 < hvc.VARIABILITY_MAX_US or collision_ok.get(u, False))] for t, us in ident.items()}
        print(f"   (b) on {feat[4:]:>2} features, {READINGS[reading]:8s}: {len(keep['X']) + len(keep['RA'])} units, {len(keep['X'])} HVCX, {len(keep['RA'])} HVCRA, {len({bird[u[0]] for us in keep.values() for u in us})} animals")
''')
# fig 4
add(23,'''
print("channels of tetrode 4 in filestats4.mat (from 1):", t["channels"].tolist(), "; read here (from 0):", TRIODE, "; same:", [c - 1 for c in t["channels"][:3]] == TRIODE)
print("\\nCrossings in the bursts away from a sorted spike, judged unlike the unit (time after the first spike, r, size):")
for thr_name, thr in (("4 SD", 4 * sd), ("authors' thresholds", deposited)):
    for b, (a, _), seg in zip(long_bursts, extra[1:], passes[BURST_SESSION][2][1:]):
        seg, spikes, unlike = seg[:, TRIODE], np.round(b * FS).astype(int) - a, []
        for g in crossings(seg, thr):
            if spikes[0] - 66 <= g[0] <= spikes[-1] + 66:
                (r, size), at = max((match(clean(seg[i - 9:i + 13].T)), i) for i in range(g[0] - 12, g[-1] + 13))
                if np.abs(spikes - at).min() > 5:
                    unlike.append((round((at - spikes[0]) / FS * 1000, 2), round(float(r), 2), round(float(size), 2)))
        print(f"   {thr_name:19s} {b[0]:7.2f} s: {unlike}")
other = hvc.spontaneous(data["7626"])[(3, 1)]
print("The bird's other session, 7626 T3C1: bursts of at least four spikes with intervals up to 10 ms:", sum(b.size >= 4 for b in hvc.bursts(other, 10.0)))
''')
# burst rate
add(25,'''
print("\\nThe authors' own burst files (burst<k>.mat), four rows per unit. Interval limit (ms) that gives exactly their burst durations from `spktimes`:")
own_bursts = {}
for u in ident["RA"]:
    t = data[u[0]]["tets"][u[1]]
    rows4 = hvc.read_mat(u[0], t["files"][f"burst{u[2]}.mat"], ["dat"])["dat"]
    x = np.sort(t["authors_spont"][u[2]]) / FS
    fits = []
    for i in range(4):
        dur = rows4[i, 2].ravel()
        made = [(k, [(v[-1] - v[0]) * 1000 for v in hvc.bursts(x, k)]) for k in (5, 10, 20, 50)]
        fits.append([k for k, m in made if len(m) == dur.size and np.allclose(m, dur, atol=0.06)] if dur.size else "no burst")
        if dur.size:
            own_bursts.setdefault(i, {})[u] = rows4[i, 3].ravel()
    print(f"   {u[0]} T{u[1]}C{u[2]}: {fits}")
print("Their rate is spikes over burst duration. Mean and SD, pooled and over units:")
for i, k in enumerate((5, 10, 20, 50)):
    v = own_bursts[i]
    pool, by_unit = np.concatenate(list(v.values())), [a.mean() for a in v.values()]
    print(f"   {k:2d} ms: pooled {pool.mean():.0f} +/- {pool.std(ddof=1):.0f}, units {np.mean(by_unit):.0f} +/- {np.std(by_unit, ddof=1):.0f};",
          "both match:", hit(pool.mean(), pool.std(ddof=1)), hit(np.mean(by_unit), np.std(by_unit, ddof=1)))
print("The criterion's rates at the authors' two wider limits:")
for limit in (20, 50):
    for m0 in (0.0, 1.0):
        got, n, k = burst_rates(limit, m0)
        print(f"   {limit} ms, {'intervals under 1 ms dropped' if m0 else 'all intervals'}:", "; ".join(f"{r[:4].strip()}{r[-7:].strip()} {m:.0f} +/- {s:.0f}{' *' if hit(m, s) else ''}" for r, (m, s) in got.items()))
''')
# variability
add(33,'''
for u in ident["X"]:
    vline(f"(a) listed, five, no {u[0]}", summary([v for v in ident["X"] if v != u], "listed")[:, 1], summary(ident["RA"], "listed")[:, 1])
fixed = dict(sds)
fixed[("6741", 4, 4)] = 0.366
vline("README, 6741 at 366 us", *(np.array([fixed[u] for u in ident[t]]) for t in ("X", "RA")))
''')
# early spikes
add(37,'''
early4 = driven & ~groups["antidromic"]
flat = lambda w: (w - np.median(w[:, :, :6], axis=2, keepdims=True))[:, :, :40].reshape(len(w), -1)
ref_w = medians["spontaneous"][:, :40].ravel()
r_of = lambda w: np.array([np.corrcoef(v, ref_w)[0, 1] for v in flat(w)])
size_of = lambda w: flat(w) @ ref_w / (ref_w @ ref_w)
prior = [round(float((q - x[x < q].max()) / FS * 1000), 2) for q in x[early4]]
print("\\nThe four spikes at 5.4 to 6.3 ms in collision trials, against the spontaneous median: r", r_of(long[early4]).round(2), ", size", size_of(long[early4]).round(2),
      "; time since the unit's previous spike (ms):", prior)
print("5th percentile of single spontaneous spikes: r %.2f, size %.2f" % (np.percentile(r_of(long[groups["spontaneous"]]), 5), np.percentile(size_of(long[groups["spontaneous"]]), 5)))
fig, axes = plt.subplots(1, 4, figsize=(12, 2.6), sharey=True)
for c, ax in enumerate(axes):
    ax.plot(np.arange(40) / FS * 1000, flat(long[early4]).reshape(-1, 4, 40)[:, c].T, color="tab:orange", lw=0.8)
    ax.plot(np.arange(40) / FS * 1000, medians["spontaneous"][c, :40], color="black", lw=2)
    ax.set(xlabel="ms", title=f"channel {c + 1}")
axes[0].set_ylabel("mV, amplified")
fig.suptitle("Four early spikes in collision trials (orange) and the spontaneous median (black)", y=1.08)
plt.show()
print("plotted range (mV):", flat(long[early4]).min().round(), "to", flat(long[early4]).max().round())
''')
# fig 9
rep(45,"longest=False, n_shuffle=100, sample=None):","longest=False, n_shuffle=100, sample=None, single=False):")
rep(45,"sp, free = hvc.spontaneous(d, longest), hvc.stim_free(d, longest)\n","sp, free = hvc.spontaneous(d, longest), hvc.stim_free(d, longest)\n        if single:                        # drop a spike within 1 ms of the one before it\n            sp = {v: o[np.r_[True, np.diff(o) >= 0.001]] if o.size else o for v, o in sp.items()}\n")
rep(45,'''        todo["late adult''','''        for u in ident["X"]:
            if u[0] != "6293":
                todo[f"without {u[0]}"] = dict(sample=[v for v in ident["X"] if v != u])
        todo["late adult''')
rep(45,'"other units that pass on 12 features": dict(choose=lambda s, v: (s, *v) in good)}','"other units that pass on 12 features": dict(choose=lambda s, v: (s, *v) in good),\n            "without spikes under 1 ms after the last": dict(single=True)}')
rep(45,'''        print(f"      {s} {bird[s]:6s} {len(v):3d} {np.median(v[:, 0]):.4f} {np.median(v[:, 1]):.4f} {np.sum(v[:, 0] > v[:, 1])}")
''','''        print(f"      {s} {bird[s]:6s} {len(v):3d} {np.median(v[:, 0]):.4f} {np.median(v[:, 1]):.4f} {np.sum(v[:, 0] > v[:, 1])}")
    diff = [np.mean(np.array(v)[:, 0] - np.array(v)[:, 1]) for v in by.values()]
    print(f"   one value per projection neuron (mean over its pairs, recorded minus shuffled): positive in {sum(np.array(diff) > 0)} of {len(diff)}, Wilcoxon P = {wilcoxon(diff).pvalue:.3f} (n = {len(diff)})")
''')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
h='entries/day-2011/hvc.py'; s=open(h).read()
e="""- `listed`, `three_sd`: which driven spikes a latency is taken over. The paper does not say; the
  notebook runs four readings and adopts the authors' own lists of trials (an assumption).
"""
assert s.count(e)==4; s=s.replace(e*4,e)
a="""in volts, sign inverted
  (Toolbox/prep4Clust.m: `dat=-dat`, "biggest spikes are usually downward deflecting")."""
assert a in s; s=s.replace(a,"""in volts, with the sign of
  the raw trace (the notebook checks this; Toolbox/prep4Clust.m inverts the trace only to detect).
- `burst<k>.mat`: `dat`, the authors' burst measures at interval limits of 5, 10, 20 and 50 ms (rows).""")
open(h,'w').write(s)
E
git diff --stat; python3 $TMPDIR/edit.py && git diff --stat; tail -c 50 entries/day-2011/reproduce_day_2011.ipynb | xxd | tail -2; date -u; (time python tools/entry.py all entries/day-2011) 2>&1 | tail -25; date -u
```

```
entries/day-2011/hvc.py                   |  11 +--
 entries/day-2011/reproduce_day_2011.ipynb | 129 +++++++++++++++++++++++++++---
 2 files changed, 119 insertions(+), 21 deletions(-)
00000020: 6f72 6d61 745f 6d69 6e6f 7222 3a20 350a  ormat_minor": 5.
00000030: 7d0a                                     }.
Tue Dec 22 23:15:22 UTC 2026
Installed kernelspec registry-day-2011 in executed/day-2011/.venv/share/jupyter/kernels/registry-day-2011
0 error(s)
pass  reproduce_day_2011.ipynb  (259 s)

real	4m32.823s
user	3m17.614s
sys	0m20.872s
Tue Dec 22 23:19:54 UTC 2026
[This command modified 1 file you've previously read: entries/day-2011/hvc.py. Call Read before editing.]
```

**Agent**

The notebook ran clean. Next, the new numbers.

**Agent calls Bash**

```bash
cat > $TMPDIR/out.py <<'E'
import json,difflib
def f(p):
    nb=json.load(open(p)); return {i:''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if o['output_type']=='stream') for i,c in enumerate(nb['cells'])}
n=f('executed/day-2011/reproduce_day_2011.ipynb')
import os
for i in (10,15,17,23,25,33,37,46,48): 
    t=n[i].splitlines()
    print(f'##### {i}'); print('\n'.join(t if i in(17,) else t[{10:-2,15:-3,23:16,25:28,33:-9,37:-8,46:-24,48:-16}[i]:]))
old=open(os.environ['TMPDIR']+'/out.txt').read()
for i in n:
    for l in n[i].splitlines():
        if i in (19,21,27,29,31,35,39,41,43,50,13,8,9) and l.strip() and l.strip() not in old: print('NEW',i,l)
E
python3 $TMPDIR/out.py
```

```
##### 10
Zip names whose date is not the recording date: [('am-1/6293_O236_122010_Adult6293pair.zip', '2010-12-14')]
6741 T4C4 from the superseded stimulus times (stimOLDtimesOLD.mat, 49 stimuli, 21 of them unchanged in stimtimes.mat): mean 3.668 ms, SD 366 us (n = 44); README 3.67 ms, 37 us
##### 15
   9306 O-593 T1C6      X  4.80/89       18           0  4.80/89 (n14)  4.80/89 (n14)  4.80/89 (n14)  4.94/90 (n14)  4.80/89 (n14)             n0
HVCX, sessions whose epoch has under ten listed trials and falls back on both epochs: {'begin': ['6091'], 'end': ['6741', '9306']}
HVCRA, sessions whose epoch has under ten listed trials and falls back on both epochs: {'begin': ['7626'], 'end': ['6293', '6871', '7626']}
##### 17
Expected: 12 units, 5 HVCX, 7 HVCRA, 9 animals

quality on 12 features, latencies listed  : 13 units, 6 HVCX, 7 HVCRA, 9 animals, 12 sessions; left out: []
quality on 12 features, latencies band    : 11 units, 5 HVCX, 6 HVCRA, 7 animals, 10 sessions; left out: ['6741 T4C4', '8588 T4C1']
quality on 12 features, latencies 3 SD    : 13 units, 6 HVCX, 7 HVCRA, 9 animals, 12 sessions; left out: []
quality on 12 features, latencies artefact: 13 units, 6 HVCX, 7 HVCRA, 9 animals, 12 sessions; left out: []
quality on  8 features, latencies listed  : 12 units, 5 HVCX, 7 HVCRA, 9 animals, 12 sessions; left out: ['6293 T3C1']
quality on  8 features, latencies band    : 10 units, 4 HVCX, 6 HVCRA, 7 animals, 10 sessions; left out: ['6293 T3C1', '6741 T4C4', '8588 T4C1']
quality on  8 features, latencies 3 SD    : 12 units, 5 HVCX, 7 HVCRA, 9 animals, 12 sessions; left out: ['6293 T3C1']
quality on  8 features, latencies artefact: 12 units, 5 HVCX, 7 HVCRA, 9 animals, 12 sessions; left out: ['6293 T3C1']

Reading (b), a unit above 125 us kept when its collision test succeeds (no antidromic spike within 1.6 ms of the latency in any collision trial):
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 385,404p attempts/adams-2017-01.yaml; head -40 questions/adams-2017.yaml; grep -n '"verifications"' -A60 schemas/attempt*.json | head -110; ls schemas; python3 - <<'E'
import yaml
s=open('attempts/day-2011-01.yaml').read(); d=yaml.safe_load(s)
o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
print(o==s, len(d['findings']))
import difflib
print(sum(1 for l in difflib.unified_diff(s.splitlines(),o.splitlines()) if l[0] in '+-'))
for i,f in enumerate(d['findings'],1): print(i,f['kind'],f.get('severity'),f['statement'][:80])
E
```

```
and its de-novo set alone 14 PD, against the paper's 12 and 38.
- kind: other
  about: paper
  statement: The Welch ANOVAs of Figs 7 and 9 compare P_PD between groups that, in the Group A
    text, are the predicted classes, cut from P_PD itself at 0.5. Such a test gives a large F
    whatever the features; on random features the notebook's pipeline gives p < 0.01 in 118 of 120
    Group A readings and in all 20 Group B draws grouped this way. It says nothing about PD unless
    every participant is classified correctly, and in Group B, where the paper's classification is
    not perfect (11 of 12 PD, 36 of 38 controls), the Fig 9 legend labels the groups PD and non-PD,
    so which grouping the F of 57.80 used is not clear.
verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
    transcripts/adams-2017/verifier-1-report.md.
  results:
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import json,yaml,re
p='entries/day-2011/reproduce_day_2011.ipynb'
nb=json.load(open(p)); C=nb['cells']
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a[:70]); C[i]['source']=s.replace(a,b).splitlines(True)
def add(i,b): C[i]['source']=(''.join(C[i]['source']).rstrip('\n')+'\n'+b.strip('\n')).splitlines(True)
rep(18,"The paper does\nnot say which features enter the measure. The twelve it lists are adopted. The 8-feature reading would also take out the\n9.9-ms unit that the paper's own latency range needs.",
"""The paper does
not say which features enter the measure. The eight are those of the method paper it cites, but the twelve it lists are kept, as the
claims file sets them. The 8-feature reading also takes out the 9.9-ms unit that the paper's own latency range needs (the longest HVCX
latency is then 4.89 ms, below), so neither set gives both the paper's sample and its latencies.""")
rep(18,"some of their stimulus times are marked late, and 11 remain.","""some of their stimulus times are marked late, and 11 remain. Keeping a unit above 125 us when its collision test succeeds changes none of
these counts: 6741 T4C4 has one collision trial, and it holds a spike at the antidromic latency. With the later adult sessions the count is
19 units from 12 animals.""")
rep(22,"**Result: partially reproduced, for both claims.** Each session holds","**Result: not reproduced, for both claims.** The criterion asks for an identified neuron and exactly 15 units, and the count fails in both. Each session holds")
rep(23,"(round((at - spikes[0]) / FS * 1000, 2), round(float(r), 2)","(round(float((at - spikes[0]) / FS * 1000), 2), round(float(r), 2)")
rep(24,"The rule for \"the\nunit's waveform\" is a choice made here.","""The rule for "the
unit's waveform" is a choice made here. The crossings it judged unlike the unit are listed. In the burst at 554.65 s none correlates
above 0.55 with the unit's waveform. Over all four bursts, one correlates as well as the rule asks (0.73, at 750.72 s) but at 0.22 of the
unit's size; it could be a strongly attenuated spike only if amplitude fell that far within a burst. The bird's other session has no burst of four spikes.""")
rep(26,"so neither is evidence. The data are consistent with the paper's rate, no more.","""so neither is evidence. The authors' own burst files, deposited with the clusters, use four limits, 5, 10, 20 and 50 ms (their burst
durations are matched exactly), and a rate of spikes over duration. That rate matches the paper at none of them. Of the criterion's rates at
the two wider limits, one matches: at 20 ms, per interval averaged over units, 246 +/- 133 Hz, at the edge of the tolerance and only with the double detections
kept (162 +/- 37 without them). The files do not say which limit the paper used, so the block stands.""")
rep(30,"collision trials the unit has a spike at 5.4 to 6.3 ms, before both windows.","""collision trials the unit has a spike at 5.4 to 6.3 ms, before both windows. Their waveforms are shown under fig6c. They come 7.1 to 7.9 ms after the
triggering spike, an interval this unit also has within its spontaneous bursts, so they may be the next spike of a burst; the data do not settle it.""")
rep(32,"6091 (the shortest) or of 6293 (the longest).","""6091 (the shortest) or of 6293 (the longest). In the `begin` and `end` lines, a unit with under ten trials in that epoch uses both epochs; these units are
listed under the latency table (6091 and 7626 at the beginning; 6741, 9306, 6293, 6871 and 7626 at the end).""")
rep(34,"The\nREADME's own values give the paper's numbers.","""With five HVCX, all four values match when 6399, 6741, 6838 or 9306
is left out, and the HVCX SD fails (0.0273) when 6091 or 6293 is. The
README's own values give the paper's numbers, but only with the 37 us it prints for 6741: with the 366 us that its stimulus
times give, HVCX is 0.133 +/- 0.118 ms. The paper's HVCX variability may therefore rest on that misprint. The epoch lines use both epochs for
units with under ten trials in one.""")
rep(36,"This one shows that the cluster is the figure's and that the paper's measures very likely\nleft out the derivative of energy.","""This one shows that the cluster is the figure's and that the paper's measures very likely
left out the derivative of energy, as the method paper it cites does (Schmitzer-Torbert et al. 2005). Whether the criterion should name
that set is asked of a reader (`questions/day-2011.yaml`).""")
rep(38,"latency and four earlier ones that fall in collision trials.","""latency and four earlier ones that fall in collision trials. Of those four, one (r 0.95, size 1.48) correlates with the spontaneous median as well as
95% of single spontaneous spikes do (r 0.90); two are close (0.88 and 0.83, at about full size) and one is not (0.62, at 0.68 of the size).""")
rep(40,"The\ncriterion asks for them to lie within the cloud.","""49% are within the spontaneous range on all three axes. The
criterion asks for them to lie within the cloud and gives no share that would do; with 31% of them outside its farthest spike and half outside its range, they
are at its edge, so the claim holds in part.""")
rep(47,"It holds with the longest stretch only,","""It holds in all eight readings when any one HVCX is left out, 6741 (the strongest) included (73 pairs, 0.0035 against 0.0012, P = 9.2e-04). Any five of
the six give 63 to 73 pairs, not the paper's 86. Pairs that share a projection neuron are not independent, as in the paper's own test; with one value per
HVCX the recorded mean is higher in 6 of 6 (P = 0.031, the least possible with six). It also holds without double detections, with the longest stretch only,""")
rep(49,"The paper has 43\npairs,","With one value per HVCRA the\nrecorded mean is higher in 6 of 7 (P = 0.031). Removing double detections changes nothing. The paper has 43\npairs,")
for t in ("fig2-hvcx-ensemble","fig3-hvcra-ensemble"): rep(51,f"| {t} | partially reproduced |",f"| {t} | not reproduced |")
rep(51,"- The README's latency for the HVCX of session 6741 (3.67 ms) cannot be obtained from its spikes (4.17 ms).","""- The README's latency for the HVCX of session 6741 (3.67 ms) comes from superseded stimulus times; the current ones give 4.17 ms. Its SD is
  printed as 37 us where those times give 366.""")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
r='entries/day-2011/README.md'; s=open(r).read()
for t in ("fig2-hvcx-ensemble","fig3-hvcra-ensemble"):
    assert f"| {t} | partially reproduced |" in s; s=s.replace(f"| {t} | partially reproduced |",f"| {t} | not reproduced |")
open(r,'w').write(s)

a='attempts/day-2011-01.yaml'; d=yaml.safe_load(open(a)); O={o['claim']:o for o in d['outcomes']}
def sub(k,x,y):
    n=O[k]['notes']; assert n.count(x)==1,(k,x); O[k]['notes']=n.replace(x,y)
def ap(k,y): O[k]['notes']=O[k]['notes'].rstrip()+' '+y
CIT="Schmitzer-Torbert et al. (2005), doi:10.1016/j.neuroscience.2004.09.066, which the Methods cite for the measures"
for o in d['outcomes']:
    for i,v in enumerate(o.get('deviations',[])):
        if v.startswith('The paper does not say which features'):
            o['deviations'][i]=v+f' Those eight are the feature space of {CIT}; the claims file treats a smaller set as a variant.'
sub('results-final-sample','so it is not adopted here.','so neither set gives both the sample and the latencies (longest HVCX 4.89 ms on eight). The eight are the feature space of the method paper cited for the measures; the twelve are kept, as the claims file sets them.')
sub('results-final-sample','A successful collision test (reading b) changes nothing.','Reading (b) gives the same counts in every case; the only collision trial of 6741 T4C4 holds a spike at the antidromic latency.')
sub('results-final-sample','there are 19 units.','there are 19 units from 12 animals.')
for k in('fig2-hvcx-ensemble','fig3-hvcra-ensemble'):
    O[k]['outcome']='not_reproduced'; ap(k,'The identified neuron is there, but the criterion requires exactly 15 units and names no partial outcome.')
ap('fig4-hvcra-burst-captured',"Of the crossings judged unlike the unit, none in the burst at 554.65 s correlates above 0.55 with its waveform; over the four bursts one reaches 0.73, at 0.22 of the unit's size. The bird's other session (7626) has no burst of four spikes.")
sub('results-hvcra-burst-rate','Question for the authors:',"The authors' deposited burst files use limits of 5, 10, 20 and 50 ms and spikes over duration, which matches at none (for example 522 +/- 2256 pooled and 510 +/- 374 over units at 10 ms). Of the criterion's rates at 20 and 50 ms, one matches, per interval over units at 20 ms (246 +/- 133), only with double detections kept (162 +/- 37 without). Question for the authors:")
ap('fig5b-collision',"They come 7.1 to 7.9 ms after the triggering spike and may be the next spike of a burst; three of the four resemble the unit's waveform (r 0.83 to 0.95), one less so (0.62).")
ap('results-latency-variability',"Leaving one HVCX out keeps the match without 6399, 6741, 6838 or 9306, and not without 6091 or 6293 (SD 0.0273). The README's 37 us for 6741 is likely a misprint of 366 us, the SD from the superseded stimulus times that give its 3.67 ms; with 366 us its values give HVCX 0.133 +/- 0.118, so the paper's figure may rest on the misprint.")
sub('results-latency-variability','at least the HVCX SD is out of tolerance.','at least the HVCX SD is out of tolerance. In the epoch readings 6091 (first), 6741 and 9306 (last) and, among HVCRA, 7626 (both), 6293 and 6871 (last) have under ten trials and use both epochs.')
sub('fig6ab-hvcra-cluster-isolated','Question for the authors:',f'They are the feature space of {CIT}; a reader is asked whether the criterion should name it (questions/day-2011.yaml). Question for the authors:')
sub('fig6d-coclustering','which holds\n    in part.' if 'which holds\n    in part.' in O['fig6d-coclustering']['notes'] else 'which holds in part.','without a threshold. With 31% of the antidromic spikes beyond the farthest spontaneous one and 49% within the spontaneous range on all three axes, it holds in part.')
ap('fig9c-hvcx-conditional-probability','All eight readings hold with any one HVCX left out (63 to 73 pairs; without 6741, 0.0035 against 0.0012, P = 9.2e-4) and without spikes under 1 ms after the last. Pairs that share an HVCX are not independent; with one value per HVCX the recorded mean is higher in 6 of 6 (P = 0.031).')
ap('fig9d-hvcra-conditional-probability','They also hold without spikes under 1 ms after the last. With one value per HVCRA the recorded mean is higher in 6 of 7 (P = 0.031).')
F=d['findings']
x='Its deposited spikes give a median of 4.17 ms, and no per-trial list is on file.'
assert x in F[4]['statement']
F[4]['statement']=F[4]['statement'].replace(x,x+' The 3.67 ms comes from superseded stimulus times left in the tetrode 2 folder (stimOLDtimesOLD.mat), which give 3.668 ms and an SD of 366 us, so the printed 37 us looks like a misplaced decimal point.')
F[8]['statement']+=f' The eight are the feature space of {CIT}. On them the sample is the reported 12 units, but the 9.9 ms HVCX of the reported latency range fails (L-ratio 0.103).'
F[9]['statement']+=" The authors' deposited burst files hold four limits, 5, 10, 20 and 50 ms. Which was used?"
F.append(dict(kind='paper_inconsistency',statement="The reported HVCX latency variability (0.078 +/- 0.035 ms) is what the data set's README values give when session 6741 has 37 us. The stimulus times behind that README row give 366 us, with which the values are 0.133 +/- 0.118 ms and the unit fails the paper's 125 us limit. With the corrected stimulus times on file the unit has 51 us. Was 37 us a misprint, and which value entered the paper?"))

rows={}
for l in open('transcripts/day-2011/verifier-1-report.md').read().split('## B.')[0].splitlines():
    m=re.match(r'\| ([a-z0-9-]+) \| ([^|]+) \| (.+) \|$',l)
    if m and m[1]!='Claim': rows[m[1]]=(m[2],m[3])
assert set(rows)==set(O),set(O)^set(rows)
P={ # problems quoted from section B
'results-final-sample':" (Problem 1) Only that variant yields 12 units with 5 HVCX, so it cannot carry a \"reproduced\" for results-final-sample. (Problem 8) Cell 17 says reading (b), the collision test, \"changes nothing\". That was not tested.",
'results-latency-variability':" (Problem 2) `listed` is an assumption, and results-latency-variability depends on it. It is reasonable. 6741 T4C4 has no list and silently takes the 3 SD window. (Problem 4) No five-unit HVCX variability is shown.",
'fig6d-coclustering':" (Problem 3) The \"within the cloud\" test for fig6d has no stated threshold.",
'fig5b-collision':" (Problem 9) Four collision trials have a spike of the unit at 5.44 to 6.30 ms, just below the window's lower edge of 6.49 ms. They are printed but not explained.",
'results-hvcra-burst-rate':" (Problem 10) Intervals of 0.05 ms (one sample) are double detections. They inflate the named readings and are removed only in the variant.",
'fig4-hvcra-burst-captured':" (Problem 11) A strongly attenuated burst spike would not be flagged. The other R-757 session (7626) was not examined.",
'fig9c-hvcx-conditional-probability':" (Problem 5) Any five of these units give 63 to 73 pairs, outside 86 ± 8.6. (Problem 6) The HVCX effect is uneven across sessions. Pairs sharing one projection neuron are treated as independent. This follows the paper, but it overstates the evidence.",
}
R={
'results-final-sample':"Outcome unchanged. The 8-feature reading stays a reading that does not decide. The eight features turn out to be those of the method paper cited for the measures, and the notebook and notes say so, with the conflict with the latency range. Reading (b) is now run for every case and gives the same counts; the single collision trial of 6741 T4C4 holds a spike at the antidromic latency. The restriction to sessions recorded before acceptance (Problem 7) was already a deviation; the notes now give the 19 units and 12 animals without it.",
'fig2-hvcx-ensemble':"Changed from partially_reproduced to not_reproduced. The criterion is a count with zero tolerance and names no partial outcome.",
'fig3-hvcra-ensemble':"Changed from partially_reproduced to not_reproduced, for the same reason as fig2-hvcx-ensemble.",
'fig4-hvcra-burst-captured':"Outcome unchanged, still marked as resting on the waveform rule. The notebook now prints the channels of tetrode 4 beside those read (the same), and r and size of every crossing judged unlike the unit. One near miss (r 0.73, size 0.22) is in the burst at 750.72 s, none in the one at 554.65 s. Session 7626 has no burst of four spikes.",
'results-hvcra-burst-rate':"Still blocked. Added the authors' deposited burst files, which use limits of 5, 10, 20 and 50 ms and do not settle which the paper used, and the criterion's rates at the two wider limits, with and without double detections.",
'fig5b-collision':"Outcome unchanged. The waveforms of the four spikes are drawn on the unit's median, with r, size and the time since the triggering spike (7.1 to 7.9 ms). Three resemble the unit; they may be the next spike of a burst, which the data do not settle.",
'results-latency-hvcx':"Outcome unchanged. The units whose epoch falls back on all trials (Problem 12) are now printed.",
'results-latency-hvcra':"Outcome unchanged. The units whose epoch falls back on all trials (Problem 12) are now printed.",
'results-latency-variability':"Outcome unchanged. Added the leave-one-out lines, which agree with the verifier's, and the statement that 6741 T4C4 takes the 3 SD window and does not give the README values. The README's 3.67 ms is traced to superseded stimulus times, whose SD is 366 us and not 37; the notes and a new finding say what this means for the paper's value.",
'fig6ab-hvcra-cluster-isolated':"Outcome unchanged. Toolbox.zip was opened: it holds no code for the two measures. The method paper the Methods cite uses the eight features, so a reader is asked whether the criterion should name them.",
'fig6d-coclustering':"The outcome was already partially_reproduced. The result now says that the criterion gives no threshold and why the numbers are read as partial.",
'fig6c-waveforms-similar':"Outcome unchanged. The four early spikes among the printed 53 are now drawn and compared with the unit.",
'fig9c-hvcx-conditional-probability':"Outcome unchanged. Added every leave-one-out, without 6741 included (all eight readings hold, P = 9.2e-4), a variant without double detections, and a test with one value per HVCX (6 of 6 higher, P = 0.031).",
'fig9d-hvcra-conditional-probability':"Outcome unchanged. Added a variant without double detections and a test with one value per HVCRA (6 of 7 higher, P = 0.031).",
}
res=[]
for o in d['outcomes']:
    k=o['claim']; oc,re_=rows[k]
    v=next(x for x in('partially_reproduced','not_reproduced','reproduced','blocked') if oc.startswith(x))
    res.append(dict(claim=k,agrees=k not in('fig2-hvcx-ensemble','fig3-hvcra-ensemble'),outcome=v,reason=re_+P.get(k,''),response=R.get(k,'No change.')))
    assert v==o['outcome'],k
d['verifications']=[dict(date='2026-12-22',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module hvc.py and the claims file, with the paper. The verifier checked helper functions on synthetic inputs and did not re-run the notebook. Its cell numbers are those of that copy. Its report is transcripts/day-2011/verifier-1-report.md.',results=res)]
yaml.safe_dump(d,open(a,'w'),sort_keys=False,allow_unicode=True,width=100)
q=dict(paper='doi:10.1152/jn.00468.2011',dataset='crcns:am-1',questions=[dict(claim='fig6ab-hvcra-cluster-isolated',asked='2026-12-22',
 question='The criterion computes L-ratio and isolation distance on all 12 features and lets a smaller set be shown only as a variant, "as the paper names none". The Methods attach "12" to the fourth criterion, visual separation, and cite Schmitzer-Torbert et al. (2005) for the two measures. That paper computes them on eight features, energy and first principal component of the energy-normalized waveform on each of four channels, and recommends these for published values. Should this set be a reading that can decide the claim, here and in the counts that use the cluster criteria?',
 passage='Methods, Spike sorting, "visual separation of the cluster from noise and other clusters on ... (of 12) dimensions" and "Isolation distance quantifies how well a cluster separates from other clusters (Harris et al. 2001; Jackson et al. 2006; Schmitzer-Torbert et al. 2005)"; Fig. 6 legend, "the 12 parameters used to sort spikes". Schmitzer-Torbert et al. 2005, doi:10.1016/j.neuroscience.2004.09.066, "The eight feature quantities (four tetrode channels, two features) defined each spike as a point in eight dimensional space".',
 why='On the deposited energy and first component the values are 0.00097 and 120.87, within tolerance of the printed 0.001 and 120.9, so the claim would be reproduced. results-final-sample would also match (12 units, 5 and 7, 9 animals), but the 9.9 ms unit would leave the sample and the longest latency of results-latency-hvcx would not match. The verifier did not report this as a misreading; the author raises it.')])
open('questions/day-2011.yaml','w').write('# Question from attempt day-2011-01 (author revision after verifier round 1, 2026-12-22) about the\n# claims file claims/day-2011.yaml. The attempt applied the criterion as written.\n'+yaml.safe_dump(q,sort_keys=False,allow_unicode=True,width=100))
E
python3 $TMPDIR/rec.py && python tools/entry.py check entries/day-2011 2>&1 | tail; grep -nP "—|\brather\b" attempts/day-2011-01.yaml questions/day-2011.yaml entries/day-2011/{README.md,hvc.py,*.ipynb}
(time python tools/entry.py all entries/day-2011) 2>&1 | tail -8; date -u
```

```
0 error(s)
Installed kernelspec registry-day-2011 in executed/day-2011/.venv/share/jupyter/kernels/registry-day-2011
0 error(s)
pass  reproduce_day_2011.ipynb  (199 s)

real	3m32.820s
user	3m34.764s
sys	0m23.442s
Tue Dec 22 23:24:58 UTC 2026
```

**Agent**

Clean pass. Two last checks: the rerun's numbers against the text, and one statement I haven't verified yet, that this unit has 7 to 8 ms intervals within its spontaneous bursts.

**Agent calls Bash**

```bash
cat > $TMPDIR/i.py <<'E'
import os,pickle,sys; sys.path.insert(0,'entries/day-2011')
import hvc,numpy as np
tab,d,b=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
x=hvc.spontaneous(d['7327'])[(3,2)]; i=np.diff(x)*1000
print('intervals 7-8 ms',((i>=7)&(i<=8)).sum(),'under 15:',np.sort(i[i<15]).round(1))
E
$TMPDIR/venv/bin/python $TMPDIR/i.py
python3 - <<'E'
import json
def f(p):
    nb=json.load(open(p)); return {i:''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if o['output_type']=='stream') for i,c in enumerate(nb['cells'])}
n=f('executed/day-2011/reproduce_day_2011.ipynb')
print(n[23][-2600:]); print(n[37][-560:]); print(n[33][-900:]); print([l for l in n[46].splitlines() if '6741' in l or 'one value' in l])
E
git status --short; git diff attempts | grep '^-' | head -40
```

```
intervals 7-8 ms 1 under 15: [ 0.   2.7  2.9  2.9  2.9  3.   3.   3.   3.   3.1  3.2  3.3  3.3  3.3
  3.4  3.4  3.4  3.4  3.4  3.4  3.5  3.5  3.5  3.6  3.6  3.7  3.7  3.7
  3.7  3.8  3.8  3.9  4.   4.   4.   4.   4.1  4.1  4.2  4.2  4.2  4.2
  4.2  4.3  4.3  4.4  4.4  4.4  4.5  4.6  4.6  4.6  4.7  4.8  4.8  5.
  5.1  5.1  5.1  5.1  5.3  5.4  5.4  5.4  5.4  5.5  5.6  5.7  5.7  5.7
  5.8  5.9  5.9  6.   6.   6.   6.1  6.2  6.3  6.3  6.3  6.3  6.4  6.5
  6.6  6.6  6.8  6.8  6.9  7.5  8.9  9.   9.   9.3  9.4 10.1 11.  11.4
 11.7 12.5]
4, not assigned to it 0
  4 SD                burst at  750.72 s: 4 sorted spikes, intervals [5.03 4.08 6.94] ms; crossings with the unit's waveform 4, not assigned to it 0
  4 SD                burst at  892.50 s: 4 sorted spikes, intervals [4.35 4.44 8.3 ] ms; crossings with the unit's waveform 4, not assigned to it 0
  authors' thresholds burst at  365.96 s: 4 sorted spikes, intervals [6.3  5.53 6.39] ms; crossings with the unit's waveform 4, not assigned to it 0
  authors' thresholds burst at  554.65 s: 4 sorted spikes, intervals [3.85 4.04 4.9 ] ms; crossings with the unit's waveform 4, not assigned to it 0
  authors' thresholds burst at  750.72 s: 4 sorted spikes, intervals [5.03 4.08 6.94] ms; crossings with the unit's waveform 4, not assigned to it 0
  authors' thresholds burst at  892.50 s: 4 sorted spikes, intervals [4.35 4.44 8.3 ] ms; crossings with the unit's waveform 4, not assigned to it 0
intervals at most 5 ms: 1 bursts of at least four spikes; complete: {'4 SD': 1, "authors' thresholds": 1}
intervals at most 10 ms: 4 bursts of at least four spikes; complete: {'4 SD': 4, "authors' thresholds": 4}
plotted voltage range (mV): [-115.   62.]
channels of tetrode 4 in filestats4.mat (from 1): [16, 15, 12, 12] ; read here (from 0): [15, 14, 11] ; same: True

[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import json,yaml
p='entries/day-2011/reproduce_day_2011.ipynb'; nb=json.load(open(p)); C=nb['cells']
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a); C[i]['source']=s.replace(a,b).splitlines(True)
rep(37,'print("5th percentile of single','''gap = np.diff(hvc.spontaneous(data["7327"])[(3, 2)]) * 1000
print(f"Spontaneous intervals of the unit: {np.sum((gap >= 1) & (gap < 7))} of 1 to 7 ms, {np.sum((gap >= 7) & (gap <= 8))} of 7 to 8 ms, {np.sum((gap > 8) & (gap < 15))} of 8 to 15 ms")
print("5th percentile of single''')
rep(30,"""triggering spike, an interval this unit also has within its spontaneous bursts, so they may be the next spike of a burst; the data do not settle it.""",
"""triggering spike, an interval that is rare in this unit's spontaneous firing (one of 7 to 8 ms, against 88 of 1 to 7 ms; fig6c), so what they are is not settled. They are
too early to be antidromic spikes at this unit's latency.""")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
a='attempts/day-2011-01.yaml'; d=yaml.safe_load(open(a))
o=next(o for o in d['outcomes'] if o['claim']=='fig5b-collision')
x="They come 7.1 to 7.9 ms after the triggering spike and may be the next spike of a burst; three"
assert x in o['notes']; o['notes']=o['notes'].replace(x,"They come 7.1 to 7.9 ms after the triggering spike, an interval rare in the unit's spontaneous firing, and what they are is not settled; three")
r=next(r for r in d['verifications'][0]['results'] if r['claim']=='fig5b-collision')
x="Three resemble the unit; they may be the next spike of a burst, which the data do not settle."
assert x in r['response']; r['response']=r['response'].replace(x,"Three resemble the unit and one less so. Such intervals are rare in its spontaneous firing, so what the four spikes are stays open; the text says so.")
yaml.safe_dump(d,open(a,'w'),sort_keys=False,allow_unicode=True,width=100)
E
python3 $TMPDIR/fix.py; ls -la scripts | head -4
python tools/entry.py all entries/day-2011 2>&1 | tail -3
python3 - <<'E'
import json
nb=json.load(open('executed/day-2011/reproduce_day_2011.ipynb'))
for c in nb['cells']:
    for o in c.get('outputs',[]):
        for l in ''.join(o.get('text','')).splitlines():
            if 'Spontaneous intervals' in l or 'notebook run in' in l: print(l)
E
python tools/entry.py check entries/day-2011 | tail -2; python tools/claims_check.py --help 2>&1 | head -3; git status --short claims; git diff --stat; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 22:56 scripts
Installed kernelspec registry-day-2011 in executed/day-2011/.venv/share/jupyter/kernels/registry-day-2011
0 error(s)
pass  reproduce_day_2011.ipynb  (293 s)
Spontaneous intervals of the unit: 88 of 1 to 7 ms, 1 of 7 to 8 ms, 10 of 8 to 15 ms
notebook run in 4.8 minutes
0 error(s)
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
 attempts/day-2011-01.yaml                 | 278 +++++++++++++++++++++++++++---
 entries/day-2011/README.md                |   4 +-
 entries/day-2011/hvc.py                   |  11 +-
 entries/day-2011/reproduce_day_2011.ipynb | 190 ++++++++++++++++----
 4 files changed, 413 insertions(+), 70 deletions(-)
Tue Dec 22 23:30:36 UTC 2026
```

**Agent**

The round-1 revision of `day-2011-01` is done. Two outcomes changed, and all 22 now match what the verifier would give. The entry runs clean (about 5 minutes), its check reports 0 errors, and nothing is committed.

## Outcomes changed
- **`fig2-hvcx-ensemble` and `fig3-hvcra-ensemble`** went from partially reproduced to not reproduced. The criterion is exactly 15 units, and the sessions have 21 and 17.

## Checks added at the verifier's request
None of these moved an outcome.
- **Final sample:** the collision-test reading is now actually run, and it gives the same counts in every case.
- **Latency variability:** with one HVCX left out, the match holds in four of six cases, as the verifier found. The notebook now lists the units whose epoch falls back on all trials.
- **Fig. 9C and D:** Fig. 9C holds with any one HVCX left out, including 6741. Both panels hold without double-detected spikes. With one value per neuron, P is 0.031 for each.
- **Fig. 4:** the channel mapping is confirmed and the rejected crossings are listed. There is one near miss, not in the example burst. The bird's other session has no burst of four spikes.
- **Fig. 5B:** the four early spikes are drawn against the unit's waveform. What they are stays open.
- **Fig. 6D:** the text now says why it is partial. The `hvc.py` docstring errors are fixed.

## New findings
- **README latency for 6741:** the 3.67 ms comes from superseded stimulus times still in the deposit. Those times give an SD of 366 µs, but the README prints 37. The paper's HVCX variability matches the README values only with the 37, so it may rest on a misprint. This is recorded as a finding.
- **Cluster-quality features:** `Toolbox.zip` has no code for the two measures. The method paper cited for them (Schmitzer-Torbert et al. 2005) uses the eight-feature set that gives Fig. 6's printed values. I kept twelve features because the claims file fixes them. Eight would match the 12-unit sample but lose the 9.9 ms latency.
- **Burst rate:** the authors' own burst files use limits of 5, 10, 20 and 50 ms but don't show which one the paper used, so the claim stays blocked.

## Not done
- **Reader question:** I added one to `questions/day-2011.yaml`, asking whether the Fig. 6 criterion should name the eight features. The verifier reported no misreading; this one is mine.
- **Fig. 9 pair counts:** the paper's 5 HVCX units and 86 pairs can't both be met with this data, since any five units give 63 to 73 pairs.
- **Critical findings:** none are rated critical, so round 2 has none to review.

## End of run

36 turns, 21 minutes, $3.17 at API prices, result: success.
