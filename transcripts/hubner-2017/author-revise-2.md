# hubner-2017 · author-revise-2 · run 52154237463

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/hubner-2017/verifier-2-report.md; ls -R entries/hubner-2017 | head -60; ls transcripts/hubner-2017 paper questions; git status --short
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7eec841e-e9eb-4fee-a491-75c97a13f333/tool-results/bnaf0h6gv.txt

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
Sun Dec 27 18:57:40 UTC 2026
## 1. Outcomes and assumptions

The claims file has 25 claims and the attempt record has 25 outcomes: 21 reproduced, 2 partially reproduced, 2 not reproduced. **I agree with all 25 as stated.** Three need a qualification:

- **homogeneity-bootstrap (partially reproduced).** This holds only for the paired test on 31 channels under readings iv and v, for the paired test on 29 channels under iv, or for any two-sample test.
  - With the paired test, readings i and ii miss S4, and iii gives three hits. By the criterion these are all not reproduced (cell 46).
  - The outcome therefore depends on the filter as well as the test. The Summary and README label says only "assumed test".
- **fig7a-em-dichotomous (reproduced).** I now agree, conditionally.
  - I re-checked Kindermans et al. 2012. It lists "Normalization of each EEG channel to zero mean and unit variance", then the bias term, and says the EEG is processed character by character.
  - The adopted features are not one of the claims file's two readings. Its best-supported reading (b) gives 1 of 5 seeds, and its reading (a) gives 5 of 5 (cell 89).
  - The margin is thin: two of the five seeds have exactly 4 sentences below 70%, the minimum allowed.
- **fig3-n150 (reproduced).** Only reading v passes. The authors' own epochs also fall within tolerance (-8.75 uV, 153.9 ms, cell 39), which supports the outcome independently of v.

**Assumptions (`assumed: true`, 9 outcomes)**

| Assumption | Outcomes | Stated | Reasonable |
|---|---|---|---|
| Filter reading v | fig3-n150, fig3-p300, fig4-s11, fig5ab, fig5c, s11-low-snr | Yes | Yes. It matches the authors' epochs best of the five readings in all 13 subjects (cell 39), but is not shown to be the paper's filter |
| Paired test, 31 channels, reading v | homogeneity-bootstrap | Yes, but the outcomes under i, ii and iii are not named | Yes |
[... 447 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7eec841e-e9eb-4fee-a491-75c97a13f333/tool-results/bnaf0h6gv.txt; sed -n 40,420p $P | cut -c1-400
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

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

### 2. Read the paper's code
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7eec841e-e9eb-4fee-a491-75c97a13f333/tool-results/bnaf0h6gv.txt; sed -n 421,1200p $P
```

```
is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
  2026-11-06 an author run was killed nine times this way, each time on its
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/hubner-2017/author-revise-1-report.md; ls registry attempts records 2>/dev/null | head; git ls-files | grep -i hubner; wc entries/hubner-2017/*
```

```
Round 1 is answered. The entry passes `entry.py all` (49 minutes, clean environment), and all 25 claims are still tested: 21 reproduced, 2 partially reproduced and 2 not reproduced. Nothing is committed.

## Outcomes
The verifier disagreed on two claims:

- **`fig6b-post-hoc`: changed from partially to not reproduced.** The criterion defines no partial outcome. The authors' own epochs also give 8 subjects with at most one error, not 10.
- **`fig7a-em-dichotomous`: stays reproduced, now resting on an assumption.** The verifier gave partial.
  - Reference 22 normalises each channel, character by character. With that added, both groups appear in 5 of 5 seeds.
  - With a bias term but no normalisation they appear in 1 of 5, and the conclusion says so.

## An error the verifier did not report
My record said 4 of 5 seeds for that EM claim, but the executed notebook showed 1 of 5. In the first characters every EM start fits perfectly, so rounding error picked the winner and results varied by machine. Ties are now broken by draw order, and a new cell shows the curves no longer move with rounding.

## Added or corrected
- **Filter:** the N150 and P300 conclusions now say they hold only under the adopted filter. N150, P300 and AUC from the authors' epochs of all 13 subjects are shown beside Table 1. AUC matches closely but N150 does not, so the filter behind Table 1 is still unknown.
- **Homogeneity test:** the bias from unequal epoch counts is confirmed. On homogeneous data the test rejects 1.7% of target and 11.1% of non-target sets, against a nominal 0.38%. Allowing for this, S8 is no longer significant and S4 is borderline.
- **Figure 2 inputs:** the channel list, a blink check and a new variant are shown. The shortfall for P2 and P3 remains unexplained.
- **S11:** the printed p-values now cover both forms of the test.
- **Findings:** four new ones. One is about this dataset: the amplifier saturated in several recordings, leaving 340 flat epochs at O1 in S3. I also rewrot
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/hubner-2017-01.yaml
```

```
<persisted-output>
Output too large (50.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7eec841e-e9eb-4fee-a491-75c97a13f333/tool-results/bcgqq30oo.txt

Preview (first 2KB):
schema_version: 3
id: hubner-2017-01
datasets:
- archive: zenodo
  id: '5831826'
  version: '5831826'
  doi: 10.5281/zenodo.5831826
  relation: primary
paper: doi:10.1371/journal.pone.0175856
date: 2026-12-27
entry: hubner-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/hubner-2017/README.md; ls -la executed/hubner-2017 executed/hubner-2017/* 2>/dev/null; python3 - <<'E'
import json
nb=json.load(open('entries/hubner-2017/reproduce_hubner_2017.ipynb'))
print(len(nb['cells']))
for i,c in enumerate(nb['cells'][:52]):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (39.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7eec841e-e9eb-4fee-a491-75c97a13f333/tool-results/bcsf4lizs.txt

Preview (first 2KB):
# Huebner et al. (2017) from Zenodo 5831826

Tests the findings of [Huebner et al. (2017)](https://doi.org/10.1371/journal.pone.0175856) on
[ZENODO:5831826](https://zenodo.org/records/5831826), the raw EEG of 13 subjects spelling a sentence
three times with a visual speller decoded without calibration by learning from label proportions.
The simulations of Figure 2 use the paper's other deposit, [ZENODO:192684](https://zenodo.org/records/192684).

| Claim | Outcome |
|---|---|
| fig2-llp-above-chance | Reproduced |
| fig2-visual-better-than-auditory | Not reproduced |
| fig2-naf-ranking | Reproduced |
| fig2-llp-needs-more-data | Reproduced |
| fig2-two-sequences-beat-three | Reproduced |
| fig3-n150 | Reproduced, assumed filter |
| fig3-p300 | Reproduced, assumed filter |
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/hubner-2017/reproduce_hubner_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    if i>=74: print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
E
```

**Agent calls Bash**

```bash
cat entries/hubner-2017/llp.py
```

```
##### 74 markdown 
**Result: reproduced, resting on an assumption about the filter.** With reading v S11 has the lowest supervised AUC (89.21, paper 89.18), the smallest target to non-target difference of the N150 (0.30 uV, the next 2.81), and no significant homogeneity test (smallest p 0.13 paired and 0.97 two-sample). Readings i, iii and iv agree. Reading ii fails the first two parts.

##### 75 markdown 
### fig6b-post-hoc

> Re-analysing every character with the LLP classifier obtained at the end of its sentence gives extremely high performance, with zero or one error for 10 of 13 subjects.

##### 76 code ['claim:fig6b-post-hoc']
for k in FILTERS:
    e = (~right[k, "posthoc"]).sum((1, 2)); print(f"{k:4s} errors per subject {dict(zip(S, e.tolist()))}: at most one in {(e <= 1).sum()}; correct {100 * right[k, 'posthoc'].mean():.1f}%")
x = right[OFFLINE, "posthoc"]; print("reading v, errors per sentence", {s: (~x[i]).sum(1).tolist() for i, s in enumerate(S)})
print("last character (the full stop) wrong post hoc in", int((~x[:, :, 62]).sum()), "sentences; subjects with at most one error in characters 1 to 62:", int(((~x[:, :, :62]).sum((1, 2)) <= 1).sum()))
o = llp.pool(llp.sentence_job, [(REF[s]["feat"][i], REF[s]["seq"][i], REF[s]["stim"][i], REF[s]["target"][i]) for s in S for i in np.split(np.arange(12852), 3)], chunksize=2)
e = (np.array([q["posthoc"] for q in o]).reshape(13, 3, 63) != ATT).sum((1, 2)); print(f"authors' own epochs (a check): errors per subject {dict(zip(S, e.tolist()))}: at most one in {(e <= 1).sum()}")
print("more than one error in the paper (claims file): S3, S8, S11; here, reading v:", [f"S{s}" for s, n in zip(S, (~x).sum((1, 2))) if n > 1])


##### 77 markdown 
**Result: not reproduced.** Post hoc 96.8% of the characters are correct with reading v, so the performance is high, but 8 of 13 subjects have at most one error, where the criterion asks for 9 to 11 and defines no partial outcome. S1 has 2 errors and S2 has 3, besides S3, S8 and S11,
[... 185 more lines not kept]
```

```
"""Loading and measures for the visual speller EEG of Zenodo 5831826 (Huebner et al. 2017).

Huebner, Verhoeven, Schmid, Mueller, Tangermann & Kindermans (2017), PLoS ONE 12(4) e0175856.

Each subjectNN.zip holds BrainVision recordings, one per group of 7 characters (3 blocks, one per
spelling of the sentence, of 9 runs). A file is fetched with one request into memory (Zenodo limits
the number of requests), its MD5 is checked, and the zip is read in place. Nothing is written to disk.

Where the parameters come from ("claims header" is the opening comment of claims/hubner-2017.yaml):

- Filter: third order Chebyshev Type II band-pass, 0.5 to 8 Hz [Methods, Preprocessing]. Attenuation
  and direction are open; FILTERS i, ii and iii are the claims header's readings, in which 0.5 and
  8 Hz are the stop-band edges, as the toolbox's cheby2 call takes them. Readings iv (forward) and v
  (forward and backward) take "between 0.5 and 8 Hz" as the pass band (-3 dB points of one pass, 20 dB).
  OFFLINE (v) and ONLINE (iv) are the readings adopted, as an assumption. The authors' own epochs of
  this study (Zenodo 192684, which the paper cites as its data) are zero phase and have about 6% of their
  power (1 to 13 Hz) above 8 Hz, which a filter with its stop band from 8 Hz would remove, so the offline analysis filtered
  both ways and 8 Hz is not the stop-band edge. Online only a forward filter is possible. FILTERS "dep" is
  not a reading of the paper: it is a third order Chebyshev II band-pass whose parameters were fitted
  here to the authors' own epoched data (Zenodo 192684, S1), which are zero phase and pass about 0.5
[... 547 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7eec841e-e9eb-4fee-a491-75c97a13f333/tool-results; sed -n 45,330p attempts/hubner-2017-01.yaml
```

```
choices. The files hold 63 EEG channels, where the Methods state 64, and no EOG channel. They do not
    say whether the EOG was regressed out (Methods, Artificial data sets). At most 0.3% of their epochs
    exceed 75 uV at Fp1 or Fp2, against 0.5 to 18.4% in the online study, which is consistent with the
    regression having been done.
- claim: fig2-visual-better-than-auditory
  outcome: not_reproduced
  notebook: reproduce_hubner_2017.ipynb
  output: claim:fig2-visual-better-than-auditory
  notes: At 4860 epochs the auditory AUC is 71.4 to 72.5% for P1 and 65.2 to 65.7% for P2, over four readings
    and five seeds, so P2 does not exceed 70% and the first part of the criterion fails. The visual AUC
    is higher than the auditory for all four matrices. On the visual data P1 is 97.8 to 98.0%, P2 93.4
    to 93.9% and P3 85.4 to 91.7%, below the registry's 95% for P2 and P3. Leaving out the baseline correction
    or Fp1 and Fp2 changes little, and regressing Fp1 and Fp2 out of the other channels does not raise
    P2 (65.0 to 65.3% and 93.2 to 93.5%). The missing channel and the undocumented EOG regression could
    contribute. The cause of the lower P2 values was not found.
  deviations:
  - How epochs are shared between sequences is open (claims file); equal sequences and all epochs used
    were both run, each with the assignment drawn over all epochs taken or within each training set. All
    give the same outcome.
  - 20 random assignments are averaged and 8 numbers of epochs from 500 to 4860 are used, both standard
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 331,900p attempts/hubner-2017-01.yaml
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7eec841e-e9eb-4fee-a491-75c97a13f333/tool-results/b3ehiny69.txt

Preview (first 2KB):
    characters before it (reading b). The claims file ranks (a) first; the record supports (b), as none
    of its 23 first characters is correct. All readings of both give the same outcome.
  - Four runs of S6 have no optical markers; their epochs are cut at the software marker plus the subject's
    median delay of 59 ms (assumption).
- claim: s4-performs-well-despite-violation
  outcome: reproduced
  notebook: reproduce_hubner_2017.ipynb
  output: claim:s4-performs-well-despite-violation
  notes: S4 92.1% against an average of 83.9%; above the average under every reading. No post hoc errors
    with readings i, iii, iv and v, one with ii. In homogeneity-bootstrap S4 target is significant, and
    so is S8 target, both in the paired tests only. The online outcomes of S4 are not in the files, so
    its accuracy is recomputed.
  deviations:
  - The recordings hold the online outcome of 1447 of 2457 characters (markers S 50 and S 51). The others
    are recomputed with a forward filter (reading iv), each character decoded by the classifier of the
    characters before it (reading b). The claims file ranks (a) first; the record supports (b), as none
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7eec841e-e9eb-4fee-a491-75c97a13f333/tool-results; head -c 23000 $D/bcsf4lizs.txt | tail -c +1900
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7eec841e-e9eb-4fee-a491-75c97a13f333/tool-results; tail -c +23000 $D/bcsf4lizs.txt
```

```
that the target marker is the
symbol to be copied; the same sentence in all blocks; optical against software markers; duplicates among
the recordings; time spent at the amplifier's limit; the timing and filter of the authors' own epochs, and
their N150, P300 and AUC beside Table 1.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/hubner-2017-01.yaml`](../../attempts/hubner-2017-01.yaml).

- `reproduce_hubner_2017.ipynb`: the analysis. Most of its run time is streaming.
- `llp.py`: loading, preprocessing, the LLP, shrinkage-LDA and EM decoders, and the simulations.
-rw-r--r-- 1 runner runner 470863 Dec 27 18:17 executed/hubner-2017/reproduce_hubner_2017.ipynb
-rw-r--r-- 1 runner runner    171 Dec 27 18:17 executed/hubner-2017/result.json

executed/hubner-2017:
total 480
drwxr-xr-x 3 runner runner   4096 Dec 27 18:17 .
drwxr-xr-x 3 runner runner   4096 Dec 27 18:57 ..
-rw-r--r-- 1 runner runner    317 Dec 27 18:17 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 27 17:26 .venv
-rw-r--r-- 1 runner runner 470863 Dec 27 18:17 reproduce_hubner_2017.ipynb
[... 237 more lines not kept]
```

```
##### 18 markdown 
### fig2-naf-ranking

> The performance of the four mixing matrices ranks in the order of ascending noise amplification factor (NAF 22, 38, 56 and 375 for P1 to P4), so the NAF characterises how well a matrix supports LLP.

##### 19 code ['claim:fig2-naf-ranking']
print("noise amplification factors", {m: round(v, 2) for m, v in NAF.items()}, "paper 22, 38, 56, 375")
for r in READ2:
    for t in ("auditory", "visual"):
        res = []
        for q in sim_seeds:
            c = curves[(q, t, *r)]; down = lambda v: bool((np.diff(v.loc[["P1", "P2", "P3", "P4"]].values) < 0).all())
            res.append((down(c.mean(axis=1)), down(c[4860]), sum(down(c[n]) for n in llp.N_EPOCHS)))
        print(r, t, "order holds (averaged, at 4860, number of 8 points), five seeds:", res)

##### 20 markdown 
**Result: reproduced.** The four factors are 21.8, 38.3, 55.9 and 375.2, and the AUC falls in the order P1, P2, P3, P4 in both tasks, averaged and at the largest number of epochs, and at all eight points, under every reading and seed.

##### 21 markdown 
### fig2-llp-needs-more-data
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7eec841e-e9eb-4fee-a491-75c97a13f333/tool-results; tail -c +2000 $D/b3ehiny69.txt | head -c 28000
```

```
ethods give a third order Chebyshev Type II filter between 0.5 and 8 Hz (Preprocessing) without
    its attenuation, its direction or whether these are pass-band or stop-band edges. Assumed here is
    a pass band (-3 dB points of one pass, 20 dB) applied forward and backward (reading v). The authors'
    own epochs (Zenodo 192684) are zero phase and have 6.0% of their power (1 to 13 Hz) above 8 Hz, where
    a stop band from 8 Hz leaves 0.0 to 0.1%. The claims file, written without the data, ranks reading
    i (forward, stop-band edges) first.
- claim: fig6b-post-hoc
  outcome: not_reproduced
  notebook: reproduce_hubner_2017.ipynb
  output: claim:fig6b-post-hoc
  measured: 8
  notes: 8 of 13 subjects have at most one error with reading v (S1 2, S2 3, S3 7, S8 9, S11 57), below
    the 9 to 11 the criterion allows. The count is 6, 5, 8 and 8 for i to iv. 96.8% of the characters
    are correct, so the high post hoc performance is there and the count of subjects is lower. The authors'
    own epochs also give 8, with the same five subjects above one error. The paper's exceptions are S3,
    S8 and S11.
  deviations:
  - The post hoc analysis uses the offline filter (reading v). All readings give the same outcome.
  - Four runs of S6 have no optical markers; their epochs are cut at the software marker plus the subject's
    median delay of 59 ms (assumption).
[... 418 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i in map(int,sys.argv[3:]):
    c=nb['cells'][i]
    if sys.argv[2]!='out' or c['cell_type']!='code': print(f"\n##### {i} src"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print(f"--- out {i}"); print(t)
E
python3 $TMPDIR/show.py executed/hubner-2017/reproduce_hubner_2017.ipynb out 7 8 12 39 46 49 84 86 89 101; cat executed/hubner-2017/*.json executed/hubner-2017/.clean-run.json
```

```
--- out 7
ten longest, seconds in one run
 S         run channel  seconds
 9 Block1_Run7     Fp1    178.0
 9 Block1_Run8     Fp1    177.9
 3 Block1_Run4      O1    133.5
 9 Block1_Run3     Fp1    119.0
 1 Block2_Run7      P9     24.3
 5 Block3_Run2     P10     21.3
 5 Block3_Run2     Fp1     16.1
 5 Block3_Run2      F4     15.1
 5 Block3_Run2      C4     12.2
 1 Block1_Run5     FC6     11.1
seconds summed over channels and runs, by subject: {1: 45.7, 3: 139.0, 4: 4.2, 5: 103.3, 6: 2.0, 7: 1.3, 8: 2.0, 9: 563.5, 11: 0.3}
S3, epochs with a flat O1: 340 in characters [24, 25, 26, 27, 28]
S3, N150 at O1 with all characters -5.15 uV, without runs 3 and 4 of block 1 -5.38 uV

--- out 8
same symbols and labels: True True

[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py entries/hubner-2017/reproduce_hubner_2017.ipynb all 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73; ls verifications docs/agents; ls tools; grep -n "homogeneity-bootstrap" -A75 claims/hubner-2017.yaml | head -120
```

```
##### 51 src
## Reconstructed means (Figure 5)

##### 52 src
### fig5ab-reconstructed-means

> With the data of all three sentences, the target and non-target means that LLP reconstructs without labels match the true class means of S6 almost flawlessly.

##### 53 src
def reconstructed(d, k, chars=slice(None)):
    m = d["sums"][k][chars].sum((0, 2)) / d["counts"][chars].sum((0, 2))[:, None, None]
    return llp.llp_means(m)
for k in FILTERS:
    r, e = reconstructed(D[6], k), erp(D[6], k); o = D[6]["channels"].index("O1"); w = (TIMES >= 100) & (TIMES <= 200)
    print(f"S6 {k:4s} correlation target {np.corrcoef(r[0][on].ravel(), e[0][on].ravel())[0, 1]:.4f}, non-target {np.corrcoef(r[1][on].ravel(), e[1][on].ravel())[0, 1]:.4f}; N150 at O1 reconstructed {r[0][w, o].min():.2f}, true {e[0][w, o].min():.2f} uV")
r, e = reconstructed(D[6], OFFLINE), erp(D[6], OFFLINE)
print("scalp patterns:", {f"{c} {w}": round(np.corrcoef(*[z[i][(TIMES >= w[0]) & (TIMES <= w[1])].mean(0) for z in (r, e)])[0, 1], 3) for i, c in enumerate(("target", "non-target")) for w in win})
print("all subjects, reading v (target, non-target):", {s: tuple(round(np.corrcoef(reconstructed(D[s], OFFLINE)[c][on].ravel(), erp(D[s], OFFLINE)[c][on].ravel())[0, 1], 3) for c in (0, 1)) for s in S})

##### 54 src
[... 298 more lines not kept]
```

**Agent**

The report asks for text fixes and a few extra outputs, and no outcome needs to change. I'm checking the round-1 report, the record schema and the EM criterion before editing.

**Agent calls Bash**

```bash
cat transcripts/hubner-2017/verifier-1-report.md; sed -n '/id: fig7a-em-dichotomous/,/^- id: fig7b/p' claims/hubner-2017.yaml; sed -n 1,75p claims/hubner-2017.yaml
```

```
## A. Outcomes

All 25 claims in the claims file are tested and none is blocked. I judged them under the notebook's adopted filters, v offline and iv online, and note where another reading changes the outcome.

| Claim | Outcome | Reason |
|---|---|---|
| fig2-llp-above-chance | reproduced | The lowest subject-averaged AUC over all matrices, sizes, readings and seeds is 51.85% auditory and 58.8% visual (cell 11). It is above 50% everywhere, but only barely for P4 on auditory data. |
| fig2-visual-better-than-auditory | not_reproduced | At 4860 epochs, auditory P2 is about 65.5%, not above 70%. Visual P2 is about 93.7% and P3 is 85 to 92%, not at least 95% (cell 14). Partial needs auditory P1 and P2 both above 70%, and this fails in every reading and seed. Visual is higher than auditory for all four matrices. |
| fig2-naf-ranking | reproduced | The NAFs are 21.78, 38.30, 55.85 and 375.25, which I recomputed. The order holds at 8 of 8 points in both paradigms, all readings and all seeds (cell 16). |
| fig2-llp-needs-more-data | reproduced | Supervised exceeds LLP everywhere (smallest gap 1.03 points) and every curve rises (cell 18). |
| fig2-two-sequences-beat-three | reproduced | P2 minus P3 is 1.0 to 3.8 points auditory and 2.9 to 9.7 visual, and P2 has the lower NAF (cell 20). |
| fig3-n150 | reproduced (depends on filter) | Reading v gives -7.31 uV and 155.4 ms, with the non-target minimum below half (cell 24). Reading iii is partial. Readings i, ii and iv miss both means. |
| fig3-p300 | reproduced (depends on filter) | Reading v gives 1.87 uV and 396.2 ms (cell 26). Readings iii and iv are partial. Readings i and ii fail both. |
| table1-supervised-auc | reproduced | The mean is 97.75% under v. All readings give 94.2 to 97.75%, within 4.75 of 97.5 (cell 28). |
| homogeneity-bootstrap | partially_reproduced | Under v, the paired test on 31 channels finds S4 and S8 targets, and the two-sample tests find none; both are partial. The paired test on 29 channels finds 
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
tail -50 attempts/hubner-2017-01.yaml; ls schema* registry 2>/dev/null; f=$(ls schema*/attempt* 2>/dev/null|head -1); python3 - <<E
import json
s=json.load(open("$f")) if "$f".endswith("json") else None
if s: 
    v=s['properties']['verifications']; print(json.dumps(v,indent=1)[:6000])
E
sed -n 1,80p tools/entry.py; grep -rn "rather\|em dash\|—" tools/entry.py | head; grep -l "round 2" attempts/*.yaml | head -4
```

```
response: No change of outcome.
  - claim: fig7a-llp-steady-improvement
    agrees: true
    outcome: reproduced
    reason: The mean goes 74.0, 79.5, 86.2, 90.7% at 1, 5, 20 and 63 characters, with a minimum of 63.6%
      (cell 60). The whole-sentence reading also passes under v, narrowly (minimum 50.1%).
    response: No change of outcome.
  - claim: fig7a-em-dichotomous
    agrees: false
    outcome: partially_reproduced
    reason: Depends on reading. With v and bias, the claims file's best-supported EM reading, both groups
      are present in only 1 of 5 seeds, because 3 sentences, not 4, are below 70% (cell 62). No bias,
      or bias with scaled features, gives 5 of 5. Problem 2, the normalisation of each channel in Kindermans
      et al. 2012 is arguably part of "the same parameters as described in [22]"; the notebook's version
      uses future epochs, does not centre, and works per feature and not per channel.
    response: The outcome stays reproduced, on a new basis. EM was run again with the normalisation of
      reference 22, per channel to zero mean and unit variance, over the epochs of each character as that
      paper describes, and over all epochs so far. Both give 5 of 5 seeds, and the first is adopted as
      an assumption. With a bias term and no normalisation it is still 1 of 5, and the conclusion says
      that this would be partially reproduced. The record had said 4 of 5 for that configuration where
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/code_edits.py <<'E'
import json
P='entries/hubner-2017/reproduce_hubner_2017.ipynb'
nb=json.load(open(P))
def rep(i,a,b):
    s=''.join(nb['cells'][i]['source']); assert s.count(a)==1,(i,a,s.count(a))
    nb['cells'][i]['source']=s.replace(a,b).splitlines(True)
def app(i,b):
    s=''.join(nb['cells'][i]['source']).rstrip('\n'); nb['cells'][i]['source']=(s+'\n'+b).splitlines(True)
rep(1,'''for k, v in FILTERS.items():
    print(k, f"{v[0]} dB, stop-band edges {v[1]:.3f} and {v[2]:.2f} Hz,", "forward and backward" if v[3] else "forward")''',
'''from scipy.signal import cheby2, sosfreqz
grid = np.geomspace(.01, 200, 100000)
for k, v in FILTERS.items():
    gain = (2 if v[3] else 1) * 20 * np.log10(np.abs(sosfreqz(cheby2(3, v[0], np.array(v[1:3]) / 500, "bandpass", output="sos"), grid, fs=1000)[1]) + 1e-12)
    print(k, f"{v[0]} dB, stop-band edges {v[1]:.3f} and {v[2]:.2f} Hz,", "forward and backward" if v[3] else "forward", f"; all passes together within 6 dB from {grid[gain >= -6.01].min():.2f} to {grid[gain >= -6.01].max():.1f} Hz")''')
rep(7,'''good = np.ones(189, bool); good[14:28] = False; i, q''','''print("S3, seconds at the limit by run and channel:", {(r[6:], c): round(n, 1) for r, x in D[3]["clipped"].items() for c, n in x.items()})
good = np.ones(189, bool); good[21:28] = False; i, q''')
rep(7,'without runs 3 and 4 of block 1','without run 4 of block 1')
app(39,'''print("N150 larger than Table 1's, subjects of 13: authors' epochs", int((PR["N150"] < TABLE1["N150"]).sum()), ", reading v", int((P["v"]["N150"] < TABLE1["N150"]).sum()))
def high(s, k=None):                                              # share() of the data check, for every subject
    good = np.ones(189, bool) if s != 6 else np.repeat([q[2] > 0 for q in D[6]["info"]], 7)
    return share(REF[s]["sums"][good] if k is None else D[s]["sums"][k][good].sum(1)[:, :, 1:])
print("share of power (1 to 13 Hz) above 8 Hz in the summed responses, %"); print(pd.DataFrame({"authors' epochs": [high(s) for s in S], **{k: [high(s, k) for s in S] for k in FILTERS}}, index=S).round(1).T.to_string())''')
rep(46,'''rows = [(k, ch, t,''','''def verdict(hits):                                                # the criterion
    if hits == ["S4 target"]: return "reproduced"
    return "partially reproduced" if not hits or ("S4 target" in hits and len(hits) <= 2) else "not reproduced"
rows = [(k, ch, t,''')
rep(46,'''{t:10s}: {len(v)} {v}")''','''{t:10s}: {len(v)} {v}, {verdict(v)}")''')
rep(46,'''print("p-values, reading v, 31 channels"); print(pd''','''print("p-values of the paired test, reading v, 29 channels:", {f"S{s} {c}": round(D[s]["boot"][OFFLINE][c, "29"]["paired"], 5) for c in ("target", "non-target") for s in S if D[s]["boot"][OFFLINE][c, "29"]["paired"] < .02})
print("p-values, reading v, 31 channels"); print(pd''')
rep(46,'''print(f"{c}, equal counts of {b[1]['k']}")''','''n1 = D[1]["boot"][OFFLINE][c, "31"]["n1"]; print(f"{c}, equal counts of {b[1]['k']}; epochs tested {n1 - b[1]['k']} with equal counts, {n1} in the test as written")''')
rep(86,'''sentences at or below 50% at some point {(c.min(1) <= 50).sum()}")''','''sentences at or below 50% at some point {(c.min(1) <= 50).sum()}" + (f", last after character {int(np.flatnonzero((c <= 50).any(0)).max()) + 1}" if c.min() <= 50 else ""))''')
s=''.join(nb['cells'][89]['source']); a=s.index('print("subjects of the sentences below 70%')
nb['cells'][89]['source']=(s[:a]+'''for q, x in zip(em_seeds, EM[CONF[0]]):
    print(f"seed {q}: sentences below 70% after 10 characters, by subject", pd.Series([f"S{SENT[i][0]}" for i in np.flatnonzero(x[:, 9] < 70)]).value_counts().sort_index().to_dict())
never = (EM[CONF[0]][:, :, 9] < 70).sum(0)
print("sentences below 70% under at least one seed", int((never > 0).sum()), ", under all five", int((never == 5).sum()), "; supervised AUC of S8 and S11 is the lowest of the 13 subjects:", sorted(tab[OFFLINE].nsmallest(2).index) == [8, 11])''').splitlines(True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp entries/hubner-2017/reproduce_hubner_2017.ipynb $TMPDIR/orig.ipynb
python3 $TMPDIR/code_edits.py; git diff --stat; date -u
cat > $TMPDIR/sub.py <<'E'
import json,sys,os
def main():
    sys.path.insert(0,'entries/hubner-2017')
    import matplotlib; matplotlib.use('Agg')
    import llp
    subs=[1,3,6,8,11]
    md5=llp.record_files(llp.RECORD)
    out=llp.pool(llp._job,[("online",s,md5[f"subject{s:02d}.zip"]) for s in subs]+[("authors",s) for s in subs])
    fake=({s:out[i] for i,s in enumerate(subs)},{},{s:out[i+5] for i,s in enumerate(subs)},md5)
    llp.load_everything=lambda:fake
    nb=json.load(open('entries/hubner-2017/reproduce_hubner_2017.ipynb')); g={}
    for i in [1,7,8,28,36,39,46,59,82,86,89]:
        s=''.join(nb['cells'][i]['source'])
        if i==28:
            s=s.replace('}, index=S)   #','}, index=range(1,14)).loc[S]   #')
        s=s.replace('i * 39:(i + 1) * 39','i * 15:(i + 1) * 15').replace('D[9]','D[8]')
        if i==5: pass
        if i==59: s="rec=np.full((len(S),3,63),-1)\n"+s
        print('=====',i,flush=True)
        exec(s,g)
if __name__=='__main__': main()
E
ls executed/hubner-2017/.venv/bin | head -3
time executed/hubner-2017/.venv/bin/python $TMPDIR/sub.py 2>&1 | tail -200; date -u
```

```
entries/hubner-2017/reproduce_hubner_2017.ipynb | 32 +++++++++----
 tools/build_site.py                             | 62 ++++++++++++++-----------
 tools/site_assets/list.js                       |  2 +-
 3 files changed, 61 insertions(+), 35 deletions(-)
Sun Dec 27 18:59:02 UTC 2026
activate
activate.bat
activate.csh
===== 1
loaded in 0.0 min
i 20 dB, stop-band edges 0.500 and 8.00 Hz, forward ; all passes together within 6 dB from 0.64 to 6.2 Hz
ii 50 dB, stop-band edges 0.500 and 8.00 Hz, forward ; all passes together within 6 dB from 1.22 to 3.3 Hz
iii 20 dB, stop-band edges 0.500 and 8.00 Hz, forward and backward ; all passes together within 6 dB from 0.72 to 5.6 Hz
iv 20 dB, stop-band edges 0.337 and 11.88 Hz, forward ; all passes together within 6 dB from 0.44 to 9.0 Hz
v 20 dB, stop-band edges 0.337 and 11.88 Hz, forward and backward ; all passes together within 6 dB from 0.50 to 8.0 Hz
dep 80 dB, stop-band edges 0.036 and 160.00 Hz, forward and backward ; all passes together within 6 dB from 0.47 to 13.3 Hz
===== 7
ten longest, seconds in one run
 S         run channel  seconds
 3 Block1_Run4      O1    133.5
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/wrap.py <<'E'
import sys; sys.path.insert(0,'entries/hubner-2017')
import numpy as np, llp
llp.count_bias=lambda *a,**k:None
def share(z):
    f=np.fft.rfftfreq(90,.01); p=(np.abs(np.fft.rfft((z-z.mean(2,keepdims=True))*np.hanning(90)[:,None],axis=2))**2).sum((0,1,3))
    return 100*p[(f>8)&(f<=13)].sum()/p[(f>=1)&(f<=13)].sum()
def auth(s):
    r=llp.load_authors(s); good=np.ones(189,bool)
    if s==6: good=~np.isin(np.arange(189)//7,[13,14,15,16])
    return ('a',s,share(r['sums'][good]))
def online(a):
    s,md5=a; d=llp.load_subject(s,md5); q0=llp.zlib.crc32(b"hubner-2017/fig7a-em-dichotomous")
    good=np.repeat([q[2]>0 for q in d['info']],7)
    sh={k:share(d['sums'][k][good].sum(1)[:,:,1:]) for k in llp.FILTERS}
    p={(c,ch):d['boot']['v'][c,ch]['paired'] for c in('target','non-target') for ch in('29','31')}
    whole={};em=[]
    for b in(1,2,3):
        i=d['block']==b
        for k in llp.FILTERS:
            whole[k,b]=llp.llp_sentence(d['feat'][k][i],d['seq'][i],d['stim'][i],d['target'][i])['whole']
        em.append(llp.em_sentence(d['feat']['v'][i],d['stim'][i],d['target'][i],[[q0+e,(s-1)*3+b-1] for e in(0,1000,2000,3000,4000)],True,'character')[:,9])
    return ('o',s,sh,p,whole,np.array(em))
def go(j): return auth(j[1]) if j[0]=='a' else online(j[1:])
E
cat > $TMPDIR/w/full.py <<'E'
import wrap,llp,pickle,os,numpy as np
if __name__=='__main__':
    md5=llp.record_files(llp.RECORD)
    o=llp.pool(wrap.go,[('o',s,md5[f"subject{s:02d}.zip"]) for s in range(1,14)]+[('a',s) for s in range(1,14)])
    pickle.dump(o,open(os.environ['TMPDIR']+'/w/full.pkl','wb'))
    for r in o[13:]: print('authors share',r[1],round(r[2],1))
    for r in o[:13]:
        print(r[1],{k:round(v,1) for k,v in r[2].items()},{k:round(v,5) for k,v in r[3].items() if v<.02})
    for k in llp.FILTERS:
        c=np.array([r[4][k,b] for r in o[:13] for b in(1,2,3)]); print(k,round(c.min(),1),(c.min(1)<=50).sum(),'last',(np.flatnonzero((c<=50).any(0))+1).tolist())
    em=np.concatenate([r[5] for r in o[:13]]); low=em<70
    print(low.sum(0),(em>=95).sum(0),{f"S{i//3+1}b{i%3+1}":low[i].astype(int).tolist() for i in range(39) if low[i].any()},(low.sum(1)==5).sum())
E
date -u; time PYTHONPATH=$TMPDIR/w executed/hubner-2017/.venv/bin/python $TMPDIR/w/full.py 2>&1 | tail -60; date -u
```

**Agent calls Bash**

```bash
cat docs/agents/author-revise.md | head -60; cat questions/hubner-2017.yaml 2>/dev/null; python tools/entry.py -h | head -30; grep -n "Preprocessing" -A25 paper/*.txt | grep -n -i "filter\|Chebyshev" | cut -c1-600
```

```
Sun Dec 27 19:09:19 UTC 2026
authors share 1 20.9
authors share 2 11.0
authors share 3 15.0
authors share 4 10.7
authors share 5 5.4
authors share 6 6.0
authors share 7 13.1
authors share 8 8.9
authors share 9 10.6
authors share 10 8.5
authors share 11 6.6
authors share 12 11.8
authors share 13 6.7
1 {'i': np.float64(0.3), 'ii': np.float64(0.0), 'iii': np.float64(0.0), 'iv': np.float64(4.8), 'v': np.float64(1.7), 'dep': np.float64(20.7)} {}
2 {'i': np.float64(0.2), 'ii': np.float64(0.0), 'iii': np.float64(0.0), 'iv': np.float64(3.8), 'v': np.float64(1.8), 'dep': np.float64(11.0)} {('non-target', '29'): np.float64(0.00125), ('non-target', '31'): np.float64(0.00652)}
3 {'i': np.float64(0.2), 'ii': np.float64(0.0), 'iii': np.float64(0.0), 'iv': np.float64(4.1), 'v': np.float64(1.6), 'dep': np.float64(14.8)} {}
4 {'i': np.float64(0.2), 'ii': np.float64(0.0), 'iii': np.float64(0.0), 'iv': np.float64(3.8), 'v': np.float64(1.8), 'dep': np.float64(10.7)} {('target', '29'): np.float64(0.0005), ('target', '31'): np.float64(0.00054)}
5 {'i': np.float64(0.1), 'ii': np.float64(0.0), 'iii': np.float64(0.0), 'iv': np.float64(1.8), 'v': np.float64(0.9), 'dep': np.float64(5.4)} {}
6 {'i': np.float64(0.1), 'ii': np.float64(0.0), 'iii': np.float64(0.0), 'iv': np.float64(1.9), 'v': np.float64(0.8), 'dep': np.float64(6.0)} {}
[... 19 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/text_edits.py <<'E'
import json
P='entries/hubner-2017/reproduce_hubner_2017.ipynb'
nb=json.load(open(P))
def rep(i,a,b):
    s=''.join(nb['cells'][i]['source']); assert s.count(a)==1,(i,a,s.count(a))
    nb['cells'][i]['source']=s.replace(a,b).splitlines(True)
rep(0,"iv (forward) and v (forward and backward) take 0.5 to 8 Hz as the pass band.","iv (forward) and v (forward and backward) take 0.5 to 8 Hz as the pass band, with -3 dB there in one pass and so -6 dB for v.")
rep(0,"The N150 and P300 claims are reproduced only under v, so they depend on this choice.","The N150 and P300 claims are reproduced only under v, and homogeneity-bootstrap with a paired test is partially reproduced only under iv and v, so they depend on this choice.")
rep(9,"best the fitted pass band of about 0.5 to 13 Hz and next reading v.","best the fitted pass band of about 0.5 to 13 Hz (0.47 to 13.3 Hz at -6 dB) and next reading v.")
rep(9,"Table 1's values for S6 therefore appear to rest on misaligned epochs, and are not a clean target.","Table 1's AUC for S6 therefore appears to rest on misaligned epochs and is not a clean target. The P300 latency does not support this for the rest of the row: it is 250 ms in the authors' epochs, 470 ms in Table 1 and 480 ms here (below).")
rep(9,"Without the two runs affected, the N150 of S3 is -5.38 uV in place of -5.15.","Run 3 of the same block reaches the limit for 5.5 s and has no flat epoch. Without run 4 the N150 of S3 is -5.30 uV in place of -5.15.")
rep(31,"The filter fitted to the authors' epochs gives -9.01 uV, outside the tolerance, so reading v is not shown","The authors' own epochs give -8.75 uV at 153.9 ms, inside both tolerances, which supports the outcome apart from reading v. The filter fitted to them gives -9.01 uV, outside the tolerance, so reading v is not shown")
rep(40,"Subject by subject their AUC is closest to Table 1 (0.11 points on average, 0.35 for reading v), but their N150 is not (0.80 uV on average, 0.84 for v). It is larger than Table 1's in 12 of 13 subjects, while reading v gives a smaller one in 12 of 13.","Subject by subject they are closest to Table 1 in AUC (0.11 points on average, 0.35 for reading v) and in N150 amplitude (0.80 uV on average, 0.84 for v). The N150 difference is systematic, though: theirs is larger than Table 1's in 12 of 13 subjects, while reading v gives a smaller one in 12 of 13.")
rep(40,"This supports a filter run in both directions","Of their power between 1 and 13 Hz, 5.4 to 20.9% lies above 8 Hz. A stop band from 8 Hz (i, ii, iii) leaves at most 0.3%, and reading v 0.8 to 1.8%, so v is also narrower than the authors' filter. This supports a filter run in both directions")
s=''.join(nb['cells'][47]['source']); a,b=s.split("\n\n",1)
nb['cells'][47]['source']=("""**Result: partially reproduced, resting on assumptions about the test and the filter.** With a paired t-test over all 31 channels and reading v, the target test of S4 is significant, as in the paper, and so is the target test of S8 (p = 0.0019). The outcome depends on both choices. With the paired test it is not reproduced under readings i and ii, where S4 is not significant, nor under iii, where S2 non-target is a third. Reading iv gives the same two tests as v. With 29 channels and reading v S2 non-target (p = 0.0013) is a third, which is not reproduced. A two-sample t-test finds nothing under any reading, which is partially reproduced. Its smallest p with 31 channels and reading v is 0.87, so it cannot be the test that gave the paper its one significant result. No combination gives S4 alone. On the authors' own epochs the paired test finds S2 non-target, S4 target and S8 target with 31 channels, and S9 target as a fourth with 29. So no filter tried here explains the difference from the paper. The deposited epochs are not exactly those behind Table 1, so another filter is not excluded.

"""+b).splitlines(True)
rep(47,"S2 non-target stays significant by permutation but not with equal counts.","S2 non-target stays significant by permutation in all five seeds and S7 non-target in 2 of 5, neither of them with equal counts. The test with equal counts also tests fewer epochs (1512 of 2268 for targets, 1890 of 3780 for non-targets), so part of the lost significance may be lost power.")
rep(50,"In other subjects some non-target correlations are lower, down to 0.845 in S13.","In other subjects some correlations are below 0.9: three for non-targets (S8 and S13 at O1, S10 at Cz, the lowest 0.845 in S13) and one for targets (S9 at Cz, 0.893).")
rep(71,"in the paired tests only, and the one","in the paired tests only and not under readings i and ii, and the one")
rep(87,"2 to 7 sentences touch 50% or less early on.","2 to 7 sentences are at 50% or less at some point, the last time after character 5 (ii) or earlier (after 1 or 2 characters with i, iii and iv).")
rep(90,"so both groups are present in 5 of 5 seeds.","so both groups are present in 5 of 5 seeds. The margin is thin, as two of the five seeds have exactly the 4 low sentences that the criterion asks for.")
rep(90,"With a bias term and no normalisation both groups","The adopted features are neither of the claims file's two readings. Its reading (a), without a bias term, gives 5 of 5. Its best-supported reading (b), a bias term and no normalisation, does not. There both groups")
s=''.join(nb['cells'][90]['source']); a=s.index("The sentences that stay low in the first seed")
nb['cells'][90]['source']=(s[:a]+"""

Which sentences start late depends more on the sentence than on the initialisation. Eight sentences are below 70% under at least one seed. Four of them, one of S8 and all three of S11, the subjects with the lowest supervised AUC, are below under all five. The other four (S2, S3, S5 and S12) are below under one to three seeds. So the dichotomy is there, and its dependence on the random start is seen in few sentences.""".replace("\n\n","\n\n",1)).splitlines(True)
rep(100,"| homogeneity-bootstrap | Partially reproduced, assumed test |","| homogeneity-bootstrap | Partially reproduced, assumed test and filter |")
rep(100,"fig3-n150 and fig3-p300 are reproduced under this reading only.","fig3-n150 and fig3-p300 are reproduced under this reading only, and homogeneity-bootstrap with the paired test is not reproduced under i, ii and iii.")
rep(100,"with a wider pass band than the Methods state, about 0.5 to 13 Hz, in all 13 subjects.","with a wider pass band than the Methods state, about 0.5 to 13 Hz (0.47 to 13.3 Hz at -6 dB in the filter fitted to them), in all 13 subjects.")
rep(100,"Its channel normalisation is taken from that paper, and ties","Its channel normalisation is taken from that paper, which is neither of the claims file's two readings of the features, and ties")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
def sub(p,prs):
    t=open(p).read()
    for a,b in prs: assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
    open(p,'w').write(t)
sub('entries/hubner-2017/README.md',[("| Partially reproduced, assumed test |","| Partially reproduced, assumed test and filter |")])
sub('entries/hubner-2017/llp.py',[("8 Hz as the pass band (-3 dB points of one pass, 20 dB).","8 Hz as the pass band (-3 dB points of one pass, 20 dB), so v is -6 dB there."),
("this study (Zenodo 192684, which the paper cites as its data) are zero phase and have about 6% of their\n  power (1 to 13 Hz) above 8 Hz, which a filter with its stop band from 8 Hz would remove, so the offline analysis filtered\n  both ways and 8 Hz is not the stop-band edge.",
"this study (Zenodo 192684, which the paper cites as its data) are zero phase and keep power above 8 Hz that\n  a filter with its stop band from 8 Hz would remove (notebook, The authors' own epochs beside Table 1), so\n  the offline analysis filtered both ways and 8 Hz is not the stop-band edge. v also keeps less than they do.")])
E
python3 $TMPDIR/text_edits.py && python3 $TMPDIR/show.py entries/hubner-2017/reproduce_hubner_2017.ipynb all 47 90 100
python3 - <<'E'
import yaml
t=open('attempts/hubner-2017-01.yaml').read(); d=yaml.safe_load(t)
for w in range(95,115):
    if yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==t: print('width',w)
E
grep -n "rather\|—" entries/hubner-2017/* attempts/hubner-2017-01.yaml | grep -v lock | head
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/text_edits.py", line 39, in <module>
    sub('entries/hubner-2017/llp.py',[("8 Hz as the pass band (-3 dB points of one pass, 20 dB).","8 Hz as the pass band (-3 dB points of one pass, 20 dB), so v is -6 dB there."),
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ("this study (Zenodo 192684, which the paper cites as its data) are zero phase and have about 6% of their\n  power (1 to 13 Hz) above 8 Hz, which a filter with its stop band from 8 Hz would remove, so the offline analysis filtered\n  both ways and 8 Hz is not the stop-band edge.",
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    "this study (Zenodo 192684, which the paper cites as its data) are zero phase and keep power above 8 Hz that\n  a filter with its stop band from 8 Hz would remove (notebook, The authors' own epochs beside Table 1), so\n  the offline analysis filtered both ways and 8 Hz is not the stop-band edge. v also keeps less than they do.")])
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/text_edits.py", line 36, in sub
    for a,b in prs: assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
                           ^^^^^^^^^^^^^
AssertionError: ('8 Hz as the pass band (-3 dB points of one pass, 20 dB).', 0)
width 100
grep: entries/hubner-2017/__pycache
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/hubner-2017/llp.py'; t=open(p).read()
for a,b in [('as the pass band (-3 dB points of one pass, 20 dB).','as the pass band (-3 dB points of one pass, 20 dB), so v is -6 dB there.'),
("this study (Zenodo 192684, which the paper cites as its data) are zero phase and have about 6% of their\n  power (1 to 13 Hz) above 8 Hz, which a filter with its stop band from 8 Hz would remove, so the offline analysis filtered\n  both ways and 8 Hz is not the stop-band edge.",
"this study (Zenodo 192684, which the paper cites as its data) are zero phase and keep power above 8 Hz that\n  a filter with its stop band from 8 Hz would remove (notebook, The authors' own epochs beside Table 1), so\n  the offline analysis filtered both ways and 8 Hz is not the stop-band edge. v also keeps less than they do.")]:
    assert t.count(a)==1,a; t=t.replace(a,b)
open(p,'w').write(t)
E
rm -r entries/hubner-2017/__pycache__
sed -n 10,32p entries/hubner-2017/llp.py; grep -n "assumed" entries/hubner-2017/README.md
python3 $TMPDIR/show.py entries/hubner-2017/reproduce_hubner_2017.ipynb all 9 40 47 90 100; python tools/entry.py check entries/hubner-2017; git diff --stat
```

```
- Filter: third order Chebyshev Type II band-pass, 0.5 to 8 Hz [Methods, Preprocessing]. Attenuation
  and direction are open; FILTERS i, ii and iii are the claims header's readings, in which 0.5 and
  8 Hz are the stop-band edges, as the toolbox's cheby2 call takes them. Readings iv (forward) and v
  (forward and backward) take "between 0.5 and 8 Hz" as the pass band (-3 dB points of one pass, 20 dB), so v is -6 dB there.
  OFFLINE (v) and ONLINE (iv) are the readings adopted, as an assumption. The authors' own epochs of
  this study (Zenodo 192684, which the paper cites as its data) are zero phase and keep power above 8 Hz that
  a filter with its stop band from 8 Hz would remove (notebook, The authors' own epochs beside Table 1), so
  the offline analysis filtered both ways and 8 Hz is not the stop-band edge. v also keeps less than they do. Online only a forward filter is possible. FILTERS "dep" is
  not a reading of the paper: it is a third order Chebyshev II band-pass whose parameters were fitted
  here to the authors' own epoched data (Zenodo 192684, S1), which are zero phase and pass about 0.5
  to 13 Hz. It is shown as a variant only.
- The first sample of each recording is subtracted before filtering, as the amplifier is DC coupled
  (standard choice). Every tenth sample is kept (standard choice, claims header).
- Epochs -200 to 700 ms, baseline -200 to 0 ms, six intervals, Fp1 and Fp2 dropped [Methods,
  Preprocessing]. Interval ends are both included (claims header, proc_jumpingMeans.m).
- Marker codes are not described in the record. S 21 and S 22 start a highlight of sequence 1 and 2,
  S201 to S242 name the symbols highlighted, and S101 to S142 the symbol to be copied when it is
  highlighted. S 50 and S 51 follow a character that was spelled correctly or wrongly online. The
  notebook's checks support each of these.
- Optical onset: the first "Optic" marker after the software marker. A highlight whose optical marker
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/hubner-2017/llp.py'; t=open(p).read()
a=t.index('  8 Hz are the stop-band edges, as'); b=t.index('  not a reading of the paper: it is a third')
t=t[:a]+'''  8 Hz are the stop-band edges, as the toolbox's cheby2 call takes them. Readings iv (forward) and v
  (forward and backward) take "between 0.5 and 8 Hz" as the pass band (-3 dB points of one pass, 20 dB),
  so v is -6 dB there. OFFLINE (v) and ONLINE (iv) are the readings adopted, as an assumption. The authors'
  own epochs of this study (Zenodo 192684, which the paper cites as its data) are zero phase and keep power
  above 8 Hz that a filter with its stop band from 8 Hz would remove (notebook, The authors' own epochs
  beside Table 1), so the offline analysis filtered both ways and 8 Hz is not the stop-band edge. v also
  keeps less than they do. Online only a forward filter is possible. FILTERS "dep" is
'''+t[b:]
open(p,'w').write(t)
p='entries/hubner-2017/reproduce_hubner_2017.ipynb'; t=open(p).read()
a="some correlations are below 0.9: three for non-targets (S8"; assert t.count(a)==1
open(p,'w').write(t.replace(a,"some correlations are below 0.9, for non-targets (S8").replace("the lowest 0.845 in S13) and one for targets (S9","the lowest 0.845 in S13) and for targets (S9"))
E
git diff entries/hubner-2017/llp.py | grep '^[-+]'
cat > $TMPDIR/record.py <<'E'
import yaml
P='attempts/hubner-2017-01.yaml'; d=yaml.safe_load(open(P))
O={o['claim']:o for o in d['outcomes']}
def n(c,a,b):
    s=O[c]['notes']; assert s.count(a)==1,(c,a); O[c]['notes']=s.replace(a,b)
def hit(s,a,b,k=1):
    assert s.count(a)==k,(a,s.count(a)); return s.replace(a,b)
cnt=0
for o in O.values():
    for i,x in enumerate(o.get('deviations',[])):
        if x.startswith('The Methods give a third order Chebyshev'):
            x=hit(x,'applied forward and backward (reading v).','applied forward and backward, so that it is -6 dB at 0.5 and 8 Hz (reading v).')
            x=hit(x,"have 6.0% of their power (1 to 13 Hz) above 8 Hz, where a stop band from 8 Hz leaves 0.0 to 0.1%.","have 5.4 to 20.9% of their power (1 to 13 Hz) above 8 Hz over the 13 subjects, where a stop band from 8 Hz leaves at most 0.3%. Reading v leaves 0.8 to 1.8%, so it is also narrower than their filter.")
            o['deviations'][i]=x; cnt+=1
print('filter deviations',cnt)
n('fig2-llp-above-chance','51.9 to 52.6%','51.9 to 52.8%')
n('fig3-n150',"so reading v is not shown to be the filter behind Table 1.","so the authors' epochs support the outcome apart from reading v, and reading v is not shown to be the filter behind Table 1.")
n('homogeneity-bootstrap',"With 29 channels S2 non-target (p = 0.0013) is a third, which is not reproduced. A two-sample t-test finds none under any reading, which is partially reproduced. With a paired test S4 target and S8 target are the only two for iv; iii adds S2 non-target; i and ii do not find S4.",
"With 29 channels S2 non-target (p = 0.0013) is a third, which is not reproduced. A two-sample t-test finds none under any reading, which is partially reproduced. The outcome also depends on the filter. With a paired test it is not reproduced under i and ii, where S4 target is not significant (S8 and S9 targets under i, S9 target under ii), nor under iii, where S2 non-target is a third. Reading iv gives S4 target and S8 target, as v does. These hold with 29 and with 31 channels.")
n('homogeneity-bootstrap',"S2 non-target stays significant by permutation and not with equal counts.","S2 non-target stays significant by permutation in five of five seeds and S7 non-target in 2 of 5, neither with equal counts. The test with equal counts also tests fewer epochs (1512 of 2268 for targets, 1890 of 3780 for non-targets), so part of the lost significance may be lost power.")
n('homogeneity-bootstrap',"with 31 channels, and S9 target as well with 29.","with 31 channels, and S9 target as well with 29. No filter tried here explains the difference from the paper.")
n('fig4-s11-sequences-similar',"(S13, non-target, O1).","(S13, non-target, O1), and one for targets is below 0.9 (S9, Cz, 0.893).")
n('s4-performs-well-despite-violation','both in the paired tests only.','both in the paired tests only, and S4 target not under readings i and ii.')
n('fig7a-llp-steady-improvement','sentences at or below 50% at some point.','sentences at or below 50% at some point, the last time after character 2, 5, 1 and 2.')
n('fig7a-em-dichotomous','so both groups are present in 5 of 5.','so both groups are present in 5 of 5. The margin is thin, as two seeds have exactly the 4 low sentences required.')
n('fig7a-em-dichotomous',"They are also in 5 of 5 with channels normalised over all epochs so far, and without a bias term. With a bias term and no normalisation they are in 1 of 5","The adopted features are neither of the claims file's two readings. They are also in 5 of 5 with channels normalised over all epochs so far, and without a bias term (reading a). With a bias term and no normalisation (reading b, the claims file's best supported) they are in 1 of 5")
n('fig7a-em-dichotomous',"With the first seed the sentences below 70% are of S8 and S11, the subjects with the lowest supervised AUC.","Eight sentences are below 70% under at least one seed. Four of them, one of S8 and three of S11, the subjects with the lowest supervised AUC, are below under all five, so the part of the claim that says it depends on the random initialisation is seen in the other four only.")
x=[i for i,q in enumerate(O['fig7a-em-dichotomous']['deviations']) if q.startswith('EM was written')]
for o in O.values():
    for i,q in enumerate(o.get('deviations',[])):
        if q.startswith('EM was written'):
            o['deviations'][i]=hit(q,'normalised over the epochs of each character (assumption).','normalised over the epochs of each character (assumption). The features are normalised, not the continuous signal (assumption), as the features are what enters the decoder.')
F=d['findings']
F[5]['statement']=hit(F[5]['statement'],"so Table 1 appears to rest on the misaligned epochs for S6.","so the AUC of S6 in Table 1 appears to rest on the misaligned epochs. The P300 latency of S6 does not show this (250 ms in those epochs, 470 in Table 1, 480 with aligned epochs).")
F[6]['statement']=hit(F[6]['statement'],"about 0.5 to 13 Hz (correlation 0.981 to 0.990)","about 0.5 to 13 Hz (0.47 to 13.3 Hz at -6 dB, correlation 0.981 to 0.990)")
F[7]['statement']=hit(F[7]['statement'],"The N150 and P300 of Table 1 match only under a pass band applied in both directions.","Of the five readings run, only a pass band of 0.5 to 8 Hz applied in both directions gives the mean N150 and P300 of Table 1 within 10%.")
F[13]['statement']=hit(F[13]['statement'],"in 5 of 5 seeds with the normalisation and in 1 of 5 without it.","in 5 of 5 seeds with the normalisation and a bias term, in 1 of 5 with a bias term alone, and in 5 of 5 with neither.")
# round 1: parts of the report that the record left out
R={r['claim']:r for r in d['verifications'][0]['results']}
R['fig3-n150']['reason']=hit(R['fig3-n150']['reason'],"Problem 1, the best match","Problem 1, readings iv and v are the author's additions, and v is adopted over the claims file's best-supported reading i, which moves fig3-n150 and fig3-p300 from not_reproduced to reproduced. Placing 0.5 and 8 Hz at -3 dB is not the usual meaning of Chebyshev II edges, and run in both directions v is -6 dB there. The best match")
R['fig6a-online-accuracy']['reason']+=" Problem 5, 1447 of 2457 characters are recorded and 1010 are recomputed, S1 to S5 entirely; the meaning of S 50 and S 51 is inferred and well supported, and the 0 of 23 correct first characters also support reading (b) over the claims file's preferred (a). Problem 9, the stimulus asynchrony averages 253.6 ms and alternates between about 14 and 16 frames, against the paper's 250 ms, which the notebook reports. Neither affects a conclusion."
R['fig6a-online-accuracy']['response']="No change of outcome. The deviations give the recorded and recomputed counts and the support for reading (b), and the asynchrony is a finding of its own."
agree="I agree with all 25 as stated."
FL="The outcome rests on filter reading v, which is stated and reasonable. It matches the authors' epochs best of the five readings in all 13 subjects (cell 39), but is not shown to be the paper's filter."
T="The filter deviation now gives the power above 8 Hz for all 13 subjects, what reading v leaves, and that v is -6 dB at 0.5 and 8 Hz."
NC="No change of outcome."
rr={
'fig2-llp-above-chance':(agree+' The record\'s "51.9 to 52.6% over the four readings and five seeds" is contradicted, as cell 12 includes 52.84, so the range is 51.9 to 52.8%.',NC+' The range is corrected to 51.9 to 52.8%.'),
'fig2-visual-better-than-auditory':(agree+' What remains is that the cause of the low P2 and P3 values is unknown.',NC+' The conclusion and notes already say that the cause was not found.'),
'fig3-n150':("Reproduced. Only reading v passes. The authors' own epochs also fall within tolerance (-8.75 uV, 153.9 ms, cell 39), which supports the outcome independently of v. It still depends on an unconfirmed filter. Cell 40 says that the authors' N150 is not closest to Table 1, but 0.80 is the smallest N150 amplitude difference of all rows; the difference is systematic, not larger.",NC+' The support from the authors\' epochs is now in the conclusion and the notes, and the sentence of cell 40 is corrected. '+T),
'fig3-p300':(FL+' It still depends on an unconfirmed filter.',NC+' '+T),
'table1-supervised-auc':(agree+' The sentence that Table 1\'s values for S6 appear to rest on misaligned epochs should be limited to the AUC. The P300 latency does not support it, at 250 ms in the authors\' epochs, 470 in Table 1 and 480 here (cells 33, 39).',NC+' The text of the data check and finding 6 are limited to the AUC and give the three latencies.'),
'homogeneity-bootstrap':("Partially reproduced holds only for the paired test on 31 channels under readings iv and v, for the paired test on 29 channels under iv, or for any two-sample test. With the paired test, readings i and ii miss S4, and iii gives three hits. By the criterion these are all not reproduced (cell 46). The outcome therefore depends on the filter as well as the test. The Summary and README label says only \"assumed test\". The p-value 0.0013 for 29 channels appears nowhere in the outputs. The outputs support only \"no filter tried here explains it\". S7 non-target is also significant by permutation in 2 of 5 seeds, and part of the significance lost with equal counts may be lost power.",
 NC+' The conclusion, notes and header name the outcome under each filter reading, and the label is "assumed test and filter". The cell prints the outcome of every combination under the criterion, the p-values with 29 channels (S2 non-target 0.00125) and the numbers of epochs tested with equal counts. S7, the possible loss of power and the narrower wording on the filter are added.'),
'fig4-s11-sequences-similar':(FL+' Cell 50 names only non-target correlations as lower, but one target correlation is also below 0.9 (S9 at Cz, 0.893, cell 49).',NC+' The conclusion and notes name it.'),
'fig5ab-reconstructed-means':(FL,NC+' '+T),
'fig5c-mean-convergence':(FL,NC+' '+T),
's11-low-snr':(FL,NC+' '+T),
'fig7a-llp-steady-improvement':("The assumption, scoring on the epochs so far, is stated and reasonable. Under v the whole-sentence scoring also passes (lowest 50.1%). The counts of sentences that touch 50% or less early on are right, but when this happens is not printed.",NC+' The cell prints the last character at which this happens, and the conclusion and notes give it (after character 5 at the latest).'),
'fig7a-em-dichotomous':("I now agree, conditionally. Kindermans et al. 2012 lists the normalisation of each channel, then the bias term, and says the EEG is processed character by character. The adopted features are not one of the claims file's two readings. Its best-supported reading (b) gives 1 of 5 seeds, and its reading (a) gives 5 of 5 (cell 89). The margin is thin, as two of the five seeds have exactly 4 sentences below 70%, the minimum allowed. The record does not say that the features, not the continuous signal, are normalised. Subjects of the low sentences are printed for the first seed only.",
 NC+' The conclusion and notes say that the adopted features are neither of the two readings, what each reading gives, and that the margin is thin. The deviation says that the features are normalised. The low sentences are printed by subject for all five seeds. Four of the eight are low under every seed, and the conclusion now says that the dependence on the random start is seen in few sentences. Finding 14 gives the result with neither normalisation nor bias term.'),
}
res=[]
for o in d['outcomes']:
    a,b=rr.get(o['claim'],(agree,NC))
    res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=a,response=b))
assert len(d['verifications'])==1 and len(res)==25 and not set(rr)-set(O)
d['verifications'].append(dict(date='2026-12-27',kind='agent',by='Independent agent (round 2; separate context, did not write the notebook)',
 reviewed="The full executed notebook of the revised run with its conclusions and summary, the helper module, the attempt record, the README and the claims file, with the paper under paper/. Cell numbers are those of that notebook. No finding was rated critical, and the verifier would not raise any finding about this dataset to critical. It found no place where the claims file misreads the paper's text and could not check its figure readings.",results=res))
yaml.safe_dump(d,open(P,'w'),sort_keys=False,width=100,allow_unicode=True)
E
python3 $TMPDIR/record.py && grep -c "" attempts/hubner-2017-01.yaml; python tools/entry.py check entries/hubner-2017; grep -n "rather\|—" attempts/hubner-2017-01.yaml entries/hubner-2017/{README.md,llp.py,reproduce_hubner_2017.ipynb}; git diff attempts | grep '^[-+]' | head -150; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/hubner-2017 2>&1 | tail -15; date -u
```

```
Sun Dec 27 19:26:54 UTC 2026
Installed kernelspec registry-hubner-2017 in executed/hubner-2017/.venv/share/jupyter/kernels/registry-hubner-2017
0 error(s)
pass  reproduce_hubner_2017.ipynb  (2230 s)

real	37m29.203s
user	72m16.802s
sys	2m33.640s
Sun Dec 27 20:04:23 UTC 2026
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/hubner-2017/reproduce_hubner_2017.ipynb out 1 7 39 46 86 89 | grep -v "^$" | cut -c1-330
```

```
--- out 1
loaded in 24.7 min
i 20 dB, stop-band edges 0.500 and 8.00 Hz, forward ; all passes together within 6 dB from 0.64 to 6.2 Hz
ii 50 dB, stop-band edges 0.500 and 8.00 Hz, forward ; all passes together within 6 dB from 1.22 to 3.3 Hz
iii 20 dB, stop-band edges 0.500 and 8.00 Hz, forward and backward ; all passes together within 6 dB from 0.72 to 5.6 Hz
iv 20 dB, stop-band edges 0.337 and 11.88 Hz, forward ; all passes together within 6 dB from 0.44 to 9.0 Hz
v 20 dB, stop-band edges 0.337 and 11.88 Hz, forward and backward ; all passes together within 6 dB from 0.50 to 8.0 Hz
dep 80 dB, stop-band edges 0.036 and 160.00 Hz, forward and backward ; all passes together within 6 dB from 0.47 to 13.3 Hz
--- out 7
ten longest, seconds in one run
 S         run channel  seconds
 9 Block1_Run7     Fp1    178.0
 9 Block1_Run8     Fp1    177.9
 3 Block1_Run4      O1    133.5
 9 Block1_Run3     Fp1    119.0
 1 Block2_Run7      P9     24.3
 5 Block3_Run2     P10     21.3
 5 Block3_Run2     Fp1     16.1
 5 Block3_Run2      F4     15.1
 5 Block3_Run2      C4     12.2
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
# every other cell: outputs of this run against those of the run the verifier read (transcribed values) via the round-2 numbers in the text
import json,re
nb=json.load(open('executed/hubner-2017/reproduce_hubner_2017.ipynb'))
for i in (12,16,30,33,36,42,49,53,56,61,64,67,70,73,76,79,84,92,95,98,101):
    t=''.join(''.join(o.get('text',[])) for o in nb['cells'][i]['outputs'])
    print('##',i); print('\n'.join(l[:260] for l in t.splitlines()[-9:] if l.strip()))
E
```

```
## 12
task     m                               
auditory P1  67.5  76.3  72.8  66.4  74.3
         P2  62.7  69.2  67.4  60.9  67.9
         P3  60.5  67.9  64.2  60.4  66.4
         P4  55.1  58.3  57.2  55.1  58.1
visual   P1  98.3  97.7  96.6  97.8  98.7
         P2  93.4  92.7  92.1  96.6  94.1
         P3  90.8  90.2  90.3  96.0  90.9
         P4  74.5  73.6  74.9  87.7  75.3
## 16
task     share drawn                        
auditory a     train  71.3  65.2  63.6  57.0
               whole  71.3  65.3  63.6  56.5
         b     train  72.1  65.0  60.0  56.6
               whole  72.0  65.3  60.1  56.8
visual   a     train  97.7  93.3  91.1  76.9
               whole  97.7  93.5  91.1  76.5
         b     train  98.0  93.2  84.8  76.3
               whole  97.9  93.3  85.0  76.4
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/hubner-2017; python tools/claims_check.py --help 2>&1 | head -5; git status --short; python3 - <<'E'
import json,yaml
nb=json.load(open('entries/hubner-2017/reproduce_hubner_2017.ipynb')); print('outputs left', sum(bool(c.get('outputs')) for c in nb['cells']))
d=yaml.safe_load(open('attempts/hubner-2017-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']), [len(v['results']) for v in d['verifications']], len(d['findings']))
E
```

```
0 error(s)
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
 M attempts/hubner-2017-01.yaml
 M entries/hubner-2017/README.md
 M entries/hubner-2017/llp.py
 M entries/hubner-2017/reproduce_hubner_2017.ipynb
 M tools/build_site.py
 M tools/site_assets/list.js
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
[... 5 more lines not kept]
```

**Agent**

Round 2 is answered. No outcome changed and nothing is proposed for a third round: the verifier agreed with all 25 (21 reproduced, 2 partially reproduced, 2 not reproduced). `entry.py all` passes in 37 minutes from a clean environment, and I checked the conclusions against that run. Nothing is committed.

## Corrected
All 14 sentences the verifier questioned are fixed, or now have the missing output behind them. The ones that matter most:
- **`homogeneity-bootstrap`:** the label is now "assumed test and filter". The text says the paired test gives not reproduced under filter readings i, ii and iii. It also mentions S7 non-target, and that the equal-count check may lose power because it tests fewer epochs.
- **Table 1, S6:** the claim that it rests on misaligned epochs is now limited to the AUC, because the P300 latency does not support it.
- **Authors' epochs:** they are closest to Table 1 in N150 amplitude as well as AUC. The N150 difference is systematic, not larger.
- **`fig7a-em-dichotomous`:** the text now says that the features used are neither of the claims file's two readings, what each reading gives, and that the margin is thin.
- **Round-1 record:** the parts of the verifier's reasons that were missing are added.

## Added to the notebook
- The outcome of every homogeneity test combination, and the p-values with 29 channels.
- The power above 8 Hz for all 13 subjects. It is 5.4 to 20.9% in the authors' epochs and 0.8 to 1.8% under the adopted filter. The record had given only S6's 6.0%.
- The band each filter passes, the time each S3 run spends at the amplifier's limit, and when LLP sentences touch 50%.
- The slow-starting EM sentences for all five seeds. Four of the eight are slow under every seed, so the claim's "depending on its random initialisation" is seen in only four sentences. The criterion does not test that part, so the outcome stands.

## Not done
- **Open questions for the paper's authors:** which filter is behind Table 1, whether the EM features were normalised, and why P2 and P3 are low in Figure 2.
- **Reader questions:** none added, as the verifier found no misreading of the paper's text. It could not check the claims file's figure readings.
- **Critical findings:** none is rated critical, so the round has no `findings` entries.

The paper should still be listed on Zenodo 192684 as well, as I reported after round 1.

## End of run

29 turns, 67 minutes, $2.32 at API prices, result: success.
