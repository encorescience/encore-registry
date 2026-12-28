# farrokhi-2020 · author-revise-2 · run 51164513595

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/farrokhi-2020/verifier-2-report.md; ls -R entries/farrokhi-2020 transcripts/farrokhi-2020 paper attempts questions 2>/dev/null | head -120; git status --short | head
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Tue Dec 22 20:52:00 UTC 2026
**Verifier report, round 2: Farrokhi & Erfanian (2020) on CRCNS mc-1**

The claims file has 36 claims and the attempt record has 36 outcomes: 14 reproduced, 19 partially_reproduced, 2 not_reproduced and 1 blocked. These match the notebook table (cell 147), the Summary (cell 146) and the README, including every "assumed" flag. `docs/protocol.md` was not in my materials, so I took the base-reading rule from `judge.py`. I did not re-run anything.

## 1. Outcomes and assumptions

**I agree with all 36 stated outcomes.** Each follows from its criterion under the stated base reading.

**Four outcomes changed from reproduced to partially_reproduced.** I agree with each, given that the hands of S1 to S4 are exchanged.

| Claim | Cell | What decides it | With the files' names |
|---|---|---|---|
| fig14-right-hand-performance | 118 | 5/6; r in X is 0.478, where 0.49 is needed | 6/6 |
| fig14-left-hand-performance | 121 | 5/6; NRMS in Y is 0.132, where 0.13 is the limit | 6/6 |
| left-right-hand-no-difference | 133 | r differs, p=0.031; with one value per session p=0.078 | p=0.53 |
| fig15-right-hand-lda-pls-better | 138 | three of four differences are out of tolerance | all four within |

- The left-hand miss is 0.002. It would pass if rounded to the paper's two decimals.
- The other 32 outcomes are unchanged from round 1, and I still agree with them.
[... 194 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c71640d-a144-4900-b96f-3fcb7f0aa5a0/tool-results/b9qkquyzl.txt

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

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c71640d-a144-4900-b96f-3fcb7f0aa5a0/tool-results/b9qkquyzl.txt; head -c 26000 $f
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
[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c71640d-a144-4900-b96f-3fcb7f0aa5a0/tool-results/b9qkquyzl.txt; tail -c +26001 $f
```

```
)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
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
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/farrokhi-2020 entries/farrokhi-2020/* transcripts/farrokhi-2020 questions/farrokhi* ; wc attempts/farrokhi-2020-01.yaml; cat attempts/farrokhi-2020-01.yaml | head -c 28000
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c71640d-a144-4900-b96f-3fcb7f0aa5a0/tool-results/bym1x3xcn.txt

Preview (first 2KB):
ls: cannot access 'questions/farrokhi*': No such file or directory
-rw-r--r-- 1 runner runner   4035 Dec 22 20:41 entries/farrokhi-2020/README.md
-rw-r--r-- 1 runner runner  19047 Dec 22 20:41 entries/farrokhi-2020/decode.py
-rw-r--r-- 1 runner runner    866 Dec 22 20:41 entries/farrokhi-2020/entry.yaml
-rw-r--r-- 1 runner runner   3450 Dec 22 20:41 entries/farrokhi-2020/judge.py
-rw-r--r-- 1 runner runner  14151 Dec 22 20:41 entries/farrokhi-2020/mc1.py
-rw-r--r-- 1 runner runner 133679 Dec 22 20:41 entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb
-rw-r--r-- 1 runner runner     36 Dec 22 20:41 entries/farrokhi-2020/requirements.in
-rw-r--r-- 1 runner runner  58250 Dec 22 20:41 entries/farrokhi-2020/requirements.lock.txt

entries/farrokhi-2020:
total 268
drwxr-xr-x   2 runner runner   4096 Dec 22 20:41 .
drwxr-xr-x 516 runner runner  20480 Dec 22 20:41 ..
-rw-r--r--   1 runner runner   4035 Dec 22 20:41 README.md
-rw-r--r--   1 runner runner  19047 Dec 22 20:41 decode.py
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/farrokhi-2020-01.yaml | head -c 29000
```

```
last 5 or 4 min of the recording,
    and all of it after the training data, are run as well.
  - Assumed that "the average of the power spectrum at seven frequency bands" (section 2.4.1) is the mean
    of the AR spectrum over the whole band. Mains interference makes peaks that a coarse grid of frequencies
    misjudges. The mean over 40 points per band is run as well.
  - The session is identified by its measured trajectory, as the criterion asks.
  - Assumed the values cover the 3 min drawn. The 5 min of testing data are run as well.
- claim: fig10-contra-reach-example
  outcome: blocked
  blocked_by: metadata_insufficient
  notebook: reproduce_farrokhi_2020.ipynb
  output: claim:fig10-contra-reach-example
  notes: Not tested. The figure names neither session nor reach and draws a short path without times.
    Its 14 vertices, projected with the drawn axes, lie close to many contralateral reaches. The three
    nearest in the testing data are 1.67, 1.97 and 2.18 points RMS away, where 8 points are 1 SD of height,
    and the nearest of all (1.28) is a reach at 4.73 min, in the training data. The five nearest reaches
    are all of session 2018-04-22_(S7), which may be the session drawn. Over its testing data the NRMS
    in X, Y and Z is 0.117, 0.136 and 0.144 with the state-based method, 0.132, 0.178 and 0.174 with the
    Kalman filter and 0.118, 0.142 and 0.154 with PLSR, so the state-based method is lowest in all three,
    where the paper has PLSR lowest in Z. In the reach at 13.90 min the state-based method is lowest in
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 attempts/farrokhi-2020-01.yaml | head -c 29000
```

```
ell.
  - Assumed (O3) that the ten folds are contiguous blocks, since neighbouring 1 s intervals overlap by
    900 ms and random folds put near copies of a test sample in the training folds. Random folds are run
    as well. The order is searched up to the number of inputs for PCA, and for PLS until the error has
    clearly passed its lowest point. The paper does not say how far it searched.
  - Assumed (O4) no constant term in the state models, as equation 10 is printed. A constant is run as
    well.
  - Assumed that the testing data are minutes 10 to 15 (unilateral) and 8 to 12 (bilateral), as section
    2.2 describes sessions of 15 and 12 min. The recordings are longer. The last 5 or 4 min of the recording,
    and all of it after the training data, are run as well.
  - Assumed that "the average of the power spectrum at seven frequency bands" (section 2.4.1) is the mean
    of the AR spectrum over the whole band. Mains interference makes peaks that a coarse grid of frequencies
    misjudges. The mean over 40 points per band is run as well.
  - Assumed that the hand names in the files of bilateral sessions S1 to S4 are exchanged. A decoder that
    tells the two hands apart from the ECoG works between S1 to S4 and between S5 and S6 and fails below
    chance across the two groups, and one trained on the unilateral sessions agrees with the names in
    S5 and S6. Figure 13 exchanges S1 as well. The names as the files give them, S1 alone exchanged, and
    S1, S3 and S4 exchanged are run as well.
  - The 21 LDA outputs enter PLS and PCA unscaled. The paper does not say; unit variance is run as well.
- claim: fig14-left-hand-performance
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +86001 attempts/farrokhi-2020-01.yaml | head -c 29000
```

```
d how were samples labelled in which both hands move?
- kind: methods_unavailable
  statement: Several details of the decoders are not given. Where does the 1 s interval lie about the
    sampling time, how were the ten cross-validation folds formed and what was the highest order searched,
    does each state's linear model have a constant term, are the LDA outputs scaled before PLS and PCA,
    and which minutes of recordings longer than 15 and 12 min were used for testing? The answer on folds
    matters. In unilateral sessions blocks choose a median order of 7 for the position and random folds
    87 (contralateral) and 120 (ipsilateral), and with random folds the state-based method loses its advantage
    in ipsilateral movement. At which frequencies is the AR spectrum averaged, and was the 50 Hz interference
    removed?
- kind: methods_unavailable
  statement: The Kalman filter is given by a reference only. Is its state position alone or position,
    velocity and acceleration, and is there one filter per direction or one for all?
- kind: methods_unavailable
  statement: The paper names a rank-sum test and a Friedman test with Tukey-Kramer, but for most p-values
    not which was used, nor whether a value is a session or a session and direction, nor what the values
    after the plus-minus sign are. With one value per session several comparisons of 3.5.2 lose significance.
- kind: methods_unavailable
  statement: The estimator of the mutual information of Figure 4, and the samples it was computed on,
    are not given.
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28500 attempts/farrokhi-2020-01.yaml
```

```
schema_version: 3
id: farrokhi-2020-01
datasets:
- archive: crcns
  id: mc-1
  version: unversioned
  doi: 10.6080/K0FN14DZ
  relation: primary
paper: doi:10.1088/1741-2552/ab848b
date: 2026-12-22
entry: farrokhi-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 1500 attempts/farrokhi-2020-01.yaml; cat entries/farrokhi-2020/README.md entries/farrokhi-2020/entry.yaml; ls executed/farrokhi-2020* 2>/dev/null; head -90 entries/farrokhi-2020/decode.py; cat entries/farrokhi-2020/judge.py; grep -rl "findings:" attempts | head -400 | xargs grep -lA3 "^  findings:" | head -3; nproc
```

```
reproduced
    reason: 'Cell 105: all four within tolerance, two only just (0.318 against a 0.315 limit; 0.032 against
      0.030). Most readings give partial, one gives not.'
    response: Outcome changed from reproduced to partially_reproduced, because the hands of S1 to S4 are
      now exchanged in the base (see fig14-right-hand-performance) and three of the four differences are
      then out of tolerance. Only the files' names give reproduced. All PCA and PLS orders are printed,
      and the search no longer stops at 100, a limit that had cut off some PCA orders in the base (the
      largest is 333).
  - claim: fig15-left-hand-lda-pls-better
    agrees: true
    outcome: partially_reproduced
    reason: 'Cell 107: r gain over PLS is 0.222, just under the 0.225 limit. All signs right and significant.'
    response: No change of outcome. The hands of S1 to S4 are now exchanged in the base (see fig14-right-hand-performance),
      and the search for the order has no limit. Both gains in r are then below the paper's by more than
      the tolerance.
  - claim: fig15-lda-pca-no-difference
    agrees: true
    outcome: reproduced
    reason: 'Cell 109: no p below 0.05 in any reading. The paper''s p>0.5 is not met for three of four
      pairs (0.21, 0.27, 0.49).'
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); sel=[int(x) for x in sys.argv[2].split(',')]
for i in sel:
    c=nb['cells'][i]; print(f"=== {i} {c['cell_type']} {c['metadata'].get('tags')} id={c.get('id')}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); print(''.join(o.get('text',o.get('data',{}).get('text/plain',[])))[:6000])
E
N=entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb
python3 $TMPDIR/d.py $N 0,9,11,12,13,15,17,25,26,27,28,44,45,55,56,57,58,64,146,147
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c71640d-a144-4900-b96f-3fcb7f0aa5a0/tool-results/bkmjd2dhl.txt

Preview (first 2KB):
=== 0 markdown None id=c000
# Reproducing Farrokhi and Erfanian (2020) from CRCNS mc-1

Paper. Farrokhi B, Erfanian A (2020). A state-based probabilistic method for decoding hand position during movement from ECoG signals in non-human primate. *Journal of Neural Engineering* 17, 026042. [doi:10.1088/1741-2552/ab848b](https://doi.org/10.1088/1741-2552/ab848b).

Text the claims were written from. The full text in the registry. Its header calls it the version of record, but its pages are stamped as the revised manuscript, JNE-103206.R2.

Dataset. CRCNS mc-1, [doi:10.6080/K0FN14DZ](https://doi.org/10.6080/K0FN14DZ), version `unversioned`. The paper cites no version, and CRCNS publishes one set of files without a version number. The archive's MD5 sum of `data.tar.gz`, printed below from its `checksums.md5`, says which files these are (67c01682ae5f67077783f105d59dee54). The description in the archive is version 0.6 of Dec 30, 2022.

What it holds. 64-channel ECoG at 1 kHz and wrist positions at 50 Hz of one macaque, in 10 ipsilateral, 10 contralateral and 6 bilateral sessions, which are the sessions of the paper. No outside data are used.

What the paper leaves open. It links no code. The claims file lists eight open details, O1 to O8. Each is run under every reading, varied one at a time from a base reading, the first the claims file lists. The outcome is the one all readings give. Where they differ it is that of the base reading and rests on an assumption. The assumptions and their reasons:

- O1, movement labels. A sample is movement while the hand's height is more than 0.5 session SD above its median, that is from leaving the rest position to returning to it. The paper gives no rule. Its Figure 2 treats Resting as a phase of its own and t
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
N=entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb; python3 $TMPDIR/d.py $N 0,9,11,12,13,15,17,25,26,27 | cut -c1-2500
```

```
=== 0 markdown None id=c000
# Reproducing Farrokhi and Erfanian (2020) from CRCNS mc-1

Paper. Farrokhi B, Erfanian A (2020). A state-based probabilistic method for decoding hand position during movement from ECoG signals in non-human primate. *Journal of Neural Engineering* 17, 026042. [doi:10.1088/1741-2552/ab848b](https://doi.org/10.1088/1741-2552/ab848b).

Text the claims were written from. The full text in the registry. Its header calls it the version of record, but its pages are stamped as the revised manuscript, JNE-103206.R2.

Dataset. CRCNS mc-1, [doi:10.6080/K0FN14DZ](https://doi.org/10.6080/K0FN14DZ), version `unversioned`. The paper cites no version, and CRCNS publishes one set of files without a version number. The archive's MD5 sum of `data.tar.gz`, printed below from its `checksums.md5`, says which files these are (67c01682ae5f67077783f105d59dee54). The description in the archive is version 0.6 of Dec 30, 2022.

What it holds. 64-channel ECoG at 1 kHz and wrist positions at 50 Hz of one macaque, in 10 ipsilateral, 10 contralateral and 6 bilateral sessions, which are the sessions of the paper. No outside data are used.

What the paper leaves open. It links no code. The claims file lists eight open details, O1 to O8. Each is run under every reading, varied one at a time from a base reading, the first the claims file lists. The outcome is the one all readings give. Where they differ it is that of the base reading and rests on an assumption. The assumptions and their reasons:

- O1, movement labels. A sample is movement while the hand's height is more than 0.5 session SD above its median, that is from leaving the rest position to returning to it. The paper gives no rule. Its Figure 2 treats Resting as a phase of its own and the dashed lines of Figure 7 enclose whole excursions. Heights of 0.25 and 1 SD and a speed rule at 0.5, 1 and 2 SD per s are run as well.
- O2, interval. The 1 s interval ends at the sampling time, as a decoder that runs while data ar
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
N=entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb; python3 $TMPDIR/d.py $N 28,44,45,55,56,57,58,59,60,61,64 | cut -c1-3500
```

```
=== 28 markdown None id=c028
**Result: reproduced.** All ten region and band pairs carry more information than the rest of the array. The ratios are 1.04 to 1.90 for ipsilateral and 1.05 to 2.13 for contralateral movement. Gamma1 is close to no difference in both (1.04 and 1.05). With only the electrodes anterior to the unlabelled curve, with 8 bins and with a centred interval one or both gamma1 pairs fail (ratios 0.97 to 1.00) and the outcome is partial. The outcome rests on the base reading and on the channel order being that of Figure 1(c).
=== 44 code ['claim:fig6-lda-separates-states'] id=c044
def sep(P, s):
    m = P.mean(0); Sw = sum(np.cov(P[s == k].T, bias=True) * (s == k).sum() for k in np.unique(s)); Sb = sum((s == k).sum() * np.outer(P[s == k].mean(0) - m, P[s == k].mean(0) - m) for k in np.unique(s))
    return np.trace(np.linalg.solve(Sw, Sb))
def pc2(Xtr, X): m = Xtr.mean(0); return (X - m) @ np.linalg.eigh(np.cov(Xtr.T))[1][:, ::-1][:, :2]
F6, demo = {}, {}
for n, r in R5.items():
    F6[n] = []
    for k in BIL:
        q = de.prepare(k, D[k], {**de.BASE, **r}); tr, te, s = q["tr"], q["te"], q["s"]; V = np.hstack([q["U"][:, :, b] @ de.lda_filters(q["U"][tr][:, :, b], s[tr]) for b in range(7)])
        Uz, Ul = q["U"].reshape(len(s), -1), de.features(D[k], {**de.BASE, **r}).reshape(len(s), -1).astype(float); o = {}
        for nm, X in (("v", V), ("z", Uz), ("log", Ul)):
            P = pc2(X[tr], X); o[nm, "train"], o[nm, "test"] = sep(P[tr], s[tr]), sep(P[te], s[te])
            if n == "base" and k == BIL[0]: demo[nm] = P[tr]; demo["s"] = s[tr]
        F6[n].append(o)
def f6(L, u, w):
    a, b = np.array([o["v", w] for o in L]), np.array([o[u, w] for o in L]); n = int((a > b).sum())
    return (FULL if n >= 5 else PART if n >= 3 else NOT), f"{n}/6 sessions; LDA {a.round(2)}, low-level {b.round(2)}"
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
N=entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb; python3 $TMPDIR/d.py $N 146,147; ls -la executed/farrokhi-2020; cat executed/farrokhi-2020/result.json | head -40
```

```
=== 146 markdown None id=c146
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| fig4-informative-sites-low-bands | Reproduced | yes |
| fig4-high-bands-widespread | Reproduced |  |
| fig4-ipsi-contra-maps-differ | Partially reproduced | yes |
| fig5-lda-patterns-differ | Reproduced | yes |
| fig5-idle-weights-opposite-sign | Reproduced |  |
| fig6-lda-separates-states | Reproduced |  |
| fig7-erd-theta-alpha-beta | Reproduced |  |
| fig7-weak-ers-delta | Partially reproduced |  |
| fig7-ers-gamma-after-movement | Not reproduced |  |
| fig8-contra-better-high-bands | Reproduced | yes |
| fig8-ipsi-better-low-bands | Partially reproduced | yes |
| fig8-ipsi-best-bands | Partially reproduced | yes |
| fig8-contra-best-bands | Partially reproduced | yes |
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py executed/farrokhi-2020/reproduce_farrokhi_2020.ipynb 9,11,12,15,17,25,27,44,55,58 | grep -v "^import" | cut -c1-600 | tail -c 29500
```

```
9 to 0.61, across the two groups 0.35 to 0.50 | trained on right against left hand of the unilateral sessions (held-out sessions told right 92%): S1 to S6 [0.53 0.46 0.53 0.52 0.59 0.53]
sessions whose hand names are the reverse of the unilateral sessions': ['2018-07-12_(S1)', '2018-07-19_(S2)', '2018-07-26_(S3)', '2018-08-14_(S4)'] | the session of Figure 13 is one of them: True

=== 15 code ['finding-mains-noise'] id=c015
# power at 50, 100 and 150 Hz over that 1 to 4 Hz away, median over channels, first two minutes, common average removed
mn = pd.DataFrame([(k[0], k[1], *np.round(d["mains"], 1)) for k, d in D.items()], columns=["paradigm", "session", "50 Hz", "100 Hz", "150 Hz"])
print(mn.to_string(index=False)); print(mn.groupby("paradigm")[["50 Hz", "100 Hz", "150 Hz"]].median())
--- out
     paradigm          session  50 Hz  100 Hz  150 Hz
    Bilateral  2018-07-12_(S1)   94.0     5.8     0.9
    Bilateral  2018-07-19_(S2)   12.7     1.4     1.1
    Bilateral  2018-07-26_(S3)   99.4     6.7     1.2
    Bilateral  2018-08-14_(S4)  125.6    10.0     1.5
    Bilateral  2018-09-27_(S5)  106.2     5.5     0.9
    Bilateral  2018-10-04_(S6)   10.1     1.7     1.0
Contralateral  2018-03-15_(S1)   55.2     7.5     1.3
Contralateral  2018-04-08_(S2)  719.0   117.1     7.3
Contralateral  2018-04-12_(S3)   63.9    10.3     1.5
Contralateral  2018-04-12_(S4)  101.3    17.2     2.2
Contralateral  2018-04-12_(S5)  106.4    16.9     2.2
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cat .gitignore | head -40; python3 - <<'E'
import json
nb=json.load(open('executed/farrokhi-2020/reproduce_farrokhi_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if i in (1,2,3,4,5,6,7,8,10,14,16,18,19,20,21,22,23,24) : print('===',i,c['cell_type'],c['metadata'].get('tags')); print(s)
    if i in (9,11,12,14,19,22,23):
        print('-- out',i); print('\n'.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))[:7000])
E
```

```
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
.DS_Store
executed/
site/
paper/
targets/local.json

# The protocol, laid over the checkout from encore-protocol at the version protocol.lock names
# (tools/protocol.sh). A file the protocol adds needs a line here; CI checks that laying it leaves the checkout clean.
/.protocol/
/docs/agents/
/docs/archives.md
/docs/archives/
/docs/author-responses.md
/docs/design.md
/docs/encore.md
/docs/outside-runs.md
[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 90,420p entries/farrokhi-2020/decode.py; grep -n "def \|http" entries/farrokhi-2020/mc1.py
```

```
self.C, self.c, self.s, self.b, self.l, self.end = C, c, c.copy(), np.zeros(p), 0, False
        self.V, self.R, self.B = np.zeros((p, 0)), np.zeros((p, 0)), np.zeros((p, 0))

    def extend(self, L):
        p, new = len(self.c), L - self.V.shape[1]
        V, R, B = (np.hstack([a, np.zeros((p, new))]) for a in (self.V, self.R, self.B))
        s, b = self.s, self.b
        for l in range(self.l, L):
            r = s.copy()
            Cr = self.C @ r
            tt = r @ Cr
            if self.end or not tt > 1e-12 * max(np.trace(self.C) / p, 1e-300) * (r @ r):
                self.end = True
                B[:, l:] = b[:, None]                 # nothing left to explain: the fit stays as it is
                break
            r, Cr = r / np.sqrt(tt), Cr / np.sqrt(tt)
            v = Cr - V[:, :l] @ (V[:, :l].T @ Cr)
            v -= V[:, :l] @ (V[:, :l].T @ v)
            v /= np.linalg.norm(v)
            V[:, l], R[:, l] = v, r
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
nb=json.load(open('executed/farrokhi-2020/reproduce_farrokhi_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    if i<66: continue
    t=(c['metadata'].get('tags') or [''])[0]
    if t.startswith('claim'):
        o='\n'.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
        print('===',i,t); print('\n'.join(l[:58] for l in o.splitlines() if 'reproduced' in l))
E
```

**Agent calls Bash**

```bash
sed -n 1,400p transcripts/farrokhi-2020/verifier-1-report.md; cat transcripts/farrokhi-2020/author-revise-1-report.md; ls schema* tools; grep -n "findings\|\"output\"" -A6 schema/attempt*.json | head -120
```

```
=== 66 claim:fig8-ipsi-best-bands
base | unit a, test a              partially_reproduced  o
base | unit b, test a              partially_reproduced  o
base | unit a, test b              partially_reproduced  o
base | unit b, test b              not_reproduced        o
O1a low                            partially_reproduced  o
O1a high                           partially_reproduced  o
O1b speed                          partially_reproduced  o
O1b low                            partially_reproduced  o
O1b high                           partially_reproduced  o
O2b centred                        partially_reproduced  o
O4b constant                       partially_reproduced  o
test = last min                    partially_reproduced  o
test = all after training          partially_reproduced  o
test 1 s after training            partially_reproduced  o
AR spectrum on 40 points           partially_reproduced  o
O3b random folds (own seed)        partially_reproduced  o
==> fig8-ipsi-best-bands: partially_reproduced  (rests on 
random folds, five seeds, outcomes: ['partially_reproduced
=== 69 claim:fig8-contra-best-bands
[... 469 more lines not kept]
```

```
**Verifier report, round 1: Farrokhi & Erfanian (2020) on CRCNS mc-1**

The claims file has 36 claims; the notebook tests 35 and blocks 1. My outcomes are 18 reproduced, 15 partially_reproduced, 2 not_reproduced and 1 blocked.

`docs/protocol.md` was not in my materials. Where readings disagree I used the rule in the `judge.py` docstring: the base reading decides. Such rows are marked "base".

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig4-informative-sites-low-bands | reproduced (base) | Cell 27: 10/10 pairs, but gamma1 is marginal (region/outside 1.04 and 1.05). Region reading (b) gives 8/10; 8 bins and the centred window give 9/10. |
| fig4-high-bands-widespread | reproduced | Cell 29: high-band coverage exceeds low-band in both paradigms (0.98 vs 0.61; 0.89 vs 0.45) under every reading. |
| fig4-ipsi-contra-maps-differ | partially_reproduced (base) | Cell 31: against delta and beta, by shape, only gamma1 differs more (r 0.46; theta-alpha 0.91). The other three contrast/measure combinations give not_reproduced. |
| fig5-lda-patterns-differ | reproduced (base) | Cell 35: 7/7 bands with all correlations below 0.5. Unit-norm weights and the high threshold give 6/7. |
| fig5-idle-weights-opposite-sign | reproduced | Cell 37: opposite-sign fraction is above 0.5 in 7/7 bands under all readings. |
| fig6-lda-separates-states | reproduced | Cell 39: 6/6 sessions, including on testing samples (LDA 1.32–1.99, low-level 0.23–0.52). |
| fig7-erd-theta-alpha-beta | reproduced | Cell 43: 4/4 falls, −0.79 to −1.00 z, p=0.0002, in all readings. |
| fig7-weak-ers-delta | partially_reproduced | Cell 45: contralateral +0.33 (p=0.0002), ipsilateral +0.03 (p=0.9). |
| fig7-ers-gamma-after-movement | not_reproduced | Cell 47: 0/8 in the base, at most 1/8 in any reading. Rests on how "movement end" is detected (B2). |
| fig8-contra-better-high-bands | reproduced (base) | Cell 51: all four bands p≤0.02 with session × direction units. Per-session units fail for gamm
[... 184 more lines not kept]
```

**Agent**

The verifier found one alternative I hadn't tested: the hand classifier may be following movement size. Four outcomes and the critical finding depend on it, so I'll test it before editing any text.

**Agent calls Bash**

```bash
date -u; ls executed/farrokhi-2020/.venv; ls executed/farrokhi-2020/.venv/*/bin 2>/dev/null | head -3
cat > $TMPDIR/load.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/farrokhi-2020')
import mc1
t=time.time(); D=mc1.load_all(); print(len(D),time.time()-t)
pickle.dump({k:{n:v for n,v in d.items() if n in('lp','te_end','tm','pos','mains','dur','names')} for k,d in D.items()},open(os.environ['TMPDIR']+'/D.pkl','wb'))
E
PY=$(find executed/farrokhi-2020/.venv -name python -path '*bin*' | head -1); echo $PY; time $PY $TMPDIR/load.py; date -u; ls -la $TMPDIR
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def show(o,p=''):
    print(json.dumps(o,indent=0)[:6000])
d=s['properties']; show(d['findings']); show(d['verifications']); show(d['outcomes'])
E
grep -n "agrees\|proposed\|severity" tools/entry.py | head -40; grep -l "round's\|^  findings:" attempts/*.yaml | head -2; grep -A12 "^  findings:" attempts/yuan-2025-01.yaml | head -30
```

```
Tue Dec 22 20:52:49 UTC 2026
CACHEDIR.TAG
bin
lib
lib64
pyvenv.cfg
share
executed/farrokhi-2020/.venv/bin/python
26 311.44945883750916

real	5m12.890s
user	11m37.331s
sys	0m25.300s
Tue Dec 22 20:58:02 UTC 2026
total 467932
drwx------  3 runner runner       4096 Dec 22 20:51 -home-runner-work--temp
drwx------  3 runner runner       4096 Dec 22 20:51 -home-runner-work-encore-registry-encore-registry
drwx------  6 runner runner       4096 Dec 22 20:58 .
drwxrwxrwt 17 nobody nogroup      4096 Dec 22 20:52 ..
-rw-r--r--  1 runner runner  479131426 Dec 22 20:58 D.pkl
[... 4 more lines not kept]
```

```
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
],
"properties": {
"kind": {
"enum": [
"metadata_error",
"data_missing",
"identifier_missing",
"metadata_insufficient",
"selection_undocumented",
"methods_unavailable",
"format_error",
[... 363 more lines not kept]
```

**Agent**

Data cached. The movement-size control takes only the saved features, so I'll run its label variants in parallel.

**Agent calls Bash**

```bash
cat > $TMPDIR/size.py <<'E'
import sys,os,pickle,time
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
sys.path.insert(0,'entries/farrokhi-2020')
import numpy as np, decode as de
np.set_printoptions(linewidth=180,precision=2,suppress=True)
D=pickle.load(open(os.environ['TMPDIR']+'/D.pkl','rb'))
rd=dict(base={},speed=dict(label='speed',thr=1.0))[sys.argv[1]]
o={**de.BASE,**rd}
S={}
for k,d in D.items():
    q=de.prepare(k,d,o); t=q['t']; U=q['U'].reshape(len(t),-1); m=q['s']!=0
    H=list(q['pos']); lab=q['s']
    ht=np.zeros(len(t)); sp=np.zeros(len(t))
    for h in H:
        p=q['pos'][h]; z=p[:,2]-np.median(p[:,2]); v=np.linalg.norm(np.gradient(p,t,axis=0),axis=1)
        w=lab==(1 if h[0]=='R' else -1) if k[0]=='Bilateral' else m
        ht[w]=z[w]; sp[w]=v[w]
    # peak height of the run of movement
    pk=np.zeros(len(t)); e=np.diff(np.r_[0,lab!=0,0].astype(int))
    for a,b in zip(np.where(e==1)[0],np.where(e==-1)[0]): pk[a:b]=ht[a:b].max()
    y=lab[m] if k[0]=='Bilateral' else np.full(m.sum(),1 if k[0]=='Ipsilateral' else -1)
    S[k]=dict(X=(U-U[~m].mean(0))[m],y=y,ht=ht[m],sp=sp[m],pk=pk[m])
print(sys.argv[1]); 
for k,s in S.items():
    if k[0]=='Bilateral': print(k[1],{n:[round(float(np.mean(s[n][s['y']==c])),2) for c in (1,-1)] for n in('ht','sp','pk')},'n',(s['y']==1).sum(),(s['y']==-1).sum())
print('uni', {n:[round(float(np.mean(np.concatenate([S[k][n] for k in S if k[0]==p]))),2) for p in('Ipsilateral','Contralateral')] for n in('ht','sp','pk')})
def match(y,strata):
    keep=[]
    for u in np.unique(strata,axis=0):
        w=np.all(strata==u,1); a,b=np.where(w&(y==1))[0],np.where(w&(y==-1))[0]; n=min(len(a),len(b))
        if n: keep+=[a[np.linspace(0,len(a)-1,n).astype(int)],b[np.linspace(0,len(b)-1,n).astype(int)]]
    return np.concatenate(keep) if keep else np.array([],int)
def strat(s,how):
    if how=='ht,sp': return np.c_[np.floor(s['ht']/1),np.floor(np.log2(s['sp']+.1))]
    if how=='pk': return np.floor(s['pk']/.5)[:,None]
    if how=='pk,ht': return np.c_[np.floor(s['pk']/1),np.floor(s['ht']/1)]
bil=[k for k in S if k[0]=='Bilateral']; uni=[k for k in S if k[0]!='Bilateral']
for how in (None,'ht,sp','pk','pk,ht'):
    M={}
    for k in bil:
        s=S[k]; i=np.arange(len(s['y'])) if how is None else match(s['y'],strat(s,how)); M[k]=(s['X'][i],s['y'][i],s['pk'][i],s['ht'][i])
    A=np.array([[de._balanced(de._axis([M[i][0][M[i][1]==1]],[M[i][0][M[i][1]==-1]])[0],M[j][0],M[j][1]) if i!=j else np.nan for j in bil] for i in bil])
    P={n:np.concatenate([S[k][n] for k in uni]) for n in S[bil[0]]}; i=np.arange(len(P['y'])) if how is None else match(P['y'],strat(P,how))
    w=de._axis([P['X'][i][P['y'][i]==1]],[P['X'][i][P['y'][i]==-1]])[0]
    print('--',how,'n per hand',[int((M[k][1]==1).sum()) for k in bil],'uni',len(i)//2); print(A.round(2)); print('uni->',np.array([de._balanced(w,M[k][0],M[k][1]) for k in bil]).round(2))
# size labels: each session's movement samples split by peak at the median of the same hand; does the hand axis tell size?
def big(k,c): s=S[k]; w=s['y']==c; return s['X'][w],np.where(s['pk'][w]>np.median(s['pk'][w]),1,-1)
print('hand axis (own session) on large vs small excursions, R hand / L hand:')
for k in bil:
    s=S[k]; w=de._axis([s['X'][s['y']==1]],[s['X'][s['y']==-1]])[0]; print(k[1],[round(de._balanced(w,*big(k,c)),2) for c in(1,-1)])
wu=de._axis([S[k]['X'] for k in uni if k[0]=='Ipsilateral'],[S[k]['X'] for k in uni if k[0]!='Ipsilateral'])[0]
print('unilateral axis on size:',[[round(de._balanced(wu,*big(k,c)),2) for c in(1,-1)] for k in bil])
E
PY=executed/farrokhi-2020/.venv/bin/python
time ( $PY $TMPDIR/size.py base > $TMPDIR/s1.txt 2>&1 & $PY $TMPDIR/size.py speed > $TMPDIR/s2.txt 2>&1 & wait ); cat $TMPDIR/s1.txt $TMPDIR/s2.txt
```

```
real	0m3.736s
user	0m5.811s
sys	0m1.052s
base
2018-07-12_(S1) {'ht': [3.45, 4.14], 'sp': [5.16, 9.26], 'pk': [4.57, 5.76]} n 792 535
2018-07-19_(S2) {'ht': [3.24, 3.82], 'sp': [5.61, 9.45], 'pk': [4.14, 5.09]} n 909 639
2018-07-26_(S3) {'ht': [3.54, 3.92], 'sp': [7.38, 7.52], 'pk': [4.77, 5.08]} n 699 591
2018-08-14_(S4) {'ht': [3.75, 3.89], 'sp': [8.91, 7.42], 'pk': [5.22, 5.17]} n 637 583
2018-09-27_(S5) {'ht': [2.93, 2.36], 'sp': [6.88, 5.46], 'pk': [4.22, 3.92]} n 796 1142
2018-10-04_(S6) {'ht': [2.89, 2.27], 'sp': [9.03, 4.72], 'pk': [3.99, 3.02]} n 848 1476
uni {'ht': [2.85, 2.24], 'sp': [5.56, 4.99], 'pk': [3.87, 2.99]}
-- None n per hand [792, 909, 699, 637, 796, 848] uni 15532
[[ nan 0.72 0.71 0.7  0.37 0.31]
 [0.65  nan 0.76 0.75 0.31 0.31]
 [0.65 0.74  nan 0.81 0.38 0.34]
 [0.7  0.71 0.77  nan 0.32 0.28]
 [0.31 0.33 0.28 0.25  nan 0.65]
 [0.29 0.27 0.27 0.2  0.72  nan]]
uni-> [0.33 0.44 0.42 0.35 0.6  0.62]
-- ht,sp n per hand [264, 384, 420, 474, 657, 508] uni 7440
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/diss.py <<'E'
import json,re
nb=json.load(open('executed/farrokhi-2020/reproduce_farrokhi_2020.ipynb'))
O={'reproduced','partially_reproduced','not_reproduced'}
for i,c in enumerate(nb['cells']):
    t=(c['metadata'].get('tags') or [''])[0]
    if not t.startswith('claim'): continue
    L='\n'.join(''.join(o.get('text',[])) for o in c['outputs']).splitlines()
    rows=[]
    for l in L:
        m=re.match(r'(.{34,}?) (reproduced|partially_reproduced|not_reproduced) ',l)
        if m and not l.startswith('==>'): rows.append((m[1].strip(),m[2]))
    if not rows: continue
    b=rows[0]; sd=[l for l in L if l.startswith('random folds, five')]
    print(f"{t[6:]} [{b[1]}] base={b[0]!r}; n={len(rows)}; differ:",[r for r in rows if r[1]!=b[1]], 'SEEDS',sorted(set(re.findall(r"'(\w+)'",sd[0]))) if sd else None)
E
cat > $TMPDIR/f6.py <<'E'
import sys,os,pickle
os.environ.update(OPENBLAS_NUM_THREADS='2')
sys.path.insert(0,'entries/farrokhi-2020')
import numpy as np,decode as de,json
D=pickle.load(open(os.environ['TMPDIR']+'/D.pkl','rb')); BIL=[k for k in D if k[0]=='Bilateral']
nb=json.load(open('entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb')); src=''.join(nb['cells'][44]['source']).split('F6, demo')[0]; exec(src)
for n,r in de.READINGS.items():
    if not n.startswith(('base','O1','O2')): continue
    out={}
    for k in BIL:
        q=de.prepare(k,D[k],{**de.BASE,**r}); tr,te,s=q['tr'],q['te'],q['s']; V=np.hstack([q['U'][:,:,b]@de.lda_filters(q['U'][tr][:,:,b],s[tr]) for b in range(7)])
        for nm,X in(('v',V),('z',q['U'].reshape(len(s),-1)),('log',D[k]['lp'].reshape(len(s),-1).astype(float))):
            P=pc2(X[tr],X); out.setdefault((nm,'train'),[]).append(sep(P[tr],s[tr])); out.setdefault((nm,'test'),[]).append(sep(P[te],s[te]))
    print(n,{(u,w):(int((np.array(out['v',w])>np.array(out[u,w])).sum()),round(float((np.array(out['v',w])/np.array(out[u,w])).min()),2)) for u in('z','log') for w in('train','test')})
E
(python3 $TMPDIR/diss.py > $TMPDIR/a.txt 2>&1 & executed/farrokhi-2020/.venv/bin/python $TMPDIR/f6.py > $TMPDIR/b.txt 2>&1 & wait); cat $TMPDIR/a.txt $TMPDIR/b.txt
python3 $TMPDIR/d.py executed/farrokhi-2020/reproduce_farrokhi_2020.ipynb 31,63,105 | sed -n '/--- out/,$p' | cut -c1-420; grep -n "def runs\|R5 = \|R5=" -r entries/farrokhi-2020/*.ipynb | cut -c1-300; date -u
```

```
fig4-informative-sites-low-bands [reproduced] base='base | unit a, test'; n=8; differ: [('base | unit b, test', 'partially_reproduced'), ('8 bins', 'partially_reproduced'), ('O2b centred', 'partially_reproduced')] SEEDS None
fig4-high-bands-widespread [reproduced] base='base'; n=7; differ: [] SEEDS None
fig4-ipsi-contra-maps-differ [partially_reproduced] base='base | unit delta, beta, test shape'; n=10; differ: [('base | unit delta, beta, test level', 'not_reproduced'), ('base | unit high bands, test shape', 'not_reproduced'), ('base | unit high bands, test level', 'not_reproduced')] SEEDS None
fig5-lda-patterns-differ [reproduced] base='base | unit a, test'; n=12; differ: [('hands exchanged in S1 only', 'partially_reproduced')] SEEDS None
fig5-idle-weights-opposite-sign [reproduced] base='base | unit a, test right'; n=16; differ: [] SEEDS None
fig6-lda-separates-states [reproduced] base='base | unit z, test train'; n=11; differ: [] SEEDS None
fig7-erd-theta-alpha-beta [reproduced] base='base'; n=9; differ: [] SEEDS None
fig7-weak-ers-delta [partially_reproduced] base='base'; n=9; differ: [] SEEDS None
fig7-ers-gamma-after-movement [not_reproduced] base='base'; n=32; differ: [] SEEDS None
fig8-contra-better-high-bands [reproduced] base='base | unit a, test i 4bands'; n=20; differ: [('base | unit b, test i 4bands', 'partially_reproduced'), ('base | unit b, test i 3bands', 'partially_reproduced'), ('O1b speed', 'partially_reproduced'), ('O1b high', 'partially_reproduced'), ('AR spectrum on 40 points', 'partially_reproduced')] SEEDS ['reproduced']
fig8-ipsi-better-low-bands [partially_reproduced] base='base | unit a, test i low'; n=16; differ: [('base | unit a, test ii low', 'reproduced'), ('base | unit b, test ii low', 'reproduced'), ('O2b centred', 'not_reproduced'), ('O3b random folds (own seed)', 'not_reproduced')] SEEDS ['not_reproduced']
fig8-ipsi-best-bands [partially_reproduced] base='base | unit a, test a'; n=16; differ: [('base | unit b, test b', 'not_reprodu
[... 85 more lines not kept]
```

**Agent**

All of fig6's feature and sample combinations also give 6 of 6. Now I'll put the size control into the helper and check that the original path's numbers don't change.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
p='entries/farrokhi-2020/decode.py'; s=open(p).read()
i=s.index('def hand_transfer('); j=s.index('# ---------- tests (D8) ----------')
new='''def _size(d, q):
    """Height above rest, speed and the peak height of the excursion, of the hand that moves, at every sample."""
    t, s, h, v, pk = q["t"], q["s"], *np.zeros((3, len(q["t"])))
    for n, p in q["pos"].items():
        w = s == (1 if n[0] == "R" or len(q["pos"]) == 1 else -1)
        h[w] = (p[:, 2] - np.median(p[:, 2]))[w]
        v[w] = np.linalg.norm(np.gradient(p, t, axis=0), axis=1)[w]
    e = np.diff(np.r_[0, (s != 0).astype(int), 0])
    for a, b in zip(np.where(e == 1)[0], np.where(e == -1)[0]):
        pk[a:b] = h[a:b].max()
    return dict(height_speed=np.c_[np.floor(h), np.floor(np.log2(v + 0.1))], peak=np.floor(pk / 0.5)[:, None])


def _matched(y, strata):
    """Samples with as many of each hand in every stratum, evenly spaced in time where there are more."""
    out = [np.zeros(0, int)]
    for u in np.unique(strata, axis=0):
        w = (strata == u).all(1)
        g = [np.where(w & (y == c))[0] for c in (1, -1)]
        n = min(map(len, g))
        out += [i[np.linspace(0, len(i) - 1, n).astype(int)] for i in g if n]
    return np.concatenate(out)


def hand_transfer(D, reading=None, keep=lambda k, d: True, match=None):
    """Is the ECoG of the hand named right alike across sessions? Features during movement minus the session's idle
    mean. Returns (bilateral sessions; balanced accuracy of telling the hands apart, trained on the row's session and
    tested on the column's; the same trained on the unilateral sessions, right hand against left; share of unilateral
    sessions told right when held out; samples per hand used in each bilateral session). Below 0.5: the names are the
    other way round from those trained on. `match`: compare the hands on movements of the same size only, in training
    and in testing, by "height_speed" (bins of 1 SD of height and a factor 2 of speed) or by the "peak" height of the
    excursion (bins of 0.5 SD). The bins are a standard choice. The unilateral sessions are then pooled per hand."""
    o, X = {**BASE, **(reading or {})}, {}
    for k, d in D.items():
        if k[0] == "Bilateral" or keep(k, d):
            q = prepare(k, d, o)
            U = q["U"].reshape(len(q["t"]), -1)
            m = q["s"] != 0
            X[k] = ((U - U[~m].mean(0))[m], q["s"][m], _size(d, q)[match][m] if match else None)
    bil = [k for k in X if k[0] == "Bilateral"]
    if match:
        for k in bil:
            i = _matched(X[k][1], X[k][2])
            X[k] = (X[k][0][i], X[k][1][i], None)

    def unilateral(R, L):
        if not match:
            return _axis([X[k][0] for k in R], [X[k][0] for k in L])
        x, g = (np.concatenate([X[k][n] for k in R + L]) for n in (0, 2))
        y = np.repeat([1, -1], [sum(len(X[k][0]) for k in ks) for ks in (R, L)])
        i = _matched(y, g)
        return _axis([x[i][y[i] == 1]], [x[i][y[i] == -1]])
    A = np.array([[_balanced(_axis([X[i][0][X[i][1] == 1]], [X[i][0][X[i][1] == -1]])[0], *X[j][:2]) if i != j else np.nan
                   for j in bil] for i in bil])
    R, L = ([k for k in X if k[0] == p] for p in ("Ipsilateral", "Contralateral"))
    w = unilateral(R, L)[0]
    held = []
    for k in R + L:
        v, c = unilateral([i for i in R if i != k], [i for i in L if i != k])
        held.append((((X[k][0] - c) @ v > 0).mean() > .5) == (k in R))
    return bil, A, np.array([_balanced(w, *X[k][:2]) for k in bil]), float(np.mean(held)), [int((X[k][1] == 1).sum()) for k in bil]


'''
s=s[:i]+new+s[j:]
s=s.replace('''- a ridge of 1e-8''','''- which hand is which in the bilateral sessions: the names in the files of S1 to S4 are assumed to be exchanged. The
  paper and the files say nothing of it; `hand_transfer` gives the evidence. The decoders here run on the files' names,
  which the three-state model does not depend on, and the notebook exchanges the scores of the two hands afterwards.
- a ridge of 1e-8''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit1.py
cat > $TMPDIR/ht.py <<'E'
import sys,os,pickle
os.environ.update(OPENBLAS_NUM_THREADS='1')
sys.path.insert(0,'entries/farrokhi-2020')
import numpy as np,decode as de
D=pickle.load(open(os.environ['TMPDIR']+'/D.pkl','rb')); low=lambda k,d:k[0]=='Contralateral' or d['mains'][0]<200
rd=dict(base={},speed=dict(label='speed',thr=1.0))[sys.argv[1]]
for m in (None,'height_speed','peak'):
  for nm,kp in(('all',lambda k,d:True),('clean',low)):
    b,A,u,h,n=de.hand_transfer(D,rd,kp,m)
    r=lambda x:f"{np.nanmin(x):.2f}-{np.nanmax(x):.2f}"
    print(sys.argv[1],m,nm,'in14',r(A[:4,:4]),'56',r(A[4:,4:]),'across',r(np.r_[A[:4,4:].ravel(),A[4:,:4].ravel()]),'uni',u.round(2),'held',h,n)
    if m=='peak' and nm=='all': print(A.round(2), 'without S1: in',r(A[1:4,1:4]),'across',r(np.r_[A[1:4,4:].ravel(),A[4:,1:4].ravel()]))
E
PY=executed/farrokhi-2020/.venv/bin/python
time ($PY $TMPDIR/ht.py base >$TMPDIR/h1.txt 2>&1 & $PY $TMPDIR/ht.py speed >$TMPDIR/h2.txt 2>&1 & wait); cat $TMPDIR/h1.txt $TMPDIR/h2.txt
grep -n "between the Cs and As\|readings\|(b)" claims/farrokhi-2020.yaml | sed -n 1,40p; grep -n -A40 "id: fig4-informative" claims/farrokhi-2020.yaml
```

```
real	0m18.584s
user	0m30.830s
sys	0m2.568s
base None all in14 0.65-0.81 56 0.65-0.72 across 0.20-0.38 uni [0.32 0.4  0.34 0.3  0.59 0.66] held 0.9 [792, 909, 699, 637, 796, 848]
base None clean in14 0.65-0.81 56 0.65-0.72 across 0.20-0.38 uni [0.39 0.45 0.44 0.38 0.56 0.61] held 0.8461538461538461 [792, 909, 699, 637, 796, 848]
base height_speed all in14 0.69-0.81 56 0.65-0.74 across 0.19-0.35 uni [0.27 0.41 0.38 0.35 0.66 0.66] held 0.95 [264, 384, 420, 474, 657, 508]
base height_speed clean in14 0.69-0.81 56 0.65-0.74 across 0.19-0.35 uni [0.25 0.37 0.32 0.35 0.61 0.7 ] held 0.8461538461538461 [264, 384, 420, 474, 657, 508]
base peak all in14 0.38-0.88 56 0.58-0.68 across 0.25-0.55 uni [0.44 0.39 0.36 0.34 0.64 0.58] held 0.9 [8, 87, 183, 498, 533, 140]
[[ nan 0.56 0.45 0.56 0.55 0.49]
 [0.88  nan 0.64 0.64 0.38 0.38]
 [0.38 0.63  nan 0.79 0.36 0.38]
 [0.88 0.55 0.79  nan 0.3  0.25]
 [0.25 0.47 0.29 0.27  nan 0.58]
 [0.44 0.38 0.31 0.27 0.68  nan]] without S1: in 0.55-0.79 across 0.25-0.47
base peak clean in14 0.38-0.88 56 0.58-0.68 across 0.25-0.55 uni [0.06 0.48 0.28 0.29 0.64 0.61] held 0.9230769230769231 [8, 87, 183, 498, 533, 140]
speed None all in14 0.59-0.68 56 0.59-0.61 across 0.35-0.50 uni [0.37 0.41 0.4  0.42 0.55 0.59] held 0.9 [1163, 1689, 1073, 1072, 1041, 1420]
speed None clean in14 0.59-0.68 56 0.59-0.61 across 0.35-0.50 uni [0.53 0.46 0.53 0.52 0.59 0.53] held 0.9230769230769231 [1163, 1689, 1073, 1072, 1041, 1420]
speed height_speed all in14 0.59-0.69 56 0.62-0.73 across 0.30-0.44 uni [0.37 0.41 0.38 0.38 0.61 0.65] held 1.0 [721, 750, 808, 930, 823, 839]
speed height_speed clean in14 0.59-0.69 56 0.62-0.73 across 0.30-0.44 uni [0.39 0.42 0.4  0.43 0.61 0.6 ] held 0.8461538461538461 [721, 750, 808, 930, 823, 839]
speed peak all in14 0.52-0.64 56 0.60-0.66 across 0.32-0.47 uni [0.4  0.43 0.36 0.36 0.62 0.62] held 0.9 [399, 502, 640, 977, 809, 530]
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json
p='entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb'; raw=open(p).read(); nb=json.loads(raw)
C=nb['cells']; g=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b): s=g(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
rep(10,"say which naming is the usual one.","say which naming is the usual one. A classifier that follows the size of a movement could flip too, as in S1 to S4 the file's left hand makes the larger excursions and in S5 and S6 the right one. The test is therefore repeated with the hands matched, in training and in testing, for height and speed at each sample, and for the peak height of the excursion.")
rep(12,"b_, A_, u_, h_ = de.hand_transfer(D, rd, kp)","b_, A_, u_, h_, _ = de.hand_transfer(D, rd, kp)")
put(12,g(12)+'''
print("\\nthe same on movements of matched size (unilateral sessions pooled per hand):")
rg = lambda *a: "%.2f to %.2f" % (np.nanmin(np.concatenate([x.ravel() for x in a])), np.nanmax(np.concatenate([x.ravel() for x in a])))
for mt in ("height_speed", "peak"):
    for ln, rd in (("base labels", {}), ("speed labels", dict(label="speed", thr=1.0))):
        for cn, kp in (("all unilateral sessions", lambda k, d: True), ("clean unilateral sessions", low)):
            b_, A_, u_, h_, n_ = de.hand_transfer(D, rd, kp, mt)
            print(f"matched by {mt}, {ln}, {cn}: between S1-S4 {rg(A_[:4, :4])}, S5 with S6 {rg(A_[4:, 4:])}, across {rg(A_[:4, 4:], A_[4:, :4])} (without S1: {rg(A_[1:4, 1:4])} and {rg(A_[1:4, 4:], A_[4:, 1:4])}) | trained on the unilateral sessions (held-out told right {h_:.0%}): S1 to S6 {u_.round(2)} | samples per hand {n_}")''')
put(15,g(15)+'''
oth = mn[mn.paradigm != "Ipsilateral"]["50 Hz"].max(); ip = mn[mn.paradigm == "Ipsilateral"]["50 Hz"]
print("largest at 50 Hz outside the ipsilateral sessions %.1f; ipsilateral sessions above it: %d of 10, from %.1f; the others at most %.1f" % (oth, (ip > oth).sum(), ip[ip > oth].min(), ip[ip <= oth].max()))''')
rep(44,'''(("z", "train"), ("z", "test"), ("log", "train"), ("log", "test")))
''','''(("z", "train"), ("z", "test"), ("log", "train"), ("log", "test")))
print("sessions of 6 with the LDA outputs further apart, every reading against every variant (u normalised or log power, training or testing samples):")
for n, L in F6.items(): print(f"   {n:26s}", {f"{u} {w}": int(sum(o["v", w] > o[u, w] for o in L)) for u in ("z", "log") for w in ("train", "test")}, "smallest ratio LDA / low-level %.2f" % min(o["v", w] / o[u, w] for o in L for u in ("z", "log") for w in ("train", "test")))
''')
F6O="The testing samples, to which the filters were not fitted, and the unnormalised log power give the same outcome in all readings."
F6N="The testing samples, to which the filters were not fitted, and the unnormalised log power give six of six sessions too, under every reading of the labels, the interval and the averaging of the spectrum."
rep(45,F6O,F6N)
LOW=" Recording quality may hide the difference in beta. Against the three ipsilateral sessions with little mains interference both theta-alpha (+0.136, p = 4e-5) and beta (+0.106, p = 0.0005) are significantly better for ipsilateral movement."
rep(64,"The finding is not found with a centred interval or with random folds.","The finding is not found with a centred interval or with random folds."+LOW)
rep(146,"With random folds it has no advantage in ipsilateral movement.","With random folds it has no advantage in r in ipsilateral movement, though its NRMS stays below the Kalman filter's (by 0.024 to 0.026).")
rep(146,"so the difference cannot be put down to the hand.","so the difference cannot be put down to the hand. For the same reason the missing ipsilateral advantage in beta may come from recording quality, as it is there against the three ipsilateral sessions with little interference.")
rep(146,"though the time course shows a slow rise.","though after isolated movements gamma3 rises within 2 to 3 s of the end of the movement and then decays slowly, over 12 s or more.")
rep(146,"far stronger in seven of the ten ipsilateral sessions than elsewhere.","in six of the ten ipsilateral sessions (2754 and more) far stronger than in any other session (1023 at most).")
rep(146,"point to S1 to S4 as the reversed ones.","point to S1 to S4 as the reversed ones, which is likely and not certain. The size of the movements does not explain it, since the split stays when the hands are matched for height and speed (0.65 to 0.81 within the groups, 0.19 to 0.35 across).")
ind=1 if raw.startswith('{\n "') else None
out=json.dumps(nb,indent=ind,ensure_ascii='\\u' in raw)+('\n' if raw.endswith('\n') else '')
open(p,'w').write(out)
p='entries/farrokhi-2020/README.md'; s=open(p).read()
a="""consistent with the electrode numbering of Figure 1(c); and which sessions the paper's example
figures show. The mean of the AR spectrum over a band was checked against 20000 frequencies. The files of four
bilateral sessions name the two hands the other way round from the other two, and the results per
hand are given with the names corrected. This"""
b="""consistent with the electrode numbering of Figure 1(c); and which sessions the paper's example
figures show. The mean of the AR spectrum over a band was checked against 20000 frequencies. The files of four
bilateral sessions name the two hands the other way round from the other two. The names in those four
are the likely wrong ones, and the results per hand are given with them exchanged. This"""
assert a in s; open(p,'w').write(s.replace(a,b))
E
python3 $TMPDIR/edit2.py && git diff --stat && git diff entries/farrokhi-2020/README.md | tail -15
python3 -c "
import yaml;s=open('attempts/farrokhi-2020-01.yaml').read();d=yaml.safe_load(s)
for w in (98,99,100,101,102,103,104,105,106,108,110): print(w, yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s)
print([x['agrees'] for x in d['verifications'][0]['results']].count(True), d['verifications'][0]['by'])"
```

```
entries/farrokhi-2020/README.md                    |  4 +-
 entries/farrokhi-2020/decode.py                    | 56 +++++++++++++++++++---
 .../farrokhi-2020/reproduce_farrokhi_2020.ipynb    | 29 +++++++----
 3 files changed, 71 insertions(+), 18 deletions(-)
diff --git a/entries/farrokhi-2020/README.md b/entries/farrokhi-2020/README.md
index 35835985..24ba88b5 100644
--- a/entries/farrokhi-2020/README.md
+++ b/entries/farrokhi-2020/README.md
@@ -55,8 +55,8 @@ against the description; that ECoG and motion share a clock in every session, by
 with the labels shifted in time; that no recording is deposited twice; that the channel order is
 consistent with the electrode numbering of Figure 1(c); and which sessions the paper's example
 figures show. The mean of the AR spectrum over a band was checked against 20000 frequencies. The files of four
-bilateral sessions name the two hands the other way round from the other two, and the results per
-hand are given with the names corrected. This and the other problems found are in the attempt record,
+bilateral sessions name the two hands the other way round from the other two. The names in those four
+are the likely wrong ones, and the results per hand are given with them exchanged. This and the other problems found are in the attempt record,
 [`attempts/farrokhi-2020-01.yaml`](../../attempts/farrokhi-2020-01.yaml).
 
 - `reproduce_farrokhi_2020.ipynb`: the analysis, about 25 minutes.
98 False
[... 11 more lines not kept]
```

**Agent**

The record round-trips at width 100, so the diff will stay small. I'll smoke-test the edited cells on cached data and write the record in the same step.

**Agent calls Bash**

```bash
cat > $TMPDIR/smoke.py <<'E'
import sys,os,pickle,json
os.environ.update(OPENBLAS_NUM_THREADS='2',MPLBACKEND='Agg')
sys.path.insert(0,'entries/farrokhi-2020')
nb=json.load(open('entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb')); g=lambda i:''.join(nb['cells'][i]['source'])
os.chdir('entries/farrokhi-2020'); exec(g(1))
D=pickle.load(open(os.environ['TMPDIR']+'/D.pkl','rb'))
for d in D.values(): d['lp40']=d['lp']
exec(g(9)); exec(g(12)); exec(g(15))
BIL=[k for k in D if k[0]=='Bilateral']; R5={n:r for n,r in de.READINGS.items() if n=='base' or n[:3] in('O1a','O1b','O2b','AR ')}; O={}
exec(g(44))
E
cat > $TMPDIR/rec.py <<'E'
import yaml,re
P='attempts/farrokhi-2020-01.yaml'; d=yaml.safe_load(open(P)); o={x['claim']:x for x in d['outcomes']}
ref=[x for x in o['fig14-right-hand-performance']['deviations']]; imp=o['fig12-ipsi-improvement']['deviations']
def pick(L,start): r=[x for x in L if x.startswith(start)]; assert len(r)==1,start; return r[0]
D=dict(O1=pick(ref,'Assumed (O1)'),O2=pick(ref,'Assumed (O2)'),O3=pick(ref,'Assumed (O3)'),O4=pick(ref,'Assumed (O4)'),TEST=pick(ref,'Assumed that the testing data'),GRID=pick(ref,'Assumed that "the average'),O5=pick(imp,'Assumed (O5)'))
HO=pick(ref,'Assumed that the hand names'); HN=HO+' The split stays when the two hands are matched for the height and speed of their movements.'
Q=dict(O1='how were movement samples labelled',O2='where does the 1 s interval lie about the sampling time',O3='how were the ten folds formed',O4='does the state model have a constant term',TEST='which minutes of the longer recordings were tested',GRID='at which frequencies was the AR spectrum averaged in a band')
NM=dict(O1='O1',O2='O2',O3='O3',O4='O4',O5='O5',O6='O6',O7='O7',TEST='the testing stretch',GRID='the averaging of the spectrum in a band',SCALE='the scaling of the LDA outputs',PCA='the components used for the state under PCA')
LONG='how were movement samples labelled, where does the 1 s interval lie about the sampling time, how were the ten folds formed, does the state model have a constant term, and which minutes of the longer recordings were tested?'
UQ=' Which test, and which unit, lies behind the p-value is also open.'
def join(a): return a[0] if len(a)==1 else ', '.join(a[:-1])+(', and ' if len(a)>2 else ' and ')+a[-1]
def trim(c,keep,none,unit=False):
    x=o[c]; dv=x['deviations']; new=[]
    for s in dv:
        k=next((k for k,v in D.items() if v==s),None)
        if k and k not in keep: assert k in none,(c,k); continue
        if s.startswith('Assumed (O6)') and 'O6' in none: continue
        if s.startswith('Assumed (O6, O7)') and 'O6' in none: continue
        if s.startswith('The 21 LDA outputs') and 'SCALE' in none: continue
        if s.startswith('Assumed that under PCA') and 'PCA' in none: continue
        new.append(s)
    for k in keep: assert any(D[k]==s for s in new),(c,k)
    new.append('Open details '+' and '.join([', '.join(NM[k] for k in none[:-1]),NM[none[-1]]])+' were each run; none changes the outcome. The base reading of each is given at the top of the notebook.' if len(none)>1 else '')
    x['deviations']=[s for s in new if s]
    n=x['notes']
    if LONG in n:
        q=join([Q[k] for k in keep]) if keep else ''
        if q: n=n.replace(LONG,q+'?')
        elif "S4? Also, "+LONG in n: n=n.replace(' Also, '+LONG,'')
        else: n=n.replace("For the paper's authors, "+LONG+UQ,"For the paper's authors, which test, and which unit, lies behind the p-value?")
        if keep and not unit: n=n.replace(UQ,'')
        if not keep: n=n.replace(UQ,'')
    x['notes']=n
A=['O1','O2','O3','O4']
trim('fig8-contra-better-high-bands',['O1','GRID'],['O2','O3','O4','TEST'],True)
trim('fig8-ipsi-better-low-bands',['O2','O3'],['O1','O4','O6','TEST','GRID'])
for c in('fig8-ipsi-best-bands','fig8-contra-best-bands'): trim(c,[],A+['TEST','GRID'],True)
trim('fig9b-contra-example',['O1','O2','O3'],['O4','O5','TEST','GRID'])
trim('fig11ab-r-all-above-diagonal',['O1','O3'],['O2','O4','O5','TEST','GRID'])
trim('fig12-ipsi-improvement',['O2','O3'],['O1','O4','O5','O6','O7','TEST','GRID'])
trim('fig12-contra-performance',['O3'],['O1','O2','O4','O5','TEST','GRID'])
trim('fig12-unilateral-nrms-improvement',['O3'],['O1','O2','O4','O5','TEST','GRID'],True)
trim('ipsi-contra-no-difference',['O2','O3'],['O1','O4','O6','TEST','GRID'])
trim('fig13-bilateral-example',['O1','O3'],['O2','O4','GRID','SCALE'] if False else ['O2','O4','TEST','GRID','SCALE'])
trim('fig11c-bilateral-better-than-others',[],A+['O5','TEST','GRID','SCALE'],True)
trim('fig14-right-hand-performance',['O1','O3','O4'],['O2','TEST','GRID','SCALE'])
trim('fig14-left-hand-performance',[],A+['TEST','GRID','SCALE'])
trim('fig14-average-performance',['O1','O3','TEST'],['O2','O4','GRID','SCALE'])
trim('left-right-hand-no-difference',['O1'],['O2','O3','O4','TEST','GRID','SCALE'],True)
trim('fig15-right-hand-lda-pls-better',[],A+['O6','O7','TEST','GRID','SCALE','PCA'])
trim('fig15-left-hand-lda-pls-better',[],A+['TEST','GRID','SCALE','PCA'])
# fig13: what the testing stretch does there
x=o['fig13-bilateral-example']; x['deviations']=[s.replace('the testing stretch, ','all data after training for testing, ') if s.startswith('Open details') else s for s in x['deviations']]
# fig4
x=o['fig4-informative-sites-low-bands']; dv=x['deviations']
dv.insert(1,'Assumed that "between the Cs and As" (section 3.1) means all electrodes from the arcuate to the labelled central sulcus, the first reading of the criterion, as nothing in the passage limits it. With only those anterior to the unlabelled curve, the second reading, 8 of the 10 pairs hold and the outcome is partial.')
dv.remove(D['GRID']); dv.append('The averaging of the spectrum in a band was run both ways and does not change the outcome.')
x['notes']=x['notes'].replace('Is the channel order','Which electrodes count as between the central and arcuate sulci? Is the channel order')
x=o['fig4-ipsi-contra-maps-differ']; x['deviations']=[s for s in x['deviations'] if s!=D['GRID'] and s!=D['O2'] and not s.startswith('Assumed (O8)')]+['The mutual information estimator (O8), the place of the interval (O2) and the averaging of the spectrum in a band are not given. Each was run in every reading and none changes the outcome.']
a="For the paper's authors, which estimator of mutual information was used, on which samples?"; assert a in x['notes']
x['notes']=x['notes'].replace(a,"For the paper's authors, against which bands, and in shape or in level, are the maps called different?")
for x in d['outcomes']: x['deviations']=[HN if s==HO else s for s in x.get('deviations',[])] or x.pop('deviations',None) if 'deviations' in x else None
for x in d['outcomes']:
    if x.get('deviations') is None: x.pop('deviations',None)
# text the outputs do not support
def sub(t,a,b): assert t.count(a)==1,(a,t[:80]); return t.replace(a,b)
F6O="The testing samples, to which the filters were not fitted, and the unnormalised log power give the same outcome in all readings."
F6N="The testing samples, to which the filters were not fitted, and the unnormalised log power give six of six sessions too, under every reading of the labels, the interval and the averaging of the spectrum."
o['fig6-lda-separates-states']['notes']=sub(o['fig6-lda-separates-states']['notes'],F6O,F6N)
LOW=" Recording quality may hide the difference in beta. Against the three ipsilateral sessions with little mains interference both theta-alpha (+0.136, p = 4e-5) and beta (+0.106, p = 0.0005) are significantly better for ipsilateral movement."
s="The finding is not found with a centred interval or with random folds."; o['fig8-ipsi-better-low-bands']['notes']=sub(o['fig8-ipsi-better-low-bands']['notes'],s,s+LOW)
F=d['findings']
F[0]['statement']=sub(F[0]['statement'],"This second test is weaker, as it is near chance when movement is labelled by speed and only unilateral sessions with little mains interference are used.","This second test is weaker. When movement is labelled by speed and only unilateral sessions with little mains interference are used, S1, S3 and S4 score 0.52 to 0.53, which no longer points to them. The size of the movements does not explain the split. With the two hands matched for height and speed the accuracy is 0.69 to 0.81 among S1 to S4, 0.65 to 0.74 between S5 and S6 and 0.19 to 0.35 across the groups, and the unilateral sessions agree with the names in S5 and S6 (0.66 each) and not in S1 to S4 (0.27 to 0.41), also with speed labels and the cleaner sessions (0.60 and 0.61 against 0.39 to 0.43).")
F[2]['statement']=sub(F[2]['statement'],"the lowest of 2500 random orders being -0.132)","the lowest of 2500 random orders being -0.132, printed by the cell tagged finding-electrode-order)")
F[8]['statement']=sub(F[8]['statement'],"the state-based method loses its advantage in ipsilateral movement.","the state-based method loses its advantage in r in ipsilateral movement, while its NRMS stays below the Kalman filter's.")
# round 1, a remark not carried over
r1={x['claim']:x for x in d['verifications'][0]['results']}
r1['fig13-bilateral-example']['reason']+=' The Figure 13 stretch runs to about 12.11 min, slightly past the base window. That rules out "last 4 min" for S1 but does not confirm 8-12 min.'
r1['fig13-bilateral-example']['response']+=' The testing window stays an assumption.'
# round 2
G='It follows from its criterion under the stated base reading. '; U=G+'Unchanged from round 1, and I still agree.'
N='No change of outcome.'
LST=' The list of assumptions now names only those that change the outcome, and the other open details are given together as run without effect. The questions to the authors in the notes are cut in the same way.'
T={c:(U,N) for c in o}
def t(c,r,s): assert c in T; T[c]=(r,s)
for c in('fig8-contra-better-high-bands','fig9b-contra-example','fig11ab-r-all-above-diagonal','fig12-ipsi-improvement','fig12-unilateral-nrms-improvement','ipsi-contra-no-difference'): t(c,U,N+LST)
FO=' Random folds change ten outcomes. This is disclosed. Block folds are the better choice because neighbouring intervals overlap by 900 ms.'
t('fig4-informative-sites-low-bands',G+'The outcome also rests on reading "between Cs and As" as all electrodes; reading (b) gives 8/10 (cell 27). The notes say so, but the deviations list does not name it as an assumption.',N+' The reading of "between the Cs and As" is now in the deviations as an assumption, with the question to the authors in the notes. The averaging of the spectrum, which changes nothing, is no longer listed as one.')
t('fig4-ipsi-contra-maps-differ',U,N+' The estimator, the interval and the averaging of the spectrum change nothing here and are no longer listed as assumptions. The reading of the criterion is the one that does.')
t('fig6-lda-separates-states',G+'Not supported as written, the sentence that the testing samples and the log power "give the same outcome in all readings". Cell 44 runs those two variants under the base labels only.',N+' The two variants are now printed under every reading of the labels, the interval and the averaging of the spectrum. All give six of six sessions, and the sentence says what was run.')
t('fig7-ers-gamma-after-movement',G+"Merged and isolated movements reach at most 2/8 (cell 55), so not_reproduced is now secure under the criterion's baseline. The summary's \"the time course shows a slow rise\" is not supported. Cell 55 shows a fast rise and a slow decay.",N+' The summary now says that gamma3 rises within 2 to 3 s of the end of an isolated movement and then decays slowly.')
t('fig8-ipsi-better-low-bands',G+'Against the three cleaner ipsilateral sessions, theta-alpha (p=4e-5) and beta (p=0.0005) are both significantly better ipsilaterally (cell 58). Neither cell 64 nor the notes mention this. The partial outcome for beta may therefore reflect recording quality.',N+' The comparison is now in the conclusion, the notes and the summary.'+LST)
t('fig8-contra-better-high-bands',G+'B3, recording quality, is resolved for the high bands; the caveat accompanies the outcome.',N+LST)
for c in('fig8-ipsi-best-bands','fig8-contra-best-bands','fig11c-bilateral-better-than-others'): t(c,G+'The record lists assumptions that do not change the outcome. Only the unit and test choice matters.',N+LST)
t('fig15-left-hand-lda-pls-better',G+'The record lists assumptions that do not change the outcome. Only the unit and test choice matters.',N+LST+' The exchange of the hands stays in the list, as the measured values use it.')
t('fig12-contra-performance',G+'The record lists assumptions that do not change the outcome. Only the folds matter.',N+LST)
for c in('fig12-ipsi-performance','fig12-unilateral-nrms','fig9a-ipsi-example'): t(c,G+'With random folds it becomes not_reproduced. This is disclosed. Block folds are the better choice because neighbouring intervals overlap by 900 ms.',N)
t('fig10-contra-reach-example','The S7 values are printed (cell 80) and blocked stands.',N)
t('fig13-bilateral-example',G+'The bilateral test window is disclosed, not resolvable from the data. The Figure 13 traces follow the peak times.',N+LST+' The remark of round 1 on the testing window is added to the reason given there.')
SZ=' The alternative the verifier named, a classifier that follows the size of the movements, is now tested (see findings).'
HB=' It would be reproduced with the files\' names. '
t('fig14-right-hand-performance','Changed from reproduced. I agree, given that the hands of S1 to S4 are exchanged. Cell 118 gives 5/6; r in X is 0.478, where 0.49 is needed. With the files\' names it is 6/6.',N+SZ+LST)
t('fig14-left-hand-performance','Changed from reproduced. I agree, given that the hands of S1 to S4 are exchanged. Cell 121 gives 5/6; NRMS in Y is 0.132, where 0.13 is the limit. The miss is 0.002 and would pass if rounded to the paper\'s two decimals. With the files\' names it is 6/6. Only the hand names matter among the assumptions listed.',N+' The values are compared unrounded for every claim since round 1.'+SZ+LST)
t('left-right-hand-no-difference','Changed from reproduced. I agree, given that the hands of S1 to S4 are exchanged. Cell 133 shows that r differs, p=0.031; with one value per session p=0.078. With the files\' names p=0.53.',N+SZ+LST)
t('fig15-right-hand-lda-pls-better','Changed from reproduced. I agree, given that the hands of S1 to S4 are exchanged. In cell 138 three of four differences are out of tolerance. With the files\' names all four are within. Only the hand names matter among the assumptions listed.',N+SZ+LST)
t('fig14-average-performance',U,N+LST)
d['verifications'].append(dict(date='2026-12-22',kind='agent',by=d['verifications'][0]['by'],
 reviewed='The full executed notebook of the first revision with its conclusions and summary, the helper modules, the README, this record and the claims file, with the paper under paper/.',
 results=[dict(claim=c,agrees=True,outcome=o[c]['outcome'],reason=T[c][0],response=T[c][1]) for c in o],
 findings=[dict(finding=1,agrees=True,reason='Cell 12 shows what the finding states. The inconsistency between the two groups is well shown. That S1-S4 are the wrong ones is less certain, and the finding says "likely". With speed labels and only the cleaner unilateral sessions, S1, S3 and S4 score 0.52-0.53, which no longer points to them. One alternative was not tested. In S1-S4 the file\'s left hand has the larger Z excursion, and in S5-S6 the right has, so a classifier that follows movement size could also flip between the groups. critical is right. The data are filed under the wrong hand label, nothing in the files or the description shows it, and per-hand results pooled over the six sessions come out wrong.',
 response='The rating stays. The alternative was tested by repeating the classification on movements of the two hands matched for height and speed, and for the peak height of the excursion. Matched for height and speed, the split between the groups stays (0.65 to 0.81 within them, 0.19 to 0.35 across) and the unilateral sessions point to S1 to S4 under every label, also with speed labels and the cleaner sessions (0.39 to 0.43). Matched for peak height only 8 samples per hand are left in S1, and the other sessions agree. The statement now gives these numbers and the 0.52 to 0.53.')]))
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
E
python3 - <<'E'
p='entries/farrokhi-2020/README.md'; s=open(p).read()
s=s.replace("""bilateral sessions name the two hands the other way round from the other two. The names in those four
are the likely wrong ones, and the results per hand are given with them exchanged. This and the other problems found are in the attempt record,
""","""bilateral sessions name the two hands the other way round from the other two. The names in those four
are the likely wrong ones, and the results per hand are given with them exchanged. This and the
other problems found are in the attempt record,
"""); open(p,'w').write(s)
E
cp attempts/farrokhi-2020-01.yaml $TMPDIR/orig.yaml
(executed/farrokhi-2020/.venv/bin/python $TMPDIR/smoke.py > $TMPDIR/sm.txt 2>&1 & python3 $TMPDIR/rec.py > $TMPDIR/rec.txt 2>&1 & wait); cat $TMPDIR/rec.txt; grep -v "^    (" $TMPDIR/sm.txt | cut -c1-420 | tail -75; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec2.py <<'E'
import yaml
P='attempts/farrokhi-2020-01.yaml'; d=yaml.safe_load(open(P)); o={x['claim']:x for x in d['outcomes']}
dv=o['fig9b-contra-example']['deviations']; i=[n for n,s in enumerate(dv) if s.startswith('Assumed the values cover the 3 min')]; assert len(i)==1
dv[i[0]]='Scored over the 3 min drawn. The 5 min of testing data were run as well and give the same outcome.'
for r in d['verifications'][1]['results']:
    r['response']=r['response'].replace('The list of assumptions now names only those that change the outcome,','Of the details of the method the paper leaves open, only those that change the outcome are now listed as assumptions,')
    if r['claim']=='fig14-average-performance': r['response']+=' The exchange of the hands stays in the list, as the measured values use it.'
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/rec2.py
cat > $TMPDIR/chk.py <<'E'
import yaml,json,re
d=yaml.safe_load(open('attempts/farrokhi-2020-01.yaml')); old=yaml.safe_load(open(__import__('os').environ['TMPDIR']+'/orig.yaml'))
nb=json.load(open('entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb')); C=nb['cells']; res={}
for i,c in enumerate(C):
    t=(c['metadata'].get('tags') or [''])[0]
    if t.startswith('claim:'): 
        for e in C[i+1:i+3]:
            s=''.join(e['source'])
            if s.startswith('**Result'): res[t[6:]]=re.sub(r'^\*\*Result.*?\*\*\s*','',s).split('\n\n')[0].strip(); break
for a,b in zip(d['outcomes'],old['outcomes']):
    c=a['claim']; assert a['outcome']==b['outcome'] and a.get('assumed')==b.get('assumed') and a.get('measured')==b.get('measured')
    if c in res and not a['notes'].startswith(res[c]): print('NOTE MISMATCH',c,'|',res[c][:80],'|',a['notes'][:80])
    if a['notes']!=b['notes']: q=a['notes'].find("For the paper's"); print('*',c,'...',a['notes'][q:] if q>=0 else '')
    if a.get('deviations')!=b.get('deviations'): print('   ',c,len(b['deviations']),'->',[x[:60] for x in a['deviations']])
txt=open('attempts/farrokhi-2020-01.yaml').read()+''.join(''.join(c['source']) for c in C if c['cell_type']=='markdown')+open('entries/farrokhi-2020/README.md').read()
print('em dash','—' in txt,'rather' in txt.lower(), len(res))
for r in d['verifications'][1]['results']: print('-',r['claim'],'|',r['reason'],'|',r['response'])
E
(python3 tools/entry.py all entries/farrokhi-2020 > $TMPDIR/all.txt 2>&1; echo exit $? >> $TMPDIR/all.txt) &
python3 $TMPDIR/chk.py > $TMPDIR/chk.txt 2>&1; wait; tail -25 $TMPDIR/all.txt; cat $TMPDIR/chk.txt; date -u
```

```
Installed kernelspec registry-farrokhi-2020 in executed/farrokhi-2020/.venv/share/jupyter/kernels/registry-farrokhi-2020
0 error(s)
pass  reproduce_farrokhi_2020.ipynb  (1131 s)
exit 0
* fig4-informative-sites-low-bands ... For the paper's authors, which estimator of mutual information was used, on which samples? Which electrodes count as between the central and arcuate sulci? Is the channel order in the deposited files the numbering of Figure 1(c)?
    fig4-informative-sites-low-bands 5 -> ['Assumed that the channel order in the files is the electrode', 'Assumed that "between the Cs and As" (section 3.1) means all', 'Assumed (O8) a histogram estimate of mutual information with', 'Assumed (O2) that the 1 s interval ends at the sampling time', 'The paper judges the figure by eye. The measure and cut-off ', 'The averaging of the spectrum in a band was run both ways an']
* fig4-ipsi-contra-maps-differ ... For the paper's authors, against which bands, and in shape or in level, are the maps called different?
    fig4-ipsi-contra-maps-differ 5 -> ['Assumed the first reading of the criterion, shape against de', 'The paper judges the figure by eye. The measure and cut-off ', 'The mutual information estimator (O8), the place of the inte']
    fig5-lda-patterns-differ 3 -> ['Assumed that the hand names in the files of bilateral sessio', "Movement labels (O1), the interval's place (O2), the averagi", 'The paper judges the figure by eye. The measure and cut-off ']
    fig5-idle-weights-opposite-sign 3 -> ['The paper judges the figure by eye. The measure and cut-off ', 'Assumed that the hand names in the files of bilateral sessio', "Movement labels (O1), the interval's place (O2) and the scal"]
* fig6-lda-separates-states ... 
* fig8-contra-better-high-bands ... For the paper's authors, how were movement samples labelled and at which frequencies was the AR spectrum averaged in a band? Which test, and which unit, lies behind the p-value is also open.
    fig8-contra-better-high-b
[... 74 more lines not kept]
```

**Agent**

The full run passed in 19 minutes. Last check: compare the fresh outputs with the previous run's outcomes and with the new numbers in the text.

**Agent calls Bash**

```bash
python3 $TMPDIR/diss.py | diff - $TMPDIR/a.txt && echo "outcomes under every reading identical to previous run"
python3 $TMPDIR/d.py executed/farrokhi-2020/reproduce_farrokhi_2020.ipynb 147 | tail -42
python3 - <<'E'
import json
nb=json.load(open('executed/farrokhi-2020/reproduce_farrokhi_2020.ipynb')); o=lambda i:'\n'.join(''.join(x.get('text',[])) for x in nb['cells'][i]['outputs'])
print('errors',[i for i,c in enumerate(nb['cells']) if any(x['output_type']=='error' for x in c.get('outputs',[]))])
for i,k in((12,'matched by'),(15,'largest at'),(44,'smallest ratio'),(58,'variant, contra'),(55,'followed by 15 s'),(105,"    ['3/4")):
    for l in o(i).splitlines():
        if k in l: print(i,l[:900])
E
python3 tools/entry.py check entries/farrokhi-2020 | tail -5; git status --short --untracked-files=no; git diff --stat
```

```
outcomes under every reading identical to previous run
O["fig10-contra-reach-example"] = ("blocked", False)
print(pd.DataFrame([(c, o, "yes" if a else "") for c, (o, a) in O.items()], columns=["claim", "outcome", "rests on an assumption"]).to_string(index=False)); print(pd.Series([o for o, _ in O.values()]).value_counts().to_dict(), "| %.0f min" % ((time.time() - T0) / 60))
--- out
                              claim              outcome rests on an assumption
   fig4-informative-sites-low-bands           reproduced                    yes
         fig4-high-bands-widespread           reproduced                       
       fig4-ipsi-contra-maps-differ partially_reproduced                    yes
           fig5-lda-patterns-differ           reproduced                    yes
    fig5-idle-weights-opposite-sign           reproduced                       
          fig6-lda-separates-states           reproduced                       
          fig7-erd-theta-alpha-beta           reproduced                       
                fig7-weak-ers-delta partially_reproduced                       
      fig7-ers-gamma-after-movement       not_reproduced                       
      fig8-contra-better-high-bands           reproduced                    yes
         fig8-ipsi-better-low-bands partially_reproduced                    yes
               fig8-ipsi-best-bands partially_reproduced                    yes
             fig8-contra-best-bands partially_reproduced                    yes
                 fig9a-ipsi-example partially_reproduced                    yes
               fig9b-contra-example       not_reproduced                    yes
[... 55 more lines not kept]
```

**Agent**

The round-2 revision is finished. The full run passed in 19 minutes with no cell errors, and `entry.py check` gives 0 errors. Nothing is committed.

## Outcomes
**No outcome changed and none is proposed**, so no third round is needed. The verifier agreed with all 36: 14 reproduced, 19 partially reproduced, 2 not reproduced and 1 blocked. Every reading gives the same outcome as in the previous run.

## Added
- **Movement size and the hand names (critical finding):** the verifier noted that the hand classifier might be following movement size. I repeated the test with the two hands matched for height and speed.
  - **Result:** the split stays, with accuracy of 0.65 to 0.81 within the two session groups and 0.19 to 0.35 across them.
  - **Which names are wrong:** the unilateral sessions still point to S1 to S4, including in the setting the verifier found weakest.
  - **Rating:** it stays `critical`, as the verifier agreed. The names in S1 to S4 are still described as "likely" wrong.
  - **Limit:** matching on peak height leaves only 8 samples per hand in S1, so that version says little about S1.
- **`fig6-lda-separates-states`:** the testing-sample and log-power variants are now printed under every reading. All give 6 of 6 sessions.
- **Mains interference:** the notebook now prints which ipsilateral sessions exceed all others.

## Corrected
- **Unsupported sentences:** all four are fixed.
  - Interference is far stronger in six ipsilateral sessions, not seven.
  - With random folds, the state-based method loses its ipsilateral advantage in r only.
  - Gamma3 power rises quickly after movement and decays slowly.
  - The `fig6-lda-separates-states` sentence now says what was run.
- **`fig8-ipsi-better-low-bands`:** the text now says recording quality may hide the beta difference.
- **Assumptions:** `fig4-informative-sites-low-bands` now lists its reading of the region as an assumption. I shortened the over-long lists and the questions to the paper's authors, including for some claims the verifier had not named.
- **Smaller fixes:** I corrected the README wording on hand names, the `decode.py` docstring, the citation in finding 3, and the round-1 reason for `fig13-bilateral-example`.
- **Record:** round 2 is entered for all 36 claims and for finding 1.

## Not done
- **Hand names and fold type:** only the paper's authors can settle these. Both remain stated assumptions, with questions to the authors in the record.
- **Questions file:** the verifier found no misreading of the paper, so I added none.

## End of run

29 turns, 30 minutes, $2.78 at API prices, result: success.
