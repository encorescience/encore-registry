# crandall-2007 · author-revise-1 · run 51194477724

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/crandall-2007/verifier-1-report.md; ls -R entries/crandall-2007 paper transcripts/crandall-2007 questions | head -80; wc docs/protocol.md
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
Tue Dec 22 23:16:21 UTC 2026
## A. Outcomes

The claims file has 23 claims. The notebook tests 5 and treats 18 as blocked. No attempt record was supplied, so the counts come from the claims file and the notebook's status table (cell 0).

| Claim | My outcome | Reason |
|---|---|---|
| fig2c-burst-duration | partially_reproduced | Juvenile median is higher: 23.5 vs 19.5 ms, p = 0.055 (cell 19). Permitted readings split: p = 0.016 to 0.037 with stored wire, order 5880, no edge bursts or pooled bursts; p = 0.055 to 0.75 for the primary, other cuts, days (b), order 256 or second motif. The direction holds in every reading. |
| fig2d-burst-rate | partially_reproduced | Adult median is higher: 24.4 vs 22.0 Hz, p = 0.078; p = 0.025 with the onset-interval definition (cell 22). The readings disagree on significance. The direction reverses slightly with the second motif (24.8 adult vs 25.1 juvenile) and with onset interval at cut 0.7, days (b). |
| burst-threshold-robust | not_reproduced | With the primary reading and bursts per motif duration, 0 of 4 tests reach p < 0.05 (median: 0.078, 0.055; mean+SD: 0.873, 0.423; cell 24). No reading shown gives a duration effect at mean+SD (p ≥ 0.26). Some readings pass one to three tests (onset-interval rate, stored wire), so a literal "some do" gives partially_reproduced there. |
| canonical-motif-longer-in-adults | partially_reproduced | Only the adult median is longer: 0.75 vs 0.66 s for motif 1, 0.73 vs 0.50 s for motif 2 (cell 26). Ranges overlap in both sets (shortest adult 0.65 s, longest juvenile 0.72 s). The result rests on picks by eye. |
| supfig3-second-juvenile | not_reproduced | No juvenile, electrode or cut passes both p < 0.05 and the sign rule in any of 5 seeds (cell 28). Confidence is low; see B3 to B5. |
| fig1-activity-outlasts-vocalization | blocked (data_missing) | Files hold only 0.5 s around a song. Neither baseline can decide the claim (B6). |
| near-vocalization-rms | blocked (data_missing) | There are no 2 s 
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/crandall-2007-01.yaml; cat questions/crandall-2007.yaml; ls executed/crandall-2007 transcripts/crandall-2007 docs/archives; cat entries/crandall-2007/{README.md,entry.yaml,requirements.in}
```

```
<persisted-output>
Output too large (30.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aba42894-6c86-4ddc-98e0-9bbf6174deef/tool-results/br7u4p8u9.txt

Preview (first 2KB):
schema_version: 3
id: crandall-2007-01
datasets:
- archive: crcns
  id: am-2
  version: unversioned
  doi: 10.6080/K0NP22C8
  relation: primary
paper: doi:10.1152/jn.00907.2006
date: 2026-12-22
entry: crandall-2007
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/crandall-2007.yaml
```

```
<persisted-output>
Output too large (42.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aba42894-6c86-4ddc-98e0-9bbf6174deef/tool-results/bh30mst0t.txt

Preview (first 2KB):
# Claims for Crandall, Aoki & Nick (2007), J Neurophysiol 97:806-816, "Developmental Modulation of
# the Temporal Relationship Between Brain and Behavior", doi:10.1152/jn.00907.2006.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-22, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, paper/10.1152-jn.00907.2006.txt (main text, Methods, legends,
# Table 1). PDF pages 2 to 7, 9 and 10 were rendered to read the figure axes, Table 1 and the
# symbols the text garbles ("<", ">", "+/-", "=" all print as one unknown character).
# Not supplied: the online supplement (Supplementary Figs. 1 to 6, Supplementary Videos 1 to 3).
# The main results rest on the main text. Four claims lean on the supplement and say so:
# burst-threshold-robust, supfig3-second-juvenile, supfig4-similarity-correlation and
# prepostmotor-phasic-all-stimuli.
# Code: the paper links none ("custom-written Matlab functions (by TA Nick)"), so none was read.
# The data set's own description says that a ToolBox of the laboratory's Matlab analysis code
# comes with the data. It is part of the data set's files, so this reader did not open it. Where it
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat -n entries/crandall-2007/hvc.py
```

```
1	"""Loading and measures for CRCNS:am-2 (Crandall, Aoki & Nick 2007).
     2	
     3	Where each parameter comes from. "Methods CPA n" is Methods, Chronic population analysis,
     4	paragraph n, of the paper; "O1" to "O8" are the open points of claims/crandall-2007.yaml.
     5	
     6	  song envelope        1 to 8 kHz band-pass, rectify, 50 Hz low-pass (Methods CPA 4)
     7	  neural envelope      300 to 6,000 Hz band-pass, rectify, 50 Hz low-pass (Methods CPA 5)
     8	  filters              FIR, Hamming window ("fixed-impulse response hamming", Methods CPA 4)
     9	  low-pass order       not in the paper (O3). LONG = 2940 (transition about 50 Hz wide), LONGER =
    10	                       5880, and LAB = 256, the order in the laboratory's findvocs2.m (ToolBox.zip)
    11	  band-pass order      256, as in findvocs2.m, for every reading
    12	  zero phase           the filter delay is removed, as findvocs2.m does
    13	  burst                a continuous period above the mean of the day's motif activity (Methods CPA 5)
    14	  canonical motifs     ASSUMPTION (O1), see MOTIFS
    15	  peak cut             O2, see the notebook
    16	  reference            O4, both readings: wire minus reference ("d") and wire as stored ("w")
    17	  envelope step        40 samples (0.91 ms), a standard choice; threshold crossings are interpolated
    18	  entropy variance     Wiener entropy as in Sound Analysis Pro: 9.27 ms windows, 1 ms step, 1,024-point
    19	                       FFT, two Slepian tapers, log of geometric over arithmetic mean power. A
    20	                       reimplementation, with the band 0.4 to 8.6 kHz (standard choice).
[... 485 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,1000p attempts/crandall-2007-01.yaml | head -c 15000
```

```
notes: The 2 s silent periods are not in the files (longest silence 1.53 s), and the files give no scale
    in microvolts (also metadata_insufficient), so neither mean can be compared with the paper. A variant
    on the silent padding (0.4 s or more, three youngest days of each electrode, 20 periods a day) gives
    1137 raw counts in juveniles and 856 in adults, ratio 1.33 (paper 1.71), p = 0.0015 (0.0012 to 0.0025
    over five seeds), and ratios of 1.35 to 1.48 for the other band and reference readings. The direction
    is the paper's if the gain was the same in all birds.
  notebook: reproduce_crandall_2007.ipynb
  output: claim:near-vocalization-rms
- claim: fig2c-burst-duration
  outcome: partially_reproduced
  notebook: reproduce_crandall_2007.ipynb
  output: claim:fig2c-burst-duration
  notes: Median over electrodes 23.5 ms in juveniles and 19.5 ms in adults, Wilcoxon rank-sum p = 0.055,
    6 and 6 electrodes. Juveniles are higher under every reading. p is 0.078 with all adult days, 0.055,
    0.200 and 0.200 at cuts of 0.8, 0.7 and 0.6, 0.025 with low-pass order 5880, 0.200 with order 256,
    0.016 with the wire alone, 0.037 without bursts at the edges, 0.025 with the mean over bursts, and
    0.749 with the second motif. The readings give reproduced or partially reproduced, and the outcome
    is that of the primary reading. It was fixed before the full data were read, but after all readings
    had been seen on a development subset (all files of seven birds, about a sixth of Blue-70 and a fifth
    of Blue-81), where it also gave p = 0.055. Without Blue-15 and Blue-70 the medians are 26.3 and 19.5
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,1000p attempts/crandall-2007-01.yaml | tail -c +15001; ls questions/crandall* executed/ executed/crandall-2007 transcripts/crandall-2007; cat entries/crandall-2007/{README.md,entry.yaml}
```

```
e left out for faulty
    channels? Which bird and syllable does Supplementary Fig. 3 show?
  assumed: true
  deviations:
  - Assumption (O1). The canonical motifs are picks made here by eye on sonograms of each bird's oldest
    day with song, as the paper does not identify its own (Methods, Chronic population analysis, "a canonical
    motif was identified by a skilled observer from the oldest day available"). The rule was the repeated
    syllable sequence without introductory notes. Blue-46, Black-161 and Blue-70 follow the sonograms
    of Figures 2A, 2B and 3A. A second pick per bird is a variant.
  - Assumption (O2). Matches count from a correlation of 0.853, the cut that gives the 116 motifs the
    paper prints for Black-161 at 6 days after implant, used for every bird. Fixed cuts of 0.6, 0.7 and
    0.8 are variants.
  - Assumption (O3, O4). The low-pass has order 2940, which falls off near 50 Hz as the text says, and
    the signal is the wire minus the reference (the data description says wires were referenced to each
    other). Order 5880, order 256 (findvocs2.m in the ToolBox) and the wire alone are variants. The band-pass
    order, 256, is that of findvocs2.m.
  - Assumption. Recordings whose reference or electrode level is more than a factor of 3 from the bird's
    median are left out, as the paper gives no rule for faulty channels. Two sessions labelled "female"
    are left out, since "All recordings were made in the absence of a female" (Methods, Subjects).
  - Entropy variance is a reimplementation of the Sound Analysis Pro feature (Wiener entropy in 9.27 ms
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 24,330p claims/crandall-2007.yaml | head -c 24000
```

```
#    300 to 10,000 Hz; microphone high-passed at 100 Hz. Five juveniles (earliest ages 62, 65, 66,
#    72 and 72 days; 6 electrodes) and four adults (Red-87 at 141 days, three over 200 days; 6
#    electrodes). Birds named: Blue-81 (Bu81), Blue-46, Blue-70 (Bu70), Black-161 (Blk161), Red-87.
#    Blue-70 was recorded on 37 days from 72 to 111 days of age (22,527 motifs).
# 2. Triode (one stereotrode) single-unit recordings in HVC of six juveniles of 53 to 62 days,
#    four of them with playback of noise, silence, tutor song, two conspecific songs and, in two
#    birds, the bird's own song. 16 units (Table 1).
# The data set's description covers set 1 only.
#
# THE BURST METHOD, used by every claim that says "the burst method" (Methods, Chronic population
# analysis, paragraphs 3 to 5, unless another place is given).
#   Preliminary songs: sounds lasting at least 500 ms with gaps of no more than 20 ms, after most
#   movement noise is removed by its high variability at intervals under 20 ms (paragraph 1).
#   Canonical motif: one per bird, chosen by a skilled observer from the oldest day available.
#   Song envelope: band-pass 1 to 8 kHz, rectify, low-pass 50 Hz. All digital filters are FIR with a
#   Hamming window.
#   Motif extraction: cross-correlate the envelopes of canonical motif and preliminary songs; sharp
#   peaks give motif onsets; cut out song and neural signal over the motif.
#   Neural envelope: band-pass 300 to 6,000 Hz, rectify, low-pass 50 Hz.
#   Burst: a continuous period above the mean of the neural motif activity of the same day.
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/crandall-2007/reproduce_crandall_2007.ipynb'))
for i,c in enumerate(nb['cells'][:26]):
    print('=====',i,c['cell_type'],c.get('id'),c['metadata'].get('tags'));print(''.join(c['source']))
E
```

```
===== 0 markdown c00 None
# Reproducing Crandall, Aoki & Nick (2007) from CRCNS am-2

**Paper.** Crandall SR, Aoki N, Nick TA (2007). Developmental modulation of the temporal relationship between
brain and behavior. *J Neurophysiol* 97:806-816.
[doi:10.1152/jn.00907.2006](https://doi.org/10.1152/jn.00907.2006). The claims file was written from the version of
record. The online supplement was not available.

**Data set.** CRCNS:am-2 (crcns:am-2/unversioned), doi:10.6080/K0NP22C8, read from the public bucket. CRCNS data sets have no versions, so
there is only this one to use; the published MD5 sums are printed by the first cell. It holds recordings of single
songs, with 0.5 s before and after, from HVC of five juvenile and four adult zebra finches.

**What it does not hold.** Blue-70, the bird followed through development, starts at 93 days of age (72 in the
paper). There are no single-unit recordings, no 2 s silences between songs, and no voltage scale.

| Claim | Status |
|---|---|
| fig2c-burst-duration, fig2d-burst-rate, burst-threshold-robust | tested |
| canonical-motif-longer-in-adults | tested |
| supfig3-second-juvenile | tested |
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/crandall-2007/reproduce_crandall_2007.ipynb'))
for i,c in enumerate(nb['cells']):
  if i>=26:
    print('=====',i,c['cell_type'],c.get('id'),c['metadata'].get('tags'));print(''.join(c['source']))
E
```

```
===== 26 code c26 ['claim:burst-threshold-robust']
rows = []
for thr in ("mean", "median", "mean+sd"):
    for n, k in (("primary", {}), ("cut 0.7", dict(cut=.7)), ("O4 (b) wire", dict(ref="w")), ("O3 order 5880", dict(order="longer")), ("days (b)", dict(days="b"))):
        V = table(thr=thr, **k)
        for m in ("dur", "rate", "rate_ioi"):
            rows.append(dict(threshold=thr, variant=n, measure=m, **compare(V, m)))
print(pd.DataFrame(rows).round(3).to_string(index=False))
===== 27 markdown c27 None
**Result: not reproduced, on assumptions.** In the primary reading none of the four tests has p below 0.05: with
the median, duration 0.078 and rate 0.055; with the mean plus one SD, 0.873 and 0.423. All four differences have
the paper's direction. With the median and the wire alone both tests pass (0.037 and 0.025), and with the mean plus
one SD duration never does (0.262 to 1.000). The tests with the mean itself are also above 0.05 here (0.055 and
0.078), so this says that the differences are weak in these data, more than that the threshold matters.
===== 28 markdown c28 None
## Longer canonical motifs in adults (canonical-motif-longer-in-adults)

> The canonical motif of every adult is longer than that of every juvenile.
===== 29 code c29 ['claim:canonical-motif-longer-in-adults']
D = pd.DataFrame([dict(bird=b, group=BIRDS[b]["group"], motif1=hvc.MOTIFS[b][0][2] - hvc.MOTIFS[b][0][1], motif2=hvc.MOTIFS[b][1][2] - hvc.MOTIFS[b][1][1]) for b in BIRDS])
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,420p claims/crandall-2007.yaml; tail -60 transcripts/crandall-2007/author-report.md; cat questions/README.md | head -40; which python; python -c "import scipy,fsspec,nbformat;print(scipy.__version__)"; nproc; free -g|head -2; ls /tmp ~/.cache 2>/dev/null; python tools/entry.py --help; grep -n "cache\|venv" tools/entry.py | head -30
```

```
source: Figure 3, D and E; Results, HVC vocal activity is sculpted daily during song development,
    paragraph 1
  quote: An abrupt crystallization of HVC activity was not observed, but instead motif burst duration
    and rate were shaped daily and plateaued at adult values at the approximate time of song
    crystallization (about 90 days) ... Comparison across all days revealed a transition from long
    bursts at a low rate to short bursts at a higher rate at about 80-85 days
  depends_on:
  - fig3d-duration-falls-with-age
  - fig3e-rate-rises-with-age
  criterion: The paper reads this off the daily means and gives no test. Two parts, on the daily
    means of the two claims it depends on. Transition, the single split of the days that best
    separates the daily means into two levels (least squares, this file's measure) falls between 78
    and 87 days, which is 80 to 85 widened by 2 days (this file's margin for "about"). The points of
    Figure 3 read as a split between 78 and 79 days for duration, at the edge of that range, and
    near 80 for rate. Plateau, the mean of the daily means from 90 days on lies within the range of
    the adult electrodes' means, computed as in fig2c-burst-duration and fig2d-burst-rate and with
    the same definition of rate, since the rates printed in Figure 2D (16 to 18.9 Hz) and Figure 3E
    (about 23 to 28 Hz from 90 days) are not on one scale. Reproduced when both parts hold for
    duration and for rate; partially reproduced when some of the four hold. "Shaped daily" is
    described from the plotted daily means and not judged.
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/crandall-2007/reproduce_crandall_2007.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']=='code':
    s=''
    for o in c['outputs']:
        s+=''.join(o.get('text',[])) if 'text' in o else str(list(o.get('data',{}).keys()))
    print('=====',i,c.get('id'),c['metadata'].get('tags'),len(s));print(s[:7000])
E
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aba42894-6c86-4ddc-98e0-9bbf6174deef/tool-results/btqalxij0.txt

Preview (first 2KB):
===== 1 c01 None 918
data set crcns:am-2/unversioned, https://crcnsarchive.s3-us-west-2.amazonaws.com/am-2/
9e856ea6280a9745f04b8e18c843ef9b  Blue15.zip
3ecdd2390870f1d7ee50d8d7718bfd93  Blue70_1.zip
3265dc4b081fbe15b2baba77557c3095  Blue70_2.zip
45f66c73fc31ec3f2b78ebcfbb4b90a1  Blue70_3.zip
3ebf7af7412dd2707a68f90876372f09  Orange222.zip
6b293d8c23c29b3769e52d2a893e8e2a  ToolBox.zip
139a7c63e11980454a2459d1bd586a17  White293.zip
ac980ec816ca775f6371ca1bef083beb  blk161.zip
22729fe1317341c7657d0341a2504165  bu46.zip
76a1c2ee49a65fe1bef1b39072eaf8fd  bu57.zip
d0bc08c744931741d50b57f63d72fd01  bu81.zip
c712e5d15f8de201fb740025aa057e1b  docs/Crandall-NickDescription.txt
5110a083efc57308f848cea82fb65701  docs/crcns-am2-data-description.pdf
192644479517f881bf23dda2ab38ea10  docs/crcns-am2-data-description.docx
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/w; echo $TMPDIR; which uv; uv venv -q --python 3.13 $TMPDIR/v && uv pip install -q --python $TMPDIR/v/bin/python --require-hashes -r entries/crandall-2007/requirements.lock.txt 2>&1 | tail -3; $TMPDIR/v/bin/python -c "import scipy;print(scipy.__version__)"; df -h $TMPDIR | tail -1; cat executed/crandall-2007/result.json | head -30; git status --short; git check-ignore executed
```

**Agent calls Bash**

```bash
sed -n 45,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aba42894-6c86-4ddc-98e0-9bbf6174deef/tool-results/btqalxij0.txt | cut -c1-230 | head -c 28000
```

```
Tue Dec 22 23:16:59 UTC 2026
/tmp/claude-1001
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
1.18.1
/dev/root       145G   62G   84G  43% /tmp/claude-1001
{
 "entry": "crandall-2007",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_crandall_2007.ipynb",
   "ok": true,
   "seconds": 1073,
   "error": null
  }
 ]
}
?? .bash_profile
?? .bashrc
?? .gitconfig
[... 9 more lines not kept]
```

```
w293    adult 2005-09-14  195            6     55           0      2.3     691   91   87   86
  w293    adult 2005-09-15  196            7    211           0     11.1     726  543  510  442
  w293    adult 2005-09-17  198            9     66           0      3.2     753  141  137  122
  w293    adult 2005-09-18  199           10    592           0     28.4     755 1270 1221 1154
  w293    adult 2005-09-19  200           11    409           0     20.0     772  876  838  763
  w293    adult 2005-09-20  201           12    368           0     16.8     818  713  702  641
  bu15 juvenile 2005-12-17   82           18      1           0      0.0     511    0    0    0
  bu15 juvenile 2005-12-30   95           31    583           0     31.1     671  972  957  941
  bu46 juvenile 2006-01-07   64            2      4           0      0.1     316    3    2    0
  bu46 juvenile 2006-01-08   65            3    178           0     10.9     291  404  339  121
  bu46 juvenile 2006-01-09   66            4    218           0     13.0     308  467  377  132
  bu46 juvenile 2006-01-10   67            5    299           0     18.4     339  670  536  181
  bu46 juvenile 2006-01-11   68            6    163           0      9.3     401  338  280  136
  bu46 juvenile 2006-01-12   69            7    146           0      7.7     382  179  130   76
  bu46 juvenile 2006-01-13   70            8     66           0      3.7     398  104   77   36
  bu57 juvenile 2006-01-27   58            9      1           0      0.0     407    0    0    0
  bu57 juvenile 2006-01-28   59           10    259           0     13.9     370  332  220   80
  bu57 juvenile 2006-01-29   60           11    251           0     14.0     396  350  222   84
  bu57 juvenile 2006-01-30   61           12    207           0     12.3     419  360  281  146
  bu57 juvenile 2006-01-31   62           13    230           0     14.1     456  409  308  168
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch.py <<'E'
p='entries/crandall-2007/hvc.py'
s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''                    for o in (("long", "longer", "lab") if rn == "d" else ("long",)):
                        ne[e, rn, o] = smooth(a_, o)
                    if pads:
                        rec.setdefault("raw", {})[e, rn] = _pads(x, a_, se, cut)
''','''                    for o in (("long", "longer", "lab") if rn == "d" else ("long", "longer")):
                        if found or o == "long":
                            ne[e, rn, o] = smooth(a_, o)
                    rec.setdefault("raw", {})[e, rn] = _pads(x, a_, se, cut)
''')
r('''        if found or pads:
''','''        if found or pads or "female" not in folder:
''')
r('''            keys = ne if c == 0 else [k for k in ne if k[1:] == ("d", "long")]
            h["ne"] = {k: ne[k][i:i + n] for k in keys}
            if c == 0:
                if syl is not None:
                    h["ev"] = _ev(sng, se, i, syl)
''','''            h["ne"] = {k: ne[k][i:i + n] for k in ne if c == 0 or k[2] != "lab"}
            if syl is not None:
                h["ev"] = _ev(sng, se, i, [v + SHIFT[bird] * c for v in syl])
            if c == 0:
                h["se"] = se[i:i + n].astype(np.float16)
''')
r('''

def members(zipname):''','''
# The two picks of each juvenile are cut from the same song: how much later motif 1 starts than motif 2, in s.
SHIFT = {b: MOTIFS[b][0][1] - MOTIFS[b][1][1] for b in SYLLABLE}


def members(zipname):''')
r('''PAD_DAYS = 6                              # the youngest days read for the silence around songs
''','''PAD_DAYS = 6                              # the youngest days read for the envelope around songs
''')
# simplify the condition: silence is now measured in every recording
r('''        # neural envelopes, only when something needs them
        cut = opt["silence"]
        pads = md in opt["pads"]
        ne = {}
        if found or pads or "female" not in folder:
            ref = d["ref"].astype(np.float32)
            for e in B["el"]:
                w = d["e%d" % e].astype(np.float32)
                for rn, x in (("d", w - ref), ("w", w)):
                    a_ = np.abs(bandpass(x, (300, 6000)))
                    for o in (("long", "longer", "lab") if rn == "d" else ("long", "longer")):
                        if found or o == "long":
                            ne[e, rn, o] = smooth(a_, o)
                    rec.setdefault("raw", {})[e, rn] = _pads(x, a_, se, cut)
''','''        # neural envelopes, only when something needs them; the RMS in silence for every recording
        cut = opt["silence"]
        pads = md in opt["pads"]
        ne = {}
        ref = d["ref"].astype(np.float32)
        for e in B["el"]:
            w = d["e%d" % e].astype(np.float32)
            for rn, x in (("d", w - ref), ("w", w)):
                a_ = np.abs(bandpass(x, (300, 6000)))
                for o in (("long", "longer", "lab") if rn == "d" else ("long", "longer")):
                    if found or (pads and o == "long"):
                        ne[e, rn, o] = smooth(a_, o)
                rec.setdefault("raw", {})[e, rn] = _pads(x, a_, se, cut)
''')
# day tables by part of the day
r('''def day_table(M, md, e, cut, c=0, ref="d", order="long", thr="mean", valid=True, folder=None):
    Y = [h["ne"][e, ref, order] for h in M if h["md"] == md and h["c"] == c and h["r"] >= cut
         and (h["ok"][e] or not valid) and (folder is None or h["folder"].startswith(folder))]
    return burst_table(np.array(Y), thr) if Y else None
''','''def day_table(M, md, e, cut, c=0, ref="d", order="long", thr="mean", valid=True, folder=None, split=None):
    """Burst measures of one day. With split (an hour), the recordings before and from that hour each get their
    own threshold (used for Blue-70 at 99 days, whose electrode level steps up at 14 h)."""
    H = [h for h in M if h["md"] == md and h["c"] == c and h["r"] >= cut
         and (h["ok"][e] or not valid) and (folder is None or h["folder"].startswith(folder))]
    if split is not None:
        late = [int(h["name"][3:5]) >= split for h in H]
        T = [burst_table(np.array([h["ne"][e, ref, order] for h, l in zip(H, late) if l == v]), thr) for v in (False, True)]
        return {k: np.concatenate([t[k] for t in T]) for k in T[0]}
    return burst_table(np.array([h["ne"][e, ref, order] for h in H]), thr) if H else None
''')
r('''def electrode(bird, M, e, cut, which="young", minn=1, c=0, **k):
    """One electrode's burst measures: ms for durations and Hz for rates, with days and motif count."""
    ds = days_of(bird, M, e, cut, c, minn)
''','''def electrode(bird, M, e, cut, which="young", minn=1, c=0, ages=None, **k):
    """One electrode's burst measures: ms for durations and Hz for rates, with days and motif count.
    ages = (first, last) keeps only the days on which the bird was that old."""
    ds = [d for d in days_of(bird, M, e, cut, c, minn) if ages is None or ages[0] <= age(bird, d) <= ages[1]]
''')
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch.py
cat > $TMPDIR/w/load.py <<'E'
import os,sys,time,pickle,resource
os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,"entries/crandall-2007")
import hvc
if __name__=="__main__":
    t=time.time(); idx=hvc.index(); tm={b:[hvc.template(b,c,idx[b]) for c in (0,1)] for b in hvc.BIRDS}
    T=os.environ["TMPDIR"]+"/w/"
    pickle.dump((idx,tm),open(T+"idx.pkl","wb"))
    print("index",time.time()-t,flush=True)
    for g in sys.argv[1:]:
        r=hvc.load([g],idx,tm)[g]; print(g,len(r),round(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6,flush=True)
        pickle.dump(r,open(T+g+".pkl","wb"),protocol=5)
        del r
E
date -u; $TMPDIR/v/bin/python $TMPDIR/w/load.py r87 blk161 bu46 && ls -la $TMPDIR/w; free -g | head -2
```

```
Tue Dec 22 23:17:38 UTC 2026
index 5.838000297546387
r87 58 15 0.228208 0.328708
blk161 465 32 0.264688 0.328708
bu46 1074 69 0.352556 0.328708
total 125448
drwxr-xr-x 2 runner runner     4096 Dec 22 23:18 .
drwx------ 8 runner runner     4096 Dec 22 23:17 ..
-rw-r--r-- 1 runner runner 34702006 Dec 22 23:18 blk161.pkl
-rw-r--r-- 1 runner runner 82569835 Dec 22 23:18 bu46.pkl
-rw-r--r-- 1 runner runner  5264820 Dec 22 23:17 idx.pkl
-rw-r--r-- 1 runner runner      707 Dec 22 23:17 load.py
-rw-r--r-- 1 runner runner     5079 Dec 22 23:17 patch.py
-rw-r--r-- 1 runner runner  5891662 Dec 22 23:17 r87.pkl
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
```

**Agent**

The remaining loads are the slow part, about 45 GB. I'll run them as two parallel jobs with 8 workers each, which keeps memory within limits.

**Agent calls Bash**

```bash
sed -i 's/hvc.load(\[g\],idx,tm)/hvc.load([g],idx,tm,procs=8)/' $TMPDIR/w/load.py; $TMPDIR/v/bin/python $TMPDIR/w/load.py bu57 bu15 o222 w293 bu81; date -u
```

**Agent calls Bash**

```bash
sleep 2; $TMPDIR/v/bin/python $TMPDIR/w/load.py bu70; free -g | head -2; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/base.py <<'E'
import os,sys,time,pickle,warnings
os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,"entries/crandall-2007")
import hvc,numpy as np,pandas as pd,zlib,json
from collections import Counter,defaultdict
from scipy import stats
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
warnings.filterwarnings("ignore",category=RuntimeWarning)
pd.set_option("display.width",220); pd.set_option("display.max_columns",40); pd.set_option("display.max_rows",400)
seed=lambda claim,k=0: zlib.crc32(f"crandall-2007/{claim}".encode())+1000*k
BIRDS=hvc.BIRDS
ADULT=[(b,e) for b in BIRDS for e in BIRDS[b]["el"] if BIRDS[b]["group"]=="adult"]
JUV=[(b,e) for b in BIRDS for e in BIRDS[b]["el"] if BIRDS[b]["group"]=="juvenile"]
T_=os.environ["TMPDIR"]+"/w/"
index,templates=pickle.load(open(T_+"idx.pkl","rb"))
def get(birds):
    R,M={}, {}
    for b in birds: R[b]=pickle.load(open(T_+b+".pkl","rb")); M[b]=hvc.motifs(b,R[b])
    return R,M
CUT=None
E
ls $TMPDIR/w
```

```
index 5.198450565338135
bu57 1452 43 0.32534 0.323004
bu15 584 60 0.378552 0.346716
o222 1674 122 0.769404 0.384592
w293 1803 163 0.86902 0.834556
bu81 12092 488 2.057112 0.86902
Tue Dec 22 23:27:12 UTC 2026
```

```
index 5.2103354930877686
bu70 26510 641 2.581688 0.344288
               total        used        free      shared  buff/cache   available
Mem:              15           1           5           0           8          14
Tue Dec 22 23:38:03 UTC 2026
```

```
base.py
blk161.pkl
bu15.pkl
bu46.pkl
bu57.pkl
bu70.pkl
bu81.pkl
idx.pkl
load.py
o222.pkl
patch.py
r87.pkl
w293.pkl
```

**Agent**

All the data are cached now. Next, the group-comparison outputs the verifier asked for: matched ages, exact p-values, the full grid of readings and match quality.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c_group.py <<'E'
# The juveniles' ages, and the exact form of the test. "62 to 72 days" keeps each juvenile's youngest day with a match in that
# range of ages, the ages of the paper's Figure 2; Blue-70 and Blue-15 have none.
exact = lambda j, a: stats.mannwhitneyu(j, a, method="exact").pvalue
OLD = [b for b in BIRDS if b not in ("bu15", "bu70")]
def values(V, m): return [[V[g][m] for g in G if V.get(g)] for G in (JUV, ADULT)]
def aged(**k):
    V, W = table(**k), table(ages=(62, 72), **k)
    return {g: (W if g in JUV else V).get(g) for g in V}
AG = [("all juveniles (primary)", V0), ("without Blue-15 and Blue-70", table(birds=OLD)), ("62 to 72 days, cut %.3f" % CUT, aged())]
AG += [(f"62 to 72 days, cut {c}", aged(cut=c)) for c in (.8, .7, .6)] + [("days with 10+ motifs", table(minn=10)), ("62 to 72 days, cut 0.6, 10+ motifs", aged(cut=.6, minn=10))]
rows = []
for n, V in AG:
    for m in ("dur", "rate", "rate_ioi"):
        j, a = values(V, m)
        rows.append(dict(juveniles=n, measure=m, juv=np.median(j), adult=np.median(a), n=f"{len(j)}/{len(a)}", p_normal=stats.ranksums(j, a).pvalue, p_exact=exact(j, a)))
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\nAge in days and number of motifs of each juvenile electrode in these tests:")
print(pd.DataFrame({n: {f"{b} e{e}": (f"{hvc.age(b, V[b, e]['days'][0])} d, {V[b, e]['n']}" if V.get((b, e)) else "none") for b, e in JUV} for n, V in AG}).T.to_string())
E
cat > c_grid.py <<'E'
# Every combination of the readings O1 (two motifs), O2 (four cuts), O3 (a) (two filter lengths), O4 (wire minus reference or wire),
# the two readings of the days, O6 and O7, for all juveniles and for those that reach the group test before 93 days.
import itertools
GRID = []
for c, cut, order, ref, dd in itertools.product((0, 1), (CUT, .8, .7, .6), ("long", "longer"), ("d", "w"), "ab"):
    V = table(c=c, cut=cut, order=order, ref=ref, days=dd)
    for who, keep in (("all juveniles", BIRDS), ("without Blue-15 and Blue-70", OLD)):
        W = {g: v for g, v in V.items() if g[0] in keep}
        for q, ms in (("duration", ("dur", "dur_in", "all", "all_in")), ("rate", ("rate", "rate_in", "rate_ioi"))):
            for m in ms:
                j, a = values(W, m); s = 1 if q == "duration" else -1
                GRID.append(dict(who=who, quantity=q, measure=m, motif=c + 1, cut=round(cut, 3), order=hvc.ORDERS[order], signal={"d": "wire - ref", "w": "wire"}[ref], days=dd,
                                 right=s * (np.median(j) - np.median(a)) > 0, sig=stats.ranksums(j, a).pvalue < .05))
GRID = pd.DataFrame(GRID); GRID["passes"] = GRID.right & GRID.sig
agg = lambda g: g.agg(combinations=("right", "size"), paper_direction=("right", "sum"), direction_and_p05=("passes", "sum"))
print(agg(GRID.groupby(["who", "quantity"], sort=False)).to_string())
print("significant in the other direction:", int((GRID.sig & ~GRID.right).sum()))
for q in ("duration", "rate"):
    print(f"\n{q}, all juveniles, share with the paper's direction and p < 0.05, by reading:")
    G = GRID[(GRID.quantity == q) & (GRID.who == "all juveniles")]
    print("  " + "; ".join(f"{k} " + ", ".join(f"{i}: {v:.0%}" for i, v in G.groupby(k, sort=False).passes.mean().items()) for k in ("motif", "cut", "order", "signal", "days", "measure")))
E
cat > c_thr.py <<'E'
# The four tests of the criterion (O5 a), and the same with O5 (b), under more readings and for the juveniles of the paper's ages.
rows = []
for n, f in (("primary", lambda **k: table(**k)), ("no Blue-15, Blue-70", lambda **k: table(birds=OLD, **k)), ("62 to 72 d, cut 0.6", lambda **k: aged(cut=.6, **k)),
             ("10+ motifs", lambda **k: table(minn=10, **k)), ("second motif", lambda **k: table(c=1, **k)), ("O4 (b) wire", lambda **k: table(ref="w", **k)), ("O3 order 5880", lambda **k: table(order="longer", **k)),
             ("wire, order 5880", lambda **k: table(ref="w", order="longer", **k)), ("cut 0.7", lambda **k: table(cut=.7, **k)), ("days (b)", lambda **k: table(days="b", **k))):
    T = {t: f(thr=t) for t in ("median", "mean+sd")}
    for l, md, mr in (("O5 a", "dur", "rate"), ("O5 b", "dur", "rate_ioi"), ("O6 b", "dur_in", "rate_in"), ("O7 b", "all", "rate")):
        o = dict(variant=n, reading=l); ok = 0
        for t, V in T.items():
            for q, m, s in (("dur", md, 1), ("rate", mr, -1)):
                j, a = values(V, m); p = stats.ranksums(j, a).pvalue; right = s * (np.median(j) - np.median(a)) > 0
                o[f"{t} {q}"] = f"{p:.3f}" + ("" if right else " (reversed)"); ok += right and p < .05
        rows.append(dict(o, passed=f"{ok} of 4"))
print("p of each test; 'reversed' marks a difference of medians against the paper's direction. n = 6/6, 4/6 without Blue-15 and Blue-70 and at 62 to 72 days, 6/4 with 10+ motifs.")
print(pd.DataFrame(rows).to_string(index=False))
E
cat > t1.py <<'E'
exec(open(os.environ["TMPDIR"]+"/w/base.py").read()) if 0 else None
import os; exec(open(os.environ["TMPDIR"]+"/w/base.py").read())
import time; t=time.time()
recs,M=get([b for b in BIRDS if b!="bu70"]); 
import pickle as _p, os.path
R70=pickle.load(open(T_+"bu70.pkl","rb")); M["bu70"]=hvc.motifs("bu70",R70)
print("loaded",time.time()-t)
nb=json.load(open("entries/crandall-2007/reproduce_crandall_2007.ipynb"))["cells"]
C={c["id"]:"".join(c["source"]) for c in nb}
r6=np.sort([h["r"] for h in M["blk161"] if h["md"]=="0307" and h["c"]==0])[::-1]; CUT=float(r6[115])
if "slim" in sys.argv: pass
exec(C["c19"])
for f in sys.argv[1:]:
    print("=======",f,time.time()-t,flush=True); exec(open(T_+f).read())
print(time.time()-t)
E
cd - >/dev/null; (time timeout 600 $TMPDIR/v/bin/python $TMPDIR/w/t1.py c_group.py c_thr.py) 2>&1 | tail -120
```

**Agent calls Bash**

```bash
(time timeout 900 $TMPDIR/v/bin/python $TMPDIR/w/t1.py c_grid.py) 2>&1 | sed -n '/c_grid/,$p'
```

```
adult    r87          1 0119  145       2   19.86        19.86           19.88    24.00     25.55
   adult    r87          2 0119  145       2   23.75        23.75           22.54    22.00     23.05
   adult   w293          2 0913  194      57   17.80        18.04           17.67    24.76     24.93
juvenile   bu15          2 1230   95     881   20.95        20.74           20.55    23.64     24.14
juvenile   bu46          2 0108   65      27   23.38        24.16           22.87    22.80     22.56
juvenile   bu57          2 0128   59      16   30.05        28.54           27.09    15.36     15.70
juvenile   bu70          2 0417   93     260   20.00        19.97           19.95    24.36     24.48
juvenile   bu81          1 0307   81       3   28.86        26.34           28.41    17.67     17.40
juvenile   bu81          2 0307   81       3   23.67        23.47           23.46    21.20     21.09

Medians over electrodes and Wilcoxon rank-sum p (juvenile/adult electrodes). The first measure is shown under every reading:
                         variant               measure    juv  adult     p   n
                         primary          duration, ms 23.525 19.467 0.055 6/6
                         primary O6 (b) no edge bursts 23.814 19.619 0.037 6/6
                         primary    O7 (b) over bursts 23.162 19.376 0.025 6/6
        days (b): all adult days          duration, ms 23.525 20.321 0.078 6/6
        days (b): all adult days O6 (b) no edge bursts 23.814 20.249 0.055 6/6
        days (b): all adult days    O7 (b) over bursts 23.162 19.910 0.025 6/6
                         cut 0.8          duration, ms 21.899 18.819 0.055 6/6
                         cut 0.7          duration, ms 21.557 19.629 0.200 6/6
[... 100 more lines not kept]
```

```
======= c_grid.py 18.38922929763794
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t1.py", line 14, in <module>
    print("=======",f,time.time()-t,flush=True); exec(open(T_+f).read())
                                                 ~~~~^^^^^^^^^^^^^^^^^^^
  File "<string>", line 7, in <module>
NameError: name 'OLD' is not defined

real	0m23.280s
user	0m19.409s
sys	0m3.527s
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; 
python3 - <<'E'
s=open('t1.py').read()
s=s.replace('import time; t=time.time()','import time; t0_=time.time()').replace('time.time()-t)','time.time()-t0_)').replace('time.time()-t,','time.time()-t0_,')
s=s.replace('exec(C["c19"])','''import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(C["c19"].replace("VV = {","VV = {} if LIGHT else {").replace("report([","0 if LIGHT else report([")) ''').replace('if "slim" in sys.argv: pass','LIGHT=1; exact = lambda j, a: stats.mannwhitneyu(j, a, method="exact").pvalue\nOLD = [b for b in BIRDS if b not in ("bu15", "bu70")]\ndef values(V, m): return [[V[g][m] for g in G if V.get(g)] for G in (JUV, ADULT)]')
open('t1.py','w').write(s)
E
cat > c_sup3.py <<'E'
# The same test under every combination of the other readings: O1 (two motifs), O2 (four cuts), O3 (a) (two filter lengths), O4, O6 and O7.
# The entropy variance is always that of the tracked syllable, whose place is shifted when the second motif is the one matched.
def sup3_grid(seeds=5):
    rngs = [np.random.default_rng(seed("supfig3-second-juvenile", k) + 1) for k in range(seeds)]; rows = []
    for b, e in [g for g in JUV if g[0] not in ("bu15", "bu70")]:
        for c in (0, 1):
            for cut in (CUT, .8, .7, .6):
                ds = hvc.days_of(b, M[b], e, cut, c, minn=5); ag = np.array([hvc.age(b, d) for d in ds])
                if len(ds) < 4: continue
                ev = []
                for d in ds:
                    v = np.array([h["ev"][0] for h in M[b] if h["md"] == d and h["c"] == c and h["r"] >= cut and h["ok"][e]]); v = v[np.isfinite(v)]
                    ev.append([(g.choice(v, 50, replace=False) if len(v) > 50 else v).mean() for g in rngs])
                ev = np.array(ev)
                for order in ("long", "longer"):
                    for ref in "dw":
                        T = [hvc.day_table(M[b], d, e, cut, c, ref=ref, order=order) for d in ds]
                        for m in ("dur", "dur_in", "all"):
                            du = np.array([np.nanmean(t[m]) for t in T])
                            for k in range(seeds):
                                r, p = stats.pearsonr(du, ev[:, k]); ra = stats.pearsonr(ag, ev[:, k])[0]; rd = stats.pearsonr(ag, du)[0]
                                rows.append(dict(bird=b, electrode=e, motif=c + 1, cut=round(cut, 3), order=hvc.ORDERS[order], signal={"d": "wire - ref", "w": "wire"}[ref], measure=m, seed=k, days=len(ds), r=r, p=p, r_ev_age=ra, r_dur_age=rd,
                                                 sig=p < .05, passes=p < .05 and (r > 0) == (ra < 0)))
    return pd.DataFrame(rows)
G3 = sup3_grid(); A3 = G3[G3.seed == 0]
print("One reading changed at a time from the primary one (motif 1, cut %.3f, order 2940, wire minus reference, O6 a, O7 a), claim's seed:" % CUT)
P3 = dict(motif=1, cut=round(CUT, 3), order=2940, signal="wire - ref", measure="dur"); rows = []
for n, ch in (("primary", {}), ("O4 (b) wire", dict(signal="wire")), ("O3 order 5880", dict(order=5880)), ("O1 second motif", dict(motif=2)), ("O6 (b) no edge bursts", dict(measure="dur_in")), ("O7 (b) over bursts", dict(measure="all"))):
    q = {**P3, **ch}; S = G3[np.logical_and.reduce([G3[k] == v for k, v in q.items()])]
    for (b, e), s in S.groupby(["bird", "electrode"], sort=False):
        z = s[s.seed == 0].iloc[0]; rows.append(dict(variant=n, bird=b, electrode=e, days=z.days, r=z.r, p=z.p, r_ev_age=z.r_ev_age, r_dur_age=z.r_dur_age, passes=z.passes, seeds_passing=f"{s.passes.sum()} of 5"))
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\nAll combinations, claim's seed. sig is p < 0.05 with either sign, passes adds the criterion's sign rule:")
print(A3.groupby(["bird", "electrode", "motif", "cut"], sort=False).agg(days=("days", "first"), combinations=("r", "size"), r_min=("r", "min"), r_max=("r", "max"), r_ev_age=("r_ev_age", "first"), sig=("sig", "sum"), passes=("passes", "sum")).round(2).to_string())
print("\ncombinations of readings (motif, cut, order, signal, measure) in which at least one series passes, by seed:", [f"{int(s.groupby(['motif', 'cut', 'order', 'signal', 'measure']).passes.any().sum())} of {s.groupby(['motif', 'cut', 'order', 'signal', 'measure']).ngroups}" for _, s in G3.groupby("seed")])
E
cat > c_99.py <<'E'
# Blue-70 without day 99, and with day 99 cut at 14 h into two parts with a threshold each.
rows = []
for c, S in S70.items():
    two = hvc.day_table(M["bu70"], "0423", 2, c, split=14); R = S.copy()
    for m in ("dur", "rate", "rate_ioi"): R.loc[R.age == 99, m] = np.nanmean(two[m]) * (1e3 if m == "dur" else 1)
    ds = hvc.days_of("bu70", M["bu70"], 2, c, minn=5)
    for n, X, dd in (("as recorded", S, ds), ("without day 99", S[S.age != 99], [d for d in ds if d != "0423"]), ("day 99 in two parts", R, ds)):
        T = [two if (d == "0423" and "two" in n) else hvc.day_table(M["bu70"], d, 2, c) for d in dd]
        o = dict(cut=round(c, 3), series=n, days=len(X), F_dur=stats.f_oneway(*[t["all"] for t in T]).statistic, F_rate=stats.f_oneway(*[t["rate"] for t in T]).statistic, dur_99=X.dur[X.age == 99].sum(), rate_99=X.rate[X.age == 99].sum())
        for l, a, b in (("dur~age", "age", "dur"), ("rate~age", "age", "rate"), ("dur~ev", "ev", "dur")):
            r, p = stats.pearsonr(X[a], X[b]); o[l] = f"{r:.2f} (p {p:.3f})"
        rows.append(dict(o, mean_dur=X.dur.mean(), mean_rate=X.rate.mean()))
print(pd.DataFrame(rows).round(1).to_string(index=False))
E
cat > c_rms3.py <<'E'
# Reading (b) of the days, three days at random for each electrode, under the claim's seed and four more. Every recording is measured.
def rms_random(k, band, ref):
    rng = np.random.default_rng(seed("near-vocalization-rms", k) + 1); G = {"juvenile": [], "adult": []}; pool = {}
    for b, e in ADULT + JUV:
        med = np.median([h["refsd"] for h in M[b]]); by = defaultdict(list)
        for r in recs[b]:
            v = (r.get("raw") or {}).get((e, ref))
            if v and v[0] >= .4 and med / 3 < r["refsd"] < med * 3 and "female" not in r["folder"]: by[r["md"]].append(v[band])
        ds = sorted(d for d in by if len(by[d]) >= 5); pool[b, e] = len(ds)
        for d in rng.choice(ds, min(3, len(ds)), replace=False): G[BIRDS[b]["group"]].append(float(np.mean(rng.choice(by[d], min(20, len(by[d])), replace=False))))
    return G, pool
print("Reading (b), three random days:")
for ref in "dw":
    for band, l in ((1, "as acquired"), (2, "300 to 6,000 Hz")):
        o = []
        for k in range(5):
            G, pool = rms_random(k, band, ref); o.append((np.mean(G["juvenile"]), np.mean(G["adult"]), stats.ttest_ind(G["juvenile"], G["adult"]).pvalue))
        print(f"{'wire minus reference' if ref == 'd' else 'wire'}, {l}: juvenile {o[0][0]:.0f}, adult {o[0][1]:.0f} raw counts, ratio {o[0][0] / o[0][1]:.2f} (seeds {min(x[0] / x[1] for x in o):.2f} to {max(x[0] / x[1] for x in o):.2f}), p = {o[0][2]:.3g} (seeds {min(x[2] for x in o):.3g} to {max(x[2] for x in o):.3g}), n = {len(G['juvenile'])} and {len(G['adult'])} days")
print("days to draw from, by electrode:", {f"{b} e{e}": n for (b, e), n in pool.items()})
E
cat > c_40.py <<'E'
exec(C["c32"].split("def sup3(")[0])
exec(C["c41"])
E
cat > c_rms0.py <<'E'
recs["bu70"]=R70
exec(C["c48"])
E
cd - >/dev/null
(time timeout 900 $TMPDIR/v/bin/python $TMPDIR/w/t1.py c_grid.py c_sup3.py) 2>&1 | sed -n '/=====/,$p'
```

**Agent calls Bash**

```bash
(time timeout 900 $TMPDIR/v/bin/python $TMPDIR/w/t1.py c_40.py c_99.py c_rms0.py c_rms3.py) 2>&1 | sed -n '/=====/,$p'
```

```
======= c_grid.py 11.142128467559814
                                      combinations  paper_direction  direction_and_p05
who                         quantity                                                  
all juveniles               duration           256              237                 67
                            rate               192              181                 84
without Blue-15 and Blue-70 duration           256              194                 61
                            rate               192              179                 66
significant in the other direction: 0

duration, all juveniles, share with the paper's direction and p < 0.05, by reading:
  motif 1: 44%, 2: 9%; cut 0.853: 48%, 0.8: 36%, 0.7: 19%, 0.6: 2%; order 2940: 17%, 5880: 35%; signal wire - ref: 12%, wire: 40%; days a: 33%, b: 20%; measure dur: 22%, dur_in: 30%, all: 25%, all_in: 28%

rate, all juveniles, share with the paper's direction and p < 0.05, by reading:
  motif 1: 50%, 2: 38%; cut 0.853: 38%, 0.8: 42%, 0.7: 44%, 0.6: 52%; order 2940: 36%, 5880: 51%; signal wire - ref: 18%, wire: 70%; days a: 58%, b: 29%; measure rate: 30%, rate_in: 52%, rate_ioi: 50%
======= c_sup3.py 55.59960746765137
One reading changed at a time from the primary one (motif 1, cut 0.853, order 2940, wire minus reference, O6 a, O7 a), claim's seed:
              variant bird  electrode  days      r     p  r_ev_age  r_dur_age  passes seeds_passing
              primary bu46          2     6 -0.491 0.323     0.349     -0.914   False        0 of 5
              primary bu57          2    10 -0.521 0.122    -0.822      0.309   False        0 of 5
              primary bu81          1    11  0.271 0.421    -0.474     -0.629   False        0 of 5
[... 64 more lines not kept]
```

```
======= c_40.py 11.29577922821045
 age  motifs   dur  rate  rate_ioi   ev  dur_all
  93     260 20.00 24.36     24.48 1.73    19.95
  94     418 19.80 23.81     23.92 1.80    19.85
  95     708 19.71 24.94     25.18 2.03    19.65
  96    1407 19.74 23.62     23.80 1.75    19.87
  97    1750 20.41 23.98     24.12 1.92    20.27
  98    1796 19.77 23.93     24.03 1.97    19.25
  99    1775 43.62  7.48      9.40 2.03    48.80
 100    1445 20.28 23.69     23.72 2.02    20.05
 101    1121 19.72 24.52     24.61 1.91    19.54
 102     916 20.72 23.70     23.91 1.94    20.61
 103     513 22.47 22.03     22.15 1.89    22.23
 104     932 21.02 23.57     23.87 1.92    20.75
 105     700 20.91 24.17     24.60 1.92    20.63
 106     928 20.07 25.01     25.33 1.95    19.89
 107    1176 20.49 23.84     24.04 1.97    20.34
 108    1516 21.04 23.27     23.33 2.10    20.96
 109    1088 20.85 23.71     23.79 2.03    20.63
 110    1542 19.52 24.68     25.03 1.93    19.39
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; 
cat > c_40.py <<'E'
exec(C["c32"].split("def sup3(")[0])
exec(C["c41"].rsplit("print(",1)[0].split("    A = table(cut=c)")[0].replace("print(","(lambda *a:None)("))
E
cat > c_sono.py <<'E'
# The songs the motifs were picked from, whole, with both picks marked.
def song(b, stem):
    z, m = next((z, m) for z, m in index[b] if m[0].endswith("/" + stem + ".mat")); return hvc.fetch(hvc.BUCKET + z + ".zip", [m])[0][1]["sng"].astype(float)
def sono(a, x, t0=0.):
    a.specgram(x, NFFT=400, noverlap=300, Fs=hvc.FS, cmap="gray_r", vmin=-35, xextent=(t0, t0 + len(x) / hvc.FS)); a.set_ylim(300, 8000); a.set_yticks([])
fig, ax = plt.subplots(len(BIRDS), 1, figsize=(15, 15)); shown = []
for a, b in zip(ax, BIRDS):
    P = hvc.MOTIFS[b]; same = P[0][0] == P[1][0]
    X = [song(b, P[0][0])] + ([] if same else [song(b, P[1][0])]); off = [0, 0 if same else len(X[0]) / hvc.FS]
    x = np.concatenate(X); sono(a, x)
    for (f, s, e), o, col, y in zip(P, off, ("tab:red", "tab:blue"), (7600, 7000)): a.plot([s + o, e + o], [y, y], color=col, lw=4)
    if not same: a.axvline(off[1], color="black", lw=1)
    a.set_title(f"{b}: {P[0][0]}" + ("" if same else f" | {P[1][0]}"), fontsize=8, loc="left"); shown.append(f"{b} {len(x) / hvc.FS:.2f} s")
ax[-1].set_xlabel("s (red: motif 1, blue: motif 2; 0.3 to 8 kHz)"); plt.tight_layout(); plt.show()
print("whole recordings drawn:", ", ".join(shown))
E
cat > c_raster.py <<'E'
# Motifs aligned at their matched onset, on each electrode's day in the primary group test. Song and neural envelopes, each row scaled
# to its own maximum, the best match at the top. The red line is the cut of the primary reading.
E1 = [(b, BIRDS[b]["el"][0]) for b in BIRDS]; fig, ax = plt.subplots(len(E1), 2, figsize=(11, 20)); rows = []
for (b, e), (a1, a2) in zip(E1, ax):
    d = V0[b, e]["days"][0]; H = sorted([h for h in M[b] if h["md"] == d and h["c"] == 0 and h["ok"][e]], key=lambda h: -h["r"]); r = np.array([h["r"] for h in H])
    S, N = np.array([h["se"].astype(float) for h in H]), np.array([h["ne"][e, "d", "long"] for h in H]); z = lambda Y: (Y - Y.mean(1, keepdims=True)) / Y.std(1, keepdims=True)
    k = int((r >= CUT).sum()); bands = {"high": r >= CUT, "mid": (r >= .7) & (r < CUT), "low": r < .7}; o = dict(bird=b, electrode=e, age=hvc.age(b, d))
    for nm, Y in (("song", S), ("neural", N)):
        for bn, q in bands.items():
            # correlation of each motif with the mean of the motifs over the cut, leaving itself out of that mean
            Z = z(Y); s, n = Z[bands["high"]].sum(0), k
            c = [np.corrcoef(Z[i], s - Z[i] if bands["high"][i] else s)[0, 1] for i in np.flatnonzero(q)] if k > 1 else []
            o[f"{nm}_{bn}"] = np.median(c) if len(c) else np.nan
    for bn, q in bands.items(): o[f"n_{bn}"] = int(q.sum())
    rows.append(o)
    for a, Y in ((a1, S), (a2, N)):
        a.imshow(Y / Y.max(1, keepdims=True), aspect="auto", extent=(0, Y.shape[1] / hvc.FE, len(Y), 0), cmap="viridis", vmin=0, vmax=1, interpolation="nearest"); a.axhline(k, color="red", lw=1)
    a1.set_ylabel(f"{b} e{e}\nmotif"); a1.set_title("song envelope", fontsize=8); a2.set_title("neural envelope", fontsize=8)
ax[-1, 0].set_xlabel("s"); ax[-1, 1].set_xlabel("s"); plt.tight_layout(); plt.show()
print(f"Median correlation of single motifs with the mean of the day's motifs over the cut. high: r >= {CUT:.3f}, mid: 0.7 to {CUT:.3f}, low: 0.6 to 0.7; n_: number of motifs.")
print(pd.DataFrame(rows).round(2).to_string(index=False))
E
cat > c_syl.py <<'E'
# The tracked syllable: the best match of the first, a middle and the last day of each series, with the window that is measured in red,
# and the length of the sound found in that window on every day.
fig, ax = plt.subplots(4, 3, figsize=(13, 9))
for A, b in zip(ax, ("bu81", "bu57", "bu46", "bu70")):
    e = BIRDS[b]["el"][-1]; ds = hvc.days_of(b, M[b], e, CUT, minn=5)
    for a, d in zip(A, (ds[0], ds[len(ds) // 2], ds[-1])):
        h = max((h for h in M[b] if h["md"] == d and h["c"] == 0 and h["ok"][e]), key=lambda h: h["r"]); i = h["i"] * hvc.DOWN; L = len(templates[b][0][1])
        sono(a, song(b, h["name"])[i:i + L]); a.plot(hvc.SYLLABLE[b], [7600] * 2, color="red", lw=4); a.set_title(f"{b}, {hvc.age(b, d)} days, r = {h['r']:.2f}, entropy variance {h['ev'][0]:.2f}", fontsize=8)
plt.tight_layout(); plt.show()
for b in ("bu81", "bu57", "bu46", "bu70"):
    e = BIRDS[b]["el"][-1]
    for cut in (CUT, .7):
        o = []
        for d in hvc.days_of(b, M[b], e, cut, minn=5):
            L = 1e3 * np.array([h["ev"][2] for h in M[b] if h["md"] == d and h["c"] == 0 and h["r"] >= cut and h["ok"][e]]); o.append(f"{hvc.age(b, d)}: {np.nanmedian(L):.0f} ({np.nanstd(L):.0f})")
        print(f"{b}, cut {cut:.3f}, window {1e3 * (hvc.SYLLABLE[b][1] - hvc.SYLLABLE[b][0] + .03):.0f} ms, median length of sound in ms (SD) by age:", ", ".join(o))
E
cat >> c_sup3.py <<'E'
print("series that pass, all seeds, number of the 12 combinations of order, signal and measure:")
print(G3[G3.passes].groupby(["bird", "electrode", "motif", "cut", "seed"], sort=False).size().unstack("seed", fill_value=0).to_string())
E
python3 - <<'E'
import os
s=open('t1.py').read()
s=s.replace('for f in sys.argv[1:]:','recs["bu70"]=R70\nwith contextlib.redirect_stdout(io.StringIO()): exec(C["c04"])\n_n=[0]\ndef _show(): _n[0]+=1; plt.savefig(T_+f"fig_{f}_{_n[0]}.png",dpi=70); plt.close("all")\nplt.show=_show\nfor f in sys.argv[1:]:')
open('t1.py','w').write(s)
E
cd - >/dev/null
(time timeout 900 $TMPDIR/v/bin/python $TMPDIR/w/t1.py c_40.py c_99.py c_rms0.py c_rms3.py) 2>&1 | sed -n '/=====/,$p'
```

**Agent calls Bash**

```bash
(time timeout 900 $TMPDIR/v/bin/python $TMPDIR/w/t1.py c_sono.py c_raster.py c_syl.py) 2>&1 | sed -n '/=====/,$p'; ls $TMPDIR/w/*.png
```

```
======= c_40.py 11.892489671707153
======= c_99.py 22.046284914016724
 cut              series  days  F_dur  F_rate  dur_99  rate_99         dur~age        rate~age          dur~ev  mean_dur  mean_rate
 0.9         as recorded    19 1270.5  2137.0    43.6      7.5 -0.11 (p 0.668)  0.17 (p 0.496)  0.19 (p 0.445)      21.5       23.2
 0.9      without day 99    18   40.0    56.4     0.0      0.0  0.16 (p 0.529)  0.18 (p 0.467) -0.01 (p 0.980)      20.3       24.1
 0.9 day 99 in two parts    19   38.1    53.8    20.4     24.0  0.15 (p 0.532)  0.19 (p 0.447)  0.00 (p 0.999)      20.3       24.1
 0.7         as recorded    19 1820.8  1606.8    45.5      7.7 -0.05 (p 0.826)  0.13 (p 0.607)  0.07 (p 0.783)      23.7       21.8
 0.7      without day 99    18   85.3    41.4     0.0      0.0  0.41 (p 0.093)  0.00 (p 0.996) -0.05 (p 0.853)      22.5       22.6
 0.7 day 99 in two parts    19   82.0    39.5    22.6     22.7  0.40 (p 0.089) -0.00 (p 0.989) -0.04 (p 0.855)      22.5       22.6
======= c_rms0.py 35.96193790435791
wire minus reference, as acquired: juvenile 1137, adult 856 raw counts, ratio 1.33 (paper 1.71), p = 0.00152 (seeds 0.00121 to 0.00252), n = 16 and 18 days
wire minus reference, 300 to 6,000 Hz: juvenile 963, adult 712 raw counts, ratio 1.35 (paper 1.71), p = 0.00096 (seeds 0.000677 to 0.00148), n = 16 and 18 days
wire, as acquired: juvenile 876, adult 596 raw counts, ratio 1.47 (paper 1.71), p = 0.000152 (seeds 8.43e-05 to 0.000224), n = 16 and 18 days
wire, 300 to 6,000 Hz: juvenile 738, adult 497 raw counts, ratio 1.48 (paper 1.71), p = 0.0002 (seeds 8.76e-05 to 0.000258), n = 16 and 18 days
by electrode: {('blk161', 2): [780, 747, 837], ('o222', 1): [686, 717, 695], ('o222', 2): [780, 794, 826], ('r87', 1): [886, 898, 860], ('r87', 2): [759, 782, 791], ('w293', 2): [1115, 1140, 1309], ('bu15', 2): [1430], ('bu46', 2): [678, 658, 717], ('bu57', 2): [1002, 1049, 1117], ('bu70', 2): [1045, 1124, 982], ('bu81', 1): [1234, 1300, 1262], ('bu81', 2): [1413, 1
[... 12 more lines not kept]
```

```
======= c_sono.py 11.729527711868286
whole recordings drawn: blk161 3.75 s, o222 6.09 s, r87 7.77 s, w293 5.36 s, bu15 4.95 s, bu46 4.08 s, bu57 3.85 s, bu70 6.00 s, bu81 9.42 s
======= c_raster.py 16.380881786346436
Median correlation of single motifs with the mean of the day's motifs over the cut. high: r >= 0.853, mid: 0.7 to 0.853, low: 0.6 to 0.7; n_: number of motifs.
  bird  electrode  age  song_high  song_mid  song_low  neural_high  neural_mid  neural_low  n_high  n_mid  n_low
blk161          2  200       0.96      0.93      0.73         0.86        0.80        0.75     116     82      9
  o222          1  255       0.98      0.77      0.69         0.73        0.01       -0.10     625     38    131
   r87          1  145       0.92      0.82      0.70         0.60        0.53        0.54       2     14      7
  w293          2  194       0.96      0.79      0.66         0.28        0.20        0.07      57     12     25
  bu15          2   95       0.95      0.89      0.64         0.56        0.56        0.22     881     76     15
  bu46          2   65       0.94      0.89      0.79         0.80        0.75        0.65      27    312     65
  bu57          2   59       0.94      0.86      0.73         0.40        0.32        0.19      16    204    112
  bu70          2   93       0.97      0.89      0.67         0.76        0.50        0.02     260   1107    859
  bu81          1   81       0.91      0.87      0.71         0.41        0.57        0.44       3    435    341
======= c_syl.py 19.67483949661255
bu81, cut 0.853, window 210 ms, median length of sound in ms (SD) by age: 82: 174 (10), 83: 185 (13), 84: 180 (11), 85: 179 (11), 86: 179 (11), 87: 177 (11), 88: 182 (13), 89: 181 (10), 90: 189 (10), 91: 183 (9), 92: 178 (9)
bu81, cut 0.700, window 210 ms, median length of sound in ms (SD) by age: 67: 190 (22), 73: 157 (24), 74: 155 (27), 75: 161 (23), 76: 167 (19), 77: 161 (20), 78: 153 (23), 79: 148 (19), 80: 143 (19), 81: 161 (19), 82: 169 (20), 83: 1
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig_sng130202_0318v2_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig_c_raster.py_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig_c_syl.py_3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/c_s4.py <<'E'
# Blue-70 with and without day 99, whose burst duration is an artefact of the level step.
rows = []
for cut in (CUT, .7):
    ds = hvc.days_of("bu70", M["bu70"], 2, cut, minn=5); T = {d: 1e3 * np.nanmean(hvc.day_table(M["bu70"], d, 2, cut)["dur"]) for d in ds}
    for n, dd in (("all days", ds), ("without day 99", [d for d in ds if d != "0423"])):
        o = [stats.pearsonr([sim[k, round(cut, 3), "bu70", d] for d in dd], [T[d] for d in dd]) for k in range(5 if cut == CUT else 1)]
        rows.append(dict(cut=round(cut, 3), series=n, days=len(dd), r=o[0][0], p=o[0][1], r_min=min(x[0] for x in o), r_max=max(x[0] for x in o), p_min=min(x[1] for x in o)))
print("Blue-70, similarity against burst duration (claim's seed; range over five seeds at the first cut):"); print(pd.DataFrame(rows).round(3).to_string(index=False))
E
cat > $TMPDIR/w/c_35.py <<'E'
import multiprocessing as _mp
hvc.pmap=lambda f,jobs,procs=2: _mp.get_context("fork").Pool(procs).map(f,jobs,chunksize=1)
exec(C["c35"])
E
(time timeout 900 $TMPDIR/v/bin/python $TMPDIR/w/t1.py c_35.py c_s4.py) 2>&1 | sed -n '/=====/,$p'
```

**Agent calls Bash**

```bash
(time timeout 900 $TMPDIR/v/bin/python $TMPDIR/w/t1.py c_sup3.py) 2>&1 | sed -n '/combinations of readings/,$p'
```

**Agent calls Bash**

```bash
sed -n '/^verifications/,/^[a-z_]*:/p' attempts/*.yaml 2>/dev/null | head -60; ls attempts | head; ls schemas schema 2>/dev/null; grep -n -A60 '"verifications"' schema*/attempt*.json | head -120; ls docs/archives* ; ls tools/ | head -50
```

```
======= c_35.py 12.242204189300537
threshold from 288 pairs of motifs of different birds: 0.667
share of stretches under the threshold: 25% between motifs of one bird, 5% between birds (by construction)
  cut bird  electrode mature_day  seed  days  sim_min  sim_max  r_sim_age      r     p  passes
0.853 bu46          2         in     0     6    9.802   12.269      0.203 -0.336 0.514   False
0.853 bu46          2        out     0     5    9.802   12.061     -0.293  0.080 0.898   False
0.853 bu57          2         in     0    10    7.922   15.984      0.770  0.200 0.580   False
0.853 bu57          2        out     0     9    7.922   15.984      0.808  0.165 0.671   False
0.853 bu70          2         in     0    19    8.109   18.231      0.836 -0.123 0.616   False
0.853 bu70          2        out     0    18    8.109   18.231      0.806 -0.085 0.737   False
0.853 bu81          1         in     0    11   15.106   22.664      0.663 -0.292 0.383   False
0.853 bu81          1        out     0    10   15.106   22.664      0.561 -0.130 0.721   False
0.853 bu81          2         in     0    11   15.106   22.664      0.663 -0.388 0.238   False
0.853 bu81          2        out     0    10   15.106   22.664      0.561 -0.259 0.470   False
0.700 bu46          2         in     0     6    7.225   13.929     -0.263  0.178 0.736   False
0.700 bu46          2        out     0     5    7.225   13.929     -0.570  0.384 0.524   False
0.700 bu57          2         in     0    10    7.240   14.200      0.923  0.204 0.572   False
0.700 bu57          2        out     0     9    7.240   14.200      0.951  0.091 0.816   False
0.700 bu70          2         in     0    19    6.147   13.809      0.834 -0.115 0.640   False
0.700 bu70          2        out     0    18    6.147   13.620      0.809 -0.083 0.744   False
[... 33 more lines not kept]
```

```
combinations of readings (motif, cut, order, signal, measure) in which at least one series passes, by seed: ['4 of 96', '21 of 96', '16 of 96', '11 of 96', '12 of 96']
series that pass, all seeds, number of the 12 combinations of order, signal and measure:
seed                         1  2   3  4  0
bird electrode motif cut                   
bu46 2         1     0.600   3  0   0  0  0
               2     0.600  10  6  10  8  0
bu81 2         2     0.853   8  4   1  4  4
     1         2     0.700   0  6   0  0  0
78.64129209518433

real	1m24.101s
user	1m19.720s
sys	0m3.570s
```

```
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
  - claim: table3-all-participants
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
      within tolerance (Mild 64 against 68 +/- 6.8).
    response: No change.
  - claim: table3-analysis-subset
    agrees: true
    outcome: reproduced
    reason: Cell 18 gives 53 / 20 / 33, 26 M / 27 F, tremors 10, sidedness 7/8/5. This holds under O6 a
[... 180 more lines not kept]
```

**Agent**

Development is finished. No outcome changes; several statements need correcting. I'm now rebuilding the notebook with the new cells and conclusions.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'E'
import json,os
W=os.environ["TMPDIR"]+"/w/"; P="entries/crandall-2007/reproduce_crandall_2007.ipynb"
nb=json.load(open(P)); L=nb["cells"]; I={c["id"]:c for c in L}
rd=lambda f: open(W+f).read().rstrip()
def setsrc(i,s): I[i]["source"]=s.strip("\n").splitlines(True)
def sub(i,a,b):
    s="".join(I[i]["source"]); assert s.count(a)==1,(i,s.count(a),a); I[i]["source"]=s.replace(a,b).splitlines(True)
def after(i,n,kind,s,tags=()):
    c=dict(cell_type=kind,id=n,metadata=({"tags":list(tags)} if tags else {}),source=s.strip("\n").splitlines(True))
    if kind=="code": c.update(execution_count=None,outputs=[])
    L.insert(L.index(I[i])+1,c); I[n]=c

sub("c14",'print("Blue-81, 7 days','''print("Blue-57 has its first matched motifs at", int(days[(days.bird == "bu57") & (days.r60 > 0)].age.min()), "days, younger than any bird in the paper (62).")
print("Blue-81, 7 days''')
after("c17","c17a","markdown",'''
The whole songs that the motifs were taken from, with both picks marked. The rule was the syllable sequence that the
bird repeats. No recording shows which motif the paper's observer chose, and the start and end times were visible when
the picks were made, before their durations were tabulated.
''')
after("c17a","c17b","code",rd("c_sono.py"))
sub("c18","2940 (O3 a), wire minus reference (O4 a), bursts","2940 (O3 a), wire minus reference (O4 a), burst rate as the number of bursts per motif duration (O5 a), bursts")
sub("c18","(reading a of the days).","""(reading a of the days). The O5 choice was not
named with the others in the first version of this notebook. It is the plain meaning of a rate in Hz, and it decides
whether fig2d has p below 0.05.""")
after("c20","c20a","code",rd("c_raster.py"))
after("c20a","c20b","markdown",'''
In every bird the motifs over the red line line up. Lower cuts take in other song in Orange-222 and Blue-70, where the
neural envelopes of matches at 0.6 to 0.7 no longer follow those over the cut (median correlations of -0.10 and 0.02).
In the other birds many matches below the cut are the same motif, so a cut set on Black-161 is strict for them: it leaves
3 of 779 matches in Blue-81, 16 of 332 in Blue-57 and 2 of 23 in Red-87 on these days.

### Ages, small counts and the full grid of readings
''')
after("c20b","c20c","code",rd("c_group.py"),["claim:fig2c-burst-duration","claim:fig2d-burst-rate"])
after("c20c","c20d","code",rd("c_grid.py"),["claim:fig2c-burst-duration","claim:fig2d-burst-rate"])
setsrc("c21",'''
**Result: partially reproduced, on assumptions.** Juvenile bursts are longer: the median over electrodes is
23.5 ms against 19.5 ms in adults, with p = 0.055 (six electrodes each; exact p = 0.065). Changing one reading at a time,
the direction holds in every variant. p is below 0.05 in some (wire alone 0.016, low-pass order 5880 0.025, no edge bursts
0.037, mean over bursts 0.025) and not in others (all adult days 0.078, cut 0.8 0.055, cuts 0.7 and 0.6 0.200, order 256
0.200, second motif 0.749). Over all 256 combinations the direction holds in 237 and p is below 0.05 with it in 67. The
outcome rests on the primary reading.

The missed significance may come from missing data. Blue-70 enters at 93 days and Blue-15 at 95, ages at which the
paper says bursts have reached adult values, and they have the shortest juvenile bursts (20.0 and 20.95 ms). Without them
the medians are 26.3 and 19.5 ms, p = 0.033 (exact 0.038), for 4 and 6 electrodes. That set is still not the paper's: Blue-81
enters at 81 days and Blue-57 at 59. Kept to 62 to 72 days, two juvenile electrodes remain at the cuts of 0.853 and 0.8
(p = 0.096 and 0.046, exact 0.143 and 0.071) and four at 0.7 and 0.6 (p = 0.286 and 0.136), always with longer juvenile bursts.
Some values rest on very few motifs, 2 for each Red-87 electrode and 3 for each Blue-81 electrode. With at least 10 motifs a
day p is 0.033, without Red-87. So these files neither confirm nor refute a significant difference at the paper's ages.
''')
setsrc("c24",'''
**Result: partially reproduced, on assumptions.** The adult median is higher, 24.4 against 22.0 Hz, with
p = 0.078 (exact 0.093). With the inverse of the onset interval it is 25.2 against 21.8 Hz, p = 0.025. The adult median is higher in
all variants but one with the first definition (second motif, 24.8 against 25.1 Hz, p = 0.873) and one with the second
(cut 0.7 with all adult days, 23.94 against 23.95 Hz, p = 0.631), and p is below 0.05 in only some. Over all 192 combinations of
readings (table above) the direction holds in 181 and p is below 0.05 with it in 84.

As for duration, the missed significance may come from missing data. Without Blue-15 and Blue-70, which enter at 95 and 93
days, p is 0.033 (exact 0.038). At 62 to 72 days p is 0.182 and 0.317 with two juvenile electrodes (cuts 0.853 and 0.8), 0.286
and 0.019 with four (cuts 0.7 and 0.6). With at least 10 motifs a day it is 0.055. The electrodes' rates, 15.4 to 26.7 Hz, are on
the scale of the rates in the paper's text and not of its Figure 2D (11.8 to 18.9 Hz).
''')
after("c26","c26a","code",rd("c_thr.py"),["claim:burst-threshold-robust"])
setsrc("c27",'''
**Result: not reproduced, on assumptions.** In the primary reading none of the four tests has p below 0.05: with
the median, duration 0.078 and rate 0.055; with the mean plus one SD, 0.873 and 0.423. All four differences have
the paper's direction. Other readings pass one to three of the four tests, never all: 3 with the wire alone (duration 0.037 and
rate 0.025 with the median, rate 0.037 with the mean plus one SD), 1 with the inverse of the onset interval, 1 without Blue-15 and
Blue-70 (rate with the median, 0.033; duration 0.055). By the wording of the criterion ("some do") those would be partially
reproduced. At 62 to 72 days (cut 0.6) none passes. With the mean plus one SD duration never passes (p from 0.109 to 1.000),
and with the second motif its direction reverses. The tests with the mean itself are also above 0.05 here (0.055 and 0.078), so
this says that the differences are weak in these data, more than that the threshold matters.
''')
after("c32","c32a","code",rd("c_sup3.py"),["claim:supfig3-second-juvenile"])
after("c32a","c32b","code",rd("c_syl.py"))
setsrc("c33",'''
**Result: not reproduced, on assumptions.** This covers Blue-46, Blue-57 and Blue-81 only. The paper's bird is not named. It may be
Blue-15, whose younger days are not in the files. In the primary reading no juvenile passes at any cut or under any of the
five seeds. At the count-calibrated cut the correlations are 0.53 and 0.31 for the two electrodes of Blue-81 (11 days,
p = 0.098 and 0.347), -0.48 for Blue-57 (10 days, p = 0.158) and -0.49 for Blue-46 (6 days, p = 0.323). Nor does any pass under the
claim's seed when the signal, the filter order, the edge bursts, the mean over bursts or the second motif is changed alone.

Of the 96 combinations of readings, 4 have a passing series under the claim's seed and 11 to 21 under the others, all of them
with the second motif or a cut of 0.6. Under the claim's seed it is electrode 2 of Blue-81 with the second motif, where burst duration falls as
entropy variance rises (r down to -0.55). Electrode 1 of the same bird has positive correlations there (0.14 to 0.41). With
at least 8 series tried for each cut, this is weak support, and the outcome stays that of the primary reading.

The sign rule matters for one series. Electrode 1 of Blue-81 has p below 0.03 at cuts of 0.8 and 0.7 under all five seeds (r = 0.59 to
0.76), and fails only because entropy variance rises with age there while bursts do not shorten. The paper prints no sign and says
"regardless of the direction of developmental change"; the rule is the claims file's reading of that. Electrode 2 of the
same bird is not significant at these cuts (p = 0.065 to 0.277), so the support would be weak without the rule too. In Blue-57 at 0.7 the
correlation is negative (r = -0.71, p = 0.021) while entropy variance falls.

The syllable is followed by its place in the motif. The sonograms show the same syllable in the window on early and late days, and at the
primary cut the length of sound in it stays within 174 to 189 ms in Blue-81, 190 to 197 in Blue-57 and 272 to 283 in Blue-46. At the cut of 0.7 it
moves more in Blue-81 (143 to 192 ms), so the correlations at that cut may partly reflect how the sound is cut out.
''')
after("c35","c35a","code",rd("c_s4.py"),["claim:supfig4-similarity-correlation"])
setsrc("c36",'''
**Result: blocked, data missing.** The claim depends on fig3d and its first reading is Blue-70, whose first 21 days are not in the
files. It would be reproduced if either that bird or the second juvenile of Supplementary Fig. 3 passed, so a failure of
the second reading alone cannot settle it. This is why it is blocked while supfig3, which asks only about birds other than
Blue-70, is tested. The second reading was run and does not support the claim: under the claim's seed r is -0.29
(p = 0.383) and -0.39 (p = 0.238) at the two electrodes of Blue-81, with one seed of five below 0.05 at each, and Blue-57 and Blue-46 never
pass.

In Blue-70 from 93 to 111 days r is -0.12 (p = 0.616), and the negative sign comes from day 99, whose burst duration is an artefact:
without it r is 0.22 (p = 0.386). Similarity to the most mature day rises with age in Blue-70 (r = 0.84) and Blue-81
(r = 0.66). The measure is a weak stand-in for Sound Analysis Pro: 25% of the sound matches between motifs of one bird, against 5%
between birds, and its percentages cannot be compared with that program's.
''')
after("c41","c41a","code",rd("c_99.py"),["claim:fig3d-duration-falls-with-age"])
setsrc("c43",'''
**Result: blocked, data missing.** The claims compare days before 80 with days after 85 or place a change at 80
to 85 days, and no recording is younger than 93 days. From 93 to 111 days burst duration and rate have no trend with
age (r = -0.11, p = 0.668 and r = 0.17, p = 0.496), and duration does not follow entropy variance (r = 0.19, p = 0.445).
Entropy variance rises (r = 0.59, p = 0.008), which says nothing about the fall the paper reports before those days.

Day 99 is an artefact. The electrode's level steps up that afternoon and one daily mean fits neither half, so the day comes out at
43.6 ms and 7.5 Hz. With a threshold for each part of the day it gives 20.4 ms and 24.0 Hz. Without it duration and entropy
variance have r = -0.01 (p = 0.980), and the ANOVA over days falls from F = 1270.5 to 40.0 for duration and from 2137.0 to
56.4 for rate.

fig3de has a part that can be tested. The mean from 90 days on lies inside the range of the adult electrodes for duration
(21.5 ms in 17.8 to 23.7) and rate (23.2 Hz in 22.0 to 26.7), and without day 99 the means are 20.3 ms and 24.1 Hz, so both plateau
parts hold. Read literally, the criterion's "some of the four hold" would make this partially reproduced. It is kept
blocked, because the transition at 80 to 85 days is the core of the claim and cannot be tested, and a plateau without the change
before it does not show development.
''')
setsrc("c46",'''
**Result: blocked, data missing.** The recordings stop 0.5 s before and after each song, and no longer silence is
there to give a baseline. Neither baseline that can be computed decides the claim, and the leads and lags above are not evidence for
or against it. Baseline (a) is the mean of the same padding that is tested, so a crossing is nearly certain. Baseline (b) is the lowest
100 ms of each recording, which the average rarely reaches, so leads and lags run to about the end of the padding in nearly every
bird, adults included. In Blue-81 at 67 days they reach it (both electrodes), and the lead does in Black-161 as well.

A measure without a baseline fits the paper for its two example birds: 250 to 500 ms from the song, activity is 1.09 and
0.93 of its level at the song's edges in Blue-81 at 67 days, and 0.68 to 0.72 in Black-161. The other juveniles (median 0.69 to
0.80) are not set apart from the adults (0.67 to 0.87).
''')
after("c48","c48a","code",rd("c_rms3.py"),["claim:near-vocalization-rms"])
sub("c49","The ratio is 1.33 to 1.48 over the readings, against 1.71 in the paper. This has the paper's direction, if the gain was the same\nin all birds, which the files do not say.",
"""The ratio is 1.33 to 1.48 over the readings, against 1.71 in the paper. With three
random days of each electrode, the criterion's other reading, the ratio is 1.41 (p = 0.0006), and 1.40 to 1.66 over readings and
seeds. Juveniles have 16 days and not 18, because Blue-15 has one day with enough silence. This has the paper's direction, if the gain
was the same in all birds, which the files do not say.""")
sub("c51","Three of the five\njuveniles enter the group comparison at 81 to 95 days, not 62 to 72.","Three of the five\njuveniles enter the group comparison at 81 to 95 days, not 62 to 72, and one at 59, so the missed significance of the group\ntests may come from missing data.")
sub("c51","- The files have no voltage","- Blue-57 has motifs from 59 days of age, younger than any bird the paper lists.\n- The files have no voltage")
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")
E
cd $TMPDIR/w && python3 - <<'E'
s=open('c_99.py').read()
s=s.replace("X.dur[X.age == 99].sum()","round(X.dur[X.age == 99].mean(), 1)").replace("X.rate[X.age == 99].sum()","round(X.rate[X.age == 99].mean(), 1)").replace("F_dur=stats","F_dur=stats").replace(").statistic",").statistic.round(1)").replace("mean_dur=X.dur.mean(), mean_rate=X.rate.mean()","mean_dur=round(X.dur.mean(), 1), mean_rate=round(X.rate.mean(), 1)").replace("pd.DataFrame(rows).round(1)","pd.DataFrame(rows)")
open('c_99.py','w').write(s)
s=open('c_sup3.py').read().replace('fill_value=0).to_string()','fill_value=0).sort_index(axis=1).to_string()'); open('c_sup3.py','w').write(s)
E
cd - >/dev/null; tail -c 20 entries/crandall-2007/reproduce_crandall_2007.ipynb | xxd | tail -2; head -c 100 entries/crandall-2007/reproduce_crandall_2007.ipynb
python3 $TMPDIR/w/build.py && sed -i 's/floor=0.6, procs=16/floor=0.6, procs=12/' entries/crandall-2007/hvc.py
git diff --stat; date -u
$TMPDIR/v/bin/python $TMPDIR/w/t1.py c_40.py c_99.py 2>&1 | sed -n '/c_99/,$p'; python tools/entry.py check entries/crandall-2007 2>&1 | tail -20
```

```
00000000: 6266 6f72 6d61 745f 6d69 6e6f 7222 3a20  bformat_minor": 
00000010: 350a 7d0a                                5.}.
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c00",
   "metadata": {},
   "source": [
     entries/crandall-2007/hvc.py                       |  53 ++-
 .../crandall-2007/reproduce_crandall_2007.ipynb    | 455 +++++++++++++++++++--
 2 files changed, 447 insertions(+), 61 deletions(-)
Tue Dec 22 23:49:53 UTC 2026
======= c_99.py 22.288527727127075
  cut              series  days  F_dur  F_rate  dur_99  rate_99         dur~age        rate~age          dur~ev  mean_dur  mean_rate
0.853         as recorded    19 1270.5  2137.0    43.6      7.5 -0.11 (p 0.668)  0.17 (p 0.496)  0.19 (p 0.445)      21.5       23.2
0.853      without day 99    18   40.0    56.4     NaN      NaN  0.16 (p 0.529)  0.18 (p 0.467) -0.01 (p 0.980)      20.3       24.1
0.853 day 99 in two parts    19   38.1    53.8    20.4     24.0  0.15 (p 0.532)  0.19 (p 0.447)  0.00 (p 0.999)      20.3       24.1
0.700         as recorded    19 1820.8  1606.8    45.5      7.7 -0.05 (p 0.826)  0.13 (p 0.607)  0.07 (p 0.783)      23.7       21.8
0.700      without day 99    18   85.3    41.4     NaN      NaN  0.41 (p 0.093)  0.00 (p 0.996) -0.05 (p 0.853)      22.5       22.6
[... 4 more lines not kept]
```

**Agent**

Checks pass. Before the full run I'm fixing two sentences I caught against the outputs (White-293 also has false low-cut matches; Blue-81 at cut 0.7 correlates positively), and updating the README.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
P="entries/crandall-2007/reproduce_crandall_2007.ipynb"; nb=json.load(open(P)); I={c["id"]:c for c in nb["cells"]}
def sub(i,a,b):
    s="".join(I[i]["source"]); assert s.count(a)==1,(i,a); I[i]["source"]=s.replace(a,b).splitlines(True)
sub("c20b","in Orange-222 and Blue-70, where the\nneural envelopes of matches at 0.6 to 0.7 no longer follow those over the cut (median correlations of -0.10 and 0.02).","in Orange-222, White-293 and Blue-70, where\nthe neural envelopes of matches at 0.6 to 0.7 no longer follow those over the cut (median correlations of -0.10, 0.07 and 0.02).")
sub("c36","Blue-57 and Blue-46 never\npass.","Blue-57 and Blue-46 never\npass. At a cut of 0.7 electrode 1 of Blue-81 goes the other way (r = 0.49, p = 0.025).")
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")
p="entries/crandall-2007/README.md"; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("where the paper prints 23.1 ms and 22.2 Hz.\n","""where the paper prints 23.1 ms and 22.2 Hz.

The two group comparisons are not at the paper's ages. Blue-15 and Blue-70 have no song before 95 and 93 days in the files,
and the paper's juveniles were 62 to 72 days old. Without these two birds both differences have p = 0.033. The notebook
also shows the group tests at 62 to 72 days, where two to four juvenile electrodes remain, and over the full grid of
readings. The second-juvenile test covers Blue-46, Blue-57 and Blue-81 only.
""")
r("- `hvc.py`: reading the zips","- `hvc.py`: reading the zips")
open(p,"w").write(s)
p="entries/crandall-2007/hvc.py"; s=open(p).read()
r("  envelope step        40","  burst rate           bursts per motif duration (O5 a) in the primary reading; 1 / onset interval is shown\n  envelope step        40")
open(p,"w").write(s)
E
grep -n "def.*hash\|README\|runtime" tools/entry.py | head; sed -n 595,640p tools/entry.py; python tools/entry.py check entries/crandall-2007 | tail -3; sed -n 1,14p entries/crandall-2007/hvc.py
```

```
375:                                    f"to the notebook and the README, and remove it from `findings`")
596:def file_hash(path: Path) -> str:
601:def entry_hash(entry_dir: Path) -> str:

def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
[... 44 more lines not kept]
```

**Agent**

Now the full run. While it executes I'll write the attempt record alongside it; that file isn't an input to the run.

**Agent calls Bash**

```bash
sed -i 's/runtime_minutes: 21/runtime_minutes: 23/' entries/crandall-2007/entry.yaml; sed -i 's/about 21 minutes/about 23 minutes/' entries/crandall-2007/README.md; date -u; python tools/entry.py all entries/crandall-2007 2>&1 | tail -15; date -u; cat executed/crandall-2007/result.json
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
import yaml
P="attempts/crandall-2007-01.yaml"; D=yaml.safe_load(open(P)); O={o["claim"]:o for o in D["outcomes"]}
def sub(c,a,b,k="notes"):
    s=O[c][k]; assert s.count(a)==1,(c,s.count(a),a); O[c][k]=s.replace(a,b)
sub("fig1-activity-outlasts-vocalization","so the lower bounds cannot be ordered. With the mean of the silent padding, all are below 200 ms in both birds except one lead of Blue-81 at 73 days (295 ms).",
 "so the lower bounds cannot be ordered. This baseline is so low that nearly every bird, adults included, reaches about the end of the padding. The mean of the silent padding is the other baseline, and it is made of the activity under test, so a crossing is nearly certain. Neither set of leads and lags is evidence for or against the claim.")
sub("near-vocalization-rms","The direction is the paper's","With three random days of each electrode, the criterion's other reading, the ratio is 1.41, p = 0.0006, and 1.40 to 1.66 over readings and seeds. Juveniles have 16 days and not 18, as Blue-15 has one. The direction is the paper's")
sub("fig2c-burst-duration","Without Blue-15 and Blue-70 the medians are 26.3 and 19.5 ms, p = 0.033.",
 "Over all 256 combinations of readings the direction holds in 237 and is significant in 67. The missed significance may come from missing data. Blue-15 and Blue-70 enter at 95 and 93 days, when the paper says bursts have reached adult values, and have the shortest juvenile bursts. Without them the medians are 26.3 and 19.5 ms, p = 0.033 (4 and 6 electrodes). At 62 to 72 days p is 0.096 and 0.046 with two juvenile electrodes (cuts 0.853 and 0.8) and 0.286 and 0.136 with four (cuts 0.7 and 0.6), with longer juvenile bursts each time. The exact form of the test gives 0.065 for 0.055, 0.038 for 0.033 and 0.071 for 0.046.")
sub("fig2c-burst-duration","Juveniles are higher under every reading.","Juveniles are higher in every variant that changes one reading.")
sub("fig2d-burst-rate","The electrodes' rates (15.4","Over all 192 combinations of readings the direction holds in 181 and is significant in 84. The missed significance may come from missing data. Without Blue-15 and Blue-70, which enter at 95 and 93 days, p = 0.033. At 62 to 72 days p is 0.182, 0.317, 0.286 and 0.019 at cuts of 0.853, 0.8, 0.7 and 0.6, with two, two, four and four juvenile electrodes. The electrodes' rates (15.4")
sub("burst-threshold-robust","The tests with the mean itself","Other readings pass one to three of the four tests and none passes all. The inverse of the onset interval gives one, and leaving out Blue-15 and Blue-70 gives one (rate with the median, 0.033, duration 0.055). At 62 to 72 days (cut 0.6) none passes. With the mean plus one SD duration never passes (p 0.109 to 1.000). The tests with the mean itself")
O["burst-threshold-robust"]["deviations"].append("The inverse of the onset interval (O5 b) is a variant, and the four tests use bursts divided by motif duration.")
late=[d for d in O["fig2c-burst-duration"]["deviations"] if d.startswith("Three of five")][0]
new=late.rstrip(".")+". Blue-57 enters at 59 days, younger than any bird in the paper. The tests without Blue-15 and Blue-70 and at 62 to 72 days are shown."
for c in ("fig2c-burst-duration","fig2d-burst-rate","burst-threshold-robust"):
    L=O[c]["deviations"]; L[L.index(late)]=new
O["fig2d-burst-rate"]["deviations"].append("Red-87 has 2 motifs and each Blue-81 electrode 3 on the day used. Days with 10 or more motifs are a variant (p = 0.055, without Red-87).")
for c in ("fig2c-burst-duration","fig2d-burst-rate","burst-threshold-robust","supfig3-second-juvenile"):
    L=O[c]["deviations"]; i=[k for k,d in enumerate(L) if d.startswith("Assumption (O2)")][0]
    L[i]=L[i].rstrip(".")+". The cut is strict in other birds (3 of 779 matches of Blue-81 on the day used), and at 7 days it gives 203 matches in Black-161 against the paper's 103."
sub("fig3d-duration-falls-with-age","at 43.6 ms.","at 43.6 ms, and F = 40.0 without that day. A threshold for each half of day 99 gives 20.4 ms, so the 43.6 ms is an artefact.")
sub("fig3e-rate-rises-with-age","p = 0.496).","p = 0.496). The rate of 7.5 Hz on day 99 is an artefact of the electrode's level step (24.0 Hz with a threshold for each half of the day).")
sub("fig3de-transition-and-plateau","or 20.3 ms and 24.1 Hz without day 99.","or 20.3 ms and 24.1 Hz without day 99. Read literally, two of four parts holding would make the claim partially reproduced. It is kept blocked because the transition is its core and cannot be tested.")
sub("fig4b-burst-duration-entropy-variance","p = 0.445).","p = 0.445, and r = -0.01, p = 0.980 without day 99, an artefact).")
sub("supfig3-second-juvenile","No juvenile passes at any cut or under any of the five seeds.","No juvenile passes in the primary reading, at any cut or under any of the five seeds.")
sub("supfig3-second-juvenile","so the sign does not agree with bursts that shorten. Four series in three juveniles were tried; Blue-15 has one day with song.",
 "so the sign does not agree with bursts that shorten. That holds under all five seeds, and the paper prints no sign, so the rule is the claims file's reading. Electrode 2 of the same bird is not significant at these cuts. No series passes under the claim's seed when one other reading is changed. Of the 96 combinations of readings (motif, cut, filter order, signal, measure), 4 have a passing series under the claim's seed and 11 to 21 under the other four, all with the second motif or a cut of 0.6. Under the claim's seed it is electrode 2 of Blue-81 with the second motif, where electrode 1 has the opposite sign. The readings therefore do not all agree, and the outcome is that of the primary one. Four series in three juveniles were tried (Blue-46, Blue-57 and Blue-81). The paper's bird may be Blue-15, which has one day with song in the files.")
D7=O["supfig3-second-juvenile"]["deviations"]; i=[k for k,d in enumerate(D7) if d.startswith("The longest syllable")][0]
D7[i]=D7[i].rstrip(".")+". Sonograms of early and late days show the same syllable in the window. At the cut of 0.853 the daily length of its sound stays within 174 to 189 ms in Blue-81, and at 0.7 it ranges from 143 to 192 ms."
O["supfig4-similarity-correlation"]["notes"]=("The claim depends on fig3d-duration-falls-with-age, blocked for the missing days of Blue-70. It would be reproduced if either Blue-70 or the second juvenile of Supplementary Fig. 3 passed, so the second reading alone cannot settle it, while supfig3-second-juvenile asks only about other birds and is tested. "
 "The second reading was run and does not support the claim. A substitute for the Sound Analysis Pro similarity correlates with burst duration at -0.29 (p = 0.383) and -0.39 (p = 0.238) at the two electrodes of Blue-81 over 11 days, with one seed of five below 0.05 at each, and Blue-57 and Blue-46 never pass. In Blue-70 from 93 to 111 days r is -0.12 (p = 0.616), and 0.22 (p = 0.386) without day 99, an artefact. "
 "The substitute separates birds weakly (25% of sound matched within a bird, 5% between birds) and is not comparable to the program's percentages. The question for the authors is which bird Supplementary Fig. 4 shows.")

no="No change."
SU="No single-unit recordings."
R={
"fig2c-burst-duration":("partially_reproduced","Juvenile median is higher: 23.5 vs 19.5 ms, p = 0.055. Permitted readings split: p = 0.016 to 0.037 with stored wire, order 5880, no edge bursts or pooled bursts; p = 0.055 to 0.75 for the primary, other cuts, days (b), order 256 or second motif. The direction holds in every reading. Two juveniles are too old for the group test (Blue-70 at 93 days, Blue-15 at 95). Without them, p = 0.033, so the missed significance may reflect missing data, and the conclusion must say so. Both Red-87 values come from 2 motifs and both Blue-81 values from 3, because the Black-161 cut is applied to every bird.",
 "Outcome unchanged. The result text and notes now say that the missed significance may come from missing data. Added the tests without Blue-15 and Blue-70, at 62 to 72 days for four cuts and with 10 or more motifs, exact p values, the full grid of readings (256 combinations for duration), sonograms of whole songs with both picks, and aligned song and neural envelopes of the matches. The grid shows that the direction fails in 19 of the 256 combinations, which the text now gives."),
"fig2d-burst-rate":("partially_reproduced","Adult median is higher: 24.4 vs 22.0 Hz, p = 0.078; p = 0.025 with the onset-interval definition. The readings disagree on significance. The direction reverses slightly with the second motif (24.8 adult vs 25.1 juvenile) and with onset interval at cut 0.7, days (b). Without Blue-15 and Blue-70, p = 0.033. The primary reading does not name the O5 choice, which decides whether fig2d is significant. Bursts per motif duration is the better-supported one.",
 "Outcome unchanged. The primary reading now names bursts per motif duration, and says that it was not named before. The text and notes say that the missed significance may come from missing data. The added tests are those of fig2c-burst-duration, with 192 combinations for rate."),
"burst-threshold-robust":("not_reproduced","With the primary reading and bursts per motif duration, 0 of 4 tests reach p < 0.05 (median 0.078, 0.055; mean+SD 0.873, 0.423). No reading shown gives a duration effect at mean+SD (p >= 0.26). Some readings pass one to three tests (onset-interval rate, stored wire), so a literal \"some do\" gives partially_reproduced there. The threshold claim was not run without Blue-15 and Blue-70.",
 "Outcome unchanged. Added the four tests without Blue-15 and Blue-70 (1 of 4 passes), at 62 to 72 days (none), with 10 or more motifs, with the second motif and under O5 b, O6 b and O7 b. No reading passes all four, and duration with the mean plus one SD never passes. The text says which readings would give partially reproduced."),
"canonical-motif-longer-in-adults":("partially_reproduced","Only the adult median is longer: 0.75 vs 0.66 s for motif 1, 0.73 vs 0.50 s for motif 2. Ranges overlap in both sets (shortest adult 0.65 s, longest juvenile 0.72 s). The result rests on picks by eye. Could not check that the picks were fixed before durations were compared, or that they are each bird's repeated sequence.",
 "Outcome unchanged. Added sonograms of the whole songs with both picks marked, which show the repeats. The notebook now says, as the record did, that start and end times were visible when the picks were made. That order cannot be shown by an output."),
"supfig3-second-juvenile":("not_reproduced","No juvenile, electrode or cut passes both p < 0.05 and the sign rule in any of 5 seeds. Confidence is low. It was not run under all open readings; only the cut and the seed vary. The bird may be Blue-15, whose younger days are missing, so \"not reproduced\" covers only Blue-46, Blue-57 and Blue-81. Blue-81 electrode 1 has r = 0.59 to 0.75, p < 0.03, in all seeds at cuts 0.8 and 0.7 and fails only because entropy variance rises with age while duration does not fall. The sign rule is the claims file's inference.",
 "Outcome unchanged. Added the test with each other reading changed alone (none passes under the claim's seed) and over all 96 combinations (4 pass under the claim's seed, 11 to 21 under the others, all with the second motif or a cut of 0.6). The text no longer says that no juvenile ever passes, and it states the three birds covered, that Blue-15 may be the paper's bird, and the caveat on the sign rule. Added sonograms of the tracked syllable on early and late days and its length on every day. No question was put to a reader, as the claims file already says that the sign is implied and not given."),
"fig1-activity-outlasts-vocalization":("blocked","Files hold only 0.5 s around a song. Neither baseline can decide the claim. Baseline (a) is the mean of the same padding being tested, so a crossing is nearly guaranteed. Baseline (b) is the minimum 100 ms running mean, so lead and lag run to about 500 ms in nearly every bird, adults included. These numbers should not be read as evidence for or against the claim.",
 "The notebook and notes now say this of both baselines and no longer argue from the leads and lags."),
"near-vocalization-rms":("blocked","There are no 2 s silences (longest 1.53 s) and no uV scale. The deviating test on short silences supports the direction: ratio 1.33 to 1.48, p <= 0.0025. It omits reading (b), three random days. Juveniles have 16 days, not 18, because Blue-15 has one usable day.",
 "The silence of every recording is now measured, and reading (b) is run with five seeds (ratio 1.40 to 1.66). The text gives the 16 days and the reason."),
"implant-day6-comparison":("blocked","Blue-70 starts at implant day 25. The adult side matches: 22.4 ms and 22.3 Hz vs 23.1 and 22.2, both within tolerance.",no),
"implant-day7-comparison":("blocked","Blue-81 day 7 is one file with 2 matches; the paper has 41 motifs. Adult duration is in tolerance (22.2 ms). Adult rate is not (17.4 vs 24.1 Hz), on 48 usable motifs.",no),
"fig3d-duration-falls-with-age":("blocked","Blue-70 is present only at 93 to 111 days, so nothing before 80 days exists. Day 99 is an artifact kept in the correlations: the wire level doubles mid-day, so a day-wide threshold gives 43.6 ms and 7.5 Hz. The ANOVA F values are inflated too.",
 "Added the series without day 99 and with a threshold for each half of that day (20.4 ms, 24.0 Hz). F for duration falls from 1270.5 to 40.0 without it. The text calls day 99 an artefact."),
"fig3e-rate-rises-with-age":("blocked","As fig3d.","As fig3d. F for rate falls from 2137.0 to 56.4 without day 99."),
"fig3de-transition-and-plateau":("blocked","The transition is untestable. Both plateau parts are testable and hold. Read literally, \"partially reproduced when some of the four hold\" is met by the two plateau parts. I keep blocked because the transition is the core of the claim. The notebook should state this choice.","The notebook and notes now state the choice and its reason."),
"fig4a-entropy-variance-falls":("blocked","The period of decline is absent. Within 93 to 111 days, entropy variance rises (r = 0.59, p = 0.008), which does not test the claim.","The notebook now says that the rise does not bear on the claim."),
"fig4b-burst-duration-entropy-variance":("blocked","Only plateau days exist: r = 0.19, p = 0.45. From the printed, rounded tables, dropping day 99 moves duration vs entropy variance from r = 0.20 to 0.00.","Computed from the data, r is -0.01 (p = 0.980) without day 99. Notebook and notes give it."),
"supfig4-similarity-correlation":("blocked","Reading (a), Blue-70, lacks days 72 to 92. Reading (b) could be run and does not support the claim. supfig3 and supfig4 are treated inconsistently. Blocked is defensible only because Blue-70 could still satisfy the criterion, and the notebook should say this. The Blue-70 negative sign is one outlier, day 99. The similarity measure is a weak proxy, not comparable to Sound Analysis Pro percentages.",
 "The notebook and notes now give this reason and say that reading (b) does not support the claim. Added Blue-70 without day 99 (r = 0.22, p = 0.386, against -0.12 with it). The text says that the percentages cannot be compared with those of Sound Analysis Pro."),
"table1-pre-and-postmotor-neurons":("blocked",SU,no),
"table1-interneurons-premotor-projection-not":("blocked","Same as table1-pre-and-postmotor-neurons (no single-unit recordings).",no),
"table1-spike-width-same":("blocked","Same as table1-pre-and-postmotor-neurons (no single-unit recordings). Only the paper's printed means exist.",no),
"prepostmotor-neurons-auditory":("blocked","No single units and no playback.",no),
}
for c in ("prepostmotor-phasic-all-stimuli","fig6j-tutor-song-strongest","fig6j-conspecific-similarity-trend","fig6k-projection-neuron-inhibited"): R[c]=("blocked","Same as prepostmotor-neurons-auditory (no single units and no playback).",no)
assert set(R)==set(O),set(O)^set(R)
for c,(o,_,_) in R.items(): assert O[c]["outcome"]==o
D["verifications"]=[dict(date="2026-12-22",kind="agent",by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
 reviewed="Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module hvc.py and the claims file, with the paper's text. It had no attempt record. The verifier tested the helper functions on synthetic inputs and listed the archive's files. Its report is transcripts/crandall-2007/verifier-1-report.md.",
 results=[dict(claim=c,agrees=True,outcome=R[c][0],reason=R[c][1],response=R[c][2]) for c in O])]
yaml.safe_dump(D,open(P,"w"),sort_keys=False,width=100,allow_unicode=True)
E
cp attempts/crandall-2007-01.yaml $TMPDIR/w/orig.yaml; python3 $TMPDIR/w/rec.py; git diff --stat attempts; grep -n "—\|rather" attempts/crandall-2007-01.yaml entries/crandall-2007/*.{md,py,ipynb}; sed -n '/^verif/,/results/p' attempts/crandall-2007-01.yaml; date -u
```

```
Tue Dec 22 23:51:25 UTC 2026
Installed kernelspec registry-crandall-2007 in executed/crandall-2007/.venv/share/jupyter/kernels/registry-crandall-2007
0 error(s)
pass  reproduce_crandall_2007.ipynb  (1549 s)
Wed Dec 23 00:17:30 UTC 2026
{
 "entry": "crandall-2007",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_crandall_2007.ipynb",
   "ok": true,
   "seconds": 1549,
   "error": null
  }
 ]
}
```

```
attempts/crandall-2007-01.yaml | 334 ++++++++++++++++++++++++++++++++++-------
 1 file changed, 282 insertions(+), 52 deletions(-)
verifications:
- date: '2026-12-22'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The executed notebook with the conclusion cells and the summary removed, the helper
    module hvc.py and the claims file, with the paper's text. It had no attempt record. The verifier tested
    the helper functions on synthetic inputs and listed the archive's files. Its report is transcripts/crandall-2007/verifier-1-report.md.
  results:
Wed Dec 23 00:17:30 UTC 2026
```

**Agent**

The run passed in 26 minutes. Next I'm checking the outputs against every conclusion: old cells against the round-1 values, new cells against the text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dump.py <<'E'
import json,sys
nb=json.load(open('executed/crandall-2007/reproduce_crandall_2007.ipynb'))
ids=sys.argv[1:]
for c in nb['cells']:
  if c['cell_type']=='code' and (not ids or c['id'] in ids):
    print('=====',c['id'],c['metadata'].get('tags'))
    for o in c['outputs']:
      print(''.join(o.get('text',[])) if 'text' in o else (o.get('ename') or list(o.get('data',{}))))
E
python3 $TMPDIR/w/dump.py > $TMPDIR/w/new.txt
sed 's/^===== [0-9]* \(c[0-9]*\) .*/===== \1/' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aba42894-6c86-4ddc-98e0-9bbf6174deef/tool-results/btqalxij0.txt | sort -u > $TMPDIR/w/o.txt; sort -u $TMPDIR/w/new.txt > $TMPDIR/w/n.txt
echo "--- old lines absent from new"; comm -23 $TMPDIR/w/o.txt $TMPDIR/w/n.txt | cut -c1-200 | head -40
python3 $TMPDIR/w/dump.py c02 c20c c20d c26a c50 | cut -c1-220 | head -90
```

```
--- old lines absent from new
  bu81 juvenile 2006-03-04   78           15    2
45712 recordings listed in 2 s
===== c01
===== c02
===== c04
===== c05
===== c07
===== c08
===== c09
===== c10
===== c11
===== c12
===== c13
===== c14
===== c15
===== c17
===== c19
===== c20
===== c23
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/dump.py c14 c17b c20a c32a c32b c35a c41a c45 c48 c48a | cut -c1-330
```

```
===== c14 ['finding-missing-days']
        first_age  last_age  days  first_implant_day
bird                                                
blk161        200       201     2                  6
o222          255       258     4                201
r87           141       145     3                 62
w293          194       201     7                  5
bu15           95        95     1                 31
bu46           64        70     7                  2
bu57           59        69    11                 10
bu70           93       111    19                 25
bu81           67        92    24                  4
Paper: Blue-70 on 37 days, 72 to 111 days of age; earliest ages of the five juveniles 62, 65, 66, 72 and 72 days.
Blue-57 has its first matched motifs at 59 days, younger than any bird in the paper (62).
Blue-81, 7 days after implant (02-24): [[1, 2]] [files, motif matches]; the paper has 41 motifs
Blue-70, 6 days after implant: 0 recordings

===== c17b None
['image/png', 'text/plain']
whole recordings drawn: blk161 3.75 s, o222 6.09 s, r87 7.77 s, w293 5.36 s, bu15 4.95 s, bu46 4.08 s, bu57 3.85 s, bu70 6.00 s, bu81 9.42 s
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
P="entries/crandall-2007/reproduce_crandall_2007.ipynb"; nb=json.load(open(P)); I={c["id"]:c for c in nb["cells"]}
def sub(i,a,b):
    s="".join(I[i]["source"]); assert s.count(a)==1,(i,a); I[i]["source"]=s.replace(a,b).splitlines(True)
sub("c27","1 without Blue-15 and\nBlue-70 (rate with the median, 0.033; duration 0.055).","and 1 without Blue-15 and\nBlue-70 (rate with the median, 0.033; duration 0.055), or 2 when edge bursts are also left out or the mean is over bursts.")
sub("c27","At 62 to 72 days (cut 0.6) none passes.","At 62 to 72 days (cut 0.6) none passes, or 1 without edge bursts.")
sub("c33","Of the 96 combinations of readings,","The tables of the other readings draw their own 50 motifs a day, so their primary row differs a little from the first table. Of the 96\ncombinations of readings,")
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")
p=__import__("os").environ["TMPDIR"]+"/w/rec.py"; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("gives one (rate with the median, 0.033, duration 0.055). At 62 to 72 days (cut 0.6) none passes.","gives one (rate with the median, 0.033, duration 0.055), or two when edge bursts are also left out or the mean is over bursts. At 62 to 72 days (cut 0.6) none passes, or one without edge bursts.")
r("(1 of 4 passes), at 62 to 72 days (none)","(1 of 4 passes, or 2 with O6 b or O7 b), at 62 to 72 days (none, or 1 with O6 b)")
open(p,"w").write(s)
E
sed -i 's/runtime_minutes: 23/runtime_minutes: 26/' entries/crandall-2007/entry.yaml; sed -i 's/about 23 minutes/about 26 minutes/' entries/crandall-2007/README.md
cp $TMPDIR/w/orig.yaml attempts/crandall-2007-01.yaml; python3 $TMPDIR/w/rec.py; python tools/entry.py check entries/crandall-2007 | tail -5
python3 - <<'E'
import yaml
a=yaml.safe_load(open(__import__("os").environ["TMPDIR"]+"/w/orig.yaml")); b=yaml.safe_load(open("attempts/crandall-2007-01.yaml"))
print("outcomes same:",[(o["claim"],o["outcome"]) for o in a["outcomes"]]==[(o["claim"],o["outcome"]) for o in b["outcomes"]], "findings same:",a["findings"]==b["findings"], len(b["verifications"][0]["results"]))
for o in b["outcomes"]:
    if o["claim"] in ("burst-threshold-robust","supfig3-second-juvenile","fig2c-burst-duration"): print(o["claim"],o["notes"],"\n")
E
date -u
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/crandall-2007 2>&1 | tail -6; date -u; python3 $TMPDIR/w/dump.py > $TMPDIR/w/new2.txt; echo "changed output lines vs previous run:"; diff $TMPDIR/w/new.txt $TMPDIR/w/new2.txt; git status --short
```

```
0 error(s)
outcomes same: True findings same: True 23
fig2c-burst-duration Median over electrodes 23.5 ms in juveniles and 19.5 ms in adults, Wilcoxon rank-sum p = 0.055, 6 and 6 electrodes. Juveniles are higher in every variant that changes one reading. p is 0.078 with all adult days, 0.055, 0.200 and 0.200 at cuts of 0.8, 0.7 and 0.6, 0.025 with low-pass order 5880, 0.200 with order 256, 0.016 with the wire alone, 0.037 without bursts at the edges, 0.025 with the mean over bursts, and 0.749 with the second motif. The readings give reproduced or partially reproduced, and the outcome is that of the primary reading. It was fixed before the full data were read, but after all readings had been seen on a development subset (all files of seven birds, about a sixth of Blue-70 and a fifth of Blue-81), where it also gave p = 0.055. Over all 256 combinations of readings the direction holds in 237 and is significant in 67. The missed significance may come from missing data. Blue-15 and Blue-70 enter at 95 and 93 days, when the paper says bursts have reached adult values, and have the shortest juvenile bursts. Without them the medians are 26.3 and 19.5 ms, p = 0.033 (4 and 6 electrodes). At 62 to 72 days p is 0.096 and 0.046 with two juvenile electrodes (cuts 0.853 and 0.8) and 0.286 and 0.136 with four (cuts 0.7 and 0.6), with longer juvenile bursts each time. The exact form of the test gives 0.065 for 0.055, 0.038 for 0.033 and 0.071 for 0.046. Question for the paper's authors. Which motif was canonical for each bird, what correlation counted as a sharp peak, was the reference subtracted, and which recordings were left out for faulty channels? 

burst-threshold-robust None of the four tests has p < 0.05 in the primary reading. With the median, duration p = 0.078 and rate p = 0.055; with the mean plus one SD, 0.873 and 0.423. All four differences have the paper's direction. With the wire alone both median tests pass (0.037 and 0.025) and one of the other two does (rate, 0.037
[... 4 more lines not kept]
```

```
Installed kernelspec registry-crandall-2007 in executed/crandall-2007/.venv/share/jupyter/kernels/registry-crandall-2007
0 error(s)
pass  reproduce_crandall_2007.ipynb  (1537 s)
Wed Dec 23 00:44:05 UTC 2026
changed output lines vs previous run:
22c22
< 45712 recordings listed in 5 s
---
> 45712 recordings listed in 6 s
25c25
< ['bu70'] 658 s
---
> ['bu70'] 652 s
27c27
< ['bu81'] 998 s
---
> ['bu81'] 999 s
29c29
< ['blk161', 'o222', 'r87', 'w293', 'bu15', 'bu46', 'bu57'] 1197 s
---
[... 27 more lines not kept]
```

**Agent**

I've revised `crandall-2007-01` for round 1. **No outcome changed**: the verifier agreed with all 23 and none needed to move. The final run passed in 26 minutes with 0 check errors, and every earlier number came out the same.

## Outcomes
- **Partially reproduced:** `fig2c-burst-duration`, `fig2d-burst-rate`, `canonical-motif-longer-in-adults`.
- **Not reproduced:** `burst-threshold-robust`, `supfig3-second-juvenile`.
- **Blocked (missing data):** the other 18.

## Corrected
- **Group tests (fig2c, fig2d):** the conclusions now say the missed significance may come from missing data. Without the two oldest juveniles (Blue-15 and Blue-70), p = 0.033 for both. At the paper's ages of 62 to 72 days only two to four juvenile electrodes remain, and p for duration is 0.046 to 0.286.
- **supfig3:** my statement that no juvenile ever passes was too strong. Under the claim's seed, 4 of 96 combinations of readings have a passing series (11 to 21 under the other seeds), so the outcome rests on the primary reading. The text also says it covers only three birds and that the sign rule is the claims file's inference.
- **Burst rate:** the primary reading now names its definition of rate, and says this was not named before.
- **Blue-70 day 99:** its values are now called an artefact. Without that day, the negative supfig4 correlation turns positive (-0.12 to 0.22, neither significant).
- **supfig4 and fig3de:** the reasons for keeping them blocked are now stated.
- **fig1:** the lead and lag numbers are no longer used as evidence.

## Added
- Exact p values, tests at matched ages and with 10 or more motifs, and the full grid of readings.
- Threshold tests under more readings, and supfig3 under the readings that were missing.
- Whole-song sonograms with both motif picks marked, aligned song and neural envelopes, and early and late views of the tracked syllable.
- Blue-70 without day 99 and with a split threshold, and near-vocalization RMS on three random days.

The round is recorded under `verifications`, with a reason and a response for each claim.

## Not done
- **No question to a reader:** the verifier found no misreading that changes an outcome, and the claims file already says the supfig3 sign is only implied.
- **Order of the motif picks:** no output can prove they were fixed before durations were compared. The notebook says their start and end times were visible when I made them.
- **Low-pass order 256:** it is left out of the full grids and shown only as a single variant, because its bursts of about 6 ms are far from the paper's.

## End of run

39 turns, 88 minutes, $2.85 at API prices, result: success.
